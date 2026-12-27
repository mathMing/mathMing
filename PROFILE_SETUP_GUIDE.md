# `mathMing` GitHub 主页配套配置与维护指南

本仓库是个人 GitHub Profile 特殊仓库（`mathMing/mathMing`），`README.md`（英文主版）和 `README_zh.md`（简体中文版）会展示在 `https://github.com/mathMing` 首页顶部。

---

## 1. 启用自托管统计图与 Snake 贡献蛇动画

本仓库包含三个自托管 GitHub Actions 工作流（均无需第三方统计服务，且已显式声明 `permissions: contents: write`）：
- `.github/workflows/update-profile.yml`（每日 `04:17 UTC` 运行 `scripts/update_profile.py`，自动同步主图 `neural-pulse-lattice.svg` 中的 `public repos` / `contrib/yr` / 版本时间戳，并更新双语 README 中的「最近活跃公开仓库」表格）
- `.github/workflows/profile-metrics.yml`（每周日 `02:00 UTC` 自动刷新 `assets/metrics-light.svg` 与 `assets/metrics-dark.svg`）
- `.github/workflows/snake.yml`（每日 `06:23 UTC` 及推送 `main` 时通过 `Platane/snk/svg-only@v3` 生成深浅色贡献蛇 SVG 到独立的 `output` 分支）

若 `git push` 提示缺少 `workflow` 权限，请在终端执行一次授权刷新后推送：

```powershell
gh auth refresh -h github.com -s workflow
git -C X:\mathMing push origin main
```

推送后，进入 **Settings -> Actions -> General -> Workflow permissions** 确认已勾选 **Read and write permissions**，然后在 **Actions** 页面手动触发一次 **Update Profile Metrics** 和 **Generate Snake** 即可生成全部动态图片。

*(可选)* 若希望统计图计入私有仓库提交数，可在 **Settings -> Secrets and variables -> Actions** 添加 `METRICS_TOKEN`（含 `read:user` 和 `repo` 权限的 PAT）。

---

## 2. 推荐置顶仓库（Customize your pins，共 6 个）

GitHub API 暂不支持直接修改用户置顶仓库，建议在 `https://github.com/mathMing` 点击 **Customize your pins** 替换为以下 6 个公开原创仓库（移除空仓库 `GOSIM` 与 fork 仓库 `gpustack`）：

1. **`k230d-part-inspector`** — 端侧 K230D 视觉质检 + INT8 模型 + Web ONNX WASM & Three.js 3D 工作台
2. **`AI4C`** — RETFound 视网膜基础模型慢病早筛与城市健康管理平台（`v1.0.0`）
3. **`agent-quota-monitor`** — 本地优先 19+ AI Coding Agent 与多账号配额监控桌面端/CLI（`v1.0.0`）
4. **`colab-monitor`** — 跨平台 Google Colab GPU/TPU 算力余量监控与抢占工具（`v1.0.0`）
5. **`PitchCraft`** — Swift 6 / iOS 18+ 实时 YIN 音高声学谜题、端侧 AI 对位与 ESP32-S3 BLE 伴侣
6. **`raster-lab`** — 在线 OpenCV.js 图像处理实验 + BGE/Qwen 本地 RAG（含 GitHub Pages 在线体验）

---

## 3. 已配置资料与后续可选待办

- [x] **Hero 模板**：采用 `Neural Pulse Lattice` 动态纯 SVG 面板（`Mingda Duan`）
- [x] **代表性项目**：按三层分组展示 9 个精选公开原创项目 + 3 个公开研究链接
- [x] **微信与小红书二维码**：保留 `assets/qr_wechat.jpg` 与 `assets/qr_xiaohongshu.jpg`
- [ ] **推送 Actions Workflow**：执行 `gh auth refresh -h github.com -s workflow && git -C X:\mathMing push origin main`
- [ ] **手动更新 Pins**：按第 2 节替换右侧 6 个置顶仓库
- [ ] **补充学术主页与社交外链**：准备好 Google Scholar / ORCID / Hugging Face / X / LinkedIn 链接后取消 README 底部注释
- [ ] **补充论文、软著与荣誉**：随公开进度取消 README 中对应 HTML 注释模板
