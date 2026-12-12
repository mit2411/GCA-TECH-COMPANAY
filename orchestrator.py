import uuid
from datetime import datetime, timezone
from typing import Dict
from backend.app.core.models import ScanRequest, ScanReport
from backend.app.agents.recon_agent import AutonomousReconAgent
from backend.app.agents.vuln_triage_agent import AIVulnTriageAgent

class GCAOrchestrator:
    """Coordinates multi-agent autonomous bug hunting workflows."""

    def __init__(self):
        self.recon_agent = AutonomousReconAgent()
        self.triage_agent = AIVulnTriageAgent()
        self.reports: Dict[str, ScanReport] = {}

    async def execute_hunt(self, req: ScanRequest) -> ScanReport:
        scan_id = f"SCAN-{uuid.uuid4().hex[:8].upper()}"
        started = datetime.now(timezone.utc)

        assets = await self.recon_agent.run_recon(req.target_domain, req.scan_depth)
        findings = await self.triage_agent.analyze_assets(req.target_domain, assets)

        if findings:
            max_cvss = max(f.cvss_score for f in findings)
            avg_cvss = sum(f.cvss_score for f in findings) / len(findings)
            risk_score = round(min(10.0, (max_cvss * 0.7) + (avg_cvss * 0.3)), 1)
        else:
            risk_score = 1.2

        summary = (
            f"GCA Autonomous Hunt completed for {req.target_domain} ({req.program_name}). "
            f"Discovered {len(assets)} active edge assets and triaged {len(findings)} verified findings "
            f"with an overall Attack Surface Risk Score of {risk_score}/10.0."
        )

        report = ScanReport(
            scan_id=scan_id,
            target_domain=req.target_domain,
            program_name=req.program_name,
            status="COMPLETED",
            started_at=started,
            completed_at=datetime.now(timezone.utc),
            assets_discovered=assets,
            findings=findings,
            risk_score=risk_score,
            executive_summary=summary,
        )
        self.reports[scan_id] = report
        return report

orchestrator = GCAOrchestrator()
