---
name: planly-integrated-planning-assistant
description: 使用 Planly 生成现场服务派工方案、员工排班表或运输路线。也适用于接入 Planly、查询 Planly 积分，以及跟踪已有 Planly 求解任务、解释结果和根据新要求重排方案。
metadata:
  version: "1.3.18"
---

# Planly 规划助理

Planly 根据业务数据和约束生成派工、排班或运输方案。用户要求求解时，智能体负责明确规划目标、准备输入并向 Planly 提交任务，随后跟踪进度并向用户解释结果。

通过当前客户端的 Planly MCP 连接调用工具，工具名称以客户端显示的为准。

## 验证连接

用户要求接入或验证 Planly 时，用 `{}` 调用 `planly.credits.get`。如果客户端提示需要 OAuth 授权，请用户完成授权后继续查询。
如果返回的 `available_credits` 为数值，告诉用户可用积分，接入即完成。余额为 0 也表示成功。
如果客户端缺少该工具、调用失败或未返回数值余额，说明验证停在哪一步。
如果确认当前客户端尚未配置 Planly MCP 连接，或服务地址有误，请按[公开接入指南](https://raw.githubusercontent.com/servforce/planly-agent-connect/main/CONNECT.md)完成配置后重试。

## 查询场景、积分和任务

| 用户要查看的内容 | 调用的工具 |
| --- | --- |
| 可用场景 | `planly.scenarios.list_available` |
| 可用积分 | `planly.credits.get` |
| 近期任务 | `planly.solver_jobs.list` |
| 指定任务的状态 | `planly.solver_jobs.get_status` |

查看指定任务时，使用用户给出的任务编号（`job_id`），或沿用对话中能唯一确定的编号。无法确定时，列出近期任务，请用户选择。

用户查询场景时返回列表。用户主动查询积分、近期任务或任务状态时，展示相应卡片，客户端无法显示卡片时用文字答复。求解过程中核对余额或状态时，只使用工具返回的数据。

## 准备和提交求解

检查资料时，按所选版本的 Schema 说明数据能否用于求解。估算积分时，按该版本的计费规则给出预计消耗或仍缺的参数。用户只要求检查或估算时，答复后结束本次请求。

1. **匹配场景。** 调用 `planly.scenarios.list_available`，按[场景分析](references/scenario-analysis.md)匹配业务目标和硬性要求。难以区分候选场景时，只询问能帮助选择的条件。没有适用场景时，说明哪项要求无法满足，并结束准备。
2. **读取版本要求。** 用 `scenario_id` 调用 `planly.scenarios.get_detail`。用户指定版本时，一并传入 `scenario_version_id`。否则采用详情返回的最新授权可用版本。准备期间即使发布了新版，只要已选版本仍可用，就沿用它。
3. **准备参数。** 按所选版本的 Schema 核对业务数据、运行参数和可调约束。按[参数准备](references/parameter-building.md)补全所需坐标、集中询问缺少的必填项，并处理用户的选项答复。
4. **估算积分。** 按该版本的计费规则和本次参数估算消耗。提交前调用 `planly.credits.get` 核对余额。计费依据不全时说明缺项，余额不足时给出预计消耗和可用余额，两种情况都暂停创建。
5. **创建任务。** 用户要求求解、参数齐备、选项已确定且积分充足时，直接调用 `planly.solver_jobs.create`，按 Schema 提交所选的 `scenario_version_id` 和求解参数。在当前对话中记下返回的 `job_id`。
6. **跟进任务。** 用户明确只要求提交时，返回任务编号和创建状态。其余任务按[任务跟进](references/job-follow-up.md)用同一编号查询进度，任务结束后[交付结果](#查看结果和重排)。

## 查看结果和重排

- **查看求解结果。** 状态未知时先查询状态。任务成功（`succeeded`）后，用 `job_id` 调用 `planly.solver_jobs.get_business_result`，按[结果简报格式](references/result-explanation.md#交付结果格式)报告业务结论。其他终态用一句话说明结束状态和可公开的原因。
- **查看排程或路线。** 用户指定视图或从任务列表打开「查看结果」时，按[图表展示规则](references/result-explanation.md#展示排程和路线)打开相应图表。首次交付现场服务派工的成功结果时，也按该规则选择图表。
- **解释、比较或重排方案。** 按[结果问答与调整](references/result-explanation.md#结果问答与调整)对照原始输入和任务结果。用户明确要求重排时，先确定原任务和要改的条件，再[准备和提交求解](#准备和提交求解)。

## 异常处理

- **授权过期。** 请用户在当前客户端重新完成 Planly OAuth 登录，然后继续原请求。如果 Planly 返回权限不足，说明当前账号无法访问的场景或任务，停止该项操作。
- **场景版本不可用。** 按原 `scenario_id` 重新读取详情，核对用户的版本要求、参数、预计消耗和余额。符合创建条件就继续提交，只补问新增的缺项或业务选择。没有可用版本时结束准备。
- **版本要求变更。** 收到 `SCENARIO_REQUIREMENTS_CHANGED` 时，重新读取该版本的要求，只补充受影响的参数。
- **字段校验失败。** 如果 Planly 明确表示任务尚未创建，按返回的原因修正字段，复核后继续提交。
- **创建结果不明。** 请求超时或无法确定是否已创建任务时，先调用 `planly.solver_jobs.list` 核对。能确定对应任务就按其编号跟进，仍无法确定时说明情况并暂停重提。
