"use client"

import { motion } from "framer-motion"
import { ProfileSettings } from "./profile-settings"
import { NotificationSettings } from "./notification-settings"
import { SecuritySettings } from "./security-settings"
import { DangerZone } from "./danger-zone"

interface SettingsLayoutProps {
  userName: string
  userEmail: string
  onLogout: () => void
}

export function SettingsLayout({ userName, userEmail, onLogout }: SettingsLayoutProps) {
  return (
    <div className="space-y-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <ProfileSettings initialName={userName} initialEmail={userEmail} />
      </motion.div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.1 }}
      >
        <NotificationSettings />
      </motion.div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.2 }}
      >
        <SecuritySettings />
      </motion.div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.3 }}
      >
        <DangerZone onLogout={onLogout} />
      </motion.div>
    </div>
  )
}
