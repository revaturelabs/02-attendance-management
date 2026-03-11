import pytest


@pytest.mark.asyncio
async def test_check_in_success(client, auth_headers):
    payload = {
        "employee_id": "EMP-001",
        "notes": "Morning shift start",
    }
    response = await client.post(
        "/api/v1/attendances/check-in", json=payload, headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "attendance_number" in data["data"]
    assert data["data"]["status"] == "checked_in"


@pytest.mark.asyncio
async def test_check_in_duplicate_rejected(client, auth_headers):
    payload = {
        "employee_id": "EMP-DUP-001",
        "notes": "First check-in",
    }
    response = await client.post(
        "/api/v1/attendances/check-in", json=payload, headers=auth_headers
    )
    assert response.status_code == 200

    # Attempt duplicate check-in
    response2 = await client.post(
        "/api/v1/attendances/check-in", json=payload, headers=auth_headers
    )
    assert response2.status_code == 422
    data = response2.json()
    assert data["success"] is False
    assert "Cannot check in twice" in data["message"]


@pytest.mark.asyncio
async def test_check_out_success(client, auth_headers):
    # First check in
    payload = {"employee_id": "EMP-CHECKOUT-001"}
    resp = await client.post(
        "/api/v1/attendances/check-in", json=payload, headers=auth_headers
    )
    assert resp.status_code == 200
    attendance_id = resp.json()["data"]["_id"]

    # Then check out
    checkout_payload = {"version": 1}
    resp2 = await client.post(
        f"/api/v1/attendances/{attendance_id}/check-out",
        json=checkout_payload,
        headers=auth_headers,
    )
    assert resp2.status_code == 200
    data = resp2.json()
    assert data["success"] is True
    assert data["data"]["status"] == "checked_out"
    assert data["data"]["duration_minutes"] is not None


@pytest.mark.asyncio
async def test_list_attendances_success(client, auth_headers):
    response = await client.get("/api/v1/attendances", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "pagination" in data


@pytest.mark.asyncio
async def test_list_attendances_with_filter(client, auth_headers):
    response = await client.get(
        "/api/v1/attendances?status=checked_in", headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True


@pytest.mark.asyncio
async def test_get_attendance_not_found(client, auth_headers):
    response = await client.get(
        "/api/v1/attendances/000000000000000000000000", headers=auth_headers
    )
    assert response.status_code == 404
    data = response.json()
    assert data["success"] is False
    assert data["error_code"] == "RESOURCE_NOT_FOUND"


@pytest.mark.asyncio
async def test_get_attendance_success(client, auth_headers, sample_attendance):
    attendance_id = str(sample_attendance["_id"])
    response = await client.get(
        f"/api/v1/attendances/{attendance_id}", headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["attendance_number"] == sample_attendance["attendance_number"]


@pytest.mark.asyncio
async def test_stub_report_returns_501(client, auth_headers):
    response = await client.get(
        "/api/v1/attendances/reports/generate", headers=auth_headers
    )
    assert response.status_code == 501


@pytest.mark.asyncio
async def test_stub_payroll_returns_501(client, auth_headers):
    response = await client.get(
        "/api/v1/attendances/reports/payroll", headers=auth_headers
    )
    assert response.status_code == 501


@pytest.mark.asyncio
async def test_unauthenticated_request_returns_error(client):
    response = await client.get("/api/v1/attendances")
    assert response.status_code in [403, 422]
