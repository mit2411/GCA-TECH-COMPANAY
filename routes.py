from fastapi import APIRouter, HTTPException
from typing import List
from backend.app.core.models import ScanRequest, ScanReport
from backend.app.agents.orchestrator import orchestrator

router = APIRouter(prefix="/api/v1", tags=["GCA Autonomous Operations"])

@router.post("/scans/launch", response_model=ScanReport)
async def launch_autonomous_scan(request: ScanRequest):
    if not request.authorized_scope_confirmed:
        raise HTTPException(
            status_code=403,
            detail="Scope authorization confirmation is mandatory before launching active reconnaissance."
        )
    domain = request.target_domain.strip().lower().replace("https://", "").replace("http://", "").split("/")[0]
    if not domain or "." not in domain:
        raise HTTPException(status_code=400, detail="Invalid target domain format.")
    request.target_domain = domain
    return await orchestrator.execute_hunt(request)

@router.get("/scans", response_model=List[ScanReport])
async def list_scans():
    return list(orchestrator.reports.values())

@router.get("/scans/{scan_id}", response_model=ScanReport)
async def get_scan_report(scan_id: str):
    report = orchestrator.reports.get(scan_id)
    if not report:
        raise HTTPException(status_code=404, detail="Scan report not found.")
    return report
