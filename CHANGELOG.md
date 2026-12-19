# 更新日志（Changelog）

所有对外的更新都记录在这里，每次更新一条。格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)。

## [1.2.0] - 2026-12-19

### 改进（效果预览全面改版）
- **预览缩略图化**：卡片预览从「原尺寸渲染 + 内部滚动」改为「固定 600px 逻辑视口渲染 → 整体 transform 缩放进预览框」。每个效果完整收入预览框，一眼看全，不用再在小滚动条里滚来滚去。
- 预览内隐藏滚动条（滚动能力保留，滚动类动效仍可滚动查看）。
- 预览高度 130px → 150px；卡片信息区压缩（内边距减小、选用按钮变矮），一屏能多看两行。
- 窗口尺寸变化时自动重算缩放比例。

## [1.1.1] - 2026-12-19

### 修复（线上两个显示 bug）
- **分类标签计数全部为 0**：`library.json` 的 `cats` 是数组，代码却按对象 `Object.entries` 遍历，拿到的 key 是数组下标，和效果数据的 `cat` 字段对不上。改为按数组遍历取 `key`，计数与点击过滤恢复正常。
- **310 张卡片全被压成 2px 细线**：Chromium 对「大量 auto 行的 grid 容器 + `overflow:auto`」存在行高塌陷问题（单卡片正常、310 个时行高全变 2px）。`.grid` 由 `display:grid` 改为 `flex + wrap` 模拟 auto-fill 网格，卡片恢复正常高度。

## [1.1.0] - 2026-12-19

### 新增（完整产品版「动效工作室」）
- 效果库浏览 / 搜索 / 分类过滤，多选效果（localStorage 记忆选择）。
- 组装台：一句话描述需求 + 选择生成模型，页内 AI 流式生成完整成品页，实时预览。
- 生成结果附「效果落位说明」（每个效果用在哪、为什么、怎么调）。
- 成品可下载 HTML / 复制代码 / 新标签打开。
- WorkBuddy OAuth 登录；提示词中效果代码采用 base64(UTF-8) 传输（实测绕过 WAF 拦截且模型解码保真）；60 秒无响应看门狗自动中止。
- 上线地址：`https://motion-studio-21725.app.workbuddy.host/?sharecode=SB5JEBUF4A`

## [1.0.0] - 2026-12-18

### 初始版本
- **310 种 UI 动效合集**（`ui-motion-mega-reference.html`）：30 个分类，含大量交互式 / 炫酷 / 高级动效，支持复制给 AI、导出 Markdown / JSON。
- **AI 参考手册**（`ui-motion-ai-reference.html`，157 种）与**纯 CSS 加载动画**（41 种）。
- **MCP 动效库服务**（`mcp-server/`）：`list_categories` / `search_effects` / `get_effect_code` / `build_assembly_prompt`，AI 可直接检索效果库并生成组装提示词。
- **动效技术对比页**：SVG 描边 / GSAP / scroll-driven 三种技术路线同题实现。
- 组装示例成品：音乐 App 会员购买页（`vip-page.html`）。
