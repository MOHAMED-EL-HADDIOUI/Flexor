"use client"

import { motion } from "framer-motion"
import { cn } from "@/lib/utils"

interface ChatMessageProps {
  role: "user" | "coach"
  content: string
  index?: number
}

export function ChatMessage({ role, content, index = 0 }: ChatMessageProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: index * 0.1 }}
      className={cn("flex", role === "user" ? "justify-end" : "justify-start")}
    >
      <div
        className={cn(
          "max-w-[80%] p-4 rounded-2xl",
          role === "user"
            ? "bg-purple-600 text-white rounded-br-md"
            : "glass-card rounded-bl-md"
        )}
      >
        <p className="text-sm leading-relaxed">{content}</p>
      </div>
    </motion.div>
  )
}
