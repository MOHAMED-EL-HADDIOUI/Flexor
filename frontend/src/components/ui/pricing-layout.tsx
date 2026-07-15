"use client"

import { PricingCard } from "./pricing-card"
import { FAQItem } from "./faq-item"

const plans = [
  {
    name: "Free",
    price: "$0",
    period: "forever",
    description: "Get started with basic brain training",
    features: [
      "3 mental reps per week",
      "Basic scoring",
      "Weekly progress report",
      "Community access",
      "1 device",
    ],
    cta: "Get Started Free",
    popular: false,
  },
  {
    name: "Pro",
    price: "$12",
    period: "per month",
    description: "Full access to all brain training features",
    features: [
      "Unlimited mental reps",
      "Advanced analytics",
      "AI Coach (Socratic mode)",
      "Custom challenges",
      "Priority support",
      "Up to 3 devices",
      "Export data",
      "API access",
    ],
    cta: "Start Pro Trial",
    popular: true,
  },
  {
    name: "Organization",
    price: "$29",
    period: "per user/month",
    description: "Team brain training with admin controls",
    features: [
      "Everything in Pro",
      "Team dashboard",
      "Anonymous team metrics",
      "Admin controls",
      "SSO integration",
      "Custom reporting",
      "Dedicated support",
      "Unlimited devices",
      "SLA guarantee",
    ],
    cta: "Contact Sales",
    popular: false,
  },
]

const faqs = [
  {
    q: "Can I switch plans?",
    a: "Yes, you can upgrade or downgrade at any time. Changes take effect immediately with prorated billing.",
  },
  {
    q: "Is there a free trial?",
    a: "Yes! Pro comes with a 14-day free trial. No credit card required.",
  },
  {
    q: "What payment methods do you accept?",
    a: "We accept all major credit cards, PayPal, and wire transfers for Organization plans.",
  },
  {
    q: "Can I cancel anytime?",
    a: "Yes, you can cancel your subscription at any time. You'll continue to have access until the end of your billing period.",
  },
]

export function PricingLayout() {
  return (
    <>
      <div className="text-center mb-16">
        <h1 className="text-4xl md:text-5xl font-bold mb-4">
          Simple, <span className="gradient-text">transparent</span> pricing
        </h1>
        <p className="text-xl text-muted-foreground max-w-2xl mx-auto">
          Invest in your cognitive fitness. Cancel anytime.
        </p>
      </div>

      <div className="grid md:grid-cols-3 gap-6 max-w-5xl mx-auto mb-20">
        {plans.map((plan) => (
          <PricingCard key={plan.name} {...plan} />
        ))}
      </div>

      <div className="max-w-3xl mx-auto">
        <h2 className="text-2xl font-bold text-center mb-8">Frequently asked questions</h2>
        <div className="space-y-4">
          {faqs.map((faq, i) => (
            <FAQItem key={i} question={faq.q} answer={faq.a} />
          ))}
        </div>
      </div>
    </>
  )
}
