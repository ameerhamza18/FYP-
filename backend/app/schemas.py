"""Pydantic request/response schemas with strict input validation (OWASP API3/API4)."""
import re
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

_URL_RE = re.compile(
    r"https?://[^\s<>\"']+", re.IGNORECASE
)


class RegisterIn(BaseModel):
    email: EmailStr = Field(max_length=255)
    password: str = Field(min_length=8, max_length=128)

    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        """OWASP-aligned policy: 8+ chars with upper, lower and digit."""
        if not (re.search(r"[A-Z]", v) and re.search(r"[a-z]", v) and re.search(r"\d", v)):
            raise ValueError("Password must contain uppercase, lowercase and digits")
        return v


class LoginIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: str
    expires_in: int


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    email: str
    role: str
    is_active: bool


class PasswordChangeIn(BaseModel):
    old_password: str = Field(min_length=1, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)

    @field_validator("new_password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        if not (re.search(r"[A-Z]", v) and re.search(r"[a-z]", v) and re.search(r"\d", v)):
            raise ValueError("Password must contain uppercase, lowercase and digits")
        return v


class AdminUserUpdateIn(BaseModel):
    is_active: Optional[bool] = None
    role: Optional[str] = Field(default=None, pattern="^(user|admin)$")


class ThreatIOCIn(BaseModel):
    ioc_type: str = Field(pattern="^(domain|keyword|sender)$")
    value: str = Field(min_length=2, max_length=255)
    severity: str = Field(default="HIGH", pattern="^(MEDIUM|HIGH|CRITICAL)$")
    description: str = Field(min_length=3, max_length=500)

    @field_validator("value")
    @classmethod
    def clean_ioc_value(cls, v: str) -> str:
        cleaned = "".join(ch for ch in v if ord(ch) >= 32).strip()
        if not cleaned:
            raise ValueError("IOC value cannot be blank")
        return cleaned


class ThreatIOCOut(BaseModel):
    id: Optional[int] = None
    ioc_type: str
    value: str
    severity: str
    description: str
    source: str = "custom"  # builtin | custom
    is_active: bool = True
    created_at: Optional[object] = None


class ThreatIOCBulkSyncIn(BaseModel):
    items: list[ThreatIOCIn] = Field(min_length=1, max_length=500)


class AuditChainVerifyOut(BaseModel):
    valid: bool
    checked_count: int
    total_records: int
    head_signature: str
    broken_at_id: Optional[int] = None
    reason: Optional[str] = None


class NotificationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    user_id: int
    title: str
    message: str
    notification_type: str
    is_read: bool
    created_at: object


class NotificationCountOut(BaseModel):
    unread_count: int


def _sanitize_text(v: str) -> str:
    """Strip control characters (except newlines/tabs) — basic injection hygiene."""
    return "".join(ch for ch in v if ch in ("\n", "\t") or ord(ch) >= 32)


def _clean_optional_str(v: Optional[str]) -> Optional[str]:
    if v is None:
        return None
    cleaned = _sanitize_text(v).strip()
    return cleaned or None


class AnalyzeTextIn(BaseModel):
    text: str = Field(min_length=1, max_length=10000)
    source: str = Field(default="unknown", max_length=32)
    sender: Optional[str] = Field(default=None, max_length=64)
    client_request_id: Optional[str] = Field(default=None, max_length=64)

    @field_validator("text")
    @classmethod
    def clean(cls, v: str) -> str:
        return _sanitize_text(v)

    @field_validator("sender", "client_request_id")
    @classmethod
    def clean_optional(cls, v: Optional[str]) -> Optional[str]:
        return _clean_optional_str(v)


class AnalyzeUrlIn(BaseModel):
    url: str = Field(min_length=4, max_length=2048)
    client_request_id: Optional[str] = Field(default=None, max_length=64)

    @field_validator("url")
    @classmethod
    def looks_like_url(cls, v: str) -> str:
        v = v.strip()
        if not v.lower().startswith(("http://", "https://")):
            v = "http://" + v
        if not _URL_RE.match(v):
            raise ValueError("Invalid URL")
        return _sanitize_text(v)

    @field_validator("client_request_id")
    @classmethod
    def clean_request_id(cls, v: Optional[str]) -> Optional[str]:
        return _clean_optional_str(v)


class SEFindingOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    technique: str
    intensity: str
    evidence: Optional[str] = None


class IndicatorOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    category: str
    severity: str
    title: str
    detail: Optional[str] = None


class AnalysisOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    input_type: str
    client_request_id: Optional[str] = None
    risk_score: int
    risk_level: str
    threat_type: str
    ml_score: Optional[float] = None
    rule_score: Optional[float] = None
    intel_score: Optional[float] = None
    url_score: Optional[float] = None
    recommendation: str
    explanation: str
    explanation_source: str
    campaign_flagged: bool
    latency_ms: Optional[float] = None
    created_at: object


class AnalysisDetailOut(AnalysisOut):
    content_snippet: str
    engine_breakdown: Optional[dict] = None
    indicators: list[IndicatorOut] = []
    se_techniques: list[SEFindingOut] = []


class CampaignOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    signature: str
    hits: int
    distinct_users: int
    severity: str
    sample_snippet: Optional[str] = None
    first_seen: object
    last_seen: object


class AdminAnalysisOut(BaseModel):
    """Flattened analysis row for the SOC threat feed, including its owner."""
    model_config = ConfigDict(from_attributes=True)
    id: int
    user_id: int
    user_email: Optional[str] = None
    input_type: str
    risk_score: int
    risk_level: str
    threat_type: str
    campaign_flagged: bool
    explanation_source: str = "template"
    latency_ms: Optional[float] = None
    content_snippet: str
    created_at: object


class AdminAnalysisPage(BaseModel):
    """Paginated envelope for the SOC threat feed."""
    total: int
    limit: int
    offset: int
    items: list[AdminAnalysisOut]


class AdminStatsOut(BaseModel):
    total_analyses: int
    high_risk: int
    phishing: int
    job_scams: int
    financial_fraud: int
    investment_scams: int
    prize_scams: int
    threat_trend: list[dict]
    top_techniques: list[dict]
    active_campaigns: int


class HealthOut(BaseModel):
    status: str
    app: str
    environment: str
