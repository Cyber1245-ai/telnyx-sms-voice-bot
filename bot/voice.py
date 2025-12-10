import telnyx
from config import TELNYX_API_KEY, TELNYX_PHONE_NUMBER

telnyx.api_key = TELNYX_API_KEY


def make_call(to: str, webhook_url: str) -> dict:
    """
    Initiate an outbound voice call via Telnyx.

    Args:
        to: Destination phone number in E.164 format
        webhook_url: URL to receive call state webhook events

    Returns:
        dict: Telnyx API response data
    """
    response = telnyx.Call.create(
        to=to,
        from_=TELNYX_PHONE_NUMBER,
        webhook_url=webhook_url,
    )
    return response


def speak_on_call(call_control_id: str, text: str, voice: str = "female") -> dict:
    """
    Use text-to-speech to speak on an active call.

    Args:
        call_control_id: The call control ID from Telnyx
        text: Text to speak
        voice: 'male' or 'female'

    Returns:
        dict: Telnyx API response
    """
    call = telnyx.Call()
    call.call_control_id = call_control_id
    response = call.speak(
        payload=text,
        voice=voice,
        language="en-US",
    )
    return response


def start_recording(call_control_id: str, channels: str = "single") -> dict:
    """
    Start recording an active call.

    Args:
        call_control_id: The call control ID from Telnyx
        channels: 'single' (mixed) or 'dual' (separate tracks)

    Returns:
        dict: Telnyx API response
    """
    call = telnyx.Call()
    call.call_control_id = call_control_id
    return call.record_start(
        format="mp3",
        channels=channels,
    )


def stop_recording(call_control_id: str) -> dict:
    """
    Stop an active call recording.

    Args:
        call_control_id: The call control ID from Telnyx

    Returns:
        dict: Telnyx API response
    """
    call = telnyx.Call()
    call.call_control_id = call_control_id
    return call.record_stop()


def hangup_call(call_control_id: str) -> dict:
    """
    Hang up an active call.

    Args:
        call_control_id: The call control ID from Telnyx

    Returns:
        dict: Telnyx API response
    """
    call = telnyx.Call()
    call.call_control_id = call_control_id
    return call.hangup()
