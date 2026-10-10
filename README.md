# StrataStream

### Watch the experiment. Keep the evidence.

**A modern C++ / Linux project for reliable edge-video recording and replay.**<br>
Built around the AMD Kria KV260 and a camera, with a practical goal: help a remote user see what happened, find the relevant recording, and understand interruptions.

**[See the demo](#working-hardware-demo)** · **[How it was run](docs/hardware-validation.md)** · **[v0.1 plan](docs/development-plan-4-weeks.md)** · **[Engineering direction](docs/vision-roadmap.md)**

> **Building in public · Hardware-validation stage**<br>
> Working now: KV260 face-detection demo and RTSP playback.<br>
> Building next: the custom C++ agent, gateway, recording and recovery pipeline.

## Working hardware demo

[![KV260 face-detection hardware demo](docs/assets/kv260-face-detection-preview-v3.gif)](docs/assets/kv260-face-detection-showcase-v3.mp4)

**On-board face detection → RTSP → playback on a Mac.**<br>
A short, working hardware-integration milestone. The presentation repeats a 2.7-second capture three times. See the [technical notes](docs/hardware-validation.md) for input, implementation and limitations.

[Full presentation MP4](docs/assets/kv260-face-detection-showcase-v3.mp4) · [Single-pass portrait MP4](docs/assets/kv260-face-detection-clean-v3.mp4) · [Static preview](docs/assets/kv260-face-detection-thumbnail-v3.png) · [Setup notes](docs/hardware-validation.md)

## The hardware

<img src="docs/assets/kv260-hardware-retouched-v1.png" alt="KV260 camera development setup with red heatsink and printed stand" width="760">

*KV260 edge-development setup: camera, active cooling, network connection and printed stand.*

## Why build this?

Imagine an experiment runs while you are away. Watching it is only the beginning: you also need recordings you can find, visible gaps when the source disconnects, and a system that does not exhaust memory when storage slows down.

StrataStream's first release is intended to provide:

- **Watch:** one H.264 RTSP stream, targeting 1080p30.
- **Record:** independently playable video segments stored on a Linux receiver.
- **Find:** manually marked events linked to their recording and time offset.
- **Recover:** bounded reconnect attempts, explicit recording gaps, and orderly shutdown.
- **Explain:** logs, queue and resource metrics, tests, and reproducible failure experiments.

AI is an optional input to that system. Reliable recording and recovery are the core engineering work.

## Progress and next milestones

| Area | Current evidence / next milestone |
|---|---|
| KV260 bring-up and remote access | Board setup and SSH access over Tailscale exercised during development |
| Vendor inference and streaming | Face-detection demo and RTSP playback demonstrated above |
| Custom C++ components | Planned: `stratastream-agent`, `stratastream-gateway`, `stratastream-cli` |
| Recording and replay | Planned: segment finalisation and event-to-file lookup |
| PostgreSQL persistence | Planned: background writes, bounded local spool, idempotent recovery |
| Tests and performance | Planned: automated tests, fault injection and a measured engineering report |

There are no published latency, throughput, accuracy, or long-duration reliability claims yet. The custom StrataStream release is not yet buildable; the [current run guide](docs/hardware-validation.md) covers the AMD reference demo.

## Engineering focus

| Design question | Planned C++ work | Why it matters |
|---|---|---|
| Who owns each resource? | RAII wrappers and explicit frame/handle ownership | Clean release during cancellation and failure |
| What if a consumer is slower? | Bounded queues and documented overload policies | Controlled memory use instead of unlimited buffering |
| What if the source disappears? | Connection state machine and cancellable retry | Recovery behaviour that can be tested and explained |
| What if PostgreSQL is unavailable? | Asynchronous persistence, local spool and stable IDs | Keep database work out of the media path |
| Can someone verify the result? | Tests, raw measurements and reproduction instructions | Evidence behind performance claims |

**Planned implementation:** C++23, Linux, CMake, GStreamer, PostgreSQL, GoogleTest and sanitizers. Existing media libraries handle codecs and transport; the project's contribution is lifecycle management, reliability, persistence and measurement.

## First-release boundary

A reviewer should eventually be able to build on the documented Linux environment, start a file/synthetic source without owning a KV260, watch and record its stream, query an event, locate its recording, and reproduce a recovery test.

WebRTC, a polished dashboard, vector retrieval, custom FPGA kernels and guaranteed 4K operation are **outside v0.1**. Hardware integration will be reported separately from software acceptance.

- [Four-week core plan](docs/development-plan-4-weeks.md) — original planning baseline; dates are targets, not evidence of completion.
- [Long-term vision and architecture](docs/vision-roadmap.md) — broader planned capabilities.
- [Hardware-validation notes](docs/hardware-validation.md) — current demo, reproduction steps and limitations.

## About the developer

Built by [Ao Zhang](https://github.com/SuperAoao), a C++ engineer with experience in Qt, real-time 3D visualisation and Linux/Windows systems, currently studying the MCS Research Pathway at the University of Sydney.

This project connects my existing systems/graphics experience with edge-video infrastructure. Proprietary work, client identities and confidential datasets are not included.

[GitHub profile](https://github.com/SuperAoao) · [LinkedIn](https://www.linkedin.com/in/ao-zhang-4239ab2a2/)

<details>
<summary>中文简介</summary>

StrataStream 是一个正在开发的 C++ / Linux 边缘视频项目：远程观看实验、保存录像、定位事件，并明确记录和恢复视频中断。

当前已展示 KV260 上的 AMD SmartCam 人脸检测与 RTSP 播放，输入为预录视频。检测程序和模型来自 AMD；这不是自研检测器，也不是完整 StrataStream 应用。

下一阶段重点是自研 C++ 组件、有界队列、分段录像、事件回放、异步数据库持久化和可复现故障测试。

</details>

## License and attribution

StrataStream code and documentation are [MIT-licensed](LICENSE), except where separately noted. AMD SmartCam and third-party models retain their own licences; no vendor binaries or models are redistributed here.

Portfolio photographs and videos have separate [media terms](docs/assets/MEDIA.md).
