"""FastAPI application — Coach Skills Dashboard.

Mobile-first PWA backend. Serves HTMX partials and a JSON/SSE API for
live sync streaming.
"""

from __future__ import annotations

import json
import logging
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Optional

import markdown
from fastapi import BackgroundTasks, FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from web import data, sync

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Application setup
# ---------------------------------------------------------------------------

_BASE_DIR = Path(__file__).parent

templates = Jinja2Templates(directory=str(_BASE_DIR / "templates"))

app = FastAPI(title="Coach Skills Dashboard")

_static_dir = _BASE_DIR / "static"
if _static_dir.exists():
    app.mount("/static", StaticFiles(directory=str(_static_dir)), name="static")


# ---------------------------------------------------------------------------
# Startup check
# ---------------------------------------------------------------------------


@app.on_event("startup")
async def _startup_check() -> None:
    """Warn if coach-context.yaml is missing at startup."""
    ctx_path = data.PROJECT_ROOT / "coach-context.yaml"
    if not ctx_path.exists():
        logger.warning(
            "coach-context.yaml not found at %s — run /sync to generate it.",
            ctx_path,
        )


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _context_age_hours(ctx: dict) -> Optional[float]:
    """Return how many hours ago the context was generated, or None."""
    raw = ctx.get("generated")
    if not raw:
        return None
    try:
        if isinstance(raw, date) and not isinstance(raw, datetime):
            generated = datetime.combine(raw, datetime.min.time())
        else:
            generated = datetime.fromisoformat(str(raw))
        delta = datetime.utcnow() - generated
        return delta.total_seconds() / 3600.0
    except (ValueError, TypeError):
        return None


def _build_dashboard_ctx(ctx: dict) -> dict:
    """Build the template context dict for the dashboard partial."""
    age_h = _context_age_hours(ctx)
    staleness_warning: bool = ctx.get("_missing", False) or (
        age_h is not None and age_h > 48
    ) or age_h is None

    acwr_val: Optional[float] = None
    load_section = ctx.get("load")
    if isinstance(load_section, dict):
        acwr_val = load_section.get("acwr_ewma")

    return {
        "ctx": ctx,
        "staleness_warning": staleness_warning,
        "acwr_value": acwr_val,
        "acwr_status": data.acwr_status(acwr_val),
        "race_days": data.race_days_remaining(ctx.get("race")),
        "sync_running": sync.is_sync_running(),
    }


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------


@app.get("/", response_class=HTMLResponse)
async def index(request: Request) -> HTMLResponse:
    """Main dashboard page."""
    ctx = data.load_coach_context()
    tpl_ctx = _build_dashboard_ctx(ctx)
    tpl_ctx["request"] = request
    tpl_ctx["active_tab"] = "dashboard"
    return templates.TemplateResponse("base.html", tpl_ctx)


@app.get("/partials/dashboard", response_class=HTMLResponse)
async def partial_dashboard(request: Request) -> HTMLResponse:
    """Dashboard partial for HTMX swap."""
    ctx = data.load_coach_context()
    tpl_ctx = _build_dashboard_ctx(ctx)
    tpl_ctx["request"] = request
    return templates.TemplateResponse("partials/dashboard.html", tpl_ctx)


@app.get("/partials/charts", response_class=HTMLResponse)
async def partial_charts(request: Request) -> HTMLResponse:
    """Charts partial — passes pre-serialised JSON to the template."""
    ctx = data.load_coach_context()
    activities = data.load_athlete_activities()
    chart_data = data.build_chart_data(activities, ctx)
    return templates.TemplateResponse(
        "partials/charts.html",
        {
            "request": request,
            "chart_data_json": json.dumps(chart_data, ensure_ascii=False),
        },
    )


@app.get("/partials/plan", response_class=HTMLResponse)
async def partial_plan(request: Request) -> HTMLResponse:
    """Training plan partial — renders PLAN.md as HTML."""
    raw = data.load_plan_md()
    plan_missing = not bool(raw.strip())
    plan_html = (
        markdown.markdown(raw, extensions=["tables", "nl2br"]) if raw else ""
    )
    return templates.TemplateResponse(
        "partials/plan.html",
        {
            "request": request,
            "plan_html": plan_html,
            "plan_missing": plan_missing,
        },
    )


@app.get("/partials/activities", response_class=HTMLResponse)
async def partial_activities(request: Request) -> HTMLResponse:
    """Recent activities partial."""
    ctx = data.load_coach_context()
    activities = data.load_athlete_activities()
    zones = ctx.get("zones", {})
    return templates.TemplateResponse(
        "partials/activities.html",
        {
            "request": request,
            "activities": activities,
            "zones": zones,
        },
    )


@app.get("/partials/sync", response_class=HTMLResponse)
async def partial_sync_panel(request: Request) -> HTMLResponse:
    """Sync panel partial (no data context required)."""
    return templates.TemplateResponse(
        "partials/sync_panel.html",
        {
            "request": request,
            "sync_running": sync.is_sync_running(),
        },
    )


@app.post("/api/sync", response_class=HTMLResponse)
async def api_sync_start(
    request: Request, background_tasks: BackgroundTasks
) -> HTMLResponse:
    """Start a Garmin sync job.

    Returns 409 if a sync is already running, otherwise returns the
    SSE connector partial that HTMX will use to stream output.
    """
    job_id = await sync.start_sync()
    if job_id is None:
        raise HTTPException(status_code=409, detail="Sync already running")

    return templates.TemplateResponse(
        "partials/sync_status.html",
        {
            "request": request,
            "job_id": job_id,
        },
    )


@app.get("/api/sync/status/{job_id}")
async def api_sync_status(job_id: str) -> StreamingResponse:
    """Server-Sent Events stream for a running sync job."""
    return StreamingResponse(
        sync.stream_sync_output(job_id),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
            "Connection": "keep-alive",
        },
    )
