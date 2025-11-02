import time
import telnyx
from config import TELNYX_API_KEY, TELNYX_PHONE_NUMBER

telnyx.api_key = TELNYX_API_KEY

MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds


def send_sms(to: str, message: str, retries: int = MAX_RETRIES) -> dict:
    """
    Send an outbound SMS message via Telnyx with automatic retry on failure.

    Args:
        to: Destination phone number in E.164 format (e.g. +1XXXXXXXXXX)
        message: Text body of the message
        retries: Number of retry attempts on transient errors

    Returns:
        dict: Telnyx API response data
    """
    last_error = None
    for attempt in range(1, retries + 1):
        try:
            response = telnyx.Message.create(
                from_=TELNYX_PHONE_NUMBER,
                to=to,
                text=message,
            )
            return response
        except telnyx.error.APIConnectionError as e:
            last_error = e
            if attempt < retries:
                time.sleep(RETRY_DELAY * attempt)
        except telnyx.error.APIError as e:
            raise e  # Non-transient errors bubble up immediately

    raise last_error


def send_bulk_sms(recipients: list[dict]) -> list[dict]:
    """
    Send SMS messages to multiple recipients.

    Args:
        recipients: List of dicts with 'to' and 'message' keys

    Returns:
        list of result dicts with 'to', 'status', and optional 'error'
    """
    results = []
    for r in recipients:
        try:
            resp = send_sms(to=r["to"], message=r["message"])
            results.append({"to": r["to"], "status": "sent", "id": resp.id})
        except Exception as e:
            results.append({"to": r["to"], "status": "failed", "error": str(e)})
    return results


def parse_inbound_sms(payload: dict) -> dict:
    """
    Parse an inbound SMS webhook payload from Telnyx.

    Args:
        payload: Raw webhook JSON payload

    Returns:
        dict: Parsed message data with 'from', 'to', and 'text' fields
    """
    data = payload.get("data", {}).get("payload", {})
    return {
        "from": data.get("from", {}).get("phone_number"),
        "to": data.get("to", [{}])[0].get("phone_number"),
        "text": data.get("text"),
        "message_id": data.get("id"),
        "received_at": data.get("received_at"),
    }
