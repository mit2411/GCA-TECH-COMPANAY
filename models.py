from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from enum import Enum

class Severity(str, Enum):
    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    INFO = "INFO"

class ScanRequest(BaseModel):
    target_domain: str = Field(..., example="example.com")
    program_name: str = Field(default="Enterprise Private Scope", example="HackerOne VDP")
    authorized_scope_confirmed: bool = Field(..., description="Must be True to execute active recon")
    scan_depth: str = Field(default="deep", pattern="^(fast|standard|deep)$")

class VulnerabilityFinding(BaseModel):
    id: str
    title: str
    severity: Severity
    cvss_score: float
    endpoint: str
    cwe: str
    confidence: float
    ai_analysis: str
    remediation: str
    poc_curl: str

class ReconAsset(BaseModel):
    subdomain: str
    ip_address: str
    status_code: int
    tech_stack: List[str]
    open_ports: List[int]

class ScanReport(BaseModel):
    scan_id: str
    target_domain: str
    program_name: str
    status: str
    started_at: datetime
    completed_at: Optional[datetime] = None
    assets_discovered: List[ReconAsset]
    findings: List[VulnerabilityFinding]
    risk_score: float
    executive_summary: str
