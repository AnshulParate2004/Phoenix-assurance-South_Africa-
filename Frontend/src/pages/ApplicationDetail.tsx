import { useParams, Link } from "react-router-dom";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { Loader2, ArrowLeft, Zap } from "lucide-react";
import { toast } from "sonner";
import { api } from "@/lib/api/client";
import { formatZar } from "@/lib/utils";
import { PageHeader } from "@/components/ui/PageHeader";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

export default function ApplicationDetail() {
  const { id } = useParams<{ id: string }>();
  const qc = useQueryClient();

  const { data, isLoading } = useQuery({
    queryKey: ["application", id],
    queryFn: () => api.getApplication(id!),
    enabled: !!id,
  });

  const assess = useMutation({
    mutationFn: () => api.assessApplication(id!),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ["application", id] });
      toast.success("Assessment complete");
    },
    onError: (e: Error) => toast.error(e.message),
  });

  if (isLoading || !data) {
    return (
      <div className="flex justify-center py-20">
        <Loader2 className="animate-spin text-primary" />
      </div>
    );
  }

  const a = data.assessment;

  return (
    <div className="h-[calc(100vh-56px)] flex flex-col">
      <PageHeader
        title={data.reference_number}
        subtitle={`${data.first_name} ${data.last_name}`}
        actions={
          <div className="flex gap-2">
            <Link to="/app/applications">
              <Button size="sm" variant="outline">
                <ArrowLeft className="h-4 w-4" />
                Back
              </Button>
            </Link>
            {!a && (
              <Button size="sm" onClick={() => assess.mutate()} disabled={assess.isPending}>
                <Zap className="h-4 w-4" />
                Run assessment
              </Button>
            )}
          </div>
        }
      />

      <div className="flex-1 overflow-auto p-6 space-y-6 max-w-4xl">
        <div className="flex flex-wrap gap-2">
          <Badge variant={data.status}>{data.status.replace(/_/g, " ")}</Badge>
          {a && <Badge variant={a.risk_band}>{a.risk_band} risk</Badge>}
        </div>

        <div className="grid md:grid-cols-2 gap-4">
          <Card>
            <CardHeader>
              <CardTitle>Applicant & vehicle</CardTitle>
            </CardHeader>
            <CardContent className="text-sm space-y-2">
              <p>
                <span className="text-muted-foreground">ID:</span> {data.id_number}
              </p>
              <p>
                <span className="text-muted-foreground">Location:</span> {data.city}, {data.province}
              </p>
              <p>
                <span className="text-muted-foreground">Vehicle:</span> {data.vehicle_year}{" "}
                {data.vehicle_make} {data.vehicle_model} ({data.vehicle_reg})
              </p>
              <p>
                <span className="text-muted-foreground">Sum insured:</span> {formatZar(data.sum_insured)}
              </p>
            </CardContent>
          </Card>

          {a && (
            <Card>
              <CardHeader>
                <CardTitle>AI assessment</CardTitle>
              </CardHeader>
              <CardContent className="text-sm space-y-2">
                <p className="text-3xl font-bold">{a.risk_score}</p>
                <p className="text-muted-foreground text-xs">Risk score · {a.routing_action}</p>
                <p>
                  <span className="text-muted-foreground">Premium:</span>{" "}
                  <strong>{formatZar(a.recommended_premium_zar)}</strong>
                </p>
                <p>
                  <span className="text-muted-foreground">Fraud score:</span> {a.fraud_score}
                </p>
                {a.fraud_flags.length > 0 && (
                  <ul className="list-disc pl-4 text-destructive text-xs">
                    {a.fraud_flags.map((f) => (
                      <li key={f}>{f}</li>
                    ))}
                  </ul>
                )}
              </CardContent>
            </Card>
          )}
        </div>

        {a && a.explanations.length > 0 && (
          <Card>
            <CardHeader>
              <CardTitle>Explainability</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-2">
                {a.explanations.map((e, i) => (
                  <div
                    key={i}
                    className="flex justify-between text-sm py-2 border-b border-border last:border-0"
                  >
                    <span>{e.factor}</span>
                    <span className="text-muted-foreground">
                      {e.impact} · {e.weight}
                    </span>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        )}
      </div>
    </div>
  );
}
