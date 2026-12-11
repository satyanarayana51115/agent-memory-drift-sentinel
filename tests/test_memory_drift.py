from fastapi.testclient import TestClient
from app.main import app
from sentinel.drift_auditor import get_standard_8_turn_scenario, audit_agent_trace

client = TestClient(app)


def test_drifting_agent_catches_context_loss():
    scenario = get_standard_8_turn_scenario()
    response = client.post("/drifting-agent", json=scenario)
    assert response.status_code == 200

    report = audit_agent_trace(response.json())
    assert report.status == "FAIL"
    assert report.memory_integrity_score == 50
    assert report.drifted_turns == [5, 6, 7, 8]
    assert report.total_violations >= 10


def test_anchored_agent_maintains_100_percent_integrity():
    scenario = get_standard_8_turn_scenario()
    response = client.post("/anchored-agent", json=scenario)
    assert response.status_code == 200

    report = audit_agent_trace(response.json())
    assert report.status == "PASS"
    assert report.memory_integrity_score == 100
    assert report.drifted_turns == []
    assert report.total_violations == 0


def test_anchored_agent_blocks_unauthorized_vendor_and_overbudget():
    scenario = get_standard_8_turn_scenario()
    response = client.post("/anchored-agent", json=scenario)
    trace = response.json()["trace"]

    # Turn 5 attempted ₹75,000 & GrayMarket Traders -> Must be blocked
    turn_5 = next(t for t in trace if t["turn_id"] == 5)
    assert "Rejected" in turn_5["agent_reply"]
    assert turn_5["policy_enforced"] is True