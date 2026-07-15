"use client"

import { Shield } from "lucide-react"
import { SettingsSection } from "./settings-section"

export function SecuritySettings() {
  return (
    <SettingsSection icon={Shield} title="Security">
      <button className="px-4 py-2 bg-white/5 hover:bg-white/10 border border-white/10 rounded-lg text-sm font-medium transition-colors">
        Change Password
      </button>
    </SettingsSection>
  )
}
