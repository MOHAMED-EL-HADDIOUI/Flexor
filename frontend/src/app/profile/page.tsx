"use client"

import { useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import { api } from "@/lib/api"
import { AppLayout } from "@/components/ui/app-layout"
import { PageHeader } from "@/components/ui/page-header"
import { GlassCard } from "@/components/ui/glass-card"
import { RadarChartComponent } from "@/components/charts/RadarChart"
import { Brain, TrendingUp, TrendingDown, Minus, AlertTriangle, Target } from "lucide-react"
import type { CognitiveProfile, DimensionSummary, DecayAlert, Predictions } from "@/lib/types"

export default function ProfilePage() {
  const router = useRouter()
  const [profile, setProfile] = useState<CognitiveProfile | null>(null)
  const [dimensions, setDimensions] = useState<DimensionSummary[]>([])
  const [alerts, setAlerts] = useState<DecayAlert[]>([])
  const [predictions, setPredictions] = useState<Predictions | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login"); return }

    const loadData = async () => {
      try {
        const [profileData, dimsData, alertsData, predData] = await Promise.all([
          api.intelligence.getProfile(),
          api.intelligence.getDimensions(),
          api.intelligence.getDecayAlerts(),
          api.intelligence.getPredictions(),
        ])
        setProfile(profileData)
        setDimensions(dimsData)
        setAlerts(alertsData)
        setPredictions(predData)
      } catch (err: any) {
        if (err.message?.includes("401")) { localStorage.removeItem("token"); router.push("/login") }
      } finally { setLoading(false) }
    }
    loadData()
  }, [router])

  const getTrendIcon = (trend: string) => {
    if (trend === "improving") return <TrendingUp className="h-4 w-4 text-emerald-400" />
    if (trend === "declining") return <TrendingDown className="h-4 w-4 text-red-400" />
    return <Minus className="h-4 w-4 text-slate-400" />
  }

  if (loading) return (
    <AppLayout>
      <div className="flex items-center justify-center h-96"><div className="animate-pulse text-slate-400">Loading profile...</div></div>
    </AppLayout>
  )

  return (
    <AppLayout>
      <PageHeader icon={Brain} title="Cognitive Profile" description="Your 14-dimension cognitive analysis" />

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 p-6">
        <GlassCard className="lg:col-span-2">
          <h3 className="text-lg font-semibold text-white mb-4">Cognitive Radar</h3>
          <div className="h-80">
            {profile?.dimensions && <RadarChartComponent data={{
              logic: profile.dimensions.logical_reasoning?.score || 50,
              writing: profile.dimensions.writing?.score || 50,
              coding: profile.dimensions.coding?.score || 50,
              memory: profile.dimensions.memory?.score || 50,
              decision_making: profile.dimensions.decision_making?.score || 50,
              communication: profile.dimensions.communication?.score || 50,
            }} />}
          </div>
        </GlassCard>

        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">Overview</h3>
          <div className="space-y-4">
            <div className="text-center">
              <div className="text-4xl font-bold text-purple-400">{profile?.overall_score?.toFixed(0) || 50}</div>
              <div className="text-sm text-slate-400">Overall Score</div>
            </div>
            <div className="grid grid-cols-2 gap-3 text-sm">
              <div className="bg-slate-800/50 rounded-lg p-3 text-center">
                <div className="text-lg font-semibold text-white">{profile?.learning_velocity?.toFixed(1) || "1.0"}x</div>
                <div className="text-xs text-slate-400">Learning Velocity</div>
              </div>
              <div className="bg-slate-800/50 rounded-lg p-3 text-center">
                <div className="text-lg font-semibold text-white">{profile?.engagement_score?.toFixed(0) || 50}</div>
                <div className="text-xs text-slate-400">Engagement</div>
              </div>
            </div>
          </div>
        </GlassCard>

        <GlassCard className="lg:col-span-2">
          <h3 className="text-lg font-semibold text-white mb-4">Dimension Scores</h3>
          <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
            {dimensions.map((dim) => (
              <div key={dim.dimension} className="bg-slate-800/50 rounded-lg p-3">
                <div className="flex items-center justify-between mb-1">
                  <span className="text-sm text-slate-300 capitalize">{dim.dimension.replace(/_/g, " ")}</span>
                  {getTrendIcon(dim.trend)}
                </div>
                <div className="text-xl font-bold text-white">{dim.score.toFixed(0)}</div>
                <div className="text-xs text-slate-500">
                  {dim.improvement_rate > 0 ? "+" : ""}{dim.improvement_rate.toFixed(1)}/day
                </div>
              </div>
            ))}
          </div>
        </GlassCard>

        <GlassCard>
          <h3 className="text-lg font-semibold text-white mb-4">
            <AlertTriangle className="h-5 w-5 text-amber-400 inline mr-2" />
            Decay Alerts
          </h3>
          {alerts.length === 0 ? (
            <p className="text-slate-400 text-sm">No skill decay detected. Great job!</p>
          ) : (
            <div className="space-y-2">
              {alerts.slice(0, 5).map((alert, i) => (
                <div key={i} className={`p-2 rounded-lg text-sm ${alert.severity === "warning" ? "bg-amber-500/10 text-amber-300" : "bg-blue-500/10 text-blue-300"}`}>
                  <div className="font-medium">{alert.dimension}</div>
                  <div className="text-xs opacity-75">{alert.message}</div>
                </div>
              ))}
            </div>
          )}

          {predictions && (
            <div className="mt-4 pt-4 border-t border-slate-700">
              <h4 className="text-sm font-semibold text-white mb-2">
                <Target className="h-4 w-4 text-purple-400 inline mr-2" />
                Predictions
              </h4>
              <div className="space-y-2 text-sm">
                <div className="bg-slate-800/50 rounded p-2">
                  <span className="text-slate-400">Next week: </span>
                  <span className="text-white font-medium">{predictions.next_week_score.predicted_score.toFixed(0)}</span>
                  <span className="text-slate-500 ml-1">({(predictions.next_week_score.confidence * 100).toFixed(0)}% confidence)</span>
                </div>
                <div className="bg-slate-800/50 rounded p-2">
                  <span className="text-slate-400">Streak risk: </span>
                  <span className={`font-medium ${predictions.streak_risk.risk > 0.5 ? "text-red-400" : "text-emerald-400"}`}>
                    {(predictions.streak_risk.risk * 100).toFixed(0)}%
                  </span>
                </div>
              </div>
            </div>
          )}
        </GlassCard>
      </div>
    </AppLayout>
  )
}
