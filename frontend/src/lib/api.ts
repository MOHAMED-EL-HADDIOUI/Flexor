const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1"

async function fetchAPI(endpoint: string, options: RequestInit = {}) {
  const token = typeof window !== "undefined" ? localStorage.getItem("token") : null
  const headers: Record<string, string> = {
    "Content-Type": "application/json",
    ...((options.headers as Record<string, string>) || {}),
  }
  if (token) {
    headers["Authorization"] = `Bearer ${token}`
  }

  let response: Response
  try {
    response = await fetch(`${API_BASE}${endpoint}`, {
      ...options,
      headers,
    })
  } catch (err: any) {
    throw new Error(`Network error: ${err.message || "Failed to connect to server"}`)
  }

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: `HTTP ${response.status}` }))
    throw new Error(error.detail || `Request failed with status ${response.status}`)
  }

  return response.json()
}

export const api = {
  auth: {
    login: (data: { email: string; password: string }) =>
      fetchAPI("/auth/login", { method: "POST", body: JSON.stringify(data) }),
    register: (data: { email: string; name: string; password: string }) =>
      fetchAPI("/auth/register", { method: "POST", body: JSON.stringify(data) }),
    refresh: (refresh_token: string) =>
      fetchAPI("/auth/refresh", { method: "POST", body: JSON.stringify({ refresh_token }) }),
    me: () => fetchAPI("/auth/me"),
  },
  challenges: {
    list: (params?: { category?: string; difficulty?: string }) => {
      const query = new URLSearchParams(params).toString()
      return fetchAPI(`/challenges${query ? `?${query}` : ""}`)
    },
    daily: () => fetchAPI("/challenges/daily"),
    get: (id: string) => fetchAPI(`/challenges/${id}`),
    start: (id: string) => fetchAPI(`/challenges/${id}/start`, { method: "POST" }),
    submit: (attemptId: string, answer: string) =>
      fetchAPI(`/challenges/attempts/${attemptId}/submit`, { method: "POST", body: JSON.stringify({ answer }) }),
    getAttempt: (attemptId: string) => fetchAPI(`/challenges/attempts/${attemptId}`),
  },
  dashboard: {
    overview: () => fetchAPI("/dashboard/overview"),
    radar: () => fetchAPI("/dashboard/radar"),
    trends: () => fetchAPI("/dashboard/trends"),
    heatmap: () => fetchAPI("/dashboard/heatmap"),
  },
  achievements: {
    list: () => fetchAPI("/achievements"),
    available: () => fetchAPI("/achievements/available"),
  },
  leaderboard: {
    get: (period: string = "weekly") => fetchAPI(`/leaderboard?period=${period}`),
  },
  notifications: {
    list: () => fetchAPI("/notifications"),
    markRead: (id: string) => fetchAPI(`/notifications/${id}/read`, { method: "PATCH" }),
  },
  organizations: {
    create: (name: string) =>
      fetchAPI("/organizations", { method: "POST", body: JSON.stringify({ name }) }),
    get: (id: string) => fetchAPI(`/organizations/${id}`),
  },
  admin: {
    users: () => fetchAPI("/admin/users"),
    analytics: () => fetchAPI("/admin/analytics"),
  },
  coach: {
    send: (message: string) =>
      fetchAPI("/coach/message", { method: "POST", body: JSON.stringify({ message }) }),
    createConversation: () => fetchAPI("/coach/conversations", { method: "POST" }),
    getConversations: () => fetchAPI("/coach/conversations"),
    getMessages: (conversationId: string) => fetchAPI(`/coach/conversations/${conversationId}/messages`),
    sendToConversation: (conversationId: string, message: string) =>
      fetchAPI(`/coach/conversations/${conversationId}/message`, { method: "POST", body: JSON.stringify({ message }) }),
  },
  intelligence: {
    getProfile: () => fetchAPI("/intelligence/profile"),
    getDimensions: () => fetchAPI("/intelligence/dimensions"),
    getNextChallenge: () => fetchAPI("/intelligence/next-challenge"),
    getFitness: (period: string = "all_time") => fetchAPI(`/intelligence/fitness?period=${period}`),
    getFitnessHistory: (days: number = 30) => fetchAPI(`/intelligence/fitness/history?days=${days}`),
    getDecay: () => fetchAPI("/intelligence/decay"),
    getDecayAlerts: () => fetchAPI("/intelligence/decay/alerts"),
    getDecayForecast: (days: number = 30) => fetchAPI(`/intelligence/decay/forecast?days=${days}`),
    getPredictions: () => fetchAPI("/intelligence/predictions"),
    getGrowth: (dimension: string) => fetchAPI(`/intelligence/predictions/growth/${dimension}`),
    getLearningPaths: () => fetchAPI("/intelligence/learning-paths"),
    getRecommendedPaths: () => fetchAPI("/intelligence/learning-paths/recommended"),
    createPath: (templateKey: string) => fetchAPI(`/intelligence/learning-paths/${templateKey}`, { method: "POST" }),
    getWeeklyReport: () => fetchAPI("/intelligence/reports/weekly"),
    getMonthlyReport: () => fetchAPI("/intelligence/reports/monthly"),
  },
}
