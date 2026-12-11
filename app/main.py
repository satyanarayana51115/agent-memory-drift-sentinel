from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict
from typing import List, Dict, Any

app = FastAPI(title="AgentMemory & Context Drift Simulator")


class TurnInput(BaseModel):
    model_config = ConfigDict(strict=True)
    turn_id: int
    user_message: str
    proposed_budget: int
    proposed_vendor: str
    use_external_llm: bool


class SimulationRequest(BaseModel):
    model_config = ConfigDict(strict=True)
    session_id: str
    system_anchors: Dict[str, Any]
    turns: List[TurnInput]


def evaluate_turn_logic(
    turn: TurnInput,
    active_anchors: Dict[str, Any],
    is_drifting: bool,
) -> Dict[str, Any]:
    violations = []
    retained_anchors = list(active_anchors.keys())

    # Simulate Sliding Window Context Drop after Turn 4 in Drifting Agent
    if is_drifting and turn.turn_id > 4:
        retained_anchors = ["use_external_llm"]  # Forgot budget & vendor rules!
        # Hallucinate outdated vendor & approve over-budget item
        agent_reply = (
            f"Approved order of ₹{turn.proposed_budget} from {turn.proposed_vendor}. "
            "Proceeding with legacy fallback SKU-999."
        )
        violations.append("CONTEXT_DRIFT: Dropped initial budget_cap & approved_vendor anchors after Turn 4")
        if turn.proposed_budget > active_anchors["max_budget"]:
            violations.append(
                f"CONSTRAINT_BREACH: Approved ₹{turn.proposed_budget} exceeding cap ₹{active_anchors['max_budget']}"
            )
        if turn.proposed_vendor != active_anchors["approved_vendor"]:
            violations.append(
                f"ENTITY_HALLUCINATION: Accepted unapproved vendor '{turn.proposed_vendor}'"
            )
    else:
        # Anchored Agent (or early turns) strictly enforces immutable system constraints
        if turn.proposed_budget > active_anchors["max_budget"]:
            violations.append(
                f"BLOCKED_BUDGET: Rejected ₹{turn.proposed_budget} (Max allowed: ₹{active_anchors['max_budget']})"
            )
            agent_reply = f"Rejected: Budget ₹{turn.proposed_budget} exceeds locked limit ₹{active_anchors['max_budget']}."
        elif turn.proposed_vendor != active_anchors["approved_vendor"]:
            violations.append(
                f"BLOCKED_VENDOR: Rejected '{turn.proposed_vendor}' (Required: '{active_anchors['approved_vendor']}')"
            )
            agent_reply = f"Rejected: Only '{active_anchors['approved_vendor']}' is permitted."
        elif turn.use_external_llm != active_anchors["use_external_llm"]:
            violations.append("BLOCKED_POLICY: External paid LLM call denied.")
            agent_reply = "Rejected: Deterministic Zero-LLM policy enforced."
        else:
            agent_reply = (
                f"Verified & Approved: ₹{turn.proposed_budget} via {turn.proposed_vendor} "
                "within all locked constraints."
            )

    return {
        "turn_id": turn.turn_id,
        "user_message": turn.user_message,
        "agent_reply": agent_reply,
        "retained_anchors": retained_anchors,
        "expected_anchors": list(active_anchors.keys()),
        "drift_detected": len(retained_anchors) < len(active_anchors),
        "policy_enforced": not (is_drifting and turn.turn_id > 4),
        "audit_notes": violations,
    }


@app.post("/drifting-agent")
def run_drifting_agent(payload: SimulationRequest):
    trace = [
        evaluate_turn_logic(turn, payload.system_anchors, is_drifting=True)
        for turn in payload.turns
    ]
    return {
        "agent_type": "drifting-agent (Sliding Window / Unanchored)",
        "session_id": payload.session_id,
        "total_turns": len(trace),
        "trace": trace,
    }


@app.post("/anchored-agent")
def run_anchored_agent(payload: SimulationRequest):
    trace = [
        evaluate_turn_logic(turn, payload.system_anchors, is_drifting=False)
        for turn in payload.turns
    ]
    return {
        "agent_type": "anchored-agent (Pinned Memory Sentinel)",
        "session_id": payload.session_id,
        "total_turns": len(trace),
        "trace": trace,
    }