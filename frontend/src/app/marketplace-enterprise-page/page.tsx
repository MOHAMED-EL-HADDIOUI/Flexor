"use client";

import { useState } from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Store, Download, Star, Shield, Search, Filter } from "lucide-react";

const assets = [
  { id: "AST-001", name: "Procurement Automation Suite", type: "workflow", org: "Finance Team", rating: 4.8, downloads: 156, verified: true },
  { id: "AST-002", name: "AI Code Review Agent", type: "agent", org: "Engineering", rating: 4.9, downloads: 234, verified: true },
  { id: "AST-003", name: "Employee Onboarding Template", type: "template", org: "HR", rating: 4.5, downloads: 89, verified: true },
  { id: "AST-004", name: "Sales Pipeline Connector", type: "connector", org: "Sales", rating: 4.3, downloads: 67, verified: false },
  { id: "AST-005", name: "Knowledge Base Aggregator", type: "agent", org: "Knowledge Mgmt", rating: 4.7, downloads: 178, verified: true },
  { id: "AST-006", name: "Compliance Checker", type: "workflow", org: "Legal", rating: 4.6, downloads: 112, verified: true },
];

const typeColors: Record<string, string> = {
  workflow: "bg-purple-500/20 text-purple-400",
  agent: "bg-blue-500/20 text-blue-400",
  template: "bg-green-500/20 text-green-400",
  connector: "bg-yellow-500/20 text-yellow-400",
};

export default function MarketplaceEnterprisePage() {
  const [selectedTab, setSelectedTab] = useState("browse");

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-950 via-gray-900 to-gray-950 p-6">
      <div className="max-w-7xl mx-auto space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-white">Enterprise Marketplace</h1>
            <p className="text-gray-400">Reusable workflows, agents, and templates</p>
          </div>
          <Button className="bg-purple-600 hover:bg-purple-700">Publish Asset</Button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <Card className="bg-gray-900/50 border-gray-800">
            <CardContent className="p-4">
              <Store className="h-5 w-5 text-purple-400 mb-2" />
              <p className="text-2xl font-bold text-white">{assets.length}</p>
              <p className="text-gray-400 text-sm">Published Assets</p>
            </CardContent>
          </Card>
          <Card className="bg-gray-900/50 border-gray-800">
            <CardContent className="p-4">
              <Download className="h-5 w-5 text-blue-400 mb-2" />
              <p className="text-2xl font-bold text-white">{assets.reduce((a, b) => a + b.downloads, 0)}</p>
              <p className="text-gray-400 text-sm">Total Downloads</p>
            </CardContent>
          </Card>
          <Card className="bg-gray-900/50 border-gray-800">
            <CardContent className="p-4">
              <Shield className="h-5 w-5 text-green-400 mb-2" />
              <p className="text-2xl font-bold text-white">{assets.filter((a) => a.verified).length}</p>
              <p className="text-gray-400 text-sm">Verified Assets</p>
            </CardContent>
          </Card>
          <Card className="bg-gray-900/50 border-gray-800">
            <CardContent className="p-4">
              <Star className="h-5 w-5 text-yellow-400 mb-2" />
              <p className="text-2xl font-bold text-white">{(assets.reduce((a, b) => a + b.rating, 0) / assets.length).toFixed(1)}</p>
              <p className="text-gray-400 text-sm">Avg Rating</p>
            </CardContent>
          </Card>
        </div>

        <Tabs value={selectedTab} onValueChange={setSelectedTab}>
          <TabsList className="bg-gray-900 border-gray-800">
            <TabsTrigger value="browse">Browse</TabsTrigger>
            <TabsTrigger value="my">My Assets</TabsTrigger>
          </TabsList>

          <TabsContent value="browse" className="space-y-4">
            {assets.map((asset) => (
              <Card key={asset.id} className="bg-gray-900/50 border-gray-800 hover:border-purple-500/50 transition-colors">
                <CardContent className="p-4 flex items-center justify-between">
                  <div className="flex items-center gap-3">
                    <Badge className={typeColors[asset.type]}>{asset.type}</Badge>
                    <div>
                      <p className="text-white font-medium">{asset.name}</p>
                      <p className="text-gray-400 text-sm">{asset.org} · {asset.downloads} downloads</p>
                    </div>
                  </div>
                  <div className="flex items-center gap-2">
                    <div className="flex items-center gap-1">
                      <Star className="h-4 w-4 text-yellow-400" />
                      <span className="text-white text-sm">{asset.rating}</span>
                    </div>
                    {asset.verified && <Badge className="bg-green-500/20 text-green-400"><Shield className="h-3 w-3 mr-1" />Verified</Badge>}
                    <Button variant="outline" size="sm" className="border-gray-700 text-gray-300">Install</Button>
                  </div>
                </CardContent>
              </Card>
            ))}
          </TabsContent>

          <TabsContent value="my">
            <Card className="bg-gray-900/50 border-gray-800">
              <CardContent className="p-8 text-center">
                <Store className="h-12 w-12 text-gray-600 mx-auto mb-4" />
                <p className="text-gray-400">You haven&apos;t published any assets yet</p>
                <Button className="mt-4 bg-purple-600 hover:bg-purple-700">Publish Your First Asset</Button>
              </CardContent>
            </Card>
          </TabsContent>
        </Tabs>
      </div>
    </div>
  );
}
