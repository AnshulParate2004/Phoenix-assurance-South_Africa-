import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { Loader2, ChevronRight } from "lucide-react";
import { api } from "@/lib/api/client";
import { formatZar } from "@/lib/utils";
import { PageHeader } from "@/components/ui/PageHeader";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";

export default function Applications() {
  const { data: apps = [], isLoading } = useQuery({
    queryKey: ["applications"],
    queryFn: () => api.listApplications(),
  });

  return (
    <div className="h-[calc(100vh-56px)] flex flex-col">
      <PageHeader
        title="Motor applications"
        subtitle={`${apps.length} applications on book`}
        actions={
          <Link to="/app/applications/new">
            <Button size="sm">New application</Button>
          </Link>
        }
      />

      <div className="flex-1 overflow-auto p-6">
        {isLoading ? (
          <div className="flex justify-center py-12">
            <Loader2 className="animate-spin text-primary" />
          </div>
        ) : apps.length === 0 ? (
          <p className="text-center text-muted-foreground py-12">No applications yet.</p>
        ) : (
          <div className="space-y-3 max-w-4xl">
            {apps.map((app) => (
              <Link
                key={app.id}
                to={`/app/applications/${app.id}`}
                className="flex items-center justify-between p-4 rounded-xl border-2 border-black bg-card shadow-[2px_2px_0px_0px_rgba(0,0,0,1)] hover:translate-x-[1px] hover:translate-y-[1px] hover:shadow-none transition-all"
              >
                <div>
                  <p className="font-semibold text-sm">{app.reference_number}</p>
                  <p className="text-muted-foreground text-xs mt-0.5">
                    {app.first_name} {app.last_name} · {app.vehicle_make} {app.vehicle_model} ·{" "}
                    {app.vehicle_reg}
                  </p>
                </div>
                <div className="flex items-center gap-3">
                  <Badge variant={app.status}>{app.status.replace(/_/g, " ")}</Badge>
                  <span className="text-sm font-medium hidden sm:inline">
                    {formatZar(app.sum_insured)}
                  </span>
                  <ChevronRight className="h-4 w-4 text-muted-foreground" />
                </div>
              </Link>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
