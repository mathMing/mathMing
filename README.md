<div align="right">
  <strong>English</strong> · <a href="./README_zh.md">简体中文</a>
</div>

<br />

<div align="center">
  <img src="./assets/neural-pulse-lattice.svg" alt="Mingda Duan (@mathMing) — Neural Pulse Lattice" width="100%" />
</div>

<br />

<div align="center">
  <a href="mailto:m320326102@sues.edu.cn">
    <img src="https://img.shields.io/badge/Academic_Email-m320326102%40sues.edu.cn-4f46e5?style=flat-square&logo=minutemailer&logoColor=white" alt="Academic Email" />
  </a>
  <a href="mailto:mathMing66@outlook.com">
    <img src="https://img.shields.io/badge/Personal_Email-mathMing66%40outlook.com-0284c7?style=flat-square&logo=microsoftoutlook&logoColor=white" alt="Personal Email" />
  </a>
  <a href="https://github.com/mathMing">
    <img src="https://img.shields.io/badge/GitHub-%40mathMing-1e293b?style=flat-square&logo=github&logoColor=white" alt="GitHub" />
  </a>
  <a href="https://github.com/mathMing/mathMing/issues">
    <img src="https://img.shields.io/badge/Discussion-Open_an_Issue-0d9488?style=flat-square&logo=githubsponsors&logoColor=white" alt="Open a Discussion" />
  </a>
</div>

---

## Transmission / About Me

Hi, I am **Mingda Duan (`@mathMing`)** — a researcher and systems engineer working at the intersection of **trustworthy machine learning, multimodal foundation models, medical imaging, AI security, and edge AI deployment**.  
My work bridges rigorous algorithmic research with reproducible, resource-aware engineering systems — from clinical pipelines and GPU solvers to cross-platform developer tools and embedded hardware.

---

## Research & Engineering Pillars

| Pillar | Focus Areas | Core Methods & Tooling |
| :--- | :--- | :--- |
| **Medical Imaging & AI for Healthcare** | Volumetric segmentation, retinal foundation models, clinical screening workflows, 3D visualization | `MONAI`, `RETFound`, `SimpleITK`, `NiBabel`, `3D Slicer` |
| **Multimodal Learning, VLM & LLM** | Vision-language alignment, missing-modality robustness, hybrid RAG, efficient inference | `PyTorch`, `Transformers`, `vLLM`, `BGE`, `Qwen` |
| **AI Security & Network Diagnostics** | Adversarial robustness, trustworthy evaluation, leak/purity diagnostics, system security | `PyTorch`, `WebRTC / DoH`, `Wireshark`, `Kali`, `Burp Suite` |
| **Edge AI, Embedded & GPU Systems** | INT8 quantization, KPU/NPU compilation, sparse GPU solvers, real-time 3D digital twins | `CanMV / K230 (nncase)`, `CUDA / MXMACA`, `ONNX WASM`, `Three.js` |

---

## Featured Projects

### Core Research, Medical AI & Edge Systems

| Project | Domain | Key Highlights | Links |
| :--- | :--- | :--- | :--- |
| **[k230d-part-inspector](https://github.com/mathMing/k230d-part-inspector)** | Edge AI · 3D Digital Twin | Industrial visual inspection on **ATK-DNK230D (CanMV K230)** v6.0 — combines explainable geometry vision with 4 hot-swappable KPU INT8 models (`TriTask` 776 KB, `Uni16` 16-domain calibrated **96.05%**, `PatchCore v4`), plus browser **ONNX WASM** inference (**100.0% @ 51–62 ms**) and a **Three.js** 3D workbench. | [Repo](https://github.com/mathMing/k230d-part-inspector) · [Docs](https://github.com/mathMing/k230d-part-inspector/tree/main/docs) |
| **[AI4C](https://github.com/mathMing/AI4C)** | Medical AI · RETFound | **TongGuan ChengKang** (Smart City Graduate Competition · Healthcare Track) — eye-to-systemic chronic disease early screening built on **RETFound**, featuring DR 5-grade classification, Grad-CAM maps, SQLite follow-up, and a Plotly 3D urban health cockpit (`PyTorch` · `FastAPI` · `Streamlit`). | [Repo](https://github.com/mathMing/AI4C) · [v1.0.0](https://github.com/mathMing/AI4C/tags) |
| **[MedFlow](https://github.com/mathMing/MedFlow)** | Medical Imaging · MLOps | Unattended 2D/3D medical imaging experiment platform (`.nii.gz` CT/MRI, endoscopy, pathology, X-ray) with **PyTorch / MONAI** factory hooks, auto lesion-slice tri-color overlays, and **Feishu WebSocket** mobile remote control (`/gpu`, `/run`, `/stop`). | [Repo](https://github.com/mathMing/MedFlow) |
| **[EDA-MUXI](https://github.com/mathMing/EDA-MUXI)** | GPU Computing · EDA | 2026 China Graduate IC Contest · EDA Elite Challenge Track 7 — sparse matrix LU solver and 4-GPU 16-worker **SPICE acceleration** on MetaX GPUs (`CUDA / MXMACA`, V14 server benchmark **87.94 / 100**, `Apache-2.0`). | [Repo](https://github.com/mathMing/EDA-MUXI) |

### Open-Source Tools & Cross-Platform Apps

| Project | Domain | Key Highlights | Links |
| :--- | :--- | :--- | :--- |
| **[agent-quota-monitor](https://github.com/mathMing/agent-quota-monitor)** | AI DevTools · Desktop/CLI | Local-first, privacy-safe quota monitor for **macOS, Windows & Linux** (`MIT`) — tracks **19+ AI coding agents & API wallets** (Codex, Gemini CLI, DeepSeek, DSH, Hermes, Claude Code, etc.) with multi-account grouping, smart switching recommendations, system tray, and encrypted local SQLite storage. | [Repo](https://github.com/mathMing/agent-quota-monitor) · [v1.0.0](https://github.com/mathMing/agent-quota-monitor/tags) |
| **[colab-monitor](https://github.com/mathMing/colab-monitor)** | Compute Ops · Desktop/CLI | Cross-platform **Google Colab GPU/TPU** (`H100`, `A100`, `G4`, `L4`, `T4`, `V6E1`, `V5E1`) availability probe & grabber — pure-Python Colab REST + OAuth2 client, OS keyring storage, 24h hit-rate heatmap, and orphan-session cost guards. | [Repo](https://github.com/mathMing/colab-monitor) · [v1.0.0](https://github.com/mathMing/colab-monitor/tags) |
| **[PitchCraft](https://github.com/mathMing/PitchCraft)** | iOS · Acoustic AI & BLE | Native **Swift 6 / iOS 18+** acoustic physics puzzle (`MIT`) — sub-4-cent **vDSP YIN** pitch tracking, zero-allocation `AVAudioSourceNode` synth, real-time 3-voice counterpoint AI, and dual-protocol **ESP32-S3 BLE** ocarina companion. | [Repo](https://github.com/mathMing/PitchCraft) |

### Live Web Demos & Additional Research

| Project | Domain | Key Highlights | Links |
| :--- | :--- | :--- | :--- |
| **[raster-lab](https://github.com/mathMing/raster-lab)** | CV Lab · Local RAG | Interactive image-processing study lab (`MIT`) — zero-upload **OpenCV.js** side-by-side parameter experiments in the browser, plus local **BGE + Qwen** hybrid RAG with citation verification and round-based study planning. | [Live Demo](https://mathming.github.io/raster-lab/) · [Repo](https://github.com/mathMing/raster-lab) |
| **[net-pulse](https://github.com/mathMing/net-pulse)** | Network Diagnostics | Zero-backend static browser diagnostic suite — explainable 0–100 multi-source IP purity scoring, live RTT / Jitter / packet-loss stress charts, **WebRTC & triple-DoH DNS leak checks**, AI/streaming reachability, and Cloudflare edge speed testing. | [Live Demo](https://mathming.github.io/net-pulse/) · [Repo](https://github.com/mathMing/net-pulse) |

> **More Public Research & Prototypes:**
> **[MissShift](https://github.com/mathMing/MissShift)** *(imputation gain prediction under missingness-mechanism shift)* ·
> **[HKS930](https://github.com/mathMing/HKS930)** *(Octos-based ARC-Bench agent adapter)* ·
> **[Protenix-RNA](https://github.com/mathMing/Protenix-RNA)** *(protein & RNA structure prediction)*

### Recently Active Public Repositories

<!-- AUTO:RECENT_REPOS:START -->
| Repository | Language | Stars / Tag | Updated | Summary |
| :--- | :--- | :---: | :---: | :--- |
| **[net-pulse](https://github.com/mathMing/net-pulse)** · [Demo](https://mathming.github.io/net-pulse/) | `JavaScript` | ★ 0 | `2026-12-17` | Pure static web diagnostics for IP purity, network stability, WebRTC & DNS leak checks, service… |
| **[raster-lab](https://github.com/mathMing/raster-lab)** · [Demo](https://mathming.github.io/raster-lab/) | `Python` | ★ 0 | `2026-12-15` | 光栅实验室 · 通过图像对照实验、带出处的问答和分轮练习理解图像处理原理。OpenCV + BGE + Qwen. |
| **[k230d-part-inspector](https://github.com/mathMing/k230d-part-inspector)** | `Python` | ★ 0 | `2026-12-10` | 正点原子 K230D BOX 零件几何特征综合质检仪与本机可视化展示平台 |
| **[PitchCraft](https://github.com/mathMing/PitchCraft)** | `Swift` | ★ 0 | `2026-12-08` | Acoustic physics puzzle, real-time YIN pitch tracking, AI counterpoint, and ESP32-S3 BLE ocarina companion… |
| **[colab-monitor](https://github.com/mathMing/colab-monitor)** | `Python` | ★ 1 · `v1.0.0` | `2026-12-08` | Cross-platform desktop & web monitor for Google Colab GPU/TPU availability (macOS, Windows, Linux) |
| **[agent-quota-monitor](https://github.com/mathMing/agent-quota-monitor)** | `Python` | ★ 0 · `v1.0.0` | `2026-12-08` | Local-first multi-agent & multi-account AI quota monitor desktop app (Codex, Gemini CLI, DeepSeek, DSH… |

<sub>Auto-synced on `2026-12-27` (Asia/Shanghai) · public non-fork repositories only</sub>
<!-- AUTO:RECENT_REPOS:END -->

---

## Tech & Hardware Stack

| Layer | Technologies & Platforms |
| :--- | :--- |
| **Languages** | ![Python](https://img.shields.io/badge/Python-334155?style=flat-square&logo=python&logoColor=white) ![C/C++](https://img.shields.io/badge/C%2FC%2B%2B-334155?style=flat-square&logo=cplusplus&logoColor=white) ![Swift](https://img.shields.io/badge/Swift_6-334155?style=flat-square&logo=swift&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-334155?style=flat-square&logo=javascript&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-334155?style=flat-square&logo=typescript&logoColor=white) ![Shell](https://img.shields.io/badge/Shell-334155?style=flat-square&logo=gnubash&logoColor=white) ![LaTeX](https://img.shields.io/badge/LaTeX-334155?style=flat-square&logo=latex&logoColor=white) |
| **Deep Learning & Multimodal** | ![PyTorch](https://img.shields.io/badge/PyTorch-4f46e5?style=flat-square&logo=pytorch&logoColor=white) ![Hugging Face](https://img.shields.io/badge/Transformers-4f46e5?style=flat-square&logo=huggingface&logoColor=white) ![ONNX](https://img.shields.io/badge/ONNX_%2F_WASM-4f46e5?style=flat-square&logo=onnx&logoColor=white) ![OpenCV](https://img.shields.io/badge/OpenCV-4f46e5?style=flat-square&logo=opencv&logoColor=white) ![vLLM](https://img.shields.io/badge/vLLM-4f46e5?style=flat-square) ![FastAPI](https://img.shields.io/badge/FastAPI-4f46e5?style=flat-square&logo=fastapi&logoColor=white) |
| **Medical Imaging & SciComp** | ![MONAI](https://img.shields.io/badge/MONAI-0284c7?style=flat-square) ![SimpleITK](https://img.shields.io/badge/SimpleITK_%2F_NiBabel-0284c7?style=flat-square) ![3D Slicer](https://img.shields.io/badge/3D_Slicer-0284c7?style=flat-square) ![NumPy](https://img.shields.io/badge/NumPy_%2F_SciPy-0284c7?style=flat-square&logo=numpy&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-0284c7?style=flat-square&logo=scikitlearn&logoColor=white) |
| **Edge AI, GPU & Embedded** | ![CanMV K230](https://img.shields.io/badge/CanMV_K230_(nncase)-0f766e?style=flat-square) ![ESP32-S3](https://img.shields.io/badge/ESP32--S3_BLE-0f766e?style=flat-square) ![CUDA](https://img.shields.io/badge/CUDA_%2F_MXMACA-0f766e?style=flat-square&logo=nvidia&logoColor=white) ![TensorRT](https://img.shields.io/badge/TensorRT-0f766e?style=flat-square) ![Linux](https://img.shields.io/badge/Linux_%2F_WSL2-0f766e?style=flat-square&logo=linux&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-0f766e?style=flat-square&logo=docker&logoColor=white) |
| **AI & Cyber Security** | ![Adversarial Robustness](https://img.shields.io/badge/Adversarial_Robustness-475569?style=flat-square) ![Kali Linux](https://img.shields.io/badge/Kali_Linux-475569?style=flat-square&logo=kalilinux&logoColor=white) ![Wireshark](https://img.shields.io/badge/Wireshark-475569?style=flat-square&logo=wireshark&logoColor=white) ![Burp Suite](https://img.shields.io/badge/Burp_Suite-475569?style=flat-square) |
| **Frontend, Desktop & 3D Viz** | ![Three.js](https://img.shields.io/badge/Three.js_%2F_WebGL-1e293b?style=flat-square&logo=threedotjs&logoColor=white) ![Vue](https://img.shields.io/badge/Vue_3-1e293b?style=flat-square&logo=vuedotjs&logoColor=white) ![React](https://img.shields.io/badge/React-1e293b?style=flat-square&logo=react&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-1e293b?style=flat-square&logo=streamlit&logoColor=white) ![SwiftUI](https://img.shields.io/badge/SwiftUI_%2F_SpriteKit-1e293b?style=flat-square) |

---

## GitHub Activity & Contribution Snake

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/metrics-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/metrics-light.svg" />
    <img alt="Mingda Duan (@mathMing) GitHub Metrics" src="./assets/metrics-light.svg" width="840" />
  </picture>
</div>

<br />

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mathMing/mathMing/output/snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mathMing/mathMing/output/snake.svg" />
    <img alt="Mingda Duan (@mathMing) Contribution Snake" src="https://raw.githubusercontent.com/mathMing/mathMing/output/snake.svg" width="100%" />
  </picture>
</div>

---

## Publications, Patents & Honors

> *Publications, preprints, software copyrights, and competition awards will be listed here as they become publicly available.*

<!--
TEMPLATE — Uncomment when ready to publish:

### News
- **[YYYY.MM]** Milestone description (e.g., paper accepted / preprint released / competition award).

### Selected Publications & Preprints
- **Paper Title Here.** Authors (**Mingda Duan** et al.). *Venue / arXiv YYYY*. [[Paper](https://arxiv.org/abs/xxxx.xxxxx)] [[Code](https://github.com/mathMing/repo)]

### Patents & Honors
- **[YYYY]** Competition / Patent / Software Copyright Name — **Tier / Reg. No.**
-->

---

## Open to Collaboration & Contact

I welcome academic collaborations, paper reproduction exchanges, open-source engineering discussions, and R&D opportunities across **medical AI, VLM/LLM systems, AI security, and edge deployment**.

| Channel | Details / Link |
| :--- | :--- |
| **Academic Email** | [m320326102@sues.edu.cn](mailto:m320326102@sues.edu.cn) *(Preferred for research & academic correspondence)* |
| **Personal Email** | [mathMing66@outlook.com](mailto:mathMing66@outlook.com) *(Engineering, open-source & general inquiries)* |
| **GitHub** | [@mathMing](https://github.com/mathMing) · [Open an Issue / Discussion](https://github.com/mathMing/mathMing/issues) |
| **WeChat** | `Mingda Duan` *(Scan QR code below)* |
| **Xiaohongshu (rednote)** | `无敌大汤圆` · rednote ID: `42153621149` *(Scan QR code below)* |
| **Academic & Social Profiles** | Google Scholar · ORCID · Hugging Face · X · LinkedIn *(Links updating — see comment block below)* |

<div align="center">
  <table>
    <tr>
      <td align="center">
        <img src="./assets/qr_wechat.jpg" width="190" alt="WeChat QR Code (Mingda Duan)" /><br />
        <sub><strong>WeChat</strong> · Mingda Duan</sub>
      </td>
      <td align="center">
        <img src="./assets/qr_xiaohongshu.jpg" width="190" alt="Xiaohongshu / rednote QR Code (42153621149)" /><br />
        <sub><strong>rednote / 小红书</strong> · ID: 42153621149</sub>
      </td>
    </tr>
  </table>
</div>

<!--
TODO — Replace the URLs below when ready:

- Google Scholar: https://scholar.google.com/citations?user=YOUR_SCHOLAR_ID
- ORCID:          https://orcid.org/YOUR-ORCID-ID
- Hugging Face:   https://huggingface.co/YOUR_HF_HANDLE
- X (Twitter):    https://x.com/YOUR_X_HANDLE
- LinkedIn:       https://www.linkedin.com/in/YOUR_LINKEDIN_ID
-->
