# `mathMing` GitHub 主页配套配置与维护指南

本仓库采用 **Material 3 Expressive Bento** 卡片风格，基于 MIT 开源项目 [metawka/expressive-profile](https://github.com/metawka/expressive-profile)（已固定审核 commit SHA `39d5cb035365bea9b5069d798ab1bb201aa36c61`），由单一 GitHub Actions 工作流自动渲染并提交全套深浅色自适应 SVG 卡片。

---

## 1. 核心文件说明

- `profile.json`：主题色（`#4F6EF7`、`expressive` 配色方案）、头像形状（`cookie12`）、简介、分组技术栈、6 个精选公开项目卡片与底部按钮配置。
- `.github/workflows/expressive-profile.yml`：每 6 小时自动运行一次（`17 */6 * * *`），同时支持在 `Actions` 页手动触发，或在修改 `profile.json` / `scripts/append_footer.py` 后自动重跑。
- `scripts/append_footer.py`：在渲染完 Bento 卡片后，自动在 `README.md` 底部追加精简的 `简体中文版` 入口、双邮箱、额外公开项目链接与折叠式微信/小红书二维码。
- `README_zh.md`：保留完整简体中文版说明（包含全部项目、研究方向与二维码）。
- `assets/qr_wechat.jpg` & `assets/qr_xiaohongshu.jpg`：受保留的二维码图片（`render.mjs` 只清理未使用的 `.svg`，不会删除 `.jpg`）。

---

## 2. 可选配置

- **计入私有仓库贡献数与语言占比**：默认 `GITHUB_TOKEN` 仅统计公开数据。若希望将近一年总贡献数（如含私有仓库的提交总数）同步到卡片，请在仓库 **Settings → Secrets and variables → Actions** 中添加名为 `METRICS_TOKEN` 的 Secret（需要 `read:user` + `repo` 权限的 PAT）。
- **替换右侧 6 个置顶仓库（Customize your pins）**：GitHub API 不支持写入个人置顶仓库，建议在 `https://github.com/mathMing` 手动替换为与 Bento 卡片一致的 6 个公开原创项目：`k230d-part-inspector`、`AI4C`、`agent-quota-monitor`、`colab-monitor`、`PitchCraft`、`raster-lab`。
- **调整风格或项目**：直接编辑 `profile.json` 推送到 `main`，Actions 会自动重绘全部浅/深色 SVG。
