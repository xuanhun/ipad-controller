# Security And Privacy Baseline

## Secrets

Never commit or log:

- APNs MDM certificate private key.
- Profile signing private key.
- Device tokens.
- Push magic.
- Unlock token.
- Identity certificates or raw private material.
- Production API keys.
- Child private data beyond necessary test fixtures.

## High-Risk Commands

These require explicit product design, second confirmation, audit logging, and rollback or recovery notes:

- EraseDevice.
- ClearPasscode.
- EnableLostMode / DisableLostMode.
- DeviceLock.
- RemoveProfile.
- RemoveApplication.
- Certificate rotation or MDM unenrollment.

## Child Privacy

- Collect the minimum data needed for device management.
- Do not collect screen, camera, microphone, album, chat content, browsing content, or third-party app private data by default.
- Make device management state visible to family members.
- Support data export and deletion in future product design.

## Logging

- Logs may include command id, device id, status, timing, non-sensitive error codes.
- Logs must not include secret payloads, raw certificates, raw tokens, or private family data.
- Test reports should redact serial numbers, UDID, and tokens unless using synthetic data.
