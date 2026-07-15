"use client"

import { CoachHeader } from "./coach-header"
import { ChatMessage } from "./chat-message"
import { ChatInput } from "./chat-input"
import { CoachSuggestions } from "./coach-suggestions"
import { PageHeader } from "./page-header"
import { HelpCircle } from "lucide-react"

interface Message {
  role: "user" | "coach"
  content: string
}

interface CoachLayoutFullProps {
  messages: Message[]
  suggestions?: string[]
  onSend: (message: string) => void
  loading?: boolean
}

export function CoachLayoutFull({ messages, suggestions, onSend, loading }: CoachLayoutFullProps) {
  return (
    <div className="flex flex-col h-[calc(100vh-64px)]">
      <div className="px-6 py-4 border-b border-white/10">
        <PageHeader title="AI Coach" icon={HelpCircle} description="Socratic method - I ask questions, you find answers" />
      </div>

      <div className="flex-1 overflow-y-auto px-6 py-4 space-y-4">
        {messages.map((msg, i) => (
          <ChatMessage key={i} role={msg.role} content={msg.content} index={i} />
        ))}
        {loading && (
          <div className="flex justify-start">
            <div className="glass-card rounded-2xl rounded-bl-md p-4">
              <div className="flex items-center gap-2 text-sm text-muted-foreground">
                <div className="flex gap-1">
                  <span className="w-2 h-2 bg-purple-400 rounded-full animate-bounce" style={{ animationDelay: "0ms" }} />
                  <span className="w-2 h-2 bg-purple-400 rounded-full animate-bounce" style={{ animationDelay: "150ms" }} />
                  <span className="w-2 h-2 bg-purple-400 rounded-full animate-bounce" style={{ animationDelay: "300ms" }} />
                </div>
                Thinking...
              </div>
            </div>
          </div>
        )}
      </div>

      <div className="px-6 py-4 border-t border-white/10">
        {suggestions && messages.length === 1 && !loading && (
          <CoachSuggestions suggestions={suggestions} onSelect={onSend} />
        )}
        <ChatInput onSend={onSend} disabled={loading} />
        <p className="text-xs text-muted-foreground text-center mt-3">
          Your coach will never give you answers directly.
        </p>
      </div>
    </div>
  )
}
