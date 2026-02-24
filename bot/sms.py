import telnyx
from config import TELNYX_API_KEY, TELNYX_PHONE_NUMBER

telnyx.api_key = TELNYX_API_KEY


def send_sms(to: str, message: str) -> dict:
    """
    Send an outbound SMS message via Telnyx.

    Args:
        to: Destination phone number in E.164 format (e.g. +1XXXXXXXXXX)
        message: Text body of the message

    Returns:
        dict: Telnyx API response data
    """
    response = telnyx.Message.create(
        from_=TELNYX_PHONE_NUMBER,
        to=to,
        text=message,
    )
    return response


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
