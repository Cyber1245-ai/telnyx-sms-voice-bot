# Changelog

All notable changes to this project will be documented here.

## [1.2.0] - 2025-12-10
### Added
- Call recording support in `voice.py` via `start_recording()` and `stop_recording()`
- `send_bulk_sms()` function for sending to multiple recipients in one call
- Unit tests for SMS and webhook modules

## [1.1.0] - 2025-11-02
### Added
- Retry logic with exponential backoff in `send_sms()`
- Bulk SMS helper `send_bulk_sms()`

### Fixed
- Webhook signature verification now correctly handles missing secrets

## [1.0.0] - 2025-10-01
### Added
- Initial release
- SMS send/receive via Telnyx
- Outbound voice calls with TTS
- Flask webhook server
- CLI interface
