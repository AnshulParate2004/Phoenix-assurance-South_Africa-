export type ApplicationStatus =
  | "draft"
  | "submitted"
  | "assessing"
  | "stp_approved"
  | "pending_review"
  | "pending_investigation"
  | "approved"
  | "declined"
  | "referred"
  | "issued";

export interface MotorApplication {
  id: string;
  reference_number: string;
  status: ApplicationStatus;
  channel: string;
  id_number: string;
  first_name: string;
  last_name: string;
  province: string;
  city: string;
  vehicle_make: string;
  vehicle_model: string;
  vehicle_year: number;
  vehicle_reg: string;
  sum_insured: number;
  popia_consent: boolean;
  created_at: string;
  updated_at: string;
}

export interface RiskExplanation {
  factor: string;
  impact: string;
  weight: number;
}

export interface RiskAssessment {
  application_id: string;
  risk_score: number;
  risk_band: string;
  routing_action: string;
  fraud_score: number;
  fraud_flags: string[];
  risk_indicators: Record<string, unknown>;
  explanations: RiskExplanation[];
  recommended_premium_zar: number;
  technical_premium_zar: number;
  model_version: string;
  pricing_model_version: string;
  assessed_at: string;
}

export interface ApplicationDetail extends MotorApplication {
  assessment: RiskAssessment | null;
  documents_count: number;
}

export interface WorkbenchItem {
  application_id: string;
  reference_number: string;
  applicant_name: string;
  risk_score: number;
  risk_band: string;
  routing_action: string;
  recommended_premium_zar: number;
  fraud_flags: string[];
  status: ApplicationStatus;
  submitted_at: string;
}

export interface UnderwritingKPIs {
  total_applications: number;
  stp_count: number;
  stp_rate_percent: number;
  pending_review_count: number;
  pending_investigation_count: number;
  approved_count: number;
  declined_count: number;
  average_risk_score: number;
  average_premium_zar: number;
  fraud_flagged_count: number;
  model_version: string;
}

export interface MotorApplicationCreate {
  id_number: string;
  first_name: string;
  last_name: string;
  email?: string;
  phone?: string;
  province: string;
  city: string;
  licence_years: number;
  prior_claims_count: number;
  ncb_years: number;
  vehicle_make: string;
  vehicle_model: string;
  vehicle_year: number;
  vehicle_reg: string;
  vin?: string;
  sum_insured: number;
  annual_mileage_km?: number;
  usage?: string;
  channel?: string;
  broker_code?: string;
  popia_consent: boolean;
}
