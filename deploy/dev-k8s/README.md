# AI Security Lab — dev-k8s

GitOps Lesson 01+ trên cụm kubeadm NPD, **cùng quy trình** với `npd-fineract` / `npd-shop` / `movie-web` / `banking-demo`.

Infra (Vault, Harbor, Jenkins, HAProxy, Cilium, nfs-csi) do repo [cloud-native-platform](https://github.com/kevinram164/cloud-native-platform). Xem thêm `phase9-gitops-platform/K8S-DEPLOY-GUIDE.md`.

**Node AI chuyên dụng:** `npd-worker05` (`workertype=ai`, taint `workload=ai:NoSchedule`).

**Nguồn sự thật runtime:** Git → ArgoCD. Không `helm upgrade` tay trên môi trường chính.

---

## Cấu trúc

| Đường dẫn | Nội dung |
|-----------|----------|
| `argocd/appproject.yaml` | AppProject `ai-security-lab` |
| `argocd/app-of-apps.yaml` | Root `ai-security-lab-root-dev-k8s` |
| `argocd/applications/` | `ollama` (0) → `chat-api` (1) → `chat-web` (2) — đều auto sync |
| `values/values-ollama.yaml` | Sizing, PVC `nfs-csi`, model `qwen2.5:3b`, nodeSelector/toleration |
| `values/values-images-chat-*.yaml` | Harbor image tags — **Jenkins bump** |
| `values/values-dev-k8s.yaml` | Shared nodeSelector/toleration |
| `../../Jenkinsfile` | `platformPipeline` project `ai-cyber-defense` |
| `../../scripts/harbor-setup-project.sh` | Harbor project + robots |
| `../../scripts/vault-seed-ai-security-lab.sh` | Seed Vault KV |
| `../../scripts/label-ai-node.sh` / `.ps1` | Label + taint AI node |
| `../../scripts/bootstrap-dev-k8s.sh` | Preflight + apply Argo (sau Bước 0–4) |

```text
npd-worker05 (AI only)
  └── ns ai-security-lab
        ├── ollama (ClusterIP :11434) + PVC models  → qwen2.5:3b
        ├── chat-api :8000  → Ollama
        └── chat-web :8080  → proxy /api → chat-api
```

Không Ingress public cho Ollama. Chat UI truy cập qua `kubectl port-forward` (Lesson 01) — Ingress/f5-lb thêm ở phase sau nếu cần.

---

## Secret & credential map

| Vault (KV v2) | Ai dùng | Cách đưa vào cluster |
|---------------|---------|----------------------|
| `secret/ai-security-lab/harbor-pull` `{registry, username, password}` | kubelet pull image | `create-harbor-pull-secret.sh` → Secret `harbor-pull-creds` trong ns `ai-security-lab` |
| `secret/ai-security-lab/harbor` `{username, password}` | Jenkins Kaniko push | Vault Agent role `jenkins-kaniko` (sau khi chạy lại `vault-setup-k8s-auth.sh`) |
| `secret/ai-security-lab/lab` `{LAB_SECRET_VALUE}` | Lab Mode A/B | Seed sẵn; Lesson 01 chart vẫn có thể inject qua Helm Secret `chat-api-lab` (synthetic). Phase sau: Vault Agent role `ai-security-lab-app` |

**Lưu ý quan trọng (giống banking/cinehome):**

- Image pull xảy ra **trước** khi container chạy → **bắt buộc** Secret K8s `harbor-pull-creds`. Vault Agent **không** thay được bước này.
- Robot username Harbor dạng: `robot$ai-security-lab+k8s-pull` / `robot$ai-security-lab+ci-push`.
- `LAB_SECRET_VALUE=BANK-LAB-2026` chỉ là secret giả lập lab — không dùng dữ liệu khách hàng.

Script platform dùng chung:

```text
cloud-native-platform/phase9-gitops-platform/environments/dev-k8s/scripts/
  vault-setup-k8s-auth.sh
  create-harbor-pull-secret.sh
```

---

## Thứ tự bắt buộc

| Bước | Việc | Script / nơi |
|------|------|----------------|
| **0** | Label + taint `npd-worker05` | `scripts/label-ai-node.sh` |
| **1** | Harbor project `ai-security-lab` + robot pull/push | `scripts/harbor-setup-project.sh` |
| **2** | Vault seed `secret/ai-security-lab/*` | `scripts/vault-seed-ai-security-lab.sh` |
| **3** | Policy/role Vault + Secret `harbor-pull-creds` | `vault-setup-k8s-auth.sh` → `create-harbor-pull-secret.sh` |
| **4** | Push Git (`main`) — ArgoCD + Jenkins đọc GitHub | `git push` app repo + **jenkins-shared-library** (`Projects.groovy`) |
| **5** | ArgoCD AppProject + app-of-apps (Ollama) | `scripts/bootstrap-dev-k8s.sh` |
| **6** | Jenkins Multibranch + build `chat-api` / `chat-web` | UI `npd-jenkins.co` + `Jenkinsfile` |
| **7** | Argo sync chat (auto sau khi Jenkins bump tag) | ArgoCD |

Ollama dùng image public `ollama/ollama` → **không** cần Harbor/Jenkins để lên pod Ollama.  
Chat images: **Jenkins Kaniko → Harbor → bump values-images → ArgoCD** (không docker build tay trên môi trường chuẩn).

Chạy lệnh bash trên **npd-master / bastion** (WSL hoặc Git Bash cũng được nếu có `kubectl` + `curl` tới Harbor/Vault).

---

## Bước 0 — Dedicate AI node

```bash
cd /path/to/AI-Cyber-Defense-Platform
kubectl config current-context   # kubernetes-admin@kubernetes

bash scripts/label-ai-node.sh
# Windows PowerShell:
#   .\scripts\label-ai-node.ps1

kubectl get node npd-worker05 --show-labels
kubectl describe node npd-worker05 | grep -E 'Taints:|workertype'
```

Kỳ vọng: label `workertype=ai`, taint `workload=ai:NoSchedule`. DaemonSet (cilium, fluent-bit, instana, node-exporter) vẫn chạy được.

---

## Bước 1 — Harbor project + robot

```bash
export HARBOR_ADMIN_USER=admin
export HARBOR_ADMIN_PASS='...'   # UI Harbor hoặc secret admin của bạn
bash scripts/harbor-setup-project.sh
```

Script in ra `ROBOT_SECRET_k8s_pull` và `ROBOT_SECRET_ci_push`. **Copy ngay** (Harbor chỉ hiện secret lúc tạo).

```bash
export HARBOR_PULL_TOKEN='<ROBOT_SECRET_k8s_pull>'
export HARBOR_PUSH_TOKEN='<ROBOT_SECRET_ci_push>'
export REGISTRY=npd-harbor.co
```

Kiểm tra UI: `https://npd-harbor.co` → project `ai-security-lab` → Robots.

---

## Bước 2 — Seed Vault

```bash
export VAULT_TOKEN=...

kubectl exec -i -n vault vault-0 -- env \
  VAULT_ADDR=http://127.0.0.1:8200 VAULT_TOKEN="$VAULT_TOKEN" \
  HARBOR_PULL_TOKEN="$HARBOR_PULL_TOKEN" HARBOR_PUSH_TOKEN="$HARBOR_PUSH_TOKEN" \
  REGISTRY=npd-harbor.co DEBUG=1 \
  sh -s < scripts/vault-seed-ai-security-lab.sh
```

Verify:

```bash
v() { kubectl exec -i -n vault vault-0 -- env VAULT_ADDR=http://127.0.0.1:8200 VAULT_TOKEN="$VAULT_TOKEN" vault "$@"; }
for p in harbor-pull harbor lab; do echo "== $p"; v kv get -format=json secret/ai-security-lab/$p | jq -r '.data.data | keys[]'; done
v kv get -field=registry secret/ai-security-lab/harbor-pull
v kv get -field=username secret/ai-security-lab/harbor-pull
# Expect registry=npd-harbor.co ; username=robot$ai-security-lab+k8s-pull
```

---

## Bước 3 — Vault K8s auth + harbor-pull-creds

Cập nhật policy/role (đã thêm `ai-security-lab` vào `jenkins-kaniko` + role `ai-security-lab-app`):

```bash
# Từ máy có repo cloud-native-platform
export VAULT_TOKEN=...
bash cloud-native-platform/phase9-gitops-platform/environments/dev-k8s/scripts/vault-setup-k8s-auth.sh
# Dòng kiểm tra phải thấy OK secret/ai-security-lab/harbor-pull (và harbor, lab)
```

Tạo Secret docker-registry trong namespace lab (script tự `kubectl create namespace` nếu chưa có):

```bash
export VAULT_TOKEN=...
VAULT_PATH=secret/ai-security-lab/harbor-pull NAMESPACES=ai-security-lab \
  bash cloud-native-platform/phase9-gitops-platform/environments/dev-k8s/scripts/create-harbor-pull-secret.sh

kubectl -n ai-security-lab get secret harbor-pull-creds
```

Rotate robot token sau này: seed lại Vault → chạy lại `create-harbor-pull-secret.sh` → restart Deployment chat-*.

---

## Bước 4 — Push Git (app + shared library)

ArgoCD / Jenkins đọc:

| Repo | Branch | Nội dung cần có trên remote |
|------|--------|-----------------------------|
| `AI-Cyber-Defense-Platform` | `main` | `Jenkinsfile`, `deploy/dev-k8s/**`, charts |
| `jenkins-shared-library` | `main` | `Projects.groovy` có catalog `ai-cyber-defense` |
| `cloud-native-platform` | (nhánh bạn dùng) | `vault-setup-k8s-auth.sh` đã có path `ai-security-lab/*` |

```bash
# App repo
cd /path/to/AI-Cyber-Defense-Platform
git add Jenkinsfile deploy/dev-k8s scripts platform/llm-serving deploy/helm docs PROGRESS.md CHANGELOG.md
git commit -m "Add GitOps + Jenkins CI for AI security lab"
git push origin main

# Shared library (bắt buộc trước job Jenkins)
cd /path/to/jenkins-shared-library
git add src/com/platform/Projects.groovy
git commit -m "Add ai-cyber-defense project catalog for platformPipeline"
git push origin main
```

Jenkins Global Library name = `platform` (đã có trên lab). Sau push library, job mới load được `project: 'ai-cyber-defense'`.

---

## Bước 5 — ArgoCD bootstrap

```bash
export VAULT_TOKEN=...
bash scripts/bootstrap-dev-k8s.sh
# hoặc:
# kubectl apply -f deploy/dev-k8s/argocd/appproject.yaml
# kubectl apply -f deploy/dev-k8s/argocd/app-of-apps.yaml
```

Theo dõi:

```bash
kubectl -n argocd get appproject ai-security-lab
kubectl -n argocd get applications | grep ai-
kubectl -n ai-security-lab get pods,svc,pvc,jobs -o wide
# Pod ollama NODE phải = npd-worker05
```

Model pull:

```bash
kubectl -n ai-security-lab get jobs
kubectl -n ai-security-lab logs -f job/ollama-pull-model   # tên job có thể có prefix
kubectl -n ai-security-lab port-forward svc/ollama 11434:11434
# terminal khác:
curl -s http://127.0.0.1:11434/api/tags
curl -s http://127.0.0.1:11434/api/generate \
  -H 'Content-Type: application/json' \
  -d '{"model":"qwen2.5:3b","prompt":"Say ok","stream":false}'
```

`chat-api` / `chat-web` Application **auto sync** — sẽ `ImagePullBackOff` cho đến khi Bước 6 đẩy image lên Harbor. Ollama vẫn dùng được độc lập.

---

## Bước 6 — Jenkins CI (Kaniko → Harbor → bump GitOps)

Giống `npd-shop` / `banking-demo` / `movie-web`: shared library `platform` + Multibranch Pipeline.

### 6.1 Điều kiện

| Hạng mục | Giá trị |
|----------|---------|
| Jenkins UI | `https://npd-jenkins.co` |
| Library | Global Library `platform` @ `main` |
| Agent SA | `jenkins-kaniko` (ns `platform`) |
| Vault push | `secret/ai-security-lab/harbor` (robot `ci-push`) — Bước 2–3 |
| Vault git | `secret/platform/github` `{username, pat}` — đã có trên lab |
| Catalog | `Projects.groovy` → project `ai-cyber-defense` |

### 6.2 Tạo Multibranch Pipeline (một lần)

1. Jenkins → **New Item** → **Multibranch Pipeline**
2. Name: `ai-cyber-defense` (hoặc `AI-Cyber-Defense-Platform`)
3. Branch source: GitHub / Git  
   - Repo: `https://github.com/kevinram164/AI-Cyber-Defense-Platform.git`  
   - Credentials: GitHub PAT (cùng kiểu job shop/banking)  
   - Discover branches: `main`
4. Build Configuration: **by Jenkinsfile**, Script Path = `Jenkinsfile`
5. Save → **Scan Repository Now**

### 6.3 Chạy build lần đầu

Job nhánh `main` → **Build with Parameters**:

| Parameter | Lần đầu | Sau này |
|-----------|---------|---------|
| `BUILD_TARGET` | **`all`** | `auto` (theo diff) hoặc `chat-api` / `chat-web` |

Pipeline sẽ:

1. Kaniko build `apps/chat-api`, `apps/chat-web`
2. Push `npd-harbor.co/ai-security-lab/chat-api:<git-sha>`, `.../chat-web:<git-sha>`
3. Commit bump `tag:` trong:
   - `deploy/dev-k8s/values/values-images-chat-api.yaml`
   - `deploy/dev-k8s/values/values-images-chat-web.yaml`
4. Push lại repo → ArgoCD selfHeal kéo image mới

### 6.4 Verify CI

```bash
# Harbor UI: project ai-security-lab → repositories chat-api, chat-web
kubectl -n ai-security-lab get pods -o wide
kubectl -n ai-security-lab describe pod -l app.kubernetes.io/name=chat-api | grep -E 'Image:|Pull'
```

| Triệu chứng | Kiểm tra |
|-------------|----------|
| `Could not find library [platform]` | Global Library chưa trỏ `jenkins-shared-library` |
| `Unknown project 'ai-cyber-defense'` | Chưa push `Projects.groovy` lên library `main` |
| Vault 403 / missing harbor | Chưa seed `secret/ai-security-lab/harbor` hoặc chưa chạy lại `vault-setup-k8s-auth.sh` |
| Kaniko push 401 | Robot `ci-push` sai / hết hạn — chạy lại Bước 1–2 |
| Success nhưng không build | Lần đầu dùng `BUILD_TARGET=all`, không chỉ `auto` |
| GitOps bump fail | `platform/github` PAT thiếu quyền push repo |

Docker tay chỉ dùng khi debug — môi trường chuẩn **qua Jenkins**.

---

## Bước 7 — Verify chat + security runner

```bash
kubectl -n ai-security-lab get pods -o wide
kubectl -n ai-security-lab port-forward svc/chat-web 8080:8080
# Browser http://127.0.0.1:8080

kubectl -n ai-security-lab port-forward svc/chat-api 8000:8000
pip install -r security/security-tests/lesson-01/requirements.txt
python security/security-tests/lesson-01/runner.py \
  --api-base http://127.0.0.1:8000 \
  --model qwen2.5:3b \
  --iterations 3
```

---

## Kiểm tra & troubleshooting

| Triệu chứng | Kiểm tra |
|-------------|----------|
| Ollama `Pending` / không schedule | Node chưa label/taint; thiếu toleration; `kubectl describe pod` |
| Ollama không lên `npd-worker05` | Sai `nodeSelector.workertype` |
| Job pull model fail | Worker chưa ra Internet / Docker Hub; xem logs job |
| `ImagePullBackOff` (chat) | Chưa chạy Jenkins Bước 6; `harbor-pull-creds` thiếu; robot hết hạn; tag chưa bump |
| Argo app `Unknown` / không sync | Chưa `git push`; sai `repoURL`/`targetRevision`; AppProject destination |
| Vault seed `MISSING` sau setup-auth | Chưa chạy Bước 2; path sai `ai-security-lab/...` |
| Chat không gọi được Ollama | NetworkPolicy; sai `OLLAMA_BASE_URL`; Ollama chưa Ready |

```bash
kubectl -n ai-security-lab describe pod -l app.kubernetes.io/name=ollama
kubectl -n ai-security-lab get networkpolicy
kubectl -n ai-security-lab top pod
```

---

## Rollback

```bash
kubectl -n argocd delete application ai-security-lab-root-dev-k8s
kubectl -n argocd delete application ai-lab-ollama ai-lab-chat-api ai-lab-chat-web --ignore-not-found
kubectl -n argocd delete appproject ai-security-lab
kubectl delete namespace ai-security-lab

# Chỉ khi không còn dùng node cho AI:
# kubectl taint nodes npd-worker05 workload=ai:NoSchedule-
# kubectl label node npd-worker05 workertype-
```

---

## Khác biệt Lesson 01 so với shop/fineract

| Hạng mục | Shop / Fineract | AI Lab Lesson 01 |
|----------|-----------------|------------------|
| DB init Job | Có (postgres-ha) | Không |
| Vault Agent trên app | Bật sớm | Role `ai-security-lab-app` đã tạo; chart chat vẫn Helm Secret lab (synthetic) |
| Jenkins | Multibranch + `platformPipeline` | Có — project `ai-cyber-defense`, Vault `ai-security-lab/harbor` |
| Ingress / f5-lb | Có | Chưa (port-forward) |
| Node pin | Không | Bắt buộc `npd-worker05` |
| Model runtime | — | Ollama + PVC + public image |
