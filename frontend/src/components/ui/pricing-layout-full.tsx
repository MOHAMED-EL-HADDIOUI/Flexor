"use client"

import { NavbarLanding } from "./navbar-landing"
import { PricingLayout } from "./pricing-layout"
import { Footer } from "./footer"

export function PricingLayoutFull() {
  return (
    <div className="min-h-screen bg-background">
      <NavbarLanding />
      <main className="pt-24 pb-16 px-4 sm:px-6 lg:px-8">
        <PricingLayout />
      </main>
      <Footer />
    </div>
  )
}
