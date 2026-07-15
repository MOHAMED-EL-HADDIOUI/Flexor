"use client";

import { useState } from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Brain, TrendingUp, AlertTriangle, Target, DollarSign, BarChart3 } from "lucide-react";

const simulations = [
  { id: "SIM-001", decision: "Expand engineering team by 20%", scenarios: 3, recommended: "Hire 15 engineers", confidence: 0.82, status: "completed" },
  { id: "SIM-002", decision: "Launch new product line", scenarios: 4, recommended: "Q3 launch", confidence: 0.71, status: "completed" },
  { id: "SIM-003", decision: "Migrate to cloud infrastructure", scenarios: 2, recommended: "Phased migration", confidence: 0.88, status: "in_progress" },
];

const risks = [
  { type: "market", severity: "high", description: "High market volatility detected", impact: "Revenue may fluctuate 10-15%" },
  { type: "talent", severity: "medium", description: "Talent shortage in AI/ML", impact: "Hiring timeline extended by 2 months" },
  { type: "technical", severity: "low", description: "Legacy system dependency", impact: "Migration cost +15%" },
];

const recommendations = [
  { priority: 1, area: "AI Adoption", action: "Increase training for underperforming departments", impact: "High", effort: "Medium" },
  { priority: 2, area: "Process Automation", action: "Automate repetitive workflows in Finance", impact: "High", effort: "Low" },
  { priority: 3, area: "Knowledge Management", action: "Consolidate knowledge bases", impact: "Medium", effort: "High" },
];

export default function DecisionCenterPage() {
  const [selectedTab, setSelectedTab] = useState("simulations");

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-950 via-gray-900 to-gray-950 p-6">
      <div className="max-w-7xl mx-auto space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-white">Decision Center</h1>
            <p className="text-gray-400">AI-powered decision intelligence</p>
          </div>
          <Button className="bg-purple-600 hover:bg-purple-700">New Simulation</Button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <Card className="bg-gray-900/50 border-gray-800">
            <CardContent className="p-4">
              <Brain className="h-5 w-5 text-purple-400 mb-2" />
              <p className="text-2xl font-bold text-white">3</p>
              <p className="text-gray-400 text-sm">Active Simulations</p>
            </CardContent>
          </Card>
          <Card className="bg-gray-900/50 border-gray-800">
            <CardContent className="p-4">
              <AlertTriangle className="h-5 w-5 text-yellow-400 mb-2" />
              <p className="text-2xl font-bold text-white">3</p>
              <p className="text-gray-400 text-sm">Risks Identified</p>
            </CardContent>
          </Card>
          <Card className="bg-gray-900/50 border-gray-800">
            <CardContent className="p-4">
              <Target className="h-5 w-5 text-green-400 mb-2" />
              <p className="text-2xl font-bold text-white">3</p>
              <p className="text-gray-400 text-sm">Recommendations</p>
            </CardContent>
          </Card>
        </div>

        <Tabs value={selectedTab} onValueChange={setSelectedTab}>
          <TabsList className="bg-gray-900 border-gray-800">
            <TabsTrigger value="simulations">Simulations</TabsTrigger>
            <TabsTrigger value="risks">Risks</TabsTrigger>
            <TabsTrigger value="recommendations">Recommendations</TabsTrigger>
          </TabsList>

          <TabsContent value="simulations" className="space-y-4">
            {simulations.map((sim) => (
              <Card key={sim.id} className="bg-gray-900/50 border-gray-800">
                <CardContent className="p-4">
                  <div className="flex items-center justify-between">
                    <div>
                      <p className="text-white font-medium">{sim.decision}</p>
                      <p className="text-gray-400 text-sm">{sim.scenarios} scenarios · Recommended: {sim.recommended}</p>
                    </div>
                    <div className="text-right">
                      <Badge className={sim.status === "completed" ? "bg-green-500/20 text-green-400" : "bg-blue-500/20 text-blue-400"}>
                        {sim.status}
                      </Badge>
                      <p className="text-gray-500 text-xs mt-1">Confidence: {(sim.confidence * 100).toFixed(0)}%</p>
                    </div>
                  </div>
                </CardContent>
              </Card>
            ))}
          </TabsContent>

          <TabsContent value="risks" className="space-y-4">
            {risks.map((risk, i) => (
              <Card key={i} className="bg-gray-900/50 border-gray-800">
                <CardContent className="p-4 flex items-center gap-3">
                  <Badge className={risk.severity === "high" ? "bg-red-500/20 text-red-400" : risk.severity === "medium" ? "bg-yellow-500/20 text-yellow-400" : "bg-green-500/20 text-green-400"}>
                    {risk.severity}
                  </Badge>
                  <div className="flex-1">
                    <p className="text-white font-medium">{risk.description}</p>
                    <p className="text-gray-400 text-sm">{risk.impact}</p>
                  </div>
                  <Badge variant="outline" className="text-gray-400">{risk.type}</Badge>
                </CardContent>
              </Card>
            ))}
          </TabsContent>

          <TabsContent value="recommendations" className="space-y-4">
            {recommendations.map((rec) => (
              <Card key={rec.priority} className="bg-gray-900/50 border-gray-800">
                <CardContent className="p-4 flex items-center justify-between">
                  <div className="flex items-center gap-3">
                    <span className="text-purple-400 font-bold">#{rec.priority}</span>
                    <div>
                      <p className="text-white font-medium">{rec.area}: {rec.action}</p>
                      <p className="text-gray-400 text-sm">Impact: {rec.impact} · Effort: {rec.effort}</p>
                    </div>
                  </div>
                  <Button variant="outline" size="sm" className="border-gray-700 text-gray-300">Apply</Button>
                </CardContent>
              </Card>
            ))}
          </TabsContent>
        </Tabs>
      </div>
    </div>
  );
}
