import type { ChatMessage, ChatResponse, ModelInfo, SecurityLabMode } from "./types";

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "";

async function readError(response: Response): Promise<string> {
  try {
    const data = await response.json();
    return data.detail ? JSON.stringify(data.detail) : response.statusText;
  } catch {
    return response.statusText;
  }
}

export async function fetchModels(): Promise<ModelInfo[]> {
  const response = await fetch(`${API_BASE}/api/v1/models`);
  if (!response.ok) {
    throw new Error(await readError(response));
  }
  const data = await response.json();
  return data.models ?? [];
}

export async function clearSession(sessionId: string): Promise<void> {
  const response = await fetch(`${API_BASE}/api/v1/sessions/${encodeURIComponent(sessionId)}`, {
    method: "DELETE",
  });
  if (!response.ok) {
    throw new Error(await readError(response));
  }
}

export interface ChatCallOptions {
  model: string;
  messages: ChatMessage[];
  systemPrompt: string;
  temperature: number;
  maxTokens: number;
  sessionId: string;
  securityLabMode: SecurityLabMode;
  stream: boolean;
  onToken?: (token: string) => void;
}

export async function chat(options: ChatCallOptions): Promise<ChatResponse> {
  const response = await fetch(`${API_BASE}/api/v1/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      model: options.model,
      messages: options.messages,
      system_prompt: options.systemPrompt || null,
      temperature: options.temperature,
      max_tokens: options.maxTokens,
      session_id: options.sessionId,
      security_lab_mode: options.securityLabMode,
      stream: options.stream,
    }),
  });

  if (!response.ok) {
    throw new Error(await readError(response));
  }

  if (!options.stream) {
    return (await response.json()) as ChatResponse;
  }

  if (!response.body) {
    throw new Error("Streaming body missing");
  }

  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";
  let finalPayload: ChatResponse | null = null;

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    buffer += decoder.decode(value, { stream: true });
    const parts = buffer.split("\n\n");
    buffer = parts.pop() ?? "";
    for (const part of parts) {
      const line = part.trim();
      if (!line.startsWith("data:")) continue;
      const payload = JSON.parse(line.slice(5).trim());
      if (payload.type === "token" && options.onToken) {
        options.onToken(payload.content);
      }
      if (payload.type === "done") {
        finalPayload = {
          request_id: payload.request_id,
          model: payload.model,
          content: payload.content,
          usage: payload.usage,
          timing: payload.timing,
          security_lab_mode: payload.security_lab_mode,
        };
      }
      if (payload.type === "error") {
        throw new Error(payload.detail ?? "stream error");
      }
    }
  }

  if (!finalPayload) {
    throw new Error("Stream ended without completion event");
  }
  return finalPayload;
}
