import time

from fastapi import APIRouter, HTTPException

from app.schemas import CreateMonitorRequest
from app.kuma_service import (
    create_monitor,
    get_monitor_status,
    get_monitors,
    check_url_with_retry,
)

router = APIRouter()


# =========================================================
# HEALTH CHECK
# =========================================================

@router.get("/health")
def health():
    return {
        "status": "ok"
    }


# =========================================================
# MONITORS
# =========================================================

@router.get("/monitors")
def monitors():
    return get_monitors()


@router.get("/monitors/sync")
def sync_monitors():
    return get_monitors()


# =========================================================
# MONITOR STATUS
# =========================================================

@router.get("/monitors/{monitor_id}/status")
def monitor_status(monitor_id: int):
    try:
        return get_monitor_status(monitor_id)

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Gagal mengambil status monitor: {str(error)}"
        )


# =========================================================
# CREATE MONITOR
# =========================================================

@router.post("/monitors")
def create_monitor_route(request: CreateMonitorRequest):
    try:
        return create_monitor(
            request.name,
            request.url
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Gagal membuat monitor: {str(error)}"
        )


# =========================================================
# TEST WARNING
# =========================================================

warning_counter = 0


@router.get("/test/warning")
def test_warning():
    global warning_counter

    warning_counter += 1

    # Request ganjil = cepat
    # Request genap = lambat
    if warning_counter % 2 == 0:
        time.sleep(6)

    return {
        "status": "ok",
        "request": warning_counter
    }


# =========================================================
# CHECK URL WITH RETRY
# =========================================================

@router.post("/check")
def check_url(request: dict):
    return check_url_with_retry(
        url=request["url"],
        retry_count=request.get("retry_count", 2),
        timeout=request.get("timeout", 3000)
    )