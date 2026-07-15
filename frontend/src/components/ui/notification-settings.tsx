"use client"

import { Bell } from "lucide-react"
import { SettingsSection } from "./settings-section"
import { ToggleSwitch } from "./toggle-switch"

export function NotificationSettings() {
  return (
    <SettingsSection icon={Bell} title="Notifications">
      <div className="space-y-3">
        <ToggleSwitch
          label="Daily reminders"
          description="Get reminded to complete your daily reps"
        />
        <ToggleSwitch
          label="Weekly reports"
          description="Receive your weekly progress summary"
        />
        <ToggleSwitch
          label="Streak warnings"
          description="Alert when your streak is at risk"
        />
        <ToggleSwitch
          label="Achievement unlocks"
          description="Celebrate when you earn new badges"
        />
      </div>
    </SettingsSection>
  )
}
