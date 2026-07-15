"use client"

import { useState, useEffect } from "react"
import { useRouter } from "next/navigation"
import { api } from "@/lib/api"
import { CoachLayoutFull } from "@/components/ui/coach-layout-full"
import type { ChatMessage } from "@/lib/types"

const initialMessages: ChatMessage[] = [
  {
    role: "coach",
    content: "Welcome to your AI Coach! I'm here to help you think independently, not to give you answers. What challenge are you working on today?",
  },
]

const suggestions = [
  "I'm stuck on a coding challenge",
  "Help me think through a decision",
  "I want to improve my writing",
  "How can I think more critically?",
]

export default function CoachPage() {
  const router = useRouter()
  const [messages, setMessages] = useState<ChatMessage[]>(initialMessages)
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    const token = localStorage.getItem("token")
    if (!token) { router.push("/login") }
  }, [router])

  const handleSend = async (text: string) => {
    if (!text.trim() || loading) return

    const userMessage: ChatMessage = { role: "user", content: text }
    setMessages((prev) => [...prev, userMessage])
    setLoading(true)

    try {
      const result = await api.coach.send(text)
      setMessages((prev) => [...prev, { role: "coach", content: result.response }])
    } catch (e: unknown) {
      const msg = e instanceof Error ? e.message : ""
      if (msg.includes("Invalid token") || msg.includes("401")) {
        localStorage.removeItem("token"); router.push("/login"); return
      }
      setMessages((prev) => [
        ...prev,
        { role: "coach", content: "I'm having trouble connecting right now. Please try again in a moment." },
      ])
    } finally {
      setLoading(false)
    }
  }

  return (
    <CoachLayoutFull
      messages={messages}
      suggestions={messages.length === 1 ? suggestions : undefined}
      onSend={handleSend}
      loading={loading}
    />
  )
}
