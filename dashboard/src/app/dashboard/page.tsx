import { AlertTriangle, Lightbulb, MessageSquare, Users } from "lucide-react";

import { MessagesChart } from "@/components/messages-chart";
import { StatCard } from "@/components/stat-card";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

/** RH dashboard overview with KPI tiles and a weekly trend chart. */
export default function DashboardPage() {
  return (
    <main className="min-h-screen px-6 py-10">
      <div className="mx-auto max-w-6xl space-y-8">
        <header>
          <h1 className="text-2xl font-semibold tracking-tight">Tableau de bord RH</h1>
          <p className="text-sm text-muted-foreground">
            Vue d&apos;ensemble du climat social — données de démonstration.
          </p>
        </header>

        <section className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
          <StatCard label="Salariés" value={248} icon={Users} trend="+4 ce mois" />
          <StatCard label="Messages" value={378} icon={MessageSquare} trend="+12%" />
          <StatCard label="Idées" value={120} icon={Lightbulb} trend="+8%" />
          <StatCard
            label="Alertes"
            value={5}
            icon={AlertTriangle}
            accent="bg-red-500/10 text-red-500"
          />
        </section>

        <Card>
          <CardHeader>
            <CardTitle>Tendance hebdomadaire</CardTitle>
          </CardHeader>
          <CardContent>
            <MessagesChart />
          </CardContent>
        </Card>
      </div>
    </main>
  );
}
