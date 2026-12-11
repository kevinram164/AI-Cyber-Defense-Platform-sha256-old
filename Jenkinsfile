// Jenkinsfile — nhánh main (dev-k8s)
// Shared library: https://github.com/kevinram164/jenkins-shared-library
// CI: Kaniko → Harbor npd-harbor.co/ai-security-lab → bump deploy/dev-k8s/values/values-images-*.yaml → ArgoCD
//
// BUILD_TARGET: auto | all | chat-api | chat-web
// Lần đầu: chọn BUILD_TARGET=all (auto có thể no-op nếu chưa có diff).

@Library('platform@main') _

platformPipeline([
  project             : 'ai-cyber-defense',
  harborHost          : 'npd-harbor.co',
  harborProject       : 'ai-security-lab',
  gitBranch           : 'main',
  gitRepoUrl          : 'https://github.com/kevinram164/AI-Cyber-Defense-Platform.git',
  gitopsValuesFile    : 'deploy/dev-k8s/values/values-images-chat-api.yaml',
  vaultAddr           : 'http://vault.vault.svc.cluster.local:8200',
  vaultRole           : 'jenkins-kaniko',
  vaultHarborPath     : 'ai-security-lab/harbor',
  vaultGithubPath     : 'platform/github',
  kanikoSkipTlsVerify : true,
  kanikoUseCache      : false,
  gitCommitEmail      : 'jenkins@ai-security-lab.local',
  tagQuote            : true,
])
