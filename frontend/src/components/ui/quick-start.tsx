"use client"

import Link from "next/link"
import { Zap, ArrowRight, Sparkles } from "lucide-react"
import { motion } from "framer-motion"

export function QuickStart() {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20, rotateX: -5 }}
      animate={{ opacity: 1, y: 0, rotateX: 0 }}
      transition={{ delay: 0.8, duration: 0.6 }}
    >
      <Link
        href="/challenges"
        className="block group"
      >
        <div className="gradient-border">
          <div className="p-6 flex items-center justify-between relative bg-gradient-to-r from-purple-500/10 via-blue-500/10 to-cyan-500/10 rounded-2xl">
            <div className="flex items-center gap-4">
              <div className="relative">
                <div className="w-14 h-14 rounded-2xl bg-gradient-to-br from-purple-500 to-blue-500 flex items-center justify-center shadow-lg shadow-purple-500/30 group-hover:shadow-purple-500/50 transition-shadow">
                  <Zap className="w-7 h-7 text-white" />
                </div>
                <div className="absolute -top-1 -right-1">
                  <Sparkles className="w-5 h-5 text-cyan-400 animate-pulse" />
                </div>
              </div>
              <div>
                <h3 className="font-semibold text-lg group-hover:text-white transition-colors">
                  Start Today&apos;s Mental Rep
                </h3>
                <p className="text-sm text-muted-foreground">
                  Take on new challenges and improve your cognitive fitness score
                </p>
              </div>
            </div>
            <div className="flex items-center gap-2 text-purple-400 group-hover:text-purple-300 transition-colors">
              <span className="font-medium">Begin</span>
              <ArrowRight className="w-5 h-5 group-hover:translate-x-2 transition-transform" />
            </div>
          </div>
        </div>
      </Link>
    </motion.div>
  )
}
