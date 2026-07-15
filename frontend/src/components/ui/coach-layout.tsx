"use client"

import { CoachHeader } from "./coach-header"
import { ChatMessage } from "./chat-message"
import { ChatInput } from "./chat-input"
import { CoachSuggestions } from "./coach-suggestions"

interface Message {
  role: "user" | "coach"
  content: string
}

interface CoachLayoutProps {
  messages: Message[]
  suggestions?: string[]
  onSend: (message: string) => void
}

export function CoachLayout({ messages, suggestions, onSend }: CoachLayoutProps) {
  return (
    <>
      <CoachHeader />

      <div className="flex-1 overflow-y-auto space-y-4 mb-6">
        {messages.map((msg, i) => (
          <ChatMessage key={i} role={msg.role} content={msg.content} index={i} />
        ))}
      </div>

      {suggestions && messages.length === 1 && (
        <CoachSuggestions suggestions={suggestions} onSelect={onSend} />
      )}

      <ChatInput onSend={onSend} />

      <p className="text-xs text-muted-foreground text-center mt-3">
        Your coach will never give you answers directly. They&apos;ll help you think through problems using questions and reflections.
      </p>
    </>
  )
}
