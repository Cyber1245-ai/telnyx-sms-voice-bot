"""
Unit tests for bot/sms.py
"""

import unittest
from unittest.mock import patch, MagicMock


class TestSendSms(unittest.TestCase):

    @patch("bot.sms.telnyx.Message.create")
    def test_send_sms_calls_api(self, mock_create):
        """send_sms should call telnyx.Message.create with correct args."""
        from bot.sms import send_sms

        mock_response = MagicMock()
        mock_response.id = "msg_abc123"
        mock_create.return_value = mock_response

        result = send_sms(to="+12025551234", message="Hello!")

        mock_create.assert_called_once()
        call_kwargs = mock_create.call_args[1]
        self.assertEqual(call_kwargs["to"], "+12025551234")
        self.assertEqual(call_kwargs["text"], "Hello!")
        self.assertEqual(result.id, "msg_abc123")

    @patch("bot.sms.telnyx.Message.create")
    def test_send_sms_returns_response(self, mock_create):
        """send_sms should return the API response object."""
        from bot.sms import send_sms

        mock_response = MagicMock()
        mock_create.return_value = mock_response

        result = send_sms(to="+13105559876", message="Test")
        self.assertEqual(result, mock_response)

    def test_parse_inbound_sms(self):
        """parse_inbound_sms should extract from, to, and text fields."""
        from bot.sms import parse_inbound_sms

        payload = {
            "data": {
                "payload": {
                    "from": {"phone_number": "+12025551234"},
                    "to": [{"phone_number": "+13105559876"}],
                    "text": "Hey there",
                    "id": "msg_xyz",
                    "received_at": "2025-01-01T12:00:00Z",
                }
            }
        }
        result = parse_inbound_sms(payload)
        self.assertEqual(result["from"], "+12025551234")
        self.assertEqual(result["to"], "+13105559876")
        self.assertEqual(result["text"], "Hey there")
        self.assertEqual(result["message_id"], "msg_xyz")


if __name__ == "__main__":
    unittest.main()
