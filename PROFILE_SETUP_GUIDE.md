# `mathMing` GitHub 主页配套配置与上线指南

本仓库是你的个人 GitHub Profile 特殊仓库（`mathMing/mathMing`），其中 `README.md`（英文主版）和 `README_zh.md`（简体中文版）会自动展示在 `https://github.com/mathMing` 首页顶部。

---

## 1. GitHub 左侧 Profile 栏配置建议

登录 GitHub 后，进入 **Settings -> Public profile**（或直接在个人主页点击 **Edit profile**），按以下建议填写左侧栏（均遵循轻量隐私原则，不包含具体学校名称）：

- **Name（显示名称）**：
  `mathMing (Tyanyuan)`
- **Bio（个人简介，限 160 字符以内，建议二选一）**：
  - *英文版（推荐，最简洁）*：
    `Researcher & Systems Engineer | Medical Imaging, VLM/LLM, AI Security & Edge AI Deployment.`
  - *中英混合版*：
    `AI Researcher & Engineer · 医学影像 / VLM & LLM / AI 安全 / 端侧嵌入式部署`
- **Status（状态徽章）**：
  `🔬 Exploring Trustworthy, Multimodal & Edge AI`
- **Location（可选）**：
  `Shanghai, China`（若希望完全隐去城市可留空）
- **Website / Social Accounts（左侧最多 4 个外链）**：
  建议按优先级填入已启用的渠道：
  1. `https://scholar.google.com/citations?user=YOUR_SCHOLAR_ID`（Google Scholar）
  2. `https://huggingface.co/YOUR_HF_HANDLE`（Hugging Face）
  3. `https://orcid.org/YOUR-ORCID-ID`（ORCID）
  4. `https://x.com/YOUR_X_HANDLE` 或 LinkedIn

---

## 2. Pinned 仓库挑选与排序策略（Customize your pins）

GitHub 个人主页右侧支持置顶最多 **6 个仓库**。建议等你准备公开仓库时，按**「工程深度 -> 研究方向覆盖 -> 工具/复现」**的顺序排版：

| 置顶位 | 建议放置的仓库类型 | 作用 |
| :---: | :--- | :--- |
| **#1** | **代表性全栈/端侧系统**（如端侧视觉质检 + 3D 数字孪生等） | 第一眼证明工程落地与完整系统能力 |
| **#2** | **医学影像分析研究/工具仓库** | 对应研究方向 1，展示 MONAI / 3D 分割等能力 |
| **#3** | **多模态 / VLM / LLM 微调或推理项目** | 对应研究方向 2，体现前沿模型与推理框架实践 |
| **#4** | **AI 安全 / 网络安全评测或工具仓库** | 对应研究方向 3，展示鲁棒性与安全工程能力 |
| **#5～#6** | **轻量脚手架 / 论文复现合集 / 个人科研主页源码** | 体现代码规范、可复现性与开源积累 |

### 推荐仓库 Topic 标签库（提升检索曝光）
在各个公开仓库的右上角 **About -> Topics** 中统一挂载以下规范标签：
- 医学影像：`medical-imaging`, `monai`, `3d-segmentation`, `ai-for-healthcare`
- 多模态与大模型：`multimodal`, `vlm`, `llm`, `pytorch`, `vllm`
- AI 与网络安全：`ai-security`, `adversarial-robustness`, `cybersecurity`
- 端侧与嵌入式：`edge-ai`, `embedded-vision`, `quantization`, `int8`, `digital-twin`, `threejs`

---

## 3. 推送到 GitHub 上线步骤

### 第一步：在 GitHub 创建同名仓库
1. 打开 `https://github.com/new`
2. **Repository name** 必须严格填写：`mathMing`（GitHub 会提示 *"You found a secret! mathMing/mathMing is a special repository..."*）
3. 选择 **Public**，不要勾选额外初始化 README（本目录已为你生成完整文件）。

### 第二步：重新验证 GitHub 登录或代理（如本机网络受阻）
此前检测到本机 GitHub CLI keyring token 已失效且默认直连握手超时。推送前请在终端确认代理或重新登录：

```powershell
# 1. 如使用本地代理（端口 7897），确认代理软件已开启
# 2. 刷新 GitHub CLI 认证（会打开浏览器授权）
gh auth refresh -h github.com
```

### 第三步：初始化并推送 `x:\mathMing`

```powershell
cd x:\mathMing
git init -b main
git add .
git commit -m "feat(profile): initialize bilingual academic-engineering GitHub profile"
git remote add origin https://github.com/mathMing/mathMing.git
git push -u origin main
```

---

## 4. 启用 GitHub Actions 自托管统计图

本仓库已内置 `.github/workflows/profile-metrics.yml`，每周日自动更新 `assets/metrics-light.svg` 和 `assets/metrics-dark.svg`，**不依赖易限流/失效的第三方公共 Vercel 接口**。

1. 推送成功后，进入 GitHub 仓库的 **Actions** 标签页。
2. 允许工作流写入权限：在 **Settings -> Actions -> General -> Workflow permissions** 中确认已选 **Read and write permissions**。
3. 在左侧选择 **Update Profile Metrics**，点击右侧 **Run workflow** 手动触发首次生成。
4. *(可选)* 如果希望统计图包含你的**私有仓库提交数与语言分布**，可在 **Settings -> Secrets and variables -> Actions** 新建名为 `METRICS_TOKEN` 的 Secret（填入拥有 `read:user` 和 `repo` 权限的 Personal Access Token）。未配置时工作流会自动回退使用默认 `github.token` 统计公开数据。

---

## 5. 待补充 TODO 清单

当前已严格按你的要求将**项目成果、论文专利、荣誉竞赛**保持干净留白（无任何虚构条目），同时所有未提供具体 ID 的外部账号均已在 `README.md` 与 `README_zh.md` 底部预埋好 HTML 注释模板。后续你只需按需逐项解锁：

- [x] **微信与小红书二维码**：已放入 `assets/qr_wechat.jpg` 与 `assets/qr_xiaohongshu.jpg` 并直接展示在双语主页中。
- [ ] **学术主页链接**：补充 Google Scholar、ORCID、Hugging Face 地址，取消 `README.md` / `README_zh.md` 底部对应注释并加入表格或徽章栏。
- [ ] **其他社交账号**：按需补充 X (Twitter)、LinkedIn，以及可选的 QQ / 微信公众号信息。
- [ ] **代表性项目**：当仓库整理妥当后，取消 `Featured Projects / 代表性项目` 下的表格注释，填入仓库名、亮点与实测指标。
- [ ] **论文、软著与动态**：随成果公开取消 `Publications, Patents & News / 学术成果与动态` 下的注释即可。
- [ ] **荣誉竞赛**：取消 `Background & Honors / 背景与荣誉竞赛` 下的列表注释，填入获奖年份与等级。
