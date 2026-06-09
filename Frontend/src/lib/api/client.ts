import type {
  ApplicationDetail,
  MotorApplication,
  MotorApplicationCreate,
  RiskAssessment,
  UnderwritingKPIs,
  WorkbenchItem,
} from "./types";

const API_KEY = import.meta.env.VITE_API_KEY || "phoenix-dev-key-change-me";

async function request<T>(path: string, options: RequestInit = {}): Promise<T> {
  const res = await fetch(path, {
    ...options,
    headers: {
      "X-API-Key": API_KEY,
      ...(options.body instanceof FormData ? {} : { "Content-Type": "application/json" }),
      ...options.headers,
    },
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(
      typeof err.detail === "string"
        ? err.detail
        : Array.isArray(err.detail)
          ? err.detail.map((e: { msg?: string }) => e.msg).join(", ")
          : "Request failed"
    );
  }
  return res.json() as Promise<T>;
}

export const api = {
  health: () => request<{ status: string; version: string }>("/api/v1/health"),

  listApplications: () => request<MotorApplication[]>("/api/v1/applications"),

  getApplication: (id: string) => request<ApplicationDetail>(`/api/v1/applications/${id}`),

  createApplication: (data: MotorApplicationCreate) =>
    request<MotorApplication>("/api/v1/applications", {
      method: "POST",
      body: JSON.stringify(data),
    }),

  assessApplication: (id: string) =>
    request<RiskAssessment>(`/api/v1/applications/${id}/assess`, { method: "POST" }),

  workbenchQueue: () => request<WorkbenchItem[]>("/api/v1/workbench/queue"),

  decide: (
    id: string,
    body: {
      decision: "approve" | "decline" | "refer";
      reason_code: string;
      notes?: string;
      adjusted_premium_zar?: number;
      approver_id: string;
    }
  ) =>
    request<Record<string, unknown>>(`/api/v1/workbench/${id}/decide`, {
      method: "POST",
      body: JSON.stringify(body),
    }),

  kpis: () => request<UnderwritingKPIs>("/api/v1/analytics/kpis"),
};
