# 家庭 iPad MDM 控制程序需求文档

版本：v0.2  
日期：2026-07-06  
项目：ipad-controller  
方案：MDM 优先，Supervised iPad 优先

## 1. 背景与目标

本项目面向家庭自有 iPad 管理场景，采用 Apple Mobile Device Management（MDM）方案，让家长可以远程配置、限制和监控家中 iPad 的使用状态。系统通过 MDM 服务端向已注册设备下发配置描述文件、限制策略和管理命令，并通过家长控制台完成规则配置、状态查看和指令操作。

产品目标：

- 家长可以集中管理一台或多台家庭 iPad。
- 家长可以远程下发设备限制、应用白名单/黑名单、单 App 模式、锁定设备等 MDM 能力。
- 服务端可以维护设备注册、APNs 推送、MDM 命令队列、执行状态和审计日志。
- 孩子端可以看到当前限制状态、学习任务和奖励时长，但系统级管控由 MDM 承担。
- 所有能力基于 Apple 官方 MDM 协议、配置描述文件和受监督设备能力实现，不依赖越狱或私有 API。

## 2. MDM 方案定位

### 2.1 核心路线

首版采用 MDM 受管设备路线：

- 家庭 iPad 需要注册到自建 MDM Server。
- 强管控功能优先要求 iPad 处于 Supervised 模式。
- 服务端通过 APNs 唤醒设备，设备再向 MDM Server 拉取命令。
- 管控策略通过配置描述文件、限制 payload、应用管理命令和设备命令实现。
- 可选配套一个普通 iPad App，用于展示规则、学习挑战、奖励时长、设备状态说明。

### 2.2 关键前提

- 家庭设备必须愿意接受 MDM 管理。
- 若需要更强限制，例如应用限制、单 App 模式、禁止修改 Screen Time、远程锁定等，应按 Supervised 设备设计。
- Supervised 模式通常需要 Apple Configurator、Apple School Manager 或 Apple Business Manager 等注册流程支持。
- MDM 管理能力不是远程桌面，不等于家长可以任意观看屏幕或代替孩子点击第三方 App。

### 2.3 能力边界

可重点实现：

- 设备注册与管理。
- 查询设备信息。
- 安装、更新、移除管理 App。
- 下发 Wi-Fi、Web Clip、限制项、单 App 模式等配置。
- 远程锁定设备。
- 远程清除设备，作为高危能力默认不在家庭版启用。
- 配置应用白名单/黑名单或限制应用使用。
- 配置内容访问、Safari、App Store、安装/删除 App 等限制。
- 记录命令状态、设备在线状态和合规状态。

不作为核心能力：

- 实时观看 iPad 屏幕。
- 远程接管完整桌面并模拟点击。
- 读取聊天内容、相册、麦克风、摄像头或第三方 App 私有数据。
- 绕过 Apple 授权、设备注册或用户可见的管理提示。

参考资料：

- Apple MDM 命令列表: https://support.apple.com/guide/deployment/device-management-command-list-dep789n2k1qp/web
- Apple MDM 协议命令与查询: https://developer.apple.com/documentation/devicemanagement/commands-and-queries
- Apple 设备监督说明: https://support.apple.com/guide/deployment/about-device-supervision-dep1d89f0bff/web
- Apple 受监督设备限制: https://support.apple.com/guide/deployment/restrictions-for-supervised-devices-dep6b5ae23e9/web
- Apple iPhone/iPad 设备限制: https://support.apple.com/guide/deployment/restrictions-for-iphone-and-ipad-dep0f7dd3d8/web
- Apple 设备注册方式: https://support.apple.com/guide/deployment/enrollment-methods-for-apple-devices-dep08f54fcf6/web
- Apple 配置描述文件: https://developer.apple.com/documentation/devicemanagement/profile
- Apple 声明式设备管理: https://support.apple.com/guide/deployment/declarative-device-management-manage-apple-depc30268577/web

## 3. 用户角色

### 3.1 家长

家庭管理员。负责创建设备组、注册 iPad、配置限制策略、下发远程命令、查看设备状态、审批额外使用时长。

### 3.2 孩子

iPad 使用者。可以看到当前设备管理状态、限制原因、可用应用、学习挑战和奖励时长。孩子不能绕过 MDM 配置修改系统限制。

### 3.3 系统管理员

维护 MDM Server、APNs 证书、设备注册链路、命令队列、日志和安全策略。

## 4. 产品范围

### 4.1 MVP 范围

- 家长账号注册与登录。
- 家庭空间与孩子资料。
- MDM Server 基础注册能力。
- 设备注册描述文件生成。
- iPad 设备注册、绑定家庭、绑定孩子。
- 设备信息查询：设备名、系统版本、序列号、监督状态、最后连接时间。
- APNs 唤醒设备。
- MDM 命令队列与状态追踪。
- 远程锁定设备。
- 下发限制配置描述文件。
- 应用白名单/黑名单策略。
- 禁止安装 App、删除 App、修改账号、修改 Screen Time 等受监督限制。
- 单 App 模式或学习模式配置。
- 家长端设备看板。
- 审计日志。

### 4.2 后续范围

- Apple Business Manager / Apple School Manager 自动设备注册。
- 声明式设备管理。
- 管理 App 安装、升级、卸载。
- Web 内容过滤策略。
- 按日程自动切换配置，例如学习时间、休息时间、睡眠时间。
- 学习挑战与奖励时长联动 MDM 策略。
- 多家长协作管理。
- 多设备批量策略。
- 设备合规报告与周报。
- 设备丢失模式。

### 4.3 明确不做

- 不做越狱控制。
- 不使用私有 API。
- 不隐藏 MDM 管理状态。
- 不做实时屏幕偷窥。
- 不承诺像远程桌面一样完整接管 iPad。
- 不在家庭版默认开放远程擦除设备；如后续加入，必须要求二次确认和单独授权。

## 5. 总体架构

系统由四部分组成：

- 家长控制台：Web 或移动端，用于管理家庭、设备、规则和命令。
- MDM Server：实现 Apple MDM 协议，负责设备注册、命令分发、Profile 管理、状态记录。
- APNs 通道：服务端通过 APNs 推送 MDM 唤醒消息，设备收到后连接 MDM Server 拉取命令。
- iPad 设备：安装 MDM 管理描述文件，接受配置和命令。可选安装孩子端 App。

MDM 命令流：

1. 家长在控制台创建操作。
2. 服务端写入 Command 队列。
3. 服务端通过 APNs 发送 MDM 唤醒。
4. iPad 收到唤醒后请求 MDM Server。
5. MDM Server 返回待执行命令。
6. iPad 执行命令并回传结果。
7. 服务端更新命令状态。
8. 家长端展示执行结果。

## 6. 核心业务流程

### 6.1 家庭与设备初始化

1. 家长注册并创建家庭。
2. 家长创建孩子资料。
3. 家长在控制台生成设备注册链接或二维码。
4. iPad 打开注册链接并安装 MDM 描述文件。
5. iPad 完成 MDM enrollment。
6. 服务端创建设备记录并读取设备信息。
7. 家长将设备分配给孩子。
8. 服务端检查设备是否 Supervised。

验收标准：

- 家长端能看到新注册的 iPad。
- 设备记录包含 UDID、序列号、设备名、系统版本、监督状态、注册时间。
- 如果设备不是 Supervised，家长端必须提示哪些强管控能力不可用。

### 6.2 Supervised 设备准备

1. 家长根据引导使用 Apple Configurator 或自动设备注册方式准备 iPad。
2. iPad 进入 Supervised 状态。
3. 设备安装 MDM 描述文件。
4. 服务端查询监督状态并标记能力等级。

验收标准：

- 家长端能清晰展示“普通受管设备”和“受监督设备”的能力差异。
- 强管控规则只能下发到满足条件的设备。
- 设备能力不足时，不允许创建无法执行的策略。

### 6.3 限制策略配置

1. 家长选择孩子或设备。
2. 家长选择策略模板：学习模式、娱乐模式、睡眠模式、临时解锁。
3. 家长配置应用限制、系统限制、时间计划。
4. 服务端生成 MDM Profile 或命令。
5. 服务端下发到目标设备。
6. 设备执行并返回状态。

验收标准：

- 策略状态包括草稿、待下发、已下发、生效中、失败、已撤销。
- 每次策略变更都记录操作人、时间、目标设备和差异。
- 策略失败时展示具体原因，例如设备离线、非 Supervised、系统版本不支持。

### 6.4 远程命令下发

1. 家长进入设备详情页。
2. 选择命令：刷新设备信息、锁定设备、安装 Profile、移除 Profile、同步策略。
3. 服务端创建命令记录。
4. 服务端通过 APNs 唤醒设备。
5. 设备连接 MDM Server 拉取命令。
6. 服务端返回命令并等待执行结果。
7. 家长端展示命令状态。

验收标准：

- 命令状态包括待发送、已唤醒、设备已连接、已发送、执行成功、执行失败、超时。
- 每条命令有唯一 ID、目标设备、命令类型、payload 摘要、创建人、过期时间、结果。
- 设备离线时命令可以等待；超过有效期自动失效。

### 6.5 学习模式

1. 家长创建学习模式策略。
2. 策略允许学习类 App，限制游戏、视频、社交、浏览器等 App。
3. 可选配置单 App 模式，只允许一个学习 App 前台使用。
4. 到达计划时间后服务端自动下发学习模式 Profile。
5. 时间结束后自动撤销或切换到其他模式。

验收标准：

- 学习模式能按时间计划生效。
- 策略切换有完整命令记录。
- 失败时家长端收到通知。

### 6.6 奖励时长

1. 家长创建学习挑战。
2. 孩子通过孩子端 App 完成挑战。
3. 家长审批或系统自动审核。
4. 服务端生成临时解锁策略。
5. 临时策略到期后自动恢复原限制。

验收标准：

- 奖励策略有明确开始时间、结束时间和目标设备。
- 奖励结束后设备自动回到原模式。
- 奖励和撤销都写入审计日志。

## 7. 功能需求

### 7.1 家长控制台

设备看板：

- 家庭设备列表。
- 设备在线/离线状态。
- 设备 Supervised 状态。
- 当前策略状态。
- 最近命令结果。
- 设备系统版本和 MDM 注册时间。

设备详情：

- 基础信息：设备名、型号、序列号、UDID、系统版本。
- 管理信息：MDM 注册状态、监督状态、Profile 列表、最后连接时间。
- 当前限制策略。
- 命令历史。
- 审计日志。

策略管理：

- 创建策略模板。
- 配置系统限制。
- 配置应用白名单/黑名单。
- 配置 Web 内容限制。
- 配置单 App 模式。
- 配置时间计划。
- 临时解锁和恢复。

远程控制：

- 刷新设备信息。
- 远程锁定。
- 安装 Profile。
- 移除 Profile。
- 同步策略。
- 安装或移除管理 App。
- 高危命令二次确认。

通知：

- 设备离线通知。
- 命令执行失败通知。
- 策略未生效通知。
- 设备解除管理通知。
- 奖励时长申请通知。

### 7.2 MDM Server

注册管理：

- 生成 enrollment profile。
- 处理 MDM Check-in。
- 维护设备身份、token、push magic、topic 等 MDM 注册信息。
- 支持设备解绑和重新注册。

APNs 推送：

- 管理 APNs MDM 证书。
- 向设备发送 MDM 唤醒。
- 记录推送结果。
- 证书过期前告警。

命令队列：

- 创建命令。
- 按设备维护待执行命令。
- 支持命令过期时间。
- 支持命令重试和失败记录。
- 记录设备对命令的 Acknowledged、Error、Idle 等响应。

Profile 管理：

- 生成配置描述文件。
- Profile 签名。
- Profile 版本管理。
- Profile 安装和移除。
- 策略到 Profile 的转换。

设备查询：

- 查询设备信息。
- 查询 Profile 列表。
- 查询已安装应用列表，按 Apple MDM 支持范围实现。
- 查询安全信息和合规状态。

审计日志：

- 记录登录、策略变更、命令创建、命令结果、设备注册、设备解绑。
- 支持按家庭、设备、操作者、时间范围检索。

### 7.3 孩子端 App（可选）

孩子端 App 不承担系统级限制执行，只负责沟通和激励：

- 展示当前模式：学习、休息、睡眠、奖励。
- 展示家长设置的说明。
- 展示学习挑战。
- 提交任务完成结果。
- 申请临时解锁。
- 接收家长消息。
- 展示剩余奖励时长。

### 7.4 后台任务

- 定时切换策略。
- 检测设备长时间离线。
- 检查 APNs 证书有效期。
- 清理过期命令。
- 生成日报和周报。
- 自动恢复临时解锁前的策略。

## 8. MDM 能力清单

### 8.1 首版必须支持

- DeviceInformation 查询。
- ProfileList 查询。
- InstallProfile。
- RemoveProfile。
- DeviceLock。
- Restrictions Profile。
- App 限制策略，按系统支持能力落地。
- Single App Mode，要求 Supervised。
- MDM 唤醒推送。

### 8.2 后续支持

- InstalledApplicationList。
- InstallApplication。
- RemoveApplication。
- ClearPasscode，按平台支持和安全策略决定是否开放。
- EnableLostMode / DisableLostMode。
- EraseDevice，高危能力，默认关闭。
- Declarative Device Management。
- Managed App Configuration。

### 8.3 能力分级

普通受管设备：

- 基础注册。
- 部分 Profile 安装。
- 部分设备信息查询。
- 基础配置下发。

Supervised 设备：

- 更完整的系统限制。
- 应用使用限制。
- 单 App 模式。
- 禁止修改 Screen Time。
- 禁止安装/删除 App。
- 更强设备管理命令。

## 9. 非功能需求

### 9.1 安全

- MDM Server 必须使用 HTTPS。
- MDM enrollment、check-in 和 command 接口必须校验设备身份。
- APNs MDM 证书加密存储。
- Profile 签名私钥加密存储。
- 家长端使用短期访问令牌和刷新令牌。
- 高危命令必须二次确认。
- 所有管理操作写入不可随意删除的审计日志。
- 设备解绑、Profile 移除、远程擦除等操作需要额外确认。

### 9.2 隐私

- 只采集 MDM 管理所需数据。
- 不采集屏幕截图、聊天内容、相册、摄像头、麦克风数据。
- 孩子端明确展示设备处于受管状态。
- 家长端展示可管理范围和不可管理范围。
- 支持导出和删除家庭数据。

### 9.3 稳定性

- 命令队列可持久化。
- APNs 推送失败可重试。
- 设备离线不丢失待执行命令。
- Profile 生成和签名失败必须有明确错误。
- 定时策略必须支持失败补偿。

### 9.4 性能

- 家长端设备列表接口 P95 响应时间目标：300ms 以内。
- 创建命令到发送 APNs 唤醒目标延迟：1 秒以内。
- 设备连接后返回命令目标延迟：300ms 以内。
- 命令状态变更到家长端展示目标延迟：5 秒以内。

## 10. 数据模型草案

### 10.1 User

- id
- phone
- email
- display_name
- role
- created_at
- updated_at

### 10.2 Family

- id
- name
- owner_user_id
- created_at
- updated_at

### 10.3 Child

- id
- family_id
- name
- avatar
- birthday
- created_at
- updated_at

### 10.4 Device

- id
- family_id
- child_id
- udid
- serial_number
- device_name
- model
- platform
- os_version
- supervised
- mdm_enrolled
- enrollment_method
- last_checkin_at
- last_apns_push_at
- status
- created_at
- updated_at

### 10.5 MdmEnrollment

- id
- device_id
- topic
- push_magic
- token
- unlock_token
- identity_certificate_fingerprint
- enrolled_at
- last_seen_at
- status

### 10.6 Policy

- id
- family_id
- name
- type
- target_child_id
- target_device_id
- schedule
- priority
- status
- created_by
- created_at
- updated_at

### 10.7 Profile

- id
- family_id
- policy_id
- identifier
- display_name
- payload_type
- payload_version
- content_hash
- signed_content_path
- status
- created_at
- updated_at

### 10.8 MdmCommand

- id
- device_id
- request_type
- command_uuid
- payload
- status
- priority
- expires_at
- created_by
- created_at
- sent_at
- acknowledged_at
- failed_at
- error_chain

### 10.9 DeviceEvent

- id
- family_id
- device_id
- event_type
- summary
- raw_payload
- occurred_at
- created_at

### 10.10 RewardLedger

- id
- family_id
- child_id
- source_type
- source_id
- minutes
- status
- effective_from
- effective_to
- created_at
- updated_at

## 11. API 草案

### 11.1 家长控制台 API

- POST /api/auth/login
- POST /api/families
- POST /api/children
- GET /api/devices
- GET /api/devices/{deviceId}
- POST /api/devices/{deviceId}/commands
- GET /api/devices/{deviceId}/commands
- POST /api/policies
- PUT /api/policies/{policyId}
- POST /api/policies/{policyId}/publish
- POST /api/policies/{policyId}/revoke
- GET /api/audit-events
- GET /api/reports/daily

### 11.2 MDM 协议接口

- GET /mdm/enroll/{token}.mobileconfig
- PUT /mdm/checkin
- PUT /mdm/connect
- GET /mdm/profiles/{profileId}

说明：

- `/mdm/checkin` 处理 Authenticate、TokenUpdate、CheckOut 等设备注册事件。
- `/mdm/connect` 处理设备拉取命令和回传命令结果。
- MDM 接口需要严格按 Apple MDM 协议处理 plist payload、证书校验和设备身份。

### 11.3 孩子端 App API

- GET /api/child/current-mode
- GET /api/child/challenges
- POST /api/child/challenges/{challengeId}/submit
- POST /api/child/unlock-requests
- GET /api/child/rewards

## 12. 推荐技术架构

### 12.1 服务端

- API 服务：Node.js / NestJS 或 Python / FastAPI。
- MDM 协议处理：独立 MDM 模块，负责 plist、证书、Profile、命令队列。
- 数据库：PostgreSQL。
- 缓存与队列：Redis。
- 异步任务：BullMQ / Celery。
- 实时状态：WebSocket 或 Server-Sent Events。
- APNs：HTTP/2 Provider API，使用 MDM Push Certificate。
- 文件存储：保存签名后的 mobileconfig 和 Profile 版本。

### 12.2 家长端

- Web 管理台：React / Next.js。
- 权限模型：家庭 Owner、家长 Admin、只读 Viewer。
- 实时状态：SSE 或 WebSocket。

### 12.3 iPad 端

- 必需：安装 MDM 管理描述文件。
- 可选：Swift / SwiftUI 孩子端 App。
- 可选 App 能力：学习挑战、申请解锁、展示当前模式。

### 12.4 证书与密钥

- HTTPS 服务器证书。
- MDM Push Certificate。
- Profile 签名证书。
- 设备身份校验证书链。
- 所有私钥必须加密存储，并支持轮换。

## 13. 版本规划

### 13.1 v0.1 MDM 原型

- 服务端基础项目。
- 家庭、孩子、设备数据模型。
- enrollment profile 生成。
- MDM check-in 和 connect 接口。
- DeviceInformation 命令。
- APNs 唤醒链路。
- 家长端设备列表。

### 13.2 v0.2 管控 MVP

- Profile 生成、签名、安装、移除。
- Restrictions Profile。
- 远程锁定。
- 命令状态追踪。
- Supervised 状态识别。
- 学习模式和睡眠模式策略。

### 13.3 v0.3 策略自动化

- 定时策略切换。
- 应用白名单/黑名单。
- 单 App 模式。
- 策略冲突检测。
- 失败重试和通知。

### 13.4 v1.0 家庭可用版

- 孩子端 App。
- 学习挑战与奖励时长。
- 多设备管理。
- 周报和审计。
- 证书过期告警。
- 安全加固。

## 14. 风险与待确认事项

### 14.1 技术风险

- MDM 协议实现复杂，需要正确处理证书、plist、APNs、命令状态机。
- Supervised 模式准备流程对普通家庭用户有门槛。
- 部分限制项依赖 iPadOS 版本和监督状态。
- 设备离线时无法实时执行命令，只能等待下次连接。
- Apple MDM 能力随系统版本变化，需要持续维护兼容矩阵。

### 14.2 产品风险

- 家长可能期待远程桌面式接管，但 MDM 不是实时遥控工具。
- 强控制容易引发家庭对抗，需要搭配解释、申请、奖励和临时放行机制。
- 设备一旦解除 MDM 管理，服务端无法继续控制，需要及时告警。

### 14.3 待确认

- 家庭设备是否都能接受抹机或重新配置进入 Supervised 模式。
- 首版是否只支持 Apple Configurator 手动注册。
- 是否需要申请或接入 Apple Business Manager / Apple School Manager。
- 家长端首版做 Web 还是移动 App。
- 是否开放远程擦除、清除密码、丢失模式等高危命令。
- 是否需要支持 iPhone、Mac 或 Apple TV。

## 15. 验收标准总览

- 家长能创建家庭、孩子和设备注册链接。
- iPad 能安装 MDM 描述文件并完成 enrollment。
- 服务端能收到 check-in 并保存设备 token、push magic、topic 等信息。
- 服务端能通过 APNs 唤醒设备。
- 设备能连接 MDM Server 并拉取命令。
- DeviceInformation 命令能成功执行并回传结果。
- 家长能下发远程锁定命令并看到完整状态。
- 家长能创建限制策略并安装 Profile。
- 家长端能展示设备是否 Supervised。
- 非 Supervised 设备不能创建依赖 Supervised 的强管控策略。
- 所有关键操作都有审计日志。
- 系统不依赖越狱、私有 API 或隐蔽监控。

