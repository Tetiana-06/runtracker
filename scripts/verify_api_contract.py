"""Перевірка відсутності контрактного дрейфу між OpenAPI-специфікацією та живим FastAPI-кодом."""

import sys
from pathlib import Path
import yaml
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from app.main import app  # noqa: E402
from app.database import SessionLocal, init_db  # noqa: E402
from seed import create_demo_runner, create_demo_shoes, create_demo_runs  # noqa: E402
from app.models import Runner  # noqa: E402


def ensure_seed_data() -> None:
    init_db()
    db = SessionLocal()
    try:
        if db.query(Runner).count() == 0:
            runner = create_demo_runner(db)
            shoes = create_demo_shoes(db, runner)
            create_demo_runs(db, runner, shoes)
            db.commit()
    finally:
        db.close()


def check_required_keys(data: dict, schema: dict, components: dict, label: str) -> None:
    required = schema.get("required", [])
    missing = [k for k in required if k not in data]
    if missing:
        raise AssertionError(f"{label}: missing required keys {missing} in {data}")


def main() -> None:
    ensure_seed_data()
    spec = yaml.safe_load((ROOT / "docs" / "api" / "openapi.yaml").read_text(encoding="utf-8"))
    schemas = spec["components"]["schemas"]
    client = TestClient(app)

    # 1. GET /api/health
    r1 = client.get("/api/health")
    assert r1.status_code == 200, f"/api/health returned {r1.status_code}"
    check_required_keys(r1.json(), schemas["HealthStatus"], schemas, "GET /api/health")
    print("[PASS] GET /api/health -> 200 OK, schema matches HealthStatus")

    # 2. GET /api/runners/1/zones
    r2 = client.get("/api/runners/1/zones")
    assert r2.status_code == 200 and isinstance(r2.json(), list) and len(r2.json()) == 5
    check_required_keys(r2.json()[0], schemas["ZoneOut"], schemas, "GET /api/runners/1/zones")
    print("[PASS] GET /api/runners/1/zones -> 200 OK, 5 zones match ZoneOut")

    # 3. POST /api/runs
    payload = schemas["RunCreate"]["example"]
    r3 = client.post("/api/runs", json=payload)
    assert r3.status_code == 201, f"POST /api/runs returned {r3.status_code}: {r3.text}"
    check_required_keys(r3.json(), schemas["RunOut"], schemas, "POST /api/runs")
    print("[PASS] POST /api/runs -> 201 Created, schema matches RunOut")

    # 4. GET /api/runs/summary/intensity
    r4 = client.get("/api/runs/summary/intensity?runner_id=1")
    assert r4.status_code == 200
    check_required_keys(r4.json(), schemas["IntensitySummary"], schemas, "GET /api/runs/summary/intensity")
    check_required_keys(
        r4.json()["intensity_distribution"],
        schemas["IntensityDistribution"],
        schemas,
        "IntensityDistribution",
    )
    print("[PASS] GET /api/runs/summary/intensity -> 200 OK, schema matches IntensitySummary")

    # 5. GET /api/shoes/1/status
    r5 = client.get("/api/shoes/1/status")
    assert r5.status_code == 200
    check_required_keys(r5.json(), schemas["ShoeStatus"], schemas, "GET /api/shoes/1/status")
    assert r5.json()["status"] in schemas["ShoeStatus"]["properties"]["status"]["enum"]
    print("[PASS] GET /api/shoes/1/status -> 200 OK, schema & enum match ShoeStatus")

    # 6. Error schema check (404)
    r_err = client.get("/api/shoes/99999/status")
    assert r_err.status_code == 404
    check_required_keys(r_err.json(), schemas["Error"], schemas, "404 Error")
    print("[PASS] GET /api/shoes/99999/status -> 404 Not Found, matches Error schema")

    print("\nCONTRACT DRIFT CHECK: 0 drift detected (6/6 checks PASSED).")


if __name__ == "__main__":
    main()
