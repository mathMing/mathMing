<div align="right">
  <a href="./README.md">English</a> · <strong>简体中文</strong>
</div>

<br />

<div align="center">
  <img src="./assets/neural-pulse-lattice.svg" alt="Mingda Duan (@mathMing) — Neural Pulse Lattice" width="100%" />
</div>

<br />

<div align="center">
  <a href="mailto:m320326102@sues.edu.cn">
    <img src="https://img.shields.io/badge/学术邮箱-m320326102%40sues.edu.cn-4f46e5?style=flat-square&logo=minutemailer&logoColor=white" alt="学术邮箱" />
  </a>
  <a href="mailto:mathMing66@outlook.com">
    <img src="https://img.shields.io/badge/个人邮箱-mathMing66%40outlook.com-0284c7?style=flat-square&logo=microsoftoutlook&logoColor=white" alt="个人邮箱" />
  </a>
  <a href="https://github.com/mathMing">
    <img src="https://img.shields.io/badge/GitHub-%40mathMing-1e293b?style=flat-square&logo=github&logoColor=white" alt="GitHub" />
  </a>
  <a href="https://github.com/mathMing/mathMing/issues">
    <img src="https://img.shields.io/badge/交流反馈-提交_Issue-0d9488?style=flat-square&logo=githubsponsors&logoColor=white" alt="交流反馈" />
  </a>
</div>

---

## 个人简介

你好，我是 **Mingda Duan（`@mathMing`）**，聚焦于**可信机器学习、多模态基础模型、医学影像分析、AI 安全与端侧 AI 工程落地**的交叉研究与系统开发。  
我的工作致力于打通**严谨的算法研究**与**可复现、资源受限可部署的工程系统**，覆盖从临床流水线、GPU 稀疏求解器到跨平台开发者工具与嵌入式硬件的完整闭环。

---

## 主要研究与工程方向

| 方向 | 关注重点 | 核心方法与工具链 |
| :--- | :--- | :--- |
| **医学影像分析与智慧医疗** | 三维医学图像分割、视网膜基础模型早筛、临床 AI 流水线与三维可视化 | `MONAI`, `RETFound`, `SimpleITK`, `NiBabel`, `3D Slicer` |
| **多模态学习与 VLM / LLM** | 视觉-语言跨模态对齐、缺失模态鲁棒性、混合检索 RAG 与高效推理 | `PyTorch`, `Transformers`, `vLLM`, `BGE`, `Qwen` |
| **AI 安全与网络诊断** | 模型对抗鲁棒性、可信评估、泄露与纯净度诊断、系统及网络安全分析 | `PyTorch`, `WebRTC / DoH`, `Wireshark`, `Kali`, `Burp Suite` |
| **端侧智能、嵌入式与 GPU 系统** | INT8 量化、NPU/KPU 编译、GPU 稀疏矩阵求解与实时 3D 数字孪生 | `CanMV / K230 (nncase)`, `CUDA / MXMACA`, `ONNX WASM`, `Three.js` |

---

## 代表性项目

### 核心研究、医学 AI 与端侧系统

| 项目名称 | 所属方向 | 核心亮点与实测指标 | 链接 |
| :--- | :--- | :--- | :--- |
| **[k230d-part-inspector](https://github.com/mathMing/k230d-part-inspector)** | 端侧 AI · 3D 数字孪生 | 正点原子 **DNK230D（CanMV K230）** 零件几何特征与 AI 综合质检仪 v6.0；融合可解释几何视觉与 KPU INT8 四模型热切换（`TriTask` 776 KB、`Uni16` 16 域分域校准 **96.05%**、`PatchCore v4`），内置浏览器端 **ONNX WASM** 实时推理（**100.0% @ 51–62 ms**）与 **Three.js** 3D 工业工作台。 | [源码](https://github.com/mathMing/k230d-part-inspector) · [文档](https://github.com/mathMing/k230d-part-inspector/tree/main/docs) |
| **[AI4C](https://github.com/mathMing/AI4C)** | 医学影像 · RETFound | **瞳观城康**（研究生智慧城市比赛·智慧医疗赛道）— 基于视网膜基础模型 **RETFound** 构建眼底—全身慢病早筛与城市健康管理平台，支持 DR 5 级分级、Grad-CAM 热力图、SQLite 随访及 Plotly 3D 城市驾驶舱（`PyTorch` · `FastAPI` · `Streamlit`）。 | [源码](https://github.com/mathMing/AI4C) · [v1.0.0](https://github.com/mathMing/AI4C/tags) |
| **[MedFlow](https://github.com/mathMing/MedFlow)** | 医学影像 · 实验流水线 | 面向 2D/3D 医学影像（CT/MRI `.nii.gz`、内窥镜、病理、X 光）科研的无人值守实验平台；支持 **PyTorch / MONAI** 工厂接口、3D 最大病灶截面三色对比图自动导出，以及**飞书 WebSocket 长连接**移动端远程管控（`/gpu`、`/run`、`/stop`）。 | [源码](https://github.com/mathMing/MedFlow) |
| **[EDA-MUXI](https://github.com/mathMing/EDA-MUXI)** | GPU 计算 · EDA | 2026 中国研究生创芯大赛·EDA 精英挑战赛赛题七（国家集成电路设计自动化技术创新中心与沐曦命题）— 基于沐曦 GPU 的稀疏矩阵求解与 4-GPU 16-Worker **SPICE 加速**（`CUDA / MXMACA`，V14 服务器实测 **87.94 / 100**，`Apache-2.0`）。 | [源码](https://github.com/mathMing/EDA-MUXI) |

### 开源工具与跨平台应用

| 项目名称 | 所属方向 | 核心亮点 | 链接 |
| :--- | :--- | :--- | :--- |
| **[agent-quota-monitor](https://github.com/mathMing/agent-quota-monitor)** | AI 开发工具 · 跨平台 | 本地优先、隐私安全的 **macOS / Windows / Linux** 桌面端、系统托盘与 CLI（`MIT`）— 统一监控 **19+ AI Coding Agent 与 API 钱包配额**（Codex、Gemini CLI、DeepSeek、DSH、Hermes、Claude Code 等），支持同平台多账号分组、智能推荐切换与本地 SQLite 脱敏存储。 | [源码](https://github.com/mathMing/agent-quota-monitor) · [v1.0.0](https://github.com/mathMing/agent-quota-monitor/tags) |
| **[colab-monitor](https://github.com/mathMing/colab-monitor)** | 算力监控 · 跨平台 | 三端 **Google Colab GPU/TPU**（`H100` / `A100` / `G4` / `L4` / `T4` / `V6E1` / `V5E1`）余量探测与抢占桌面软件 — 内嵌纯 Python Colab REST + OAuth2 客户端、系统钥匙串凭证存储、24h 历史命中率热力图与孤儿实例防扣费保护。 | [源码](https://github.com/mathMing/colab-monitor) · [v1.0.0](https://github.com/mathMing/colab-monitor/tags) |
| **[PitchCraft](https://github.com/mathMing/PitchCraft)** | iOS · 声学 AI 与蓝牙硬件 | **声波迷城** — 原生 **Swift 6 / iOS 18+** 声学物理谜题应用（`MIT`），集成 `Accelerate/vDSP` 亚 4 音分 YIN 音高追踪、零分配 `AVAudioSourceNode` 合成器、端侧三声部对位法 AI，以及兼容 Apple BLE MIDI 与 8 字节校验协议的 **ESP32-S3 BLE** 陶笛伴侣。 | [源码](https://github.com/mathMing/PitchCraft) |

### 在线 Demo 与其他公开研究

| 项目名称 | 所属方向 | 核心亮点 | 链接 |
| :--- | :--- | :--- | :--- |
| **[raster-lab](https://github.com/mathMing/raster-lab)** | 图像处理教学 · 本地 RAG | **光栅实验室**（`MIT`）— 浏览器内基于 **OpenCV.js** 零上传进行三组单变量对照实验；Python 完整模式支持 **BGE + Qwen** 混合检索、带出处逐项核对问答与分轮复习规划。 | [在线体验](https://mathming.github.io/raster-lab/) · [源码](https://github.com/mathMing/raster-lab) |
| **[net-pulse](https://github.com/mathMing/net-pulse)** | 网络诊断 · 纯静态应用 | 零后端浏览器端网络诊断面板 — 聚合多源 IP 画像给出可解释 0–100 纯净度评分，支持实时 RTT / Jitter / 丢包压测、**WebRTC 与三方 DoH DNS 泄露检测**、AI/流媒体可达性及 Cloudflare 边缘测速。 | [在线体验](https://mathming.github.io/net-pulse/) · [源码](https://github.com/mathMing/net-pulse) |

> **更多公开研究与原型：**
> **[MissShift](https://github.com/mathMing/MissShift)** *（缺失机制泛化下的补全收益预测）* ·
> **[HKS930](https://github.com/mathMing/HKS930)** *（基于 Octos 的 ARC-Bench 智能体适配器）* ·
> **[Protenix-RNA](https://github.com/mathMing/Protenix-RNA)** *（蛋白质与 RNA 结构预测）*

### 最近活跃公开仓库

<!-- AUTO:RECENT_REPOS:START -->
| 仓库 | 语言 | Star / 版本 | 最近更新 | 简介 |
| :--- | :--- | :---: | :---: | :--- |
| **[net-pulse](https://github.com/mathMing/net-pulse)** · [在线](https://mathming.github.io/net-pulse/) | `JavaScript` | ★ 0 | `2026-12-17` | Pure static web diagnostics for IP purity, network stability, WebRTC & DNS leak checks, service… |
| **[raster-lab](https://github.com/mathMing/raster-lab)** · [在线](https://mathming.github.io/raster-lab/) | `Python` | ★ 0 | `2026-12-15` | 光栅实验室 · 通过图像对照实验、带出处的问答和分轮练习理解图像处理原理。OpenCV + BGE + Qwen. |
| **[k230d-part-inspector](https://github.com/mathMing/k230d-part-inspector)** | `Python` | ★ 0 | `2026-12-10` | 正点原子 K230D BOX 零件几何特征综合质检仪与本机可视化展示平台 |
| **[PitchCraft](https://github.com/mathMing/PitchCraft)** | `Swift` | ★ 0 | `2026-12-08` | Acoustic physics puzzle, real-time YIN pitch tracking, AI counterpoint, and ESP32-S3 BLE ocarina companion… |
| **[colab-monitor](https://github.com/mathMing/colab-monitor)** | `Python` | ★ 1 · `v1.0.0` | `2026-12-08` | Cross-platform desktop & web monitor for Google Colab GPU/TPU availability (macOS, Windows, Linux) |
| **[agent-quota-monitor](https://github.com/mathMing/agent-quota-monitor)** | `Python` | ★ 0 · `v1.0.0` | `2026-12-08` | Local-first multi-agent & multi-account AI quota monitor desktop app (Codex, Gemini CLI, DeepSeek, DSH… |

<sub>自动同步于 `2026-12-27`（Asia/Shanghai）· 仅统计公开非 fork 原创仓库</sub>
<!-- AUTO:RECENT_REPOS:END -->

---

## 技术栈与软硬件平台

| 技术分层 | 工具、框架与硬件平台 |
| :--- | :--- |
| **编程语言** | ![Python](https://img.shields.io/badge/Python-334155?style=flat-square&logo=python&logoColor=white) ![C/C++](https://img.shields.io/badge/C%2FC%2B%2B-334155?style=flat-square&logo=cplusplus&logoColor=white) ![Swift](https://img.shields.io/badge/Swift_6-334155?style=flat-square&logo=swift&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-334155?style=flat-square&logo=javascript&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-334155?style=flat-square&logo=typescript&logoColor=white) ![Shell](https://img.shields.io/badge/Shell-334155?style=flat-square&logo=gnubash&logoColor=white) ![LaTeX](https://img.shields.io/badge/LaTeX-334155?style=flat-square&logo=latex&logoColor=white) |
| **深度学习与多模态** | ![PyTorch](https://img.shields.io/badge/PyTorch-4f46e5?style=flat-square&logo=pytorch&logoColor=white) ![Hugging Face](https://img.shields.io/badge/Transformers-4f46e5?style=flat-square&logo=huggingface&logoColor=white) ![ONNX](https://img.shields.io/badge/ONNX_%2F_WASM-4f46e5?style=flat-square&logo=onnx&logoColor=white) ![OpenCV](https://img.shields.io/badge/OpenCV-4f46e5?style=flat-square&logo=opencv&logoColor=white) ![vLLM](https://img.shields.io/badge/vLLM-4f46e5?style=flat-square) ![FastAPI](https://img.shields.io/badge/FastAPI-4f46e5?style=flat-square&logo=fastapi&logoColor=white) |
| **医学影像与科学计算** | ![MONAI](https://img.shields.io/badge/MONAI-0284c7?style=flat-square) ![SimpleITK](https://img.shields.io/badge/SimpleITK_%2F_NiBabel-0284c7?style=flat-square) ![3D Slicer](https://img.shields.io/badge/3D_Slicer-0284c7?style=flat-square) ![NumPy](https://img.shields.io/badge/NumPy_%2F_SciPy-0284c7?style=flat-square&logo=numpy&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-0284c7?style=flat-square&logo=scikitlearn&logoColor=white) |
| **端侧智能、GPU 与嵌入式** | ![CanMV K230](https://img.shields.io/badge/CanMV_K230_(nncase)-0f766e?style=flat-square) ![ESP32-S3](https://img.shields.io/badge/ESP32--S3_BLE-0f766e?style=flat-square) ![CUDA](https://img.shields.io/badge/CUDA_%2F_MXMACA-0f766e?style=flat-square&logo=nvidia&logoColor=white) ![TensorRT](https://img.shields.io/badge/TensorRT-0f766e?style=flat-square) ![Linux](https://img.shields.io/badge/Linux_%2F_WSL2-0f766e?style=flat-square&logo=linux&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-0f766e?style=flat-square&logo=docker&logoColor=white) |
| **AI 安全与网络安全** | ![Adversarial Robustness](https://img.shields.io/badge/Adversarial_Robustness-475569?style=flat-square) ![Kali Linux](https://img.shields.io/badge/Kali_Linux-475569?style=flat-square&logo=kalilinux&logoColor=white) ![Wireshark](https://img.shields.io/badge/Wireshark-475569?style=flat-square&logo=wireshark&logoColor=white) ![Burp Suite](https://img.shields.io/badge/Burp_Suite-475569?style=flat-square) |
| **前端、桌面端与三维可视化** | ![Three.js](https://img.shields.io/badge/Three.js_%2F_WebGL-1e293b?style=flat-square&logo=threedotjs&logoColor=white) ![Vue](https://img.shields.io/badge/Vue_3-1e293b?style=flat-square&logo=vuedotjs&logoColor=white) ![React](https://img.shields.io/badge/React-1e293b?style=flat-square&logo=react&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-1e293b?style=flat-square&logo=streamlit&logoColor=white) ![SwiftUI](https://img.shields.io/badge/SwiftUI_%2F_SpriteKit-1e293b?style=flat-square) |

---

## GitHub 活跃度统计与贡献蛇动画

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/metrics-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/metrics-light.svg" />
    <img alt="Mingda Duan (@mathMing) GitHub 统计概览" src="./assets/metrics-light.svg" width="840" />
  </picture>
</div>

<br />

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mathMing/mathMing/output/snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mathMing/mathMing/output/snake.svg" />
    <img alt="Mingda Duan (@mathMing) 贡献蛇动画" src="https://raw.githubusercontent.com/mathMing/mathMing/output/snake.svg" width="100%" />
  </picture>
</div>

---

## 学术成果与荣誉动态

> *论文、预印本、专利/软件著作权及竞赛获奖记录将随公开进度陆续更新。*

<!--
模板 — 准备公开时取消注释并按需替换：

### 近期动态
- **[YYYY.MM]** 里程碑进展描述（如论文录用 / 预印本发布 / 竞赛获奖）。

### 论文与预印本
- **论文标题。** 作者列表（**Mingda Duan** 等）. *会议/期刊或 arXiv YYYY*. [[Paper](https://arxiv.org/abs/xxxx.xxxxx)] [[Code](https://github.com/mathMing/repo)]

### 专利、软著与荣誉
- **[YYYY]** 竞赛 / 专利 / 软著名称 — **奖项等级 / 登记号**
-->

---

## 开放合作与联系方式

非常欢迎围绕**医学影像 AI、VLM/LLM 多模态系统、AI 安全与端侧嵌入式部署**开展学术合作、论文复现交流、开源共建以及研发机会沟通。

| 联系渠道 | 账号 / 说明 |
| :--- | :--- |
| **学术邮箱** | [m320326102@sues.edu.cn](mailto:m320326102@sues.edu.cn) *（科研合作与学术联系优先）* |
| **个人邮箱** | [mathMing66@outlook.com](mailto:mathMing66@outlook.com) *（工程交流、开源协作与日常联系）* |
| **GitHub** | [@mathMing](https://github.com/mathMing) · [通过 Issue 留言交流](https://github.com/mathMing/mathMing/issues) |
| **微信** | `Mingda Duan` *（扫下方二维码添加好友）* |
| **小红书 (rednote)** | `无敌大汤圆` · 小红书号：`42153621149` *（扫下方二维码关注）* |
| **学术与国际社区** | Google Scholar · ORCID · Hugging Face · X · LinkedIn *（链接补充中，见下方注释模板）* |

<div align="center">
  <table>
    <tr>
      <td align="center">
        <img src="./assets/qr_wechat.jpg" width="190" alt="微信二维码（Mingda Duan）" /><br />
        <sub><strong>微信 WeChat</strong> · Mingda Duan</sub>
      </td>
      <td align="center">
        <img src="./assets/qr_xiaohongshu.jpg" width="190" alt="小红书二维码（无敌大汤圆 · 42153621149）" /><br />
        <sub><strong>小红书 / rednote</strong> · ID: 42153621149</sub>
      </td>
    </tr>
  </table>
</div>

<!--
TODO — 准备好具体账号链接后按需替换：

- Google Scholar: https://scholar.google.com/citations?user=YOUR_SCHOLAR_ID
- ORCID:          https://orcid.org/YOUR-ORCID-ID
- Hugging Face:   https://huggingface.co/YOUR_HF_HANDLE
- X (Twitter):    https://x.com/YOUR_X_HANDLE
- LinkedIn:       https://www.linkedin.com/in/YOUR_LINKEDIN_ID
-->
