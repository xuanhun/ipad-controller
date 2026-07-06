# Apple MDM Boundary

本项目以 Apple 官方 MDM 能力为边界。需求和实现必须先判断能力来源，再决定是否进入产品范围。

## Capability Sources

- MDM enrollment and check-in.
- APNs MDM wakeup.
- MDM commands and queries.
- Configuration Profiles.
- Supervised device restrictions.
- Declarative Device Management, as a later-stage capability.
- Optional child App, used for communication and incentives, not system-level enforcement.

## Must State Prerequisites

- Supervised device requirement.
- iPadOS version requirement.
- Apple Configurator / Apple Business Manager / Apple School Manager enrollment path.
- Network requirement for APNs and MDM Server.
- Certificate and profile signing requirement.

## Out Of Bounds

- Jailbreak.
- Private APIs.
- Hidden monitoring.
- Real-time remote desktop control.
- Reading third-party app private content.
- Capturing screen, camera, microphone, album, chat content, or child private content without explicit compliant design.

## Product Language Rule

Use precise terms:

- Prefer “远程锁定”, “下发限制策略”, “安装配置描述文件”, “切换学习模式”.
- Avoid “接管桌面”, “远程操控所有 App”, “实时查看屏幕” unless explicitly describing unsupported scope.
