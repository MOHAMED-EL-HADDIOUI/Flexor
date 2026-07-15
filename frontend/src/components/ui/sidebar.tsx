"use client"

import Link from "next/link"
import { usePathname } from "next/navigation"
import { Brain, Home, Target, BarChart3, Award, Trophy, Users, Settings, LogOut, HelpCircle, Zap, User, Clock, BookOpen, Store, CreditCard, Shield, Globe, Repeat, Timer, Layout, FolderKanban, Calendar, FileText, Plug, Search, TrendingUp, Bell, GitBranch, Bot, LayoutTemplate, Code, Puzzle, Link2, Webhook, Database, Layers, Activity, FileCode, Box, DollarSign, Cpu, Briefcase, CheckCircle, Server, Building, Lightbulb, Monitor, Workflow, Wrench, Beaker, Cloud, Eye, Truck, Heart } from "lucide-react"
import { cn } from "@/lib/utils"

const navItems = [
  { href: "/dashboard", label: "Dashboard", icon: Home },
  { href: "/business-os-page", label: "Business OS", icon: Building },
  { href: "/revenue-page", label: "Revenue", icon: DollarSign },
  { href: "/customer-success-page", label: "Customer Success", icon: Heart },
  { href: "/finance-operations-page", label: "Finance", icon: DollarSign },
  { href: "/human-capital-page", label: "Human Capital", icon: Users },
  { href: "/supply-chain-page", label: "Supply Chain", icon: Truck },
  { href: "/executive-ai-page", label: "Executive AI", icon: Lightbulb },
  { href: "/process-intelligence-page", label: "Process Intel", icon: Workflow },
  { href: "/platform-page", label: "Platform IDP", icon: Layout },
  { href: "/cloud-page", label: "Cloud Ops", icon: Cloud },
  { href: "/sre-page", label: "SRE", icon: Shield },
  { href: "/observability-page", label: "Observability", icon: Eye },
  { href: "/secops-page", label: "SecOps", icon: Shield },
  { href: "/software-architecture-page", label: "Architecture", icon: Layers },
  { href: "/engineering-dashboard-page", label: "Engineering", icon: BarChart3 },
  { href: "/code-review-page", label: "Code Review", icon: FileCode },
  { href: "/testing-page", label: "Testing", icon: Beaker },
  { href: "/devops-page", label: "DevOps", icon: Settings },
  { href: "/industries-page", label: "Industries", icon: Globe },
  { href: "/challenges", label: "Challenges", icon: Target },
  { href: "/agents-page", label: "Agents", icon: Bot },
  { href: "/prompt-studio", label: "Prompts", icon: FileText },
  { href: "/knowledge", label: "Knowledge", icon: BookOpen },
  { href: "/developer-page", label: "Developer", icon: Code },
  { href: "/search-page", label: "Search", icon: Search },
  { href: "/profile", label: "Profile", icon: User },
  { href: "/settings", label: "Settings", icon: Settings },
]

export function Sidebar() {
  const pathname = usePathname()

  return (
    <aside className="hidden lg:flex flex-col w-72 border-r border-white/5 bg-background/80 backdrop-blur-xl min-h-screen">
      {/* Logo */}
      <div className="p-6 border-b border-white/5">
        <Link href="/dashboard" className="flex items-center gap-3 group">
          <div className="relative">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-purple-500 to-blue-500 flex items-center justify-center shadow-lg shadow-purple-500/25 group-hover:shadow-purple-500/40 transition-shadow">
              <Brain className="w-5 h-5 text-white" />
            </div>
            <div className="absolute -top-1 -right-1 w-3 h-3 bg-cyan-400 rounded-full animate-pulse" />
          </div>
          <div>
            <span className="font-bold text-lg">Flexor</span>
            <div className="text-xs text-muted-foreground">Train your brain</div>
          </div>
        </Link>
      </div>

      {/* Navigation */}
      <nav className="flex-1 px-4 py-6 space-y-1">
        {navItems.map((item) => {
          const isActive = pathname === item.href
          return (
            <Link
              key={item.href}
              href={item.href}
              className={cn(
                "flex items-center gap-3 px-4 py-3 rounded-xl text-sm font-medium transition-all duration-300",
                isActive
                  ? "bg-gradient-to-r from-purple-500/20 to-blue-500/20 text-white border border-purple-500/30 shadow-lg shadow-purple-500/10"
                  : "text-muted-foreground hover:bg-white/5 hover:text-foreground hover:border hover:border-white/10"
              )}
            >
              <item.icon className={cn("w-5 h-5", isActive && "text-purple-400")} />
              {item.label}
              {isActive && (
                <div className="ml-auto w-1.5 h-1.5 rounded-full bg-purple-400 shadow-lg shadow-purple-400/50" />
              )}
            </Link>
          )
        })}
      </nav>

      {/* Bottom section */}
      <div className="p-4 border-t border-white/5">
        {/* Pro badge */}
        <div className="mb-4 p-4 rounded-xl bg-gradient-to-br from-purple-500/10 to-blue-500/10 border border-purple-500/20">
          <div className="flex items-center gap-2 mb-2">
            <Zap className="w-4 h-4 text-purple-400" />
            <span className="text-sm font-semibold">Pro Features</span>
          </div>
          <p className="text-xs text-muted-foreground">
            Unlock advanced analytics and AI coaching
          </p>
        </div>

        {/* Sign out */}
        <Link
          href="/"
          className="flex items-center gap-3 px-4 py-3 rounded-xl text-sm text-muted-foreground hover:bg-red-500/10 hover:text-red-400 transition-all duration-300"
        >
          <LogOut className="w-5 h-5" />
          Sign Out
        </Link>
      </div>
    </aside>
  )
}
