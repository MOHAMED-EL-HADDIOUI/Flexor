"use client"

import Link from "next/link"

export function InteractiveDemo() {
  return (
    <section className="py-20 px-4 sm:px-6 lg:px-8 bg-gradient-to-b from-background via-purple-900/10 to-background">
      <div className="max-w-4xl mx-auto">
        <div className="glass-card p-8 md:p-12 glow-border">
          <div className="text-center mb-8">
            <h2 className="text-2xl font-bold mb-2">Try a Mental Rep</h2>
            <p className="text-muted-foreground">See what a Flexor challenge looks like</p>
          </div>
          <div className="bg-black/20 rounded-xl p-6 mb-6">
            <div className="flex items-center gap-2 text-sm text-purple-400 mb-3">
              <span className="px-2 py-0.5 rounded bg-purple-500/20">Writing</span>
              <span className="px-2 py-0.5 rounded bg-blue-500/20">Medium</span>
              <span className="ml-auto text-muted-foreground">5:00</span>
            </div>
            <p className="text-lg mb-4">Rewrite this email to be professional and clear:</p>
            <div className="bg-white/5 rounded-lg p-4 text-sm text-muted-foreground font-mono">
              &quot;hey can u send me that report by tomorrow i need it for the meeting with the client also can u fix the numbers on page 3 they look wrong to me thx&quot;
            </div>
          </div>
          <div className="flex gap-4 justify-center">
            <Link
              href="/register"
              className="px-6 py-2 bg-purple-600 hover:bg-purple-700 text-white rounded-lg font-medium transition-colors"
            >
              Try It Now
            </Link>
          </div>
        </div>
      </div>
    </section>
  )
}
