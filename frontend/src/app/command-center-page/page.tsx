"use client";

import { useState } from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Activity, AlertTriangle, CheckCircle, Clock, Zap, Shield } from "lucide-react";

const liveMetrics = [
  { name: "Active Users", value: 245, change: "+12", icon: Activity },
  { name: "AI Agents", value: 12, change: "+2", icon: Zap },
  { name: "Processes Running", value: 8, change: "0", icon: Clock },
  { name: "Open Incidents", value: 3, change: "-1", icon: AlertTriangle },
];

const executiveSummary = {
  highlights: ["AI adoption up 15% this quarter", "Productivity improved 8% across departments", "Knowledge base grew by 200 items"],
  risks: ["Two projects at risk of delay", "Sales team AI adoption below target"],
  recommendations: ["Increase AI training for underperforming departments", "Review project timelines for at-risk items"],
};

const incidents = [
  { id: "INC-001", title: "Sales pipeline bottleneck", severity: "medium", status: "investigating", assignee: "AI Agent" },
  { id: "INC-002", title: "HR onboarding delay", severity: "low", status: "resolved", assignee: "System" },
  { id: "INC-003", title: "Finance report timeout", severity: "high", status: "open", assignee: "Unassigned" },
];

export default function CommandCenterPage() {
  const [selectedTab, setSelectedTab] = useState("overview");

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-950 via-gray-900 to-gray-950 p-6">
      <div className="max-w-7xl mx-auto space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-white">Command Center</h1>
            <p className="text-gray-400">Real-time organization intelligence</p>
          </div>
          <div className="flex gap-2">
            <Button variant="outline" className="border-gray-700 text-gray-300">Export Report</Button>
            <Button className="bg-purple-600 hover:bg-purple-700">AI Summary</Button>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          {liveMetrics.map((metric) => (
            <Card key={metric.name} className="bg-gray-900/50 border-gray-800">
              <CardContent className="p-4">
                <div className="flex items-center justify-between">
                  <metric.icon className="h-5 w-5 text-purple-400" />
                  <span className="text-green-400 text-sm">{metric.change}</span>
                </div>
                <p className="text-2xl font-bold text-white mt-2">{metric.value}</p>
                <p className="text-gray-400 text-sm">{metric.name}</p>
              </CardContent>
            </Card>
          ))}
        </div>

        <Tabs value={selectedTab} onValueChange={setSelectedTab}>
          <TabsList className="bg-gray-900 border-gray-800">
            <TabsTrigger value="overview">AI Summary</TabsTrigger>
            <TabsTrigger value="incidents">Incidents</TabsTrigger>
          </TabsList>

          <TabsContent value="overview" className="space-y-4">
            <Card className="bg-gray-900/50 border-gray-800">
              <CardHeader>
                <CardTitle className="text-white">Executive Summary</CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                <div>
                  <h3 className="text-green-400 text-sm font-medium mb-2">Highlights</h3>
                  {executiveSummary.highlights.map((h, i) => (
                    <p key={i} className="text-gray-300 text-sm flex items-center gap-2">
                      <CheckCircle className="h-4 w-4 text-green-400" /> {h}
                    </p>
                  ))}
                </div>
                <div>
                  <h3 className="text-yellow-400 text-sm font-medium mb-2">Risks</h3>
                  {executiveSummary.risks.map((r, i) => (
                    <p key={i} className="text-gray-300 text-sm flex items-center gap-2">
                      <AlertTriangle className="h-4 w-4 text-yellow-400" /> {r}
                    </p>
                  ))}
                </div>
                <div>
                  <h3 className="text-blue-400 text-sm font-medium mb-2">Recommendations</h3>
                  {executiveSummary.recommendations.map((r, i) => (
                    <p key={i} className="text-gray-300 text-sm flex items-center gap-2">
                      <Zap className="h-4 w-4 text-blue-400" /> {r}
                    </p>
                  ))}
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          <TabsContent value="incidents" className="space-y-4">
            {incidents.map((inc) => (
              <Card key={inc.id} className="bg-gray-900/50 border-gray-800">
                <CardContent className="p-4 flex items-center justify-between">
                  <div className="flex items-center gap-3">
                    <Badge className={inc.severity === "high" ? "bg-red-500/20 text-red-400" : inc.severity === "medium" ? "bg-yellow-500/20 text-yellow-400" : "bg-green-500/20 text-green-400"}>
                      {inc.severity}
                    </Badge>
                    <div>
                      <p className="text-white font-medium">{inc.title}</p>
                      <p className="text-gray-500 text-sm">{inc.id} · {inc.assignee}</p>
                    </div>
                  </div>
                  <Badge variant="outline" className="text-gray-400">{inc.status}</Badge>
                </CardContent>
              </Card>
            ))}
          </TabsContent>
        </Tabs>
      </div>
    </div>
  );
}
