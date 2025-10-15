"""
Unit tests for bot/webhooks.py
"""

import unittest
from bot.webhooks import handle_event


class TestHandleEvent(unittest.TestCase):

    def _make_payload(self, event_type: str, extra: dict = None) -> dict:
        payload = {
            "data": {
                "event_type": event_type,
                "payload": extra or {},
            }
        }
        return payload

    def test_handle_message_received(self):
        payload = self._make_payload(
            "message.received",
            {"from": {"phone_number": "+12025551234"}, "text": "Hi"},
        )
        result = handle_event(payload)
        self.assertEqual(result["status"], "ok")
        self.assertEqual(result["event"], "message.received")

    def test_handle_call_initiated(self):
        payload = self._make_payload("call.initiated", {"call_control_id": "abc"})
        result = handle_event(payload)
        self.assertEqual(result["event"], "call.initiated")

    def test_handle_call_answered(self):
        payload = self._make_payload("call.answered", {"call_control_id": "abc"})
        result = handle_event(payload)
        self.assertEqual(result["event"], "call.answered")

    def test_handle_call_hangup(self):
        payload = self._make_payload("call.hangup", {"call_control_id": "abc"})
        result = handle_event(payload)
        self.assertEqual(result["event"], "call.hangup")

    def test_unhandled_event(self):
        payload = self._make_payload("unknown.event")
        result = handle_event(payload)
        self.assertEqual(result["status"], "unhandled")
        self.assertEqual(result["event_type"], "unknown.event")


if __name__ == "__main__":
    unittest.main()
