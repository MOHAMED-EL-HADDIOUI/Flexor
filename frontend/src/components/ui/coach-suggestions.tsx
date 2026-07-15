"use client"

interface CoachSuggestionsProps {
  suggestions: string[]
  onSelect: (suggestion: string) => void
}

export function CoachSuggestions({ suggestions, onSelect }: CoachSuggestionsProps) {
  return (
    <div className="flex flex-wrap gap-2 mb-4">
      {suggestions.map((s) => (
        <button
          key={s}
          onClick={() => onSelect(s)}
          className="px-3 py-1.5 rounded-full bg-white/5 border border-white/10 text-sm text-muted-foreground hover:bg-white/10 transition-colors"
        >
          {s}
        </button>
      ))}
    </div>
  )
}
