/**
 * Flexor TypeScript SDK — Auto-generated client
 */

const API_BASE = process.env.FLEXOR_API_URL || "http://localhost:8000/api/v1";

async function fetchAPI(endpoint: string, options: RequestInit = {}) {
  const headers: Record<string, string> = {
    "Content-Type": "application/json",
    ...((options.headers as Record<string, string>) || {}),
  };

  const response = await fetch(`${API_BASE}${endpoint}`, { ...options, headers });
  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: `HTTP ${response.status}` }));
    throw new Error(error.detail || `Request failed with status ${response.status}`);
  }
  return response.json();
}

export class FlexorClient {
  private apiKey?: string;

  constructor(apiKey?: string) {
    this.apiKey = apiKey;
  }

  private headers(): Record<string, string> {
    const h: Record<string, string> = { "Content-Type": "application/json" };
    if (this.apiKey) h["Authorization"] = `Bearer ${this.apiKey}`;
    return h;
  }

  async authLogin(email: string, password: string) {
    return fetchAPI("/auth/login", { method: "POST", headers: this.headers(), body: JSON.stringify({ email, password }) });
  }

  async authRegister(email: string, name: string, password: string) {
    return fetchAPI("/auth/register", { method: "POST", headers: this.headers(), body: JSON.stringify({ email, name, password }) });
  }

  async authMe() {
    return fetchAPI("/auth/me", { headers: this.headers() });
  }

  async listChallenges(category?: string, difficulty?: string) {
    const params = new URLSearchParams();
    if (category) params.set("category", category);
    if (difficulty) params.set("difficulty", difficulty);
    return fetchAPI(`/challenges?${params}`, { headers: this.headers() });
  }

  async startChallenge(challengeId: string) {
    return fetchAPI(`/challenges/${challengeId}/start`, { method: "POST", headers: this.headers() });
  }

  async submitAttempt(attemptId: string, answer: string) {
    return fetchAPI(`/challenges/attempts/${attemptId}/submit`, { method: "POST", headers: this.headers(), body: JSON.stringify({ answer }) });
  }

  async getProfile() {
    return fetchAPI("/intelligence/profile", { headers: this.headers() });
  }

  async getFitness(period: string = "all_time") {
    return fetchAPI(`/intelligence/fitness?period=${period}`, { headers: this.headers() });
  }

  async getPredictions() {
    return fetchAPI("/intelligence/predictions", { headers: this.headers() });
  }

  async sendCoachMessage(message: string) {
    return fetchAPI("/coach/message", { method: "POST", headers: this.headers(), body: JSON.stringify({ message }) });
  }

  async health() {
    return fetchAPI("/health");
  }
}
