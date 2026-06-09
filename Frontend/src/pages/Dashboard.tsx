import { useQuery } from "@tanstack/react-query";
import {
  FileText,
  ShieldCheck,
  AlertTriangle,
  DollarSign,
  Loader2,
  ClipboardList,
} from "lucide-react";
import { api } from "@/lib/api/client";
import { formatZar } from "@/lib/utils";
import { PageHeader } from "@/components/ui/PageHeader";
import { MetricCard } from "@/components/ui/MetricCard";
import { Link } from "react-router-dom";
import { Button } from "@/components/ui/button";

export default function Dashboard() {
  const { data: kpis, isLoading, error } = useQuery({
    queryKey: ["kpis"],
    queryFn: () => api.kpis(),
    refetchInterval: 30_000,
  });

  const metrics = kpis
    ? [
        {
          label: "Total applications",
          value: kpis.total_applications,
          icon: <FileText size={18} />,
          iconBg: "bg-primary/10",
          iconColor: "text-primary",
        },
        {
          label: "STP issued",
          value: kpis.stp_count,
          icon: <ShieldCheck size={18} />,
          iconBg: "bg-emerald-500/10",
          iconColor: "text-emerald-600",
        },
        {
          label: "STP rate",
          value: `${kpis.stp_rate_percent}%`,
          icon: <ShieldCheck size={18} />,
          iconBg: "bg-sky-500/10",
          iconColor: "text-sky-600",
        },
        {
          label: "Pending review",
          value: kpis.pending_review_count,
          icon: <ClipboardList size={18} />,
          iconBg: "bg-amber-500/10",
          iconColor: "text-amber-600",
        },
        {
          label: "Investigation queue",
          value: kpis.pending_investigation_count,
          icon: <AlertTriangle size={18} />,
          iconBg: "bg-destructive/10",
          iconColor: "text-destructive",
          alert: kpis.pending_investigation_count > 0,
        },
        {
          label: "Avg premium",
          value: formatZar(kpis.average_premium_zar),
          icon: <DollarSign size={18} />,
          iconBg: "bg-accent/10",
          iconColor: "text-accent",
        },
        {
          label: "Avg risk score",
          value: kpis.average_risk_score,
          icon: <AlertTriangle size={18} />,
          iconBg: "bg-muted",
          iconColor: "text-foreground",
        },
        {
          label: "Fraud flagged",
          value: kpis.fraud_flagged_count,
          icon: <AlertTriangle size={18} />,
          iconBg: "bg-destructive/10",
          iconColor: "text-destructive",
        },
      ]
    : [];

  return (
    <div className="h-[calc(100vh-56px)] flex flex-col">
      <PageHeader
        title="Underwriting dashboard"
        subtitle={`Model ${kpis?.model_version ?? "—"} · Real-time KPIs`}
        actions={
          <Link to="/app/workbench">
            <Button size="sm" variant="outline">
              Workbench
            </Button>
          </Link>
        }
      />

      <div className="flex-1 overflow-auto p-6 max-w-[1600px] mx-auto w-full">
        {isLoading ? (
          <div className="flex items-center justify-center py-20 text-muted-foreground">
            <Loader2 className="w-5 h-5 animate-spin text-primary mr-3" />
            Loading dashboard…
          </div>
        ) : error ? (
          <div className="rounded-xl border-2 border-destructive bg-destructive/5 p-6 text-center">
            <AlertTriangle className="w-8 h-8 text-destructive mx-auto mb-2" />
            <p className="font-medium">Backend unavailable</p>
            <p className="text-sm text-muted-foreground mt-1">
              Start the API: <code className="text-xs">uvicorn app.main:app --reload</code>
            </p>
          </div>
        ) : (
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
            {metrics.map((m, idx) => (
              <MetricCard key={m.label} {...m} delay={idx * 0.05} />
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
