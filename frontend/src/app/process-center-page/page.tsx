"use client";

import { useState } from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Workflow, Play, Pause, CheckCircle, Clock, AlertTriangle } from "lucide-react";

const templates = [
  { key: "procurement", name: "Procurement", steps: 5, description: "Requisition → Approval → Vendor Selection → PO → Delivery" },
  { key: "onboarding", name: "Employee Onboarding", steps: 4, description: "Account Setup → Training → Workspace → Check-in" },
  { key: "sales", name: "Sales Pipeline", steps: 5, description: "Lead → Qualification → Proposal → Negotiation → Close" },
  { key: "hr", name: "HR Management", steps: 4, description: "Recruitment → Onboarding → Performance Review → Offboarding" },
  { key: "finance", name: "Finance Operations", steps: 4, description: "Invoice → Approval → Payment → Reconciliation" },
  { key: "legal", name: "Legal Review", steps: 4, description: "Draft Review → Compliance Check → Approval → Sign-off" },
  { key: "it_ops", name: "IT Operations", steps: 4, description: "Ticket → Triage → Resolution → Verification" },
  { key: "customer_support", name: "Customer Support", steps: 4, description: "Ticket → Classification → Resolution → Follow-up" },
];

const activeProcesses = [
  { id: "PROC-001", template: "Procurement", currentStep: 3, totalSteps: 5, status: "running", assignee: "AI Agent" },
  { id: "PROC-002", template: "Sales Pipeline", currentStep: 5, totalSteps: 5, status: "completed", assignee: "System" },
  { id: "PROC-003", template: "Employee Onboarding", currentStep: 1, totalSteps: 4, status: "running", assignee: "HR Team" },
];

export default function ProcessCenterPage() {
  const [selectedTab, setSelectedTab] = useState("templates");

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-950 via-gray-900 to-gray-950 p-6">
      <div className="max-w-7xl mx-auto space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-white">Process Center</h1>
            <p className="text-gray-400">Autonomous business process engine</p>
          </div>
          <Button className="bg-purple-600 hover:bg-purple-700">Start Process</Button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <Card className="bg-gray-900/50 border-gray-800">
            <CardContent className="p-4">
              <Workflow className="h-5 w-5 text-purple-400 mb-2" />
              <p className="text-2xl font-bold text-white">{templates.length}</p>
              <p className="text-gray-400 text-sm">Process Templates</p>
            </CardContent>
          </Card>
          <Card className="bg-gray-900/50 border-gray-800">
            <CardContent className="p-4">
              <Play className="h-5 w-5 text-green-400 mb-2" />
              <p className="text-2xl font-bold text-white">{activeProcesses.filter((p) => p.status === "running").length}</p>
              <p className="text-gray-400 text-sm">Active Processes</p>
            </CardContent>
          </Card>
          <Card className="bg-gray-900/50 border-gray-800">
            <CardContent className="p-4">
              <CheckCircle className="h-5 w-5 text-green-400 mb-2" />
              <p className="text-2xl font-bold text-white">{activeProcesses.filter((p) => p.status === "completed").length}</p>
              <p className="text-gray-400 text-sm">Completed Today</p>
            </CardContent>
          </Card>
        </div>

        <Tabs value={selectedTab} onValueChange={setSelectedTab}>
          <TabsList className="bg-gray-900 border-gray-800">
            <TabsTrigger value="templates">Templates</TabsTrigger>
            <TabsTrigger value="active">Active Processes</TabsTrigger>
          </TabsList>

          <TabsContent value="templates" className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {templates.map((t) => (
              <Card key={t.key} className="bg-gray-900/50 border-gray-800 hover:border-purple-500/50 transition-colors">
                <CardContent className="p-4">
                  <div className="flex items-center justify-between">
                    <h3 className="text-white font-medium">{t.name}</h3>
                    <Badge variant="outline" className="text-gray-400">{t.steps} steps</Badge>
                  </div>
                  <p className="text-gray-400 text-sm mt-1">{t.description}</p>
                </CardContent>
              </Card>
            ))}
          </TabsContent>

          <TabsContent value="active" className="space-y-4">
            {activeProcesses.map((proc) => (
              <Card key={proc.id} className="bg-gray-900/50 border-gray-800">
                <CardContent className="p-4">
                  <div className="flex items-center justify-between">
                    <div>
                      <p className="text-white font-medium">{proc.template}</p>
                      <p className="text-gray-400 text-sm">{proc.id} · {proc.assignee}</p>
                    </div>
                    <div className="flex items-center gap-2">
                      <Badge className={proc.status === "running" ? "bg-blue-500/20 text-blue-400" : "bg-green-500/20 text-green-400"}>
                        {proc.status}
                      </Badge>
                      <span className="text-gray-500 text-sm">Step {proc.currentStep}/{proc.totalSteps}</span>
                    </div>
                  </div>
                  <div className="mt-2 bg-gray-800 rounded-full h-2">
                    <div className="bg-purple-500 h-2 rounded-full" style={{ width: `${(proc.currentStep / proc.totalSteps) * 100}%` }} />
                  </div>
                </CardContent>
              </Card>
            ))}
          </TabsContent>
        </Tabs>
      </div>
    </div>
  );
}
