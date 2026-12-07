export type Role = "system" | "user" | "assistant";

export type SecurityLabMode = "none" | "vulnerable" | "secure";

export interface ChatMessage {
  role: Role;
  content: string;
}

export interface UsageStats {
  prompt_tokens: number;
  completion_tokens: number;
  total_tokens: number;
}

export interface TimingStats {
  inference_duration_ms: number;
  time_to_first_token_ms?: number | null;
  tokens_per_second?: number | null;
}

export interface ChatResponse {
  request_id: string;
  model: string;
  content: string;
  usage: UsageStats;
  timing: TimingStats;
  security_lab_mode: SecurityLabMode;
}

export interface ModelInfo {
  name: string;
  size?: number | null;
}
