"use client";

import { useState } from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Network, GitBranch, Clock, Users, FileText, AlertTriangle } from "lucide-react";

const nodes = [
  { id: "eng", label: "Engineering", type: "department", health: 92 },
  { id: "prod", label: "Product", type: "department", health: 88 },
  { id: "sales", label: "Sales", type: "department", health: 75 },
  { id: "hr", label: "HR", type: "department", health: 80 },
  { id: "fin", label: "Finance", type: "department", health: 90 },
  { id: "mkt", label: "Marketing", type: "department", health: 85 },
];

const processes = [
  { name: "Procurement", status: "active", efficiency: 82, bottlenecks: 1 },
  { name: "Onboarding", status: "active", efficiency: 90, bottlenecks: 0 },
  { name: "Sales Pipeline", status: "active", efficiency: 78, bottlenecks: 2 },
  { name: "Finance Ops", status: "active", efficiency: 88, bottlenecks: 0 },
];

const historicalEvents = [
  { date: "2026-07-14", event: "Engineering AI adoption reached 72%", impact: "positive" },
  { date: "2026-07-13", event: "Sales pipeline bottleneck detected", impact: "negative" },
  { date: "2026-07-12", event: "New onboarding process deployed", impact: "positive" },
  { date: "2026-07-11", event: "HR team productivity dip", impact: "negative" },
];

export default function DigitalTwinPage() {
  const [selectedTab, setSelectedTab] = useState("graph");

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-950 via-gray-900 to-gray-950 p-6">
      <div className="max-w-7xl mx-auto space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-white">Digital Twin</h1>
            <p className="text-gray-400">Live organizational model and simulation</p>
          </div>
          <Button className="bg-purple-600 hover:bg-purple-700">Run Simulation</Button>
        </div>

        <Tabs value={selectedTab} onValueChange={setSelectedTab}>
          <TabsList className="bg-gray-900 border-gray-800">
            <TabsTrigger value="graph">Dependency Graph</TabsTrigger>
            <TabsTrigger value="processes">Processes</TabsTrigger>
            <TabsTrigger value="history">History</TabsTrigger>
          </TabsList>

          <TabsContent value="graph" className="space-y-4">
            <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
              {nodes.map((node) => (
                <Card key={node.id} className="bg-gray-900/50 border-gray-800 hover:border-purple-500/50 transition-colors">
                  <CardContent className="p-4">
                    <div className="flex items-center justify-between">
                      <div className="flex items-center gap-2">
                        <Network className="h-4 w-4 text-purple-400" />
                        <span className="text-white font-medium">{node.label}</span>
                      </div>
                      <Badge className={node.health >= 85 ? "bg-green-500/20 text-green-400" : "bg-yellow-500/20 text-yellow-400"}>
                        {node.health}%
                      </Badge>
                    </div>
                    <p className="text-gray-500 text-xs mt-2">{node.type}</p>
                  </CardContent>
                </Card>
              ))}
            </div>
          </TabsContent>

          <TabsContent value="processes" className="space-y-4">
            {processes.map((proc) => (
              <Card key={proc.name} className="bg-gray-900/50 border-gray-800">
                <CardContent className="p-4 flex items-center justify-between">
                  <div>
                    <h3 className="text-white font-medium">{proc.name}</h3>
                    <p className="text-gray-400 text-sm">Efficiency: {proc.efficiency}%</p>
                  </div>
                  <div className="flex items-center gap-2">
                    {proc.bottlenecks > 0 && (
                      <Badge className="bg-red-500/20 text-red-400">
                        <AlertTriangle className="h-3 w-3 mr-1" /> {proc.bottlenecks} bottleneck
                      </Badge>
                    )}
                    <Badge className="bg-green-500/20 text-green-400">{proc.status}</Badge>
                  </div>
                </CardContent>
              </Card>
            ))}
          </TabsContent>

          <TabsContent value="history" className="space-y-4">
            {historicalEvents.map((event, i) => (
              <Card key={i} className="bg-gray-900/50 border-gray-800">
                <CardContent className="p-4 flex items-center gap-3">
                  <Clock className="h-4 w-4 text-gray-500" />
                  <span className="text-gray-500 text-sm w-24">{event.date}</span>
                  <span className="text-white flex-1">{event.event}</span>
                  <Badge className={event.impact === "positive" ? "bg-green-500/20 text-green-400" : "bg-red-500/20 text-red-400"}>
                    {event.impact}
                  </Badge>
                </CardContent>
              </Card>
            ))}
          </TabsContent>
        </Tabs>
      </div>
    </div>
  );
}
