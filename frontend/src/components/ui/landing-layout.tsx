"use client"

import { NavbarLanding } from "./navbar-landing"
import { HeroSection } from "./hero-section"
import { FeatureCard } from "./feature-card"
import { InteractiveDemo } from "./interactive-demo"
import { TestimonialCard } from "./testimonial-card"
import { PricingLayout } from "./pricing-layout"
import { CTASection } from "./cta-section"
import { Footer } from "./footer"
import { Brain, Zap, Target, BarChart3, Users, Star } from "lucide-react"

const features = [
  {
    icon: Brain,
    title: "Mental Reps",
    description: "Short, focused exercises that train your independent thinking skills.",
  },
  {
    icon: Zap,
    title: "AI Dependence Meter",
    description: "Track how much you rely on AI and build confidence in your own abilities.",
  },
  {
    icon: Target,
    title: "Cognitive Fitness Score",
    description: "A proprietary score that measures your problem-solving capabilities.",
  },
  {
    icon: BarChart3,
    title: "Progress Tracking",
    description: "Beautiful charts and heatmaps showing your growth over time.",
  },
  {
    icon: Users,
    title: "Team Dashboard",
    description: "Anonymous team metrics to track organizational thinking health.",
  },
  {
    icon: Star,
    title: "Gamification",
    description: "XP, levels, achievements, and leaderboards to keep you motivated.",
  },
]

const testimonials = [
  {
    name: "Sarah Chen",
    role: "Senior Engineer",
    content: "Flexor helped me realize how much I was leaning on Copilot. Now I solve problems first, then verify with AI.",
    score: 87,
  },
  {
    name: "Marcus Rodriguez",
    role: "Product Manager",
    content: "The daily reps keep my thinking sharp. My team's critical thinking scores improved 40% in 3 months.",
    score: 92,
  },
  {
    name: "Emily Watson",
    role: "Computer Science Student",
    content: "I was scared I'd forget how to code without AI. Flexor proved I'm still a strong problem solver.",
    score: 78,
  },
]

export function LandingLayout() {
  return (
    <div className="min-h-screen bg-background">
      <NavbarLanding />

      <HeroSection
        title="The Gym for"
        highlight="Your Brain"
        subtitle="AI makes everyone more productive. But are you still capable of solving problems without it? Flexor trains and measures your independent thinking."
        cta="Take the Cognitive Fitness Test"
        ctaHref="/register"
      />

      {/* Features */}
      <section id="features" className="py-20 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          <div className="text-center mb-16">
            <h2 className="text-3xl md:text-4xl font-bold mb-4">
              Everything you need to stay <span className="gradient-text">sharp</span>
            </h2>
            <p className="text-muted-foreground text-lg max-w-2xl mx-auto">
              Built for the AI age. Train your brain, track your growth, and never lose your edge.
            </p>
          </div>
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
            {features.map((feature, i) => (
              <FeatureCard key={feature.title} {...feature} index={i} />
            ))}
          </div>
        </div>
      </section>

      <InteractiveDemo />

      {/* Testimonials */}
      <section className="py-20 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          <div className="text-center mb-16">
            <h2 className="text-3xl md:text-4xl font-bold mb-4">
              Loved by <span className="gradient-text">thinkers</span>
            </h2>
          </div>
          <div className="grid md:grid-cols-3 gap-6">
            {testimonials.map((t, i) => (
              <TestimonialCard key={t.name} {...t} index={i} />
            ))}
          </div>
        </div>
      </section>

      <section id="pricing" className="py-20 px-4 sm:px-6 lg:px-8">
        <PricingLayout />
      </section>

      <CTASection
        title="Ready to train your brain?"
        subtitle="Join thousands of thinkers who are staying sharp in the AI age."
        cta="Start Your Free Trial"
        ctaHref="/register"
      />

      <Footer />
    </div>
  )
}
