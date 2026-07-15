/**
 * Flexor Design System Tokens
 * Centralized tokens for consistent styling across all components.
 * Reference: Linear, Raycast, Stripe Dashboard quality.
 */

// ─── Colors ──────────────────────────────────────────────
export const colors = {
  // Background
  bg: {
    primary: "#0a0a1a",
    secondary: "#0f0f23",
    tertiary: "#141428",
    elevated: "#1a1a2e",
    overlay: "rgba(0, 0, 0, 0.6)",
  },

  // Surface
  surface: {
    primary: "rgba(255, 255, 255, 0.03)",
    secondary: "rgba(255, 255, 255, 0.05)",
    tertiary: "rgba(255, 255, 255, 0.08)",
    hover: "rgba(255, 255, 255, 0.08)",
    active: "rgba(255, 255, 255, 0.12)",
    disabled: "rgba(255, 255, 255, 0.02)",
  },

  // Border
  border: {
    primary: "rgba(255, 255, 255, 0.06)",
    secondary: "rgba(255, 255, 255, 0.1)",
    focus: "rgba(139, 92, 246, 0.5)",
    error: "rgba(239, 68, 68, 0.5)",
    success: "rgba(34, 197, 94, 0.5)",
  },

  // Text
  text: {
    primary: "rgba(255, 255, 255, 0.95)",
    secondary: "rgba(255, 255, 255, 0.6)",
    tertiary: "rgba(255, 255, 255, 0.4)",
    disabled: "rgba(255, 255, 255, 0.25)",
    inverse: "#0a0a1a",
  },

  // Brand
  brand: {
    purple: "#8b5cf6",
    blue: "#3b82f6",
    cyan: "#06b6d4",
    gradient: "linear-gradient(135deg, #8b5cf6, #3b82f6, #06b6d4)",
  },

  // Status
  status: {
    success: "#22c55e",
    warning: "#f59e0b",
    error: "#ef4444",
    info: "#3b82f6",
  },

  // Semantic
  semantic: {
    emerald: { solid: "#10b981", muted: "rgba(16, 185, 129, 0.15)" },
    blue: { solid: "#3b82f6", muted: "rgba(59, 130, 246, 0.15)" },
    purple: { solid: "#8b5cf6", muted: "rgba(139, 92, 246, 0.15)" },
    cyan: { solid: "#06b6d4", muted: "rgba(6, 182, 212, 0.15)" },
    amber: { solid: "#f59e0b", muted: "rgba(245, 158, 11, 0.15)" },
    orange: { solid: "#f97316", muted: "rgba(249, 115, 22, 0.15)" },
    red: { solid: "#ef4444", muted: "rgba(239, 68, 68, 0.15)" },
    rose: { solid: "#f43f5e", muted: "rgba(244, 63, 94, 0.15)" },
    pink: { solid: "#ec4899", muted: "rgba(236, 72, 153, 0.15)" },
    indigo: { solid: "#6366f1", muted: "rgba(99, 102, 241, 0.15)" },
    violet: { solid: "#8b5cf6", muted: "rgba(139, 92, 246, 0.15)" },
    teal: { solid: "#14b8a6", muted: "rgba(20, 184, 166, 0.15)" },
    gray: { solid: "#6b7280", muted: "rgba(107, 114, 128, 0.15)" },
  },
} as const

// ─── Typography ──────────────────────────────────────────
export const typography = {
  fontFamily: {
    sans: "Inter, system-ui, -apple-system, sans-serif",
    mono: "JetBrains Mono, 'SF Mono', Consolas, monospace",
    display: "Inter, system-ui, sans-serif",
  },

  fontSize: {
    xs: "0.75rem",
    sm: "0.875rem",
    base: "1rem",
    lg: "1.125rem",
    xl: "1.25rem",
    "2xl": "1.5rem",
    "3xl": "1.875rem",
    "4xl": "2.25rem",
    "5xl": "3rem",
  },

  fontWeight: {
    normal: 400,
    medium: 500,
    semibold: 600,
    bold: 700,
    extrabold: 800,
  },

  lineHeight: {
    none: 1,
    tight: 1.25,
    snug: 1.375,
    normal: 1.5,
    relaxed: 1.625,
    loose: 2,
  },

  letterSpacing: {
    tighter: "-0.05em",
    tight: "-0.025em",
    normal: "0",
    wide: "0.025em",
    wider: "0.05em",
    widest: "0.1em",
  },
} as const

// ─── Spacing ─────────────────────────────────────────────
export const spacing = {
  0: "0",
  0.5: "0.125rem",
  1: "0.25rem",
  1.5: "0.375rem",
  2: "0.5rem",
  2.5: "0.625rem",
  3: "0.75rem",
  3.5: "0.875rem",
  4: "1rem",
  5: "1.25rem",
  6: "1.5rem",
  7: "1.75rem",
  8: "2rem",
  9: "2.25rem",
  10: "2.5rem",
  12: "3rem",
  14: "3.5rem",
  16: "4rem",
  20: "5rem",
  24: "6rem",
  28: "7rem",
  32: "8rem",
} as const

// ─── Border Radius ───────────────────────────────────────
export const radius = {
  none: "0",
  sm: "0.375rem",
  md: "0.5rem",
  lg: "0.75rem",
  xl: "1rem",
  "2xl": "1.25rem",
  "3xl": "1.5rem",
  full: "9999px",
} as const

// ─── Shadows ─────────────────────────────────────────────
export const shadows = {
  none: "none",
  sm: "0 1px 2px 0 rgba(0, 0, 0, 0.05)",
  md: "0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -2px rgba(0, 0, 0, 0.1)",
  lg: "0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -4px rgba(0, 0, 0, 0.1)",
  xl: "0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1)",
  "2xl": "0 25px 50px -12px rgba(0, 0, 0, 0.25)",
  inner: "inset 0 2px 4px 0 rgba(0, 0, 0, 0.05)",

  // Brand glows
  glowPurple: "0 0 20px rgba(139, 92, 246, 0.3), 0 0 40px rgba(139, 92, 246, 0.1)",
  glowBlue: "0 0 20px rgba(59, 130, 246, 0.3), 0 0 40px rgba(59, 130, 246, 0.1)",
  glowCyan: "0 0 20px rgba(6, 182, 212, 0.3), 0 0 40px rgba(6, 182, 212, 0.1)",

  // Card elevation
  card: "0 4px 24px rgba(0, 0, 0, 0.3), 0 1px 2px rgba(0, 0, 0, 0.2)",
  cardHover: "0 8px 40px rgba(139, 92, 246, 0.15), 0 4px 24px rgba(0, 0, 0, 0.3)",
  cardActive: "0 2px 12px rgba(0, 0, 0, 0.2)",
} as const

// ─── Motion ──────────────────────────────────────────────
export const motion = {
  duration: {
    instant: "50ms",
    fast: "100ms",
    normal: "200ms",
    slow: "300ms",
    slower: "500ms",
    slowest: "700ms",
  },

  easing: {
    default: "cubic-bezier(0.4, 0, 0.2, 1)",
    linear: "linear",
    in: "cubic-bezier(0.4, 0, 1, 1)",
    out: "cubic-bezier(0, 0, 0.2, 1)",
    inOut: "cubic-bezier(0.4, 0, 0.2, 1)",
    spring: "cubic-bezier(0.34, 1.56, 0.64, 1)",
    bounce: "cubic-bezier(0.68, -0.55, 0.265, 1.55)",
  },

  scale: {
    hover: 1.02,
    active: 0.98,
    focus: 1.01,
  },
} as const

// ─── Blur ────────────────────────────────────────────────
export const blur = {
  none: "0",
  sm: "4px",
  md: "8px",
  lg: "16px",
  xl: "24px",
  "2xl": "40px",
  glass: "20px",
} as const

// ─── Opacity ─────────────────────────────────────────────
export const opacity = {
  0: "0",
  5: "0.05",
  10: "0.1",
  20: "0.2",
  25: "0.25",
  30: "0.3",
  40: "0.4",
  50: "0.5",
  60: "0.6",
  70: "0.7",
  75: "0.75",
  80: "0.8",
  90: "0.9",
  95: "0.95",
  100: "1",
} as const

// ─── Z-Index ─────────────────────────────────────────────
export const zIndex = {
  hide: -1,
  auto: "auto",
  base: 0,
  docked: 10,
  dropdown: 1000,
  sticky: 1100,
  banner: 1200,
  overlay: 1300,
  modal: 1400,
  popover: 1500,
  toast: 1700,
  tooltip: 1800,
  command: 1900,
} as const

// ─── Grid ────────────────────────────────────────────────
export const grid = {
  columns: 12,
  gutter: "1.5rem",
  margin: "1.5rem",
  maxWidth: {
    sm: "640px",
    md: "768px",
    lg: "1024px",
    xl: "1280px",
    "2xl": "1400px",
  },
} as const

// ─── Breakpoints ─────────────────────────────────────────
export const breakpoints = {
  sm: "640px",
  md: "768px",
  lg: "1024px",
  xl: "1280px",
  "2xl": "1536px",
} as const

// ─── Component Tokens ────────────────────────────────────
export const components = {
  button: {
    height: {
      sm: "32px",
      md: "36px",
      lg: "40px",
      xl: "48px",
    },
    padding: {
      sm: "0 12px",
      md: "0 16px",
      lg: "0 20px",
      xl: "0 24px",
    },
    radius: radius.lg,
    fontSize: {
      sm: typography.fontSize.sm,
      md: typography.fontSize.sm,
      lg: typography.fontSize.base,
      xl: typography.fontSize.lg,
    },
  },

  input: {
    height: {
      sm: "32px",
      md: "36px",
      lg: "40px",
    },
    padding: "0 12px",
    radius: radius.lg,
    borderWidth: "1px",
  },

  card: {
    padding: {
      sm: spacing[4],
      md: spacing[5],
      lg: spacing[6],
      xl: spacing[8],
    },
    radius: radius.xl,
    borderWidth: "1px",
  },

  badge: {
    height: {
      sm: "20px",
      md: "24px",
      lg: "28px",
    },
    padding: {
      sm: "0 6px",
      md: "0 8px",
      lg: "0 12px",
    },
    radius: radius.full,
    fontSize: {
      sm: typography.fontSize.xs,
      md: typography.fontSize.sm,
      lg: typography.fontSize.sm,
    },
  },

  avatar: {
    size: {
      xs: "24px",
      sm: "32px",
      md: "40px",
      lg: "48px",
      xl: "64px",
      "2xl": "80px",
    },
    radius: radius.full,
  },

  icon: {
    size: {
      xs: "14px",
      sm: "16px",
      md: "20px",
      lg: "24px",
      xl: "32px",
    },
  },
} as const
