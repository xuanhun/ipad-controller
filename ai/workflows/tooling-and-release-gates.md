# Tooling And Release Gates

目标：统一研发工具、脚本、测试报告和合并前检查，减少“能跑但不可维护”的变更。

## Tooling Principles

- 脚本放在 `scripts/`，用途写清楚。
- 测试报告放在 `test-reports/`，不要混入源码目录。
- 配置样例可以提交，真实证书、私钥、token、APNs 凭据不得提交。
- MDM plist/mobileconfig 生成应优先使用结构化库或标准序列化，不用脆弱字符串拼接。
- 新增工具必须说明输入、输出、失败模式和验证方式。

## Current Gate

```bash
python3 scripts/validate_wisdom_system.py
```

## Future Runtime Gates

项目代码落地后，在本文件补充：

- 后端单元测试命令。
- MDM 协议模拟测试命令。
- 家长端构建命令。
- lint/typecheck 命令。
- 安全扫描或 secret scan 命令。

## Release Checklist

- 需求或 spec 已更新。
- 计划 checklist 已完成。
- 测试报告存在。
- 高危能力有二次确认、审计和回滚说明。
- 没有提交真实密钥、证书私钥、设备 token、家庭隐私数据。
- `git status --short` 中只包含本次相关变更。
