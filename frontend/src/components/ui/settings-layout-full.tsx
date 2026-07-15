"use client"

import { ProfileSettings } from "./profile-settings"
import { NotificationSettings } from "./notification-settings"
import { SecuritySettings } from "./security-settings"
import { DangerZone } from "./danger-zone"
import { PageHeader } from "./page-header"
import { Settings } from "lucide-react"

interface SettingsLayoutFullProps {
  userName: string
  userEmail: string
  onLogout: () => void
}

export function SettingsLayoutFull({ userName, userEmail, onLogout }: SettingsLayoutFullProps) {
  return (
    <>
      <PageHeader title="Settings" icon={Settings} />
      <div className="space-y-6">
        <ProfileSettings initialName={userName} initialEmail={userEmail} />
        <NotificationSettings />
        <SecuritySettings />
        <DangerZone onLogout={onLogout} />
      </div>
    </>
  )
}
