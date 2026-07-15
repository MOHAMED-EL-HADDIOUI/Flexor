import type { Metadata } from "next"
import "./globals.css"

export const metadata: Metadata = {
  title: "Flexor - Train Your Brain",
  description: "Gym for your brain. Train and measure independent thinking through mental reps.",
  keywords: ["brain training", "cognitive fitness", "AI independence", "mental reps", "thinking skills"],
  openGraph: {
    title: "Flexor - Train Your Brain Before AI Thinks For You",
    description: "Gym for your brain. Train and measure independent thinking through mental reps.",
    type: "website",
  },
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" className="dark">
      <body className="min-h-screen bg-background antialiased">
        {children}
      </body>
    </html>
  )
}
