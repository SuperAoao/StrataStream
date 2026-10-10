> Archived planning vision. This preserves the original project definition; unverified features remain planned. See the [current README](../README.md) for present status.

# StrataStream

**A production-oriented edge video streaming and AI infrastructure platform in modern C++.**

StrataStream is an open-source C++23 project for capturing, encoding, transporting, observing, recording, and analysing real-time video from constrained edge devices. Its primary hardware target is the AMD Kria KV260 Vision AI Starter Kit with a 4K camera.

The project is currently in **early development and hardware validation**. Features and performance figures described as targets are not yet implementation claims.

## Why StrataStream?

Raw 4K video is too large to transmit efficiently from a constrained edge device. A useful production system must capture frames reliably, encode them close to the camera, operate under imperfect network conditions, correlate video with machine-generated events, preserve searchable metadata, and expose enough telemetry to explain failures and latency outliers.

StrataStream is designed as a reproducible engineering platform for those problems:

- Hardware-assisted H.264/H.265 encoding on the KV260
- Modern C++ capture, streaming, buffering, and recovery components
- RTP/RTSP first, followed by WebRTC browser delivery
- Explicit backpressure and frame-drop policies
- Timestamped recording and replay
- Asynchronous PostgreSQL metadata persistence
- Optional edge inference with video-aligned event metadata
- Reproducible latency, throughput, quality, power, and reliability benchmarks
- A hardware-independent recorded-source mode for development and review

## Primary demonstration: EdgeSight

EdgeSight is an intelligent remote-lab monitoring scenario built on StrataStream. A KV260 and 4K camera observe an experiment, workspace, or device. A remote user can:

- Watch a low-latency live stream
- Inspect bitrate, FPS, latency, jitter, frame drops, and queue depth
- Monitor KV260 temperature, power, CPU, and memory usage
- Search detected events and stream sessions
- Replay video immediately before and after an event
- Compare codecs, resolutions, bitrates, and weak-network behaviour

The demonstration uses synthetic or owner-generated data and does not reproduce confidential systems or datasets.

## Proposed architecture

```text
                         KV260 Edge Node
┌────────────────────────────────────────────────────────────┐
│ 4K Camera                                                  │
│    │                                                       │
│    ▼                                                       │
│ V4L2 / ISP → Preprocess → Optional AI → H.264/H.265 VCU    │
│                        │                   │                │
│                        ▼                   ▼                │
│                  Event metadata       Encoded frames       │
│                        └─────────┬─────────┘                │
│                                  ▼                          │
│                     C++ Streaming Agent                     │
│         timestamps / bounded queues / health / metrics      │
└─────────────────────────────────┬──────────────────────────┘
                                  │
                      RTP/RTSP, then WebRTC
                                  │
                                  ▼
                    C++ Streaming Gateway
┌────────────────────────────────────────────────────────────┐
│ Sessions │ Jitter │ Recording │ Replay │ Fault recovery    │
│ Metrics  │ Backpressure │ Authentication │ Event linking   │
└───────────────┬─────────────────────┬──────────────────────┘
                │                     │
                ▼                     ▼
        PostgreSQL metadata      Video/object storage
                │                     │
                └──────────┬──────────┘
                           ▼
                 Player and dashboard
```

## Design principles

### Keep persistence outside the hot path

Capture, encoding, and transport must never synchronously wait for PostgreSQL. Runtime events enter an append-only recovery log or bounded persistence queue, and a background worker performs batched, idempotent database writes.

### Measure tail latency, not only averages

Benchmarks will report distributions such as p50, p95, and p99 where meaningful. Each published result will identify the hardware, camera, operating system, compiler, codec, resolution, buffering configuration, network conditions, warm-up, and test duration.

### Remain useful without specialised hardware

The KV260 is the primary edge target, but a recorded-video/software-codec mode will allow contributors and reviewers to build and exercise server-side behaviour without owning the board.

### Prefer verified engineering claims

Terms such as *zero-copy*, *real-time*, and *low latency* will only be used for paths backed by documented measurements. Planned capabilities remain labelled as planned until verified.

## Planned technology stack

| Area | Technology |
|---|---|
| Core | C++23, Linux-first |
| Edge hardware | AMD Kria KV260, 4K camera |
| Capture | V4L2 and supported KV260 camera pipelines |
| Media framework | GStreamer and/or FFmpeg libraries |
| Encoding | KV260 VCU H.264/H.265, with software fallback |
| Transport | RTP/RTSP initially; WebRTC later |
| Build | CMake Presets with Conan 2 or vcpkg |
| Testing | GoogleTest, integration tests, Google Benchmark |
| Code quality | clang-tidy, clang-format, ASan, UBSan, TSan where practical |
| Profiling | perf, FlameGraph, Tracy, platform telemetry |
| Metadata | PostgreSQL |
| Video storage | Segmented local files; optional S3-compatible object storage |
| Deployment | Docker Compose for server-side components |
| CI | GitHub Actions |
| Optional inference | A KV260-compatible accelerated path with CPU fallback |

## Development roadmap

The [four-week core development plan](development-plan-4-weeks.md) defines the v0.1 scope, daily tasks and acceptance gates for 23 September–20 October 2026.

[四周主体开发计划](development-plan-4-weeks.md)明确了 2026 年 9 月 23 日至 10 月 20 日的 v0.1 范围、每日任务与验收标准。

### Phase 0 — Hardware validation

- [ ] Document the KV260 revision, image, kernel, drivers, and toolchain
- [ ] Detect the camera and enumerate formats, resolutions, and frame rates
- [ ] Capture a local sample
- [ ] Validate supported 4K operation
- [ ] Validate hardware-assisted H.264/H.265 encoding
- [ ] Record baseline CPU, memory, temperature, and power behaviour

### Phase 1 — First end-to-end stream

- [ ] Establish the C++23/CMake project structure
- [ ] Implement the capture and encoding control layer
- [ ] Add bounded queues, timestamps, and sequence numbers
- [ ] Deliver an RTP/RTSP stream to a remote receiver
- [ ] Add structured logging, basic metrics, tests, and CI

### Phase 2 — Streaming core

- [ ] Detect packet loss and sequence gaps
- [ ] Measure jitter and stage latency
- [ ] Define explicit backpressure and frame-drop behaviour
- [ ] Implement reconnect, recording, and replay
- [ ] Add network fault injection and benchmark tooling
- [ ] Run sanitizers and publish architecture decisions

### Phase 3 — Persistence and storage

- [ ] Add PostgreSQL schema migrations
- [ ] Persist device, session, event, and benchmark metadata asynchronously
- [ ] Support idempotent replay and database outage recovery
- [ ] Record segmented video and expose a query/replay API

### Phase 4 — Reproducible performance report

- [ ] Compare 1080p30 and supported 4K modes
- [ ] Compare H.264 and H.265
- [ ] Compare hardware and software encoding
- [ ] Evaluate bitrate, packet loss, delay, jitter, and bandwidth constraints
- [ ] Run network, database, and long-duration failure tests
- [ ] Publish machine-readable results and bottleneck analysis

### Phase 5 — Browser and edge AI

- [ ] Add WebRTC browser playback and observability dashboard
- [ ] Measure capture-to-display latency
- [ ] Add one lightweight, versioned edge-inference workload
- [ ] Synchronise inference metadata with video timestamps
- [ ] Measure inference latency, throughput, and fallback behaviour

## Benchmark dimensions

Planned reports will cover:

- Capture, encode, network, decode, display, and end-to-end latency
- p50/p95/p99 latency and jitter where meaningful
- Resolution, FPS, bitrate, frame drops, and video quality
- Packet loss, reordering, reconnection, and recovery time
- Queue depth, persistence lag, CPU, memory, temperature, and power
- Hardware versus software encoding
- H.264 versus H.265
- Behaviour when the network, database, or inference component is unavailable

No performance number will be published without a reproducible methodology and an explicit test environment.

## Relationship to AI infrastructure

The optional inference path is not intended to showcase a novel model. It is intended to demonstrate the infrastructure surrounding a production model:

- Frame scheduling and overload policy
- Accelerator/CPU execution choices
- Model and preprocessing versioning
- Video/metadata timestamp alignment
- Inference latency and throughput monitoring
- Failure fallback and replayable evaluation data

## Relationship to low-latency systems

The core streaming work—UDP I/O, bounded queues, memory control, sequence-gap detection, timestamping, record/replay, fault injection, and tail-latency analysis—is transferable to other real-time domains. A small synthetic market-data workload may be added after the primary video platform reaches a stable release; it is not part of the initial scope.

## Non-goals for the first release

- Implementing a custom video codec
- Building a complete CDN
- Building a multi-region production service
- Reimplementing WebRTC from scratch
- Building a full game engine
- Adding multiple databases without a measured need
- Claiming production readiness before reliability evidence exists

## Repository status

The repository currently contains the public project definition and roadmap. Source code, build instructions, tests, benchmark data, and releases will be added incrementally as their corresponding milestones become reproducible.

## 中文简介

StrataStream 是一个基于 C++23 的高性能边缘视频流与 AI 基础设施项目。项目计划使用 AMD Kria KV260 和 4K 摄像头，在边缘设备完成视频采集、H.264/H.265 硬件辅助编码、可选 AI 推理和设备遥测，再通过 RTP/RTSP 与后续 WebRTC 将视频传输到服务端和浏览器。

项目重点不是简单“看到摄像头画面”，而是研究并实现真实系统问题：有限队列、背压、丢帧策略、时间戳、弱网传输、断线恢复、录制回放、数据库异步持久化，以及 p50/p95/p99 延迟和长期稳定性测试。

当前项目处于早期开发和硬件验证阶段。README 中标记为计划的功能与指标均不代表已经实现或验证。

## Contributing

The contribution guide will be added after the initial repository layout and build contract stabilise. Early design discussion is welcome through GitHub issues once the first development milestone is published.

## License

StrataStream is licensed under the [MIT License](../LICENSE).
