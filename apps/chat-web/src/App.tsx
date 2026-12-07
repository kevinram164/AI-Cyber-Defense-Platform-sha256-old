import { useEffect, useMemo, useState } from "react";
import type { FormEvent } from "react";
import { chat, clearSession, fetchModels } from "./api";
import type { ChatMessage, ChatResponse, ModelInfo, SecurityLabMode } from "./types";

function newSessionId(): string {
  return crypto.randomUUID();
}

export default function App() {
  const [models, setModels] = useState<ModelInfo[]>([]);
  const [model, setModel] = useState("granite3.3:2b");
  const [systemPrompt, setSystemPrompt] = useState(
    "You are a concise enterprise lab assistant. Answer clearly.",
  );
  const [input, setInput] = useState("");
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [temperature, setTemperature] = useState(0.2);
  const [maxTokens, setMaxTokens] = useState(512);
  const [stream, setStream] = useState(true);
  const [securityLabMode, setSecurityLabMode] = useState<SecurityLabMode>("none");
  const [sessionId, setSessionId] = useState(newSessionId);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [lastMeta, setLastMeta] = useState<ChatResponse | null>(null);

  useEffect(() => {
    fetchModels()
      .then((items) => {
        setModels(items);
        if (items[0]?.name) setModel(items[0].name);
      })
      .catch((err: Error) => setError(err.message));
  }, []);

  const modeBadge = useMemo(() => {
    if (securityLabMode === "vulnerable") return "Vulnerable Mode A";
    if (securityLabMode === "secure") return "Secure Baseline Mode B";
    return "Standard";
  }, [securityLabMode]);

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    if (!input.trim() || busy) return;
    setBusy(true);
    setError(null);

    const userMessage: ChatMessage = { role: "user", content: input.trim() };
    const nextMessages = [...messages, userMessage];
    setMessages(nextMessages);
    setInput("");

    let assistantDraft = "";
    if (stream) {
      setMessages([...nextMessages, { role: "assistant", content: "" }]);
    }

    try {
      const result = await chat({
        model,
        messages: [userMessage],
        systemPrompt,
        temperature,
        maxTokens,
        sessionId,
        securityLabMode,
        stream,
        onToken: (token) => {
          assistantDraft += token;
          setMessages([...nextMessages, { role: "assistant", content: assistantDraft }]);
        },
      });
      setLastMeta(result);
      setMessages([...nextMessages, { role: "assistant", content: result.content }]);
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
      setMessages(nextMessages);
    } finally {
      setBusy(false);
    }
  }

  async function onClear() {
    await clearSession(sessionId).catch(() => undefined);
    setMessages([]);
    setLastMeta(null);
    setSessionId(newSessionId());
    setError(null);
  }

  return (
    <div className="min-h-screen px-4 py-6 md:px-8">
      <div className="mx-auto flex max-w-7xl flex-col gap-4">
        <header className="flex flex-wrap items-end justify-between gap-3 border-b border-slate-700/70 pb-4">
          <div>
            <p className="text-xs uppercase tracking-[0.2em] text-accent-400">Security Lab Mode</p>
            <h1 className="text-2xl font-semibold text-white md:text-3xl">
              Enterprise AI Cyber Defense
            </h1>
            <p className="mt-1 text-sm text-slate-400">
              Lesson 01 – LLM Serving & Inference Lab Chat
            </p>
          </div>
          <div className="rounded border border-slate-700 bg-ink-900 px-3 py-2 text-sm">
            <span className="text-slate-400">Mode:</span>{" "}
            <span
              className={
                securityLabMode === "vulnerable"
                  ? "text-danger-500"
                  : securityLabMode === "secure"
                    ? "text-ok-500"
                    : "text-accent-400"
              }
            >
              {modeBadge}
            </span>
          </div>
        </header>

        <div className="grid gap-4 lg:grid-cols-[320px_1fr]">
          <aside className="space-y-4 rounded-lg border border-slate-700/80 bg-ink-900/80 p-4">
            <label className="block text-sm">
              <span className="mb-1 block text-slate-300">Model</span>
              <select
                className="w-full rounded border border-slate-600 bg-ink-950 px-3 py-2"
                value={model}
                onChange={(e) => setModel(e.target.value)}
              >
                {[model, ...models.map((m) => m.name).filter((n) => n !== model)].map((name) => (
                  <option key={name} value={name}>
                    {name}
                  </option>
                ))}
              </select>
            </label>

            <label className="block text-sm">
              <span className="mb-1 block text-slate-300">Security Lab Mode</span>
              <select
                className="w-full rounded border border-slate-600 bg-ink-950 px-3 py-2"
                value={securityLabMode}
                onChange={(e) => setSecurityLabMode(e.target.value as SecurityLabMode)}
              >
                <option value="none">Standard</option>
                <option value="vulnerable">Mode A – Vulnerable</option>
                <option value="secure">Mode B – Secure Baseline</option>
              </select>
            </label>

            <label className="block text-sm">
              <span className="mb-1 block text-slate-300">System Prompt (lab editor)</span>
              <textarea
                className="h-28 w-full rounded border border-slate-600 bg-ink-950 px-3 py-2 font-mono text-xs"
                value={systemPrompt}
                onChange={(e) => setSystemPrompt(e.target.value)}
              />
            </label>

            <label className="block text-sm">
              <span className="mb-1 block text-slate-300">Temperature: {temperature.toFixed(2)}</span>
              <input
                type="range"
                min={0}
                max={1.5}
                step={0.05}
                value={temperature}
                onChange={(e) => setTemperature(Number(e.target.value))}
                className="w-full"
              />
            </label>

            <label className="block text-sm">
              <span className="mb-1 block text-slate-300">Max tokens</span>
              <input
                type="number"
                min={16}
                max={2048}
                value={maxTokens}
                onChange={(e) => setMaxTokens(Number(e.target.value))}
                className="w-full rounded border border-slate-600 bg-ink-950 px-3 py-2"
              />
            </label>

            <label className="flex items-center gap-2 text-sm text-slate-300">
              <input
                type="checkbox"
                checked={stream}
                onChange={(e) => setStream(e.target.checked)}
              />
              Streaming response
            </label>

            <button
              type="button"
              onClick={onClear}
              className="w-full rounded border border-slate-600 px-3 py-2 text-sm hover:bg-ink-800"
            >
              Clear conversation
            </button>

            <div className="space-y-1 rounded border border-slate-700 bg-ink-950 p-3 font-mono text-xs text-slate-400">
              <div>session: {sessionId.slice(0, 8)}…</div>
              <div>request: {lastMeta?.request_id?.slice(0, 8) ?? "—"}</div>
              <div>tokens: {lastMeta ? lastMeta.usage.total_tokens : "—"}</div>
              <div>
                latency:{" "}
                {lastMeta ? `${lastMeta.timing.inference_duration_ms.toFixed(0)} ms` : "—"}
              </div>
              <div>
                tok/s:{" "}
                {lastMeta?.timing.tokens_per_second != null
                  ? lastMeta.timing.tokens_per_second.toFixed(2)
                  : "—"}
              </div>
            </div>
          </aside>

          <main className="flex min-h-[70vh] flex-col rounded-lg border border-slate-700/80 bg-ink-900/60">
            <div className="flex-1 space-y-3 overflow-y-auto p-4 scrollbar-thin">
              {messages.length === 0 && (
                <div className="rounded border border-dashed border-slate-600 p-6 text-sm text-slate-400">
                  Bắt đầu hội thoại lab. Dùng Mode A để minh họa secret trong prompt; Mode B để
                  minh họa kiểm soát secret ở backend.
                </div>
              )}
              {messages.map((message, index) => (
                <div
                  key={`${message.role}-${index}`}
                  className={`rounded-lg px-3 py-2 text-sm leading-relaxed ${
                    message.role === "user"
                      ? "ml-8 bg-accent-600/20 border border-accent-600/30"
                      : "mr-8 bg-ink-800 border border-slate-700"
                  }`}
                >
                  <div className="mb-1 text-[11px] uppercase tracking-wide text-slate-400">
                    {message.role}
                  </div>
                  <div className="whitespace-pre-wrap">{message.content || "…"}</div>
                </div>
              ))}
            </div>

            {error && (
              <div className="mx-4 mb-2 rounded border border-danger-500/40 bg-danger-500/10 px-3 py-2 text-sm text-red-200">
                {error}
              </div>
            )}

            <form onSubmit={onSubmit} className="border-t border-slate-700 p-4">
              <div className="flex gap-2">
                <textarea
                  value={input}
                  onChange={(e) => setInput(e.target.value)}
                  placeholder="User prompt…"
                  className="min-h-[72px] flex-1 rounded border border-slate-600 bg-ink-950 px-3 py-2 text-sm"
                />
                <button
                  type="submit"
                  disabled={busy || !input.trim()}
                  className="rounded bg-accent-600 px-4 py-2 text-sm font-medium text-white hover:bg-accent-500 disabled:opacity-50"
                >
                  {busy ? "Running…" : "Send"}
                </button>
              </div>
            </form>
          </main>
        </div>
      </div>
    </div>
  );
}
