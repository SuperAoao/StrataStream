# StrataStream: four-week core development plan
# StrataStream：四周主体开发计划

Planning date: 23 September 2026; delivery window: 23 September–20 October 2026, inclusive.

计划制定日：2026 年 9 月 23 日；交付周期：2026 年 9 月 23 日至 10 月 20 日，共四周。

Owner: Ao Zhang; target: a reproducible v0.1 engineering demonstrator with a documented hardware integration status.

负责人：Ao Zhang；目标：可复现的 v0.1 工程演示版本，并明确记录硬件接入状态。

This plan replaces earlier dates for core delivery; the broader flagship and vector-retrieval roadmaps remain future work rather than requirements for this release.

本计划替代此前关于主体交付的日期安排；更完整的旗舰功能与向量检索路线仍属于后续工作，不作为本次版本的完成要求。

## 1. What must work on day 28
## 1. 第 28 天必须具备什么

A reviewer can build the project on the documented Linux reference environment, start a prerecorded or synthetic source, watch its RTSP stream, record playable segments, query events, replay the associated recording, and reproduce one fault-recovery experiment.

评审者能够在有文档说明的 Linux 参考环境中构建项目，启动录制或合成输入，观看 RTSP 视频流，录制可播放分段，查询事件、回放对应录像，并复现一个故障恢复实验。

Your own demo additionally uses the KV260 camera if the board passes the early hardware gate; if it does not, release the software demonstrator and clearly label physical-camera integration as incomplete.

如果板卡通过早期硬件验收，你自己的演示还应使用 KV260 摄像头；如果未通过，则交付软件演示版本，并明确标注物理摄像头接入尚未完成。

The release demonstrates C++ ownership, bounded resource use, asynchronous processing, recovery and measurement; production readiness requires additional operational evidence beyond these four weeks.

本版本展示 C++ 所有权管理、有界资源使用、异步处理、恢复与测量能力；生产可用性需要四周之外更多运行证据。

## 2. Scope contract
## 2. 范围约定

| Scope / 范围 | Four-week requirement / 四周要求 |
|---|---|
| Input / 输入 | Reproducible file or synthetic source; camera adapter if validated / 可复现的文件或合成源；验证通过后加入相机适配器 |
| Format / 格式 | One working H.264 configuration, targeting 1080p30 / 一种可工作的 H.264 配置，目标为 1080p30 |
| Transport / 传输 | One RTSP session using RTP, with TCP interleaving as the reference mode / 一个使用 RTP 的 RTSP 会话，以 TCP 交织传输作为参考模式 |
| Recovery / 恢复 | Receiver reconnect, bounded retry and clean shutdown / 接收端重连、有界重试与干净退出 |
| Recording / 录像 | Keyframe-aligned segments and timestamp-to-file lookup / 关键帧对齐分段与时间戳到文件的查找 |
| Metadata / 元数据 | Sessions, finalized segments and manually generated events in PostgreSQL / PostgreSQL 保存会话、已完成分段和手动生成事件 |
| Outage handling / 故障处理 | Local metadata spool, idempotent replay and explicit overflow policy / 本地元数据暂存日志、幂等回放与明确溢出策略 |
| Observability / 可观测性 | Structured logs and machine-readable metrics / 结构化日志与机器可读指标 |
| Evidence / 证据 | Automated tests, one benchmark report and a short demo / 自动化测试、一份基准报告和简短演示 |

Defer WebRTC, a polished dashboard, H.265 comparisons, guaranteed 4K, custom codecs, custom lock-free queues, distributed deployment, live ANN search and FPGA kernel development.

延后 WebRTC、精美仪表盘、H.265 对比、保证 4K、自定义编解码器、自定义无锁队列、分布式部署、在线 ANN 搜索及 FPGA 内核开发。

Use an existing RTSP-capable player for viewing, and a CLI for event queries and replay lookup; neither a browser player nor a REST service is needed to pass v0.1.

使用现有支持 RTSP 的播放器观看，用 CLI 查询事件与回放位置；通过 v0.1 验收不要求浏览器播放器或 REST 服务。

## 3. Time budget and working rhythm
## 3. 时间预算与工作节奏

Budget approximately 160 focused hours: 36 in week 1, 40 in week 2, 40 in week 3 and 44 in week 4, including testing and documentation; reserve four of the 28 days mainly for integration and recovery from delays.

预算约 160 小时专注工作：第一周 36 小时、第二周 40 小时、第三周 40 小时、第四周 44 小时，包含测试与文档；28 天中预留四天主要用于集成和消化延期。

Use roughly six focused hours on implementation days, with shorter review days; degree work remains a separate commitment, so missed capacity must reduce scope rather than silently remove verification.

实现日安排约六小时专注工作，复盘日适当缩短；毕业工作仍是独立任务，因此投入不足时应缩减范围，而不能悄悄省略验证。

Each day should end with one runnable change, its test evidence, and a short note recording the bottleneck and next step.

每天结束时，应有一项可运行改动、对应测试证据，以及记录瓶颈和下一步的简短笔记。

## 4. Architecture and implementation decisions
## 4. 架构与实现决策

The main flow is source → C++ edge agent → RTSP/RTP → C++ gateway → finalized recording segments; session and segment events flow separately through a bounded metadata queue and local spool to PostgreSQL.

主流程为输入源 → C++ 边缘代理 → RTSP/RTP → C++ 网关 → 已完成录像分段；会话和分段事件另经有界元数据队列与本地暂存日志写入 PostgreSQL。

Select GStreamer as the first media framework and use its RTSP/RTP, codec and muxing components; the C++ contribution is lifecycle control, ownership, queue policy, recovery, persistence and instrumentation.

选用 GStreamer 作为首个媒体框架，使用其 RTSP/RTP、编解码与封装组件；C++ 实现重点为生命周期控制、所有权、队列策略、恢复、持久化和测量。

Confirm available plugins, licences and camera paths on day 1 before committing to a pipeline; record exact versions in the build manifest rather than prescribing unverified board compatibility.

第一天先确认可用插件、许可与相机路径，再确定管线；在构建清单记录确切版本，不预先承诺未经验证的板卡兼容性。

Use C++23 for the Linux reference build and native board builds initially; if the board toolchain blocks progress, record the issue and use a compatible media publisher on the board while retaining the C++ gateway, marking this as a partial edge implementation.

Linux 参考构建采用 C++23，板端初期优先原生构建；若板端工具链阻碍进度，则记录问题，板端先使用兼容的媒体发布程序，同时保留 C++ 网关，并标注为边缘端部分实现。

Use CMake, one pinned dependency strategy, GoogleTest and separate sanitizer builds; the Mac is a development workstation, while Linux is the acceptance environment for this release.

使用 CMake、单一且固定版本的依赖方案、GoogleTest 和独立 sanitizer 构建；Mac 用作开发工作站，Linux 作为本次版本验收环境。

Keep the initial core to three targets: `stratastream-agent`, `stratastream-gateway` and `stratastream-cli`, sharing small libraries for configuration, resource wrappers, queues and metrics.

初期核心限定为三个程序：`stratastream-agent`、`stratastream-gateway` 和 `stratastream-cli`，通过小型公共库共享配置、资源封装、队列和指标。

## 5. Week 1: build and first stream, 23–29 September
## 5. 第一周：构建与首条视频流，9 月 23–29 日

| Day / 日期 | Work / 工作 | Evidence / 验收证据 |
|---|---|---|
| D1 · Sep 23 / 9月23日 | Inventory board, camera, Linux host and media plugins; establish CMake / 盘点板卡、相机、Linux 主机及媒体插件；建立 CMake | Environment manifest and successful minimal build / 环境清单与最小构建成功 |
| D2 · Sep 24 / 9月24日 | Probe camera and encoding; validate file-source pipeline / 验证相机与编码；验证文件输入管线 | Short playable sample and hardware gate decision / 可播放短样本与硬件决策 |
| D3 · Sep 25 / 9月25日 | Implement configuration, logging and media-handle RAII / 实现配置、日志与媒体句柄 RAII | Invalid configuration tests and clean resource release / 非法配置测试与正确资源释放 |
| D4 · Sep 26 / 9月26日 | Wrap source and RTSP publishing in the C++ agent / 在 C++ 代理中封装输入源与 RTSP 发布 | Player displays the reference stream / 播放器能显示参考视频流 |
| D5 · Sep 27 / 9月27日 | Add bounded queue policy, counters and timestamps / 加入有界队列策略、计数器与时间戳 | Queue bounds and shutdown tests / 队列上限与退出测试 |
| D6 · Sep 28 / 9月28日 | Build CI and run a 30-minute stream / 建立 CI 并运行 30 分钟视频流 | CI result and saved metrics / CI 结果与已保存指标 |
| D7 · Sep 29 / 9月29日 | Integration buffer and first walkthrough / 集成缓冲与首次讲解 | Repeatable first-stream instructions / 可重复的首次推流说明 |

Hardware gate: by the end of D2, record capture modes, a playable sample and whether accelerated encoding actually works; if unresolved, cap subsequent hardware troubleshooting at two hours per week until the software gate passes.

硬件决策点：D2 结束前记录采集模式、可播放样本与硬件编码是否确实可用；仍未解决时，在软件验收通过前，将后续硬件排障限制为每周两小时。

Week-1 exit: a clean build starts a reference stream, plays for 30 minutes, exposes basic counters and shuts down without deadlock; physical-camera status is explicitly recorded.

第一周出口：干净构建可启动参考视频流，播放 30 分钟，提供基本计数并无死锁退出；明确记录物理相机状态。

## 6. Week 2: recovery and record/replay, 30 September–6 October
## 6. 第二周：恢复与录制回放，9 月 30 日–10 月 6 日

| Day / 日期 | Work / 工作 | Evidence / 验收证据 |
|---|---|---|
| D8 · Sep 30 / 9月30日 | Implement gateway receiver and connection state machine / 实现网关接收端与连接状态机 | Connecting, streaming, retrying and stopping transitions / 连接、推流、重试与停止状态转换 |
| D9 · Oct 1 / 10月1日 | Add timeout and capped retry backoff / 加入超时与有上限的重试退避 | Automated publisher-stop/restart test / 自动化发布端停止与重启测试 |
| D10 · Oct 2 / 10月2日 | Add segmented recording with finalized-file events / 加入分段录像与文件完成事件 | Multiple independently playable segments / 多个可独立播放分段 |
| D11 · Oct 3 / 10月3日 | Add timestamp/segment mapping and replay CLI / 加入时间戳到分段映射与回放 CLI | Event time resolves to the correct file and offset / 事件时间对应正确文件与偏移 |
| D12 · Oct 4 / 10月4日 | Isolate slow storage and define overload behaviour / 隔离慢存储并定义过载行为 | Slow-writer test with bounded queues / 慢写入测试中队列保持有界 |
| D13 · Oct 5 / 10月5日 | Run two-hour session and repeated reconnect tests / 运行两小时会话与重复重连测试 | Recovery log, recording samples and memory trace / 恢复日志、录像样本与内存曲线 |
| D14 · Oct 6 / 10月6日 | Integration buffer and review recording semantics / 集成缓冲并复盘录像语义 | A repeatable live-to-record-to-replay demo / 可重复的实时观看—录像—回放演示 |

Week-2 exit: finalized segments remain playable after a receiver restart, event times resolve correctly, and a restarted publisher is rediscovered automatically under the documented timeout policy.

第二周出口：接收端重启后，已完成分段仍可播放；事件时间解析正确；发布端重启后，在文档规定的超时策略下自动重新连接。

## 7. Week 3: PostgreSQL and metadata recovery, 7–13 October
## 7. 第三周：PostgreSQL 与元数据恢复，10 月 7–13 日

| Day / 日期 | Work / 工作 | Evidence / 验收证据 |
|---|---|---|
| D15 · Oct 7 / 10月7日 | Define IDs, session/segment/event records and migrations / 定义 ID、会话／分段／事件记录及迁移 | Schema and documented uniqueness rules / 表结构与明确唯一性规则 |
| D16 · Oct 8 / 10月8日 | Implement a background batched database writer / 实现后台批量数据库写入 | Media callbacks do not wait for database calls / 媒体回调不等待数据库操作 |
| D17 · Oct 9 / 10月9日 | Add bounded local spool and durable acknowledgement / 加入有界本地暂存日志与持久确认 | Truncated-tail handling and restart recovery tests / 截断尾部处理与重启恢复测试 |
| D18 · Oct 10 / 10月10日 | Implement idempotent replay and checkpoint advancement / 实现幂等回放与检查点推进 | Replaying the same events creates no duplicates / 重复回放相同事件不产生重复记录 |
| D19 · Oct 11 / 10月11日 | Add CLI event insertion, search and replay lookup / 加入 CLI 事件插入、搜索与回放定位 | Query by session/time returns playable clips / 按会话与时间查询得到可播放片段 |
| D20 · Oct 12 / 10月12日 | Stop PostgreSQL for five minutes, then restore it / 停止 PostgreSQL 五分钟后恢复 | Stream continues and retained events drain / 视频流持续、保留事件补写完成 |
| D21 · Oct 13 / 10月13日 | Integration buffer and freeze features / 集成缓冲并冻结功能 | End-to-end acceptance script / 端到端验收脚本 |

Week-3 exit: events can be searched after a database outage, replay is idempotent, queues and spool are bounded, and the documented durability promise survives a process restart.

第三周出口：数据库故障后事件仍可查询，回放具备幂等性，队列与暂存日志有界，文档声明的持久性承诺经得起进程重启。

## 8. Week 4: verification and delivery, 14–20 October
## 8. 第四周：验证与交付，10 月 14–20 日

| Day / 日期 | Work / 工作 | Evidence / 验收证据 |
|---|---|---|
| D22 · Oct 14 / 10月14日 | Run ASan/UBSan and separate queue/state-machine TSan tests / 运行 ASan/UBSan，以及独立队列／状态机 TSan 测试 | Fix or explain findings, preserving logs / 修复或解释发现，保留日志 |
| D23 · Oct 15 / 10月15日 | Run baseline, delayed-network and overload scenarios / 运行基线、网络延迟与过载场景 | Comparable machine-readable result sets / 可比较的机器可读结果 |
| D24 · Oct 16 / 10月16日 | Run eight-hour soak and disk-capacity checks / 运行八小时稳定性与磁盘容量测试 | Memory, queue, disk and recovery traces / 内存、队列、磁盘与恢复轨迹 |
| D25 · Oct 17 / 10月17日 | Profile one bottleneck and retest the targeted change / 分析一个瓶颈并复测针对性修改 | Before/after measurements or documented negative finding / 修改前后测量或记录负面发现 |
| D26 · Oct 18 / 10月18日 | Reproduce from a clean checkout; test validated board path / 从干净检出复现；测试已验证的板端路径 | Fresh-start evidence and hardware status / 全新环境启动证据与硬件状态 |
| D27 · Oct 19 / 10月19日 | Write report, limitations and record a three-minute demo / 撰写报告、局限并录制三分钟演示 | README walkthrough and benchmark report / README 操作说明与基准报告 |
| D28 · Oct 20 / 10月20日 | Final buffer, acceptance review and v0.1 release preparation / 最终缓冲、验收与 v0.1 发布准备 | Completed release checklist and remaining-issues list / 完成的发布清单与剩余问题列表 |

An eight-hour soak is elapsed runtime and can run unattended with monitoring; it is not eight hours of continuous manual effort.

八小时稳定性测试指运行时长，可在监控下无人值守执行，不等于八小时连续人工投入。

## 9. Correctness rules to decide before implementation
## 9. 实现前需要明确的正确性规则

**Ownership:** wrap media references and file/database handles in resource-owning types, and define who releases a frame when it is queued, dropped, cancelled or processed.

**所有权：**使用资源持有类型封装媒体引用及文件／数据库句柄，定义帧入队、丢弃、取消与处理时由谁释放。

**Backpressure:** bound all application and media-framework queues; for live viewing, drop stale raw frames before encoding when necessary, and avoid arbitrary removal of encoded interdependent frames.

**背压：**限制所有应用与媒体框架队列；实时观看必要时在编码前丢弃过期原始帧，避免随意删除存在相互依赖的编码帧。

**Recording overload:** if storage cannot keep up, stop or restart recording at a clean boundary and emit a visible gap event while preserving live service where possible.

**录像过载：**存储跟不上时，在清晰边界停止或重启录像并生成可见缺口事件，同时尽可能维持实时服务。

**Time:** preserve source PTS and session identity, use monotonic clocks for local durations, and record wall-clock time separately for user queries; never subtract unrelated host clocks and label the result network latency.

**时间：**保留源 PTS 与会话身份，本机时长使用单调时钟，用户查询另行记录墙钟时间；不能相减未对齐的主机时钟并称为网络延迟。

**Reconnect:** each source restart establishes a new timing epoch, with bounded retry and cancellation; old PTS values must not contaminate the new session's latency statistics.

**重连：**每次源重启建立新的计时时期，重试有上限且可取消；旧 PTS 不能污染新会话的延迟统计。

**Segment completion:** expose only finalized files as replayable; reconcile orphaned finalized files after restart and label an unfinished tail segment as potentially unavailable.

**分段完成：**只有已完成文件才能标记为可回放；重启后核对未登记的已完成文件，并将未完成尾段标为可能不可用。

**Durability:** queued metadata is not durable until the background spool writer completes the documented sync step; guarantee recovery only for durably acknowledged events, and specify process-crash versus power-loss coverage.

**持久性：**排队元数据在后台暂存写入者完成规定同步步骤之前并不持久；只对已持久确认事件承诺恢复，并明确覆盖进程崩溃还是掉电。

**Idempotency:** use stable event IDs and replay checkpoints that advance only after a committed database transaction; repeated delivery must not duplicate events.

**幂等性：**使用稳定事件 ID，回放检查点仅在数据库事务提交后推进；重复投递不得产生重复事件。

**Capacity:** configure byte limits for spool and recordings; when full, preserve the declared retention contract, surface an error and reject or drop new work explicitly rather than growing without bounds.

**容量：**为暂存日志和录像配置字节上限；容量耗尽时遵循声明的保留约定、暴露错误并明确拒绝或丢弃新任务，而非无限增长。

## 10. Acceptance targets and benchmark protocol
## 10. 验收目标与基准方案

The numbers below are engineering targets to test, not achieved performance; record any change to them before the final benchmark with its reason.

下列数字是需要验证的工程目标，不是已取得的性能；最终基准之前若修改目标，应记录原因。

| Check / 检查项 | Target / 目标 |
|---|---|
| Clean setup / 干净环境 | All documented commands work on the pinned Linux reference environment / 文档命令在固定 Linux 参考环境可用 |
| Baseline stream / 基线视频流 | Sustain the agreed input rate for 30 minutes; target 1080p30 if the host supports it / 维持约定输入速率 30 分钟；主机支持时目标为 1080p30 |
| Recovery / 恢复 | Resume within 15 seconds after publisher availability in the reference test / 参考测试中发布端恢复可用后 15 秒内继续 |
| Database outage / 数据库故障 | Five minutes offline without blocking media; drain retained metadata after recovery / 离线五分钟不阻塞媒体；恢复后补写保留元数据 |
| Queue capacity / 队列容量 | No queue exceeds its configured item or byte limit / 无队列超过配置条目或字节上限 |
| Soak / 稳定性 | Eight hours without crash or deadlock; investigate any continuing post-warm-up memory growth / 八小时无崩溃或死锁；调查预热后持续内存增长 |
| Memory / 内存 | Set a gateway RSS ceiling after D6 baseline, with at most 20% unexplained growth between post-warm-up sampling windows / D6 基线后确定网关 RSS 上限；预热后采样窗口间不明增长最多 20% |
| Recording / 录像 | Finalized segments play; sampled events resolve to the expected time interval / 已完成分段可播放；抽样事件对应预期时间区间 |
| Recovery correctness / 恢复正确性 | No duplicate IDs or loss of acknowledged durable metadata in tested restart scenarios / 已测试重启场景中无重复 ID 或已持久确认元数据丢失 |

Use a fixed source, codec, bitrate, resolution and thread configuration, with two minutes of warm-up and three independent ten-minute measured runs per short benchmark scenario.

短基准场景固定输入、编码、码率、分辨率与线程配置，每次预热两分钟，独立执行三次十分钟测量。

Report frame rate, bitrate, queue depth, drops, CPU, RSS, disk growth, reconnect duration and persistence lag, plus p50/p95/p99 for locally measurable stage times with sample counts.

报告帧率、码率、队列深度、丢帧、CPU、RSS、磁盘增长、重连时长与持久化滞后，并为本地可测阶段时长报告 p50/p95/p99 与样本数量。

Measure capture-to-display delay only with a documented optical or synchronized-clock method; otherwise report local stage timings and mark end-to-end delay as unmeasured.

只有使用有文档说明的光学法或时钟同步方法时才测量采集到显示延迟；否则报告本地阶段时长，并将端到端延迟标为未测量。

Treat TCP-interleaved RTSP and UDP transport as different experiments; do not infer application frame loss directly from injected network packet loss when retransmission is present.

将 TCP 交织 RTSP 与 UDP 传输视为不同实验；存在重传时，不能由注入的网络丢包直接推断应用丢帧。

Run fault injection in an isolated test environment, targeting only the test interface or container; record added delay, bandwidth limits and the exact restoration procedure.

在隔离测试环境执行故障注入，只针对测试接口或容器；记录附加延迟、带宽限制与明确恢复步骤。

## 11. Suggested repository layout
## 11. 建议仓库结构

These are proposed paths to create during implementation, not currently implemented components.

以下为实施过程中建议创建的路径，并非当前已实现组件。

| Path / 路径 | Responsibility / 职责 |
|---|---|
| `apps/agent/` | Source and publisher lifecycle / 输入与发布生命周期 |
| `apps/gateway/` | Receiver, recording and recovery / 接收、录像与恢复 |
| `apps/cli/` | Queries, manual events and replay lookup / 查询、手动事件与回放定位 |
| `src/core/` | Configuration, RAII, queues and clocks / 配置、RAII、队列与时钟 |
| `src/media/` | Framework adapters and segment handling / 媒体框架适配与分段处理 |
| `src/storage/` | Metadata spool and PostgreSQL writer / 元数据暂存与 PostgreSQL 写入 |
| `tests/` | Unit, integration and failure tests / 单元、集成与故障测试 |
| `benchmarks/` | Configurations and repeatable runners / 配置与可重复运行器 |
| `db/migrations/` | Versioned schema changes / 版本化表结构变更 |
| `deploy/` | Reference environment and local database setup / 参考环境与本地数据库启动 |
| `docs/adr/` | Short architecture decisions / 简短架构决策 |
| `docs/reports/` | Methodology, results and limitations / 方法、结果与局限 |

Keep large recordings out of Git; distribute only permitted small samples and store benchmark outputs with a manifest linking them to a commit and environment.

大型录像不放入 Git；仅分发许可允许的小样本，基准结果通过清单关联提交版本与环境。

## 12. Schedule protection and expansion path
## 12. 进度保护与扩展路径

If week 1 slips, fix the file-source path and postpone hardware work; if week 2 slips, retain simple segment lookup and defer polished replay UX; after D21 accept only bug fixes, tests and documentation.

第一周延期时优先修好文件输入并延后硬件工作；第二周延期时保留简单分段定位并延后回放体验打磨；D21 后仅接受错误修复、测试与文档工作。

Do not remove bounded queues, correctness checks or failure visibility to recover time; reduce optional formats, inputs or interfaces instead.

不要为了赶时间取消有界队列、正确性检查或故障可见性；应缩减可选格式、输入或接口。

Prepare vector-search integration through stable observation IDs, timestamps, clip references and versioned metadata only; embedding generation, pgvector and ANN experiments begin after the core acceptance gate.

本阶段仅通过稳定观测 ID、时间戳、视频引用与版本化元数据为向量搜索预留接口；嵌入生成、pgvector 与 ANN 实验在主体验收后启动。

This keeps the later StrataVector experiment connected to a working capture-and-replay system, while the four-week deliverable remains independently useful.

这样后续 StrataVector 实验可以连接到已工作的采集回放系统，同时四周交付物自身也有独立价值。

## 13. Release checklist and progress tracking
## 13. 发布清单与进度跟踪

- [ ] W1: reproducible build, reference stream and recorded hardware decision.

  第一周：可复现构建、参考视频流与已记录的硬件决策。

- [ ] W2: reconnect, finalized recordings and replay lookup.

  第二周：重连、已完成录像与回放定位。

- [ ] W3: asynchronous database writes, durable spool and idempotent recovery.

  第三周：数据库异步写入、持久暂存与幂等恢复。

- [ ] W4: clean reproduction, fault tests, soak report and demo.

  第四周：干净环境复现、故障测试、稳定性报告与演示。

- [ ] Document supported input modes, toolchain, measured results and known limitations.

  记录支持的输入模式、工具链、实测结果与已知局限。

- [ ] Explain ownership, backpressure, timing and recovery without reading generated code.

  能够不照读生成代码，解释所有权、背压、计时和恢复设计。

Daily log template: date; goal; completed change; test command and result; measured finding; blocker; next action; commit ID.

每日记录模板：日期；目标；完成改动；测试命令与结果；测量发现；阻碍；下一步；提交 ID。

Status at plan creation: all milestones are pending, and the inspected repository contains the project definition rather than the planned implementation.

计划创建时状态：所有里程碑均待完成，已检查仓库包含项目定义，尚不包含计划中的实现。
