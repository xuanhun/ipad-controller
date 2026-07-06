# MDM Development Standards

## Server Modules

MDM Server should be separated into clear modules:

- Enrollment profile generation.
- Check-in handler.
- Connect handler.
- Device identity and enrollment store.
- Command queue and state machine.
- APNs wakeup sender.
- Profile builder and signer.
- Policy compiler.
- Audit logger.

## Command State Machine

Minimum states:

- `created`
- `queued`
- `apns_requested`
- `device_connected`
- `sent`
- `acknowledged`
- `failed`
- `expired`
- `cancelled`

Store Apple response status and error chain without leaking secrets.

## Profile Rules

- Profile identifiers must be stable and namespaced.
- Profile content must be versioned or hash-addressed.
- Signed content should be reproducible from stored policy data when possible.
- Removal must be tracked like installation.

## Policy Compiler Rules

- Policy inputs are family-facing concepts: learning mode, sleep mode, allow list, block list, temporary unlock.
- Compiler outputs are MDM profiles or commands.
- Compiler must reject unsupported targets before command creation.
- Compiler must return actionable error messages.

## Audit Rules

Audit every management action:

- actor
- target device
- action
- payload summary
- command/profile id
- timestamp
- result
- failure reason

Payload summary must avoid secrets and child-sensitive content.
