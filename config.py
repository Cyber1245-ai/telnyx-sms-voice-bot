import os
from dotenv import load_dotenv

load_dotenv()

TELNYX_API_KEY = os.getenv("TELNYX_API_KEY")
TELNYX_PHONE_NUMBER = os.getenv("TELNYX_PHONE_NUMBER")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "")
PORT = int(os.getenv("PORT", 5000))

if not TELNYX_API_KEY:
    raise EnvironmentError("TELNYX_API_KEY is not set. Please configure your .env file.")

if not TELNYX_PHONE_NUMBER:
    raise EnvironmentError("TELNYX_PHONE_NUMBER is not set. Please configure your .env file.")
