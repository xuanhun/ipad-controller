# Testing System Workflow

目标：为 MDM 项目建立分层测试和证据体系，让每个迭代都能回答“改了什么、怎么验证、还剩什么风险”。

## Test Layers

1. 文档测试：需求是否有验收标准；设计是否标注 MDM 能力来源和 Supervised 前提；高危能力是否有安全和审计说明。
2. 单元测试：plist 解析和生成、mobileconfig/Profile payload 生成、命令状态机、策略到 Profile 的转换、权限和审计规则。
3. 协议模拟测试：MDM check-in、MDM connect、APNs 唤醒后的设备拉取命令流程。
4. 集成测试：家长端创建策略到 MDM 命令入队、Profile 安装/移除、DeviceInformation 查询、离线和超时恢复。
5. 设备验证：真机或 Apple Configurator 准备的 Supervised iPad，记录设备型号、iPadOS 版本、监督状态和证据。
6. 安全测试：证书和私钥不进入日志，设备身份校验失败时拒绝命令，高危命令二次确认，审计日志不可缺失。

## Report Location

- 手工验证：`test-reports/manual/YYYY-MM-DD-xxx.md`
- 自动测试：`test-reports/automated/YYYY-MM-DD-xxx.md`
- 真机验证：`test-reports/device/YYYY-MM-DD-xxx.md`
- 安全验证：`test-reports/security/YYYY-MM-DD-xxx.md`

## Report Template

```md
# YYYY-MM-DD Test Report

## Target

## Environment

## Cases

| Case | Result | Evidence | Notes |
| --- | --- | --- | --- |

## Failures

## Residual Risk

## Next Actions
```

## Minimum Gate Before Merge

- 需求或设计变更：文档测试通过。
- MDM 协议变更：单元测试 + 协议模拟测试通过。
- 家长端流程变更：相关 API/界面验证通过。
- 高危命令变更：安全测试和审计测试通过。
- 真机能力声明：必须有设备验证报告。
