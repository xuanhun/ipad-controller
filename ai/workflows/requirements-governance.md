# Requirements Governance Workflow

目标：把家庭 iPad 控制的想法变成符合 Apple MDM 能力边界、可设计、可开发、可测试的需求。

## Inputs

- 用户原始诉求。
- 当前需求文档：[../../docs/requirements.md](../../docs/requirements.md)。
- MDM 能力边界：[../references/apple-mdm-boundary.md](../references/apple-mdm-boundary.md)。
- 安全隐私基线：[../references/security-privacy-baseline.md](../references/security-privacy-baseline.md)。

## Process

1. 识别真实目标：家长想达成什么管理效果，孩子端需要什么体验，服务端需要什么控制闭环。
2. 判定能力来源：MDM command、Configuration Profile、Supervised restriction、APNs wakeup、孩子端 App、服务端业务逻辑。
3. 标注能力等级：普通受管设备可做、Supervised 才可做、Apple 不允许、后续调研。
4. 写清验收标准：每个需求必须能通过 UI、接口、日志、设备响应或报告验证。
5. 拆出风险：证书、隐私、离线、系统版本、设备解除管理、家长误操作、高危命令。
6. 更新文档：稳定主线改 `docs/requirements.md`；新模块或重大取舍写入 `docs/superpowers/specs/YYYY-MM-DD-xxx.md`。

## Requirement Template

```md
# YYYY-MM-DD Feature Name

## Problem

## Scope

## MDM Capability Mapping

## User Flow

## Data And API Impact

## Security And Privacy

## Test Plan

## Acceptance Criteria

## Open Questions
```

## Gates

- 不承诺实时屏幕接管、隐蔽监控、私有 API 或越狱方案。
- 涉及 Supervised 能力时必须写明设备前提。
- 涉及远程擦除、清除密码、丢失模式等高危命令时必须要求二次确认和审计。
- 需求不能只有“要实现”，必须包含可验证的成功标准。
