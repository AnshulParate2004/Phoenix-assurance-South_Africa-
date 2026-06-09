import { useQuery } from "@tanstack/react-query";
import { Loader2 } from "lucide-react";
import { api } from "@/lib/api/client";
import { formatZar } from "@/lib/utils";
import { PageHeader } from "@/components/ui/PageHeader";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

export default function Analytics() {
  const { data, isLoading } = useQuery({
    queryKey: ["kpis"],
    queryFn: () => api.kpis(),
  });

  return (
    <div className="h-[calc(100vh-56px)] flex flex-col">
      <PageHeader title="Analytics & governance" subtitle="Stage 7 · KPIs and model version" />

      <div className="flex-1 overflow-auto p-6 max-w-4xl">
        {isLoading ? (
          <Loader2 className="animate-spin text-primary mx-auto" />
        ) : data ? (
          <div className="grid sm:grid-cols-2 gap-4">
            <Card>
              <CardHeader>
                <CardTitle>Volume</CardTitle>
              </CardHeader>
              <CardContent className="text-sm space-y-2">
                <p>Total applications: <strong>{data.total_applications}</strong></p>
                <p>STP issued: <strong>{data.stp_count}</strong> ({data.stp_rate_percent}%)</p>
                <p>Declined: <strong>{data.declined_count}</strong></p>
              </CardContent>
            </Card>
            <Card>
              <CardHeader>
                <CardTitle>Queues</CardTitle>
              </CardHeader>
              <CardContent className="text-sm space-y-2">
                <p>Pending review: <strong>{data.pending_review_count}</strong></p>
                <p>Investigation: <strong>{data.pending_investigation_count}</strong></p>
                <p>Fraud flagged: <strong>{data.fraud_flagged_count}</strong></p>
              </CardContent>
            </Card>
            <Card>
              <CardHeader>
                <CardTitle>Risk & pricing</CardTitle>
              </CardHeader>
              <CardContent className="text-sm space-y-2">
                <p>Avg risk score: <strong>{data.average_risk_score}</strong></p>
                <p>Avg premium: <strong>{formatZar(data.average_premium_zar)}</strong></p>
              </CardContent>
            </Card>
            <Card>
              <CardHeader>
                <CardTitle>Model governance</CardTitle>
              </CardHeader>
              <CardContent className="text-sm">
                <p className="font-mono text-xs bg-muted p-2 rounded border-2 border-black">
                  {data.model_version}
                </p>
              </CardContent>
            </Card>
          </div>
        ) : null}
      </div>
    </div>
  );
}
