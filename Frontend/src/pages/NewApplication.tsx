import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { useMutation } from "@tanstack/react-query";
import { toast } from "sonner";
import { api } from "@/lib/api/client";
import { PageHeader } from "@/components/ui/PageHeader";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

const PROVINCES = [
  "Gauteng",
  "Western Cape",
  "KwaZulu-Natal",
  "Eastern Cape",
  "Mpumalanga",
  "Limpopo",
  "North West",
  "Free State",
  "Northern Cape",
];

export default function NewApplication() {
  const navigate = useNavigate();
  const [form, setForm] = useState({
    id_number: "9001015800085",
    first_name: "",
    last_name: "",
    email: "",
    phone: "",
    province: "Gauteng",
    city: "",
    licence_years: 5,
    prior_claims_count: 0,
    ncb_years: 3,
    vehicle_make: "",
    vehicle_model: "",
    vehicle_year: 2021,
    vehicle_reg: "",
    sum_insured: 350000,
    popia_consent: true,
  });

  const create = useMutation({
    mutationFn: async () => {
      const app = await api.createApplication({
        ...form,
        licence_years: Number(form.licence_years),
        prior_claims_count: Number(form.prior_claims_count),
        ncb_years: Number(form.ncb_years),
        vehicle_year: Number(form.vehicle_year),
        sum_insured: Number(form.sum_insured),
      });
      const assessment = await api.assessApplication(app.id);
      return { app, assessment };
    },
    onSuccess: ({ app }) => {
      toast.success("Application assessed");
      navigate(`/app/applications/${app.id}`);
    },
    onError: (e: Error) => toast.error(e.message),
  });

  const set = (k: string, v: string | number | boolean) =>
    setForm((f) => ({ ...f, [k]: v }));

  return (
    <div className="h-[calc(100vh-56px)] flex flex-col">
      <PageHeader title="New motor application" subtitle="Submit & run AI risk assessment" />

      <div className="flex-1 overflow-auto p-6 max-w-3xl">
        <form
          onSubmit={(e) => {
            e.preventDefault();
            create.mutate();
          }}
          className="space-y-6"
        >
          <Card>
            <CardHeader>
              <CardTitle>Applicant</CardTitle>
            </CardHeader>
            <CardContent className="grid sm:grid-cols-2 gap-4">
              <div>
                <Label>SA ID (13 digits)</Label>
                <Input
                  value={form.id_number}
                  onChange={(e) => set("id_number", e.target.value)}
                  maxLength={13}
                  required
                />
              </div>
              <div>
                <Label>First name</Label>
                <Input value={form.first_name} onChange={(e) => set("first_name", e.target.value)} required />
              </div>
              <div>
                <Label>Last name</Label>
                <Input value={form.last_name} onChange={(e) => set("last_name", e.target.value)} required />
              </div>
              <div>
                <Label>Province</Label>
                <select
                  className="flex h-10 w-full rounded-lg border-2 border-black px-3 text-sm shadow-[2px_2px_0px_0px_rgba(0,0,0,1)]"
                  value={form.province}
                  onChange={(e) => set("province", e.target.value)}
                >
                  {PROVINCES.map((p) => (
                    <option key={p}>{p}</option>
                  ))}
                </select>
              </div>
              <div>
                <Label>City</Label>
                <Input value={form.city} onChange={(e) => set("city", e.target.value)} required />
              </div>
              <div>
                <Label>Licence years</Label>
                <Input
                  type="number"
                  value={form.licence_years}
                  onChange={(e) => set("licence_years", e.target.value)}
                />
              </div>
              <div>
                <Label>Prior claims</Label>
                <Input
                  type="number"
                  value={form.prior_claims_count}
                  onChange={(e) => set("prior_claims_count", e.target.value)}
                />
              </div>
              <div>
                <Label>NCB years</Label>
                <Input
                  type="number"
                  value={form.ncb_years}
                  onChange={(e) => set("ncb_years", e.target.value)}
                />
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle>Vehicle</CardTitle>
            </CardHeader>
            <CardContent className="grid sm:grid-cols-2 gap-4">
              <div>
                <Label>Make</Label>
                <Input value={form.vehicle_make} onChange={(e) => set("vehicle_make", e.target.value)} required />
              </div>
              <div>
                <Label>Model</Label>
                <Input value={form.vehicle_model} onChange={(e) => set("vehicle_model", e.target.value)} required />
              </div>
              <div>
                <Label>Year</Label>
                <Input
                  type="number"
                  value={form.vehicle_year}
                  onChange={(e) => set("vehicle_year", e.target.value)}
                />
              </div>
              <div>
                <Label>Registration</Label>
                <Input value={form.vehicle_reg} onChange={(e) => set("vehicle_reg", e.target.value)} required />
              </div>
              <div className="sm:col-span-2">
                <Label>Sum insured (ZAR)</Label>
                <Input
                  type="number"
                  value={form.sum_insured}
                  onChange={(e) => set("sum_insured", e.target.value)}
                />
              </div>
            </CardContent>
          </Card>

          <label className="flex items-center gap-2 text-sm">
            <input
              type="checkbox"
              checked={form.popia_consent}
              onChange={(e) => set("popia_consent", e.target.checked)}
              className="rounded border-2 border-black"
            />
            POPIA consent obtained
          </label>

          <Button type="submit" disabled={create.isPending} className="w-full sm:w-auto">
            {create.isPending ? "Assessing…" : "Submit & assess risk"}
          </Button>
        </form>
      </div>
    </div>
  );
}
