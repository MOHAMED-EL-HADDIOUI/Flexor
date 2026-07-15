"use client";

import { useState } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Progress } from "@/components/ui/progress";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Building2, Users, Brain, Zap, TrendingUp, Shield } from "lucide-react";

const departments = [
  { name: "Engineering", headcount: 120, productivity: 87, aiAdoption: 72, status: "healthy" },
  { name: "Product", headcount: 35, productivity: 82, aiAdoption: 68, status: "healthy" },
  { name: "Sales", headcount: 45, productivity: 78, aiAdoption: 55, status: "attention" },
  { name: "Marketing", headcount: 25, productivity: 80, aiAdoption: 62, status: "healthy" },
  { name: "HR", headcount: 15, productivity: 75, aiAdoption: 45, status: "attention" },
  { name: "Finance", headcount: 20, productivity: 85, aiAdoption: 58, status: "healthy" },
];

const kpis = [
  { name: "Revenue", value: "$12.4M", target: "$15M", progress: 83 },
  { name: "AI Adoption", value: "62%", target: "80%", progress: 78 },
  { name: "Process Efficiency", value: "81%", target: "90%", progress: 90 },
  { name: "Employee Satisfaction", value: "4.2/5", target: "4.5/5", progress: 93 },
];

const recentAlerts = [
  { type: "warning", message: "Sales team AI adoption below target", time: "2h ago" },
  { type: "info", message: "New procurement workflow deployed", time: "4h ago" },
  { type: "success", message: "Engineering productivity up 5%", time: "1d ago" },
];

export default function EnterprisePage() {
  const [selectedTab, setSelectedTab] = useState("overview");

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-950 via-gray-900 to-gray-950 p-6">
      <div className="max-w-7xl mx-auto space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-white">Enterprise Overview</h1>
            <p className="text-gray-400">AI-native enterprise operating system</p>
          </div>
          <Badge className="bg-green-500/20 text-green-400">All Systems Operational</Badge>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          {kpis.map((kpi) => (
            <Card key={kpi.name} className="bg-gray-900/50 border-gray-800">
              <CardContent className="p-4">
                <p className="text-gray-400 text-sm">{kpi.name}</p>
                <p className="text-2xl font-bold text-white">{kpi.value}</p>
                <Progress value={kpi.progress} className="mt-2" />
                <p className="text-xs text-gray-500 mt-1">Target: {kpi.target}</p>
              </CardContent>
            </Card>
          ))}
        </div>

        <Tabs value={selectedTab} onValueChange={setSelectedTab}>
          <TabsList className="bg-gray-900 border-gray-800">
            <TabsTrigger value="overview">Overview</TabsTrigger>
            <TabsTrigger value="departments">Departments</TabsTrigger>
            <TabsTrigger value="alerts">Alerts</TabsTrigger>
          </TabsList>

          <TabsContent value="overview" className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <Card className="bg-gray-900/50 border-gray-800">
                <CardHeader>
                  <CardTitle className="text-white flex items-center gap-2">
                    <Building2 className="h-5 w-5" /> Organization
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <p className="text-gray-400">6 departments, 260 employees</p>
                  <p className="text-green-400 text-sm mt-2">Health Score: 82/100</p>
                </CardContent>
              </Card>
              <Card className="bg-gray-900/50 border-gray-800">
                <CardHeader>
                  <CardTitle className="text-white flex items-center gap-2">
                    <Brain className="h-5 w-5" /> AI Intelligence
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <p className="text-gray-400">12 AI agents active</p>
                  <p className="text-blue-400 text-sm mt-2">62% organization-wide adoption</p>
                </CardContent>
              </Card>
              <Card className="bg-gray-900/50 border-gray-800">
                <CardHeader>
                  <CardTitle className="text-white flex items-center gap-2">
                    <Zap className="h-5 w-5" /> Process Automation
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <p className="text-gray-400">15 processes automated</p>
                  <p className="text-purple-400 text-sm mt-2">20% efficiency improvement</p>
                </CardContent>
              </Card>
            </div>
          </TabsContent>

          <TabsContent value="departments" className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {departments.map((dept) => (
                <Card key={dept.name} className="bg-gray-900/50 border-gray-800">
                  <CardContent className="p-4">
                    <div className="flex justify-between items-start">
                      <div>
                        <h3 className="text-white font-medium">{dept.name}</h3>
                        <p className="text-gray-400 text-sm">{dept.headcount} employees</p>
                      </div>
                      <Badge className={dept.status === "healthy" ? "bg-green-500/20 text-green-400" : "bg-yellow-500/20 text-yellow-400"}>
                        {dept.status}
                      </Badge>
                    </div>
                    <div className="mt-3 space-y-2">
                      <div className="flex justify-between text-sm">
                        <span className="text-gray-400">Productivity</span>
                        <span className="text-white">{dept.productivity}%</span>
                      </div>
                      <Progress value={dept.productivity} className="h-1" />
                      <div className="flex justify-between text-sm">
                        <span className="text-gray-400">AI Adoption</span>
                        <span className="text-white">{dept.aiAdoption}%</span>
                      </div>
                      <Progress value={dept.aiAdoption} className="h-1" />
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          </TabsContent>

          <TabsContent value="alerts" className="space-y-4">
            {recentAlerts.map((alert, i) => (
              <Card key={i} className="bg-gray-900/50 border-gray-800">
                <CardContent className="p-4 flex items-center gap-3">
                  <Badge className={alert.type === "warning" ? "bg-yellow-500/20 text-yellow-400" : alert.type === "success" ? "bg-green-500/20 text-green-400" : "bg-blue-500/20 text-blue-400"}>
                    {alert.type}
                  </Badge>
                  <span className="text-white flex-1">{alert.message}</span>
                  <span className="text-gray-500 text-sm">{alert.time}</span>
                </CardContent>
              </Card>
            ))}
          </TabsContent>
        </Tabs>
      </div>
    </div>
  );
}
