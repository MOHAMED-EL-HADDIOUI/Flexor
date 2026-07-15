/**
 * TypeScript types mirroring the backend Pydantic schemas.
 * Do NOT use `any` in components — use these types instead.
 */

// ─── Auth ────────────────────────────────────────────────

export interface TokenResponse {
  access_token: string
  refresh_token: string
  token_type: string
}

export interface User {
  id: string
  email: string
  name: string
  avatar_url: string | null
  cognitive_score: number
  level: CognitiveLevel
  xp: number
  streak_days: number
  ai_dependence_score: number
  subscription_tier: SubscriptionTier
  is_admin: boolean
  created_at: string
}

export type CognitiveLevel = "beginner" | "explorer" | "thinker" | "strategist" | "mastermind"
export type SubscriptionTier = "free" | "pro" | "enterprise"

// ─── Challenge ───────────────────────────────────────────

export interface Challenge {
  id: string
  title: string
  description: string
  category: ChallengeCategory
  difficulty: Difficulty
  time_limit_seconds: number
  prompt: string
  expected_answer_type: AnswerType
  sample_solution: string | null
  evaluation_criteria: Record<string, number> | null
  is_active: boolean
  created_at: string
}

export type ChallengeCategory =
  | "writing" | "coding" | "decision" | "math" | "memory"
  | "communication" | "critical_thinking" | "bug_fixing"
  | "product_design" | "system_design" | "presentation" | "interview"

export type Difficulty = "easy" | "medium" | "hard" | "expert"
export type AnswerType = "text" | "code" | "multiple_choice"

// ─── Attempt ─────────────────────────────────────────────

export interface Attempt {
  id: string
  challenge_id: string
  status: AttemptStatus
  time_taken_seconds: number | null
  accuracy_score: number | null
  originality_score: number | null
  reasoning_score: number | null
  speed_score: number | null
  confidence_score: number | null
  overall_score: number | null
  ai_evaluation: AttemptEvaluation | null
  used_ai_hint: boolean
  started_at: string
  submitted_at: string | null
  evaluated_at: string | null
}

export type AttemptStatus = "in_progress" | "submitted" | "evaluated"

export interface AttemptEvaluation {
  accuracy_score: number
  originality_score: number
  reasoning_score: number
  speed_score: number
  confidence_score: number
  overall_score: number
  feedback: string
  breakdown: {
    word_count: number
    time_taken: number
    time_limit: number
    efficiency: number
  }
}

// ─── Dashboard ───────────────────────────────────────────

export interface DashboardOverview {
  cognitive_score: number
  level: CognitiveLevel
  xp: number
  streak_days: number
  ai_dependence_score: number
  ai_dependence_label: string
  today_score: number
  weekly_score: number
  challenges_completed_today: number
  challenges_completed_week: number
  independent_wins: number
}

export interface RadarData {
  logic: number
  writing: number
  coding: number
  memory: number
  decision_making: number
  communication: number
}

export interface TrendPoint {
  date: string
  score: number
  challenges: number
}

export interface TrendsResponse {
  weekly: TrendPoint[]
  monthly: TrendPoint[]
}

export interface HeatmapDay {
  date: string
  count: number
  level: number
}

export interface HeatmapResponse {
  data: HeatmapDay[]
  total_active_days: number
  current_streak: number
  longest_streak: number
}

// ─── Gamification ────────────────────────────────────────

export interface Achievement {
  id: string
  achievement_type: string
  title: string
  description: string
  icon_url: string | null
  unlocked_at: string
}

export interface AchievementDefinition {
  type: string
  title: string
  description: string
  icon: string
  requirement: string
}

export interface LeaderboardEntry {
  rank: number
  user_id: string
  user_name: string
  user_avatar: string | null
  score: number
  level: CognitiveLevel
}

export interface LeaderboardResponse {
  period: string
  entries: LeaderboardEntry[]
  user_rank: number | null
}

// ─── Notification ────────────────────────────────────────

export interface Notification {
  id: string
  type: NotificationType
  title: string
  body: string
  read: boolean
  created_at: string
}

export type NotificationType = "reminder" | "report" | "challenge" | "streak" | "achievement"

// ─── Admin ───────────────────────────────────────────────

export interface AdminAnalytics {
  total_users: number
  total_challenges: number
  total_attempts: number
  average_score: number
  average_dependence: number
}

export interface AdminUser {
  id: string
  email: string
  name: string
  level: CognitiveLevel
  score: number
  xp: number
  streak_days: number
  subscription_tier: SubscriptionTier
  created_at: string
}

export interface AdminUsersResponse {
  users: AdminUser[]
  total: number
}

// ─── Organization ────────────────────────────────────────

export interface Organization {
  id: string
  name: string
  slug: string
  subscription_tier: string
}

export interface OrgMetrics {
  organization_id: string
  name: string
  member_count: number
  team_count: number
  anonymous: boolean
  message: string
}

// ─── Coach ───────────────────────────────────────────────

export interface CoachResponse {
  response: string
  hints: string[]
  follow_up_questions: string[]
}

// ─── Report ──────────────────────────────────────────────

export interface WeeklyReport {
  period_start: string
  period_end: string
  challenges_completed: number
  average_score: number
  total_time_seconds: number
  independent_wins: number
  independence_rate: number
}

export interface MonthlyReport extends WeeklyReport {
  cognitive_score: number
  level: CognitiveLevel
}

// ─── Chat ────────────────────────────────────────────────

export interface ChatMessage {
  role: "user" | "coach"
  content: string
}

// ─── Intelligence ──────────────────────────────────────

export interface CognitiveProfile {
  overall_score: number
  learning_velocity: number
  fatigue_score: number
  engagement_score: number
  dimensions: Record<string, DimensionScore>
  last_analysis_at: string | null
}

export interface DimensionScore {
  score: number
  confidence_interval: number
  trend: "improving" | "stable" | "declining"
  improvement_rate: number
  sessions_count: number
  last_practiced_at: string | null
}

export interface DimensionSummary {
  dimension: string
  score: number
  trend: string
  improvement_rate: number
}

export interface AdaptiveChallenge {
  challenge_id: string
  title: string
  category: string
  difficulty: string
  explanation: string
  reasons: string[]
}

export interface FitnessScore {
  overall_score: number
  breakdown: Record<string, number>
  explanation: string
  skill_scores: Record<string, number>
  period: string
  total_challenges: number
}

export interface FitnessHistoryPoint {
  date: string
  challenges: number
  avg_score: number
}

export interface SkillDecayItem {
  dimension: string
  current_score: number
  predicted_score: number
  days_since_practice: number
  retention_rate: number
  recommended_review_date: string
  priority: number
  trend: string
}

export interface DecayAlert {
  type: string
  severity: string
  dimension: string
  message: string
  action: string
  priority: number
}

export interface Predictions {
  next_week_score: ScorePrediction
  streak_risk: RiskPrediction
  burnout_risk: RiskPrediction
}

export interface ScorePrediction {
  predicted_score: number
  confidence: number
  trend: string
  explanation: string
  factors: Record<string, unknown>
}

export interface RiskPrediction {
  risk: number
  explanation: string
  factors: Record<string, unknown>
}

export interface SkillGrowth {
  current_score: number
  predicted_30_days: number
  growth_rate: number
  milestones: Record<string, number>
  explanation: string
}

export interface LearningPath {
  id: string
  title: string
  description: string
  target_dimension: string
  objectives: string[]
  milestones: { name: string; requirement: string }[]
  recommended_frequency: number
  estimated_completion_days: number
  progress_percent: number
  created_at: string
}

export interface RecommendedPath {
  template_key: string
  title: string
  description: string
  target_dimension: string
  current_score: number
  improvement_potential: number
  objectives: string[]
  estimated_days: number
}

export interface Conversation {
  id: string
  title: string
  created_at: string
  updated_at: string
}
