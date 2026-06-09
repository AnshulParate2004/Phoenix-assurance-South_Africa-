"""Domain enumerations for motor underwriting workflow."""

import enum


class ApplicationChannel(str, enum.Enum):
    DIRECT_DIGITAL = "direct_digital"
    BROKER_PORTAL = "broker_portal"
    MOBILE = "mobile"


class ApplicationStatus(str, enum.Enum):
    DRAFT = "draft"
    SUBMITTED = "submitted"
    ASSESSING = "assessing"
    STP_APPROVED = "stp_approved"
    PENDING_REVIEW = "pending_review"
    PENDING_INVESTIGATION = "pending_investigation"
    APPROVED = "approved"
    DECLINED = "declined"
    REFERRED = "referred"
    ISSUED = "issued"


class RiskBand(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class RoutingAction(str, enum.Enum):
    STP_BIND = "stp_bind"
    UNDERWRITER_REVIEW = "underwriter_review"
    FRAUD_INVESTIGATION = "fraud_investigation"
    DECLINE = "decline"


class UnderwriterDecision(str, enum.Enum):
    APPROVE = "approve"
    DECLINE = "decline"
    REFER = "refer"
    ADJUST_PREMIUM = "adjust_premium"


class DocumentType(str, enum.Enum):
    SA_ID = "sa_id"
    DRIVERS_LICENCE = "drivers_licence"
    VEHICLE_REGISTRATION = "vehicle_registration"
    PROOF_OF_RESIDENCE = "proof_of_residence"
    OTHER = "other"
