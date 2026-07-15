"use client"

interface HeatmapDay {
  date: string
  count: number
  level: number
}

const levelColors = [
  "bg-white/5",
  "bg-purple-500/20",
  "bg-purple-500/40",
  "bg-purple-500/60",
  "bg-purple-500/80",
]

export function HeatmapChart({ data }: { data: HeatmapDay[] }) {
  const weeks: HeatmapDay[][] = []
  let currentWeek: HeatmapDay[] = []

  data.forEach((day, i) => {
    currentWeek.push(day)
    if (currentWeek.length === 7 || i === data.length - 1) {
      weeks.push(currentWeek)
      currentWeek = []
    }
  })

  return (
    <div className="overflow-x-auto">
      <div className="flex gap-1 min-w-max">
        {weeks.map((week, wi) => (
          <div key={wi} className="flex flex-col gap-1">
            {week.map((day) => (
              <div
                key={day.date}
                className={`w-3 h-3 rounded-sm ${levelColors[day.level] || levelColors[0]} transition-colors hover:ring-1 hover:ring-purple-400/50`}
                title={`${day.date}: ${day.count} challenges`}
              />
            ))}
          </div>
        ))}
      </div>
    </div>
  )
}
