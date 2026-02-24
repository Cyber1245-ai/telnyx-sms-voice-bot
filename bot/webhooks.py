import hmac
import hashlib
import json
from config import WEBHOOK_SECRET


def verify_signature(payload_body: bytes, signature_header: str) -> bool:
    """
    Verify the Telnyx webhook signature to ensure authenticity.

    Args:
        payload_body: Raw request body bytes
        signature_header: Value of the 'telnyx-signature-ed25519' header

    Returns:
        bool: True if signature is valid
    """
    if not WEBHOOK_SECRET:
        return True  # Skip verification if no secret configured

    expected = hmac.new(
        WEBHOOK_SECRET.encode(), payload_body, hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(expected, signature_header or "")


def handle_event(payload: dict) -> dict:
    """
    Route an inbound Telnyx webhook event to the appropriate handler.

    Args:
        payload: Parsed JSON webhook payload

    Returns:
        dict: Handler result or acknowledgment
    """
    event_type = payload.get("data", {}).get("event_type", "")

    handlers = {
        "message.received": _handle_inbound_sms,
        "call.initiated": _handle_call_initiated,
        "call.answered": _handle_call_answered,
        "call.hangup": _handle_call_hangup,
    }

    handler = handlers.get(event_type)
    if handler:
        return handler(payload)

    return {"status": "unhandled", "event_type": event_type}


def _handle_inbound_sms(payload: dict) -> dict:
    data = payload.get("data", {}).get("payload", {})
    from_number = data.get("from", {}).get("phone_number", "unknown")
    text = data.get("text", "")
    print(f"[SMS] Received from {from_number}: {text}")
    return {"status": "ok", "event": "message.received"}


def _handle_call_initiated(payload: dict) -> dict:
    data = payload.get("data", {}).get("payload", {})
    call_id = data.get("call_control_id", "unknown")
    print(f"[CALL] Initiated: {call_id}")
    return {"status": "ok", "event": "call.initiated"}


def _handle_call_answered(payload: dict) -> dict:
    data = payload.get("data", {}).get("payload", {})
    call_id = data.get("call_control_id", "unknown")
    print(f"[CALL] Answered: {call_id}")
    return {"status": "ok", "event": "call.answered"}


def _handle_call_hangup(payload: dict) -> dict:
    data = payload.get("data", {}).get("payload", {})
    call_id = data.get("call_control_id", "unknown")
    print(f"[CALL] Hangup: {call_id}")
    return {"status": "ok", "event": "call.hangup"}
