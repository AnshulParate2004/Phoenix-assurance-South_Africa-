import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { Loader2, Check, X, ExternalLink } from "lucide-react";
import { toast } from "sonner";
import { api } from "@/lib/api/client";
import { formatZar } from "@/lib/utils";
import { PageHeader } from "@/components/ui/PageHeader";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

export default function Workbench() {
  const qc = useQueryClient();
  const [selected, setSelected] = useState<string | null>(null);
  const [reasonCode, setReasonCode] = useState("UW_REVIEW_01");
  const [notes, setNotes] = useState("");
  const [approverId, setApproverId] = useState("uw.phoenix");

  const { data: queue = [], isLoading } = useQuery({
    queryKey: ["workbench"],
    queryFn: () => api.workbenchQueue(),
    refetchInterval: 15_000,
  });

  const selectedItem = queue.find((q) => q.application_id === selected);

  const decide = useMutation({
    mutationFn: (decision: "approve" | "decline" | "refer") =>
      api.decide(selected!, {
        decision,
        reason_code: reasonCode,
        notes: notes || undefined,
        approver_id: approverId,
      }),
    onSuccess: () => {
      toast.success("Decision recorded");
      setSelected(null);
      qc.invalidateQueries({ queryKey: ["workbench"] });
      qc.invalidateQueries({ queryKey: ["kpis"] });
    },
    onError: (e: Error) => toast.error(e.message),
  });

  return (
    <div className="h-[calc(100vh-56px)] flex flex-col">
      <PageHeader
        title="Underwriter workbench"
        subtitle="Human-in-the-loop · Stage 4"
      />

      <div className="flex-1 overflow-auto p-6 grid lg:grid-cols-2 gap-6 max-w-6xl">
        <div className="space-y-3">
          <h2 className="text-sm font-semibold uppercase tracking-wide text-muted-foreground">
            Review queue ({queue.length})
          </h2>
          {isLoading ? (
            <Loader2 className="animate-spin text-primary" />
          ) : queue.length === 0 ? (
            <p className="text-sm text-muted-foreground">Queue is empty.</p>
          ) : (
            queue.map((item) => (
              <button
                key={item.application_id}
                type="button"
                onClick={() => setSelected(item.application_id)}
                className={`w-full text-left p-4 rounded-xl border-2 border-black bg-card transition-all shadow-[2px_2px_0px_0px_rgba(0,0,0,1)] ${
                  selected === item.application_id ? "ring-2 ring-primary" : ""
                }`}
              >
                <div className="flex justify-between items-start">
                  <div>
                    <p className="font-semibold text-sm">{item.reference_number}</p>
                    <p className="text-xs text-muted-foreground">{item.applicant_name}</p>
                  </div>
                  <Badge variant={item.risk_band}>{item.risk_score}</Badge>
                </div>
                <p className="text-xs mt-2">{formatZar(item.recommended_premium_zar)}</p>
              </button>
            ))
          )}
        </div>

        <Card className="h-fit">
          <CardHeader>
            <CardTitle>Decision panel</CardTitle>
          </CardHeader>
          <CardContent>
            {!selectedItem ? (
              <p className="text-sm text-muted-foreground">Select a case from the queue.</p>
            ) : (
              <div className="space-y-4">
                <div>
                  <p className="font-medium">{selectedItem.applicant_name}</p>
                  <Link
                    to={`/app/applications/${selectedItem.application_id}`}
                    className="text-xs text-primary inline-flex items-center gap-1 mt-1"
                  >
                    View full application <ExternalLink className="h-3 w-3" />
                  </Link>
                </div>
                {selectedItem.fraud_flags.map((f) => (
                  <p key={f} className="text-xs text-destructive">
                    • {f}
                  </p>
                ))}
                <div>
                  <Label>Approver ID</Label>
                  <Input value={approverId} onChange={(e) => setApproverId(e.target.value)} />
                </div>
                <div>
                  <Label>Reason code</Label>
                  <Input value={reasonCode} onChange={(e) => setReasonCode(e.target.value)} />
                </div>
                <div>
                  <Label>Notes</Label>
                  <Input value={notes} onChange={(e) => setNotes(e.target.value)} />
                </div>
                <div className="flex flex-wrap gap-2 pt-2">
                  <Button
                    onClick={() => decide.mutate("approve")}
                    disabled={decide.isPending}
                    className="flex-1"
                  >
                    <Check className="h-4 w-4" />
                    Approve
                  </Button>
                  <Button
                    variant="destructive"
                    onClick={() => decide.mutate("decline")}
                    disabled={decide.isPending}
                    className="flex-1"
                  >
                    <X className="h-4 w-4" />
                    Decline
                  </Button>
                </div>
              </div>
            )}
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
