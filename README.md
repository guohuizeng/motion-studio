# Motion Studio · 动效工作室 🐝

310 种网页 UI 动效资源库 + AI 组装引擎：在效果库里挑选动效 → 一句话描述想要的页面 → AI 把选中的动效组装成一个可直接运行的完整单文件 HTML。

## 在线地址

- **动效工作室（完整产品版）**：https://motion-studio-21725.app.workbuddy.host/?sharecode=SB5JEBUF4A
  （WorkBuddy 登录 → 挑效果 → 填需求 → 页内 AI 流式生成 → 预览 / 下载 / 复制）

## 功能一览

| 模块 | 说明 |
| --- | --- |
| 效果库 | 310 种动效，30 个分类（按钮 / 弹窗 / 加载 / 卡片 / 粒子 / 3D / 光标 / 滚动 / 文字特效 / Canvas / 物理 / UX 微交互…），搜索 + 分类过滤 |
| 组装台 | 多选效果（localStorage 记忆），提示词体积预估与超限提醒 |
| AI 生成 | 页内调用大模型流式生成成品页；效果代码 base64 传输（防 WAF 误拦）；60s 无响应看门狗；生成后附「效果落位说明」 |
| MCP 服务 | `mcp-server/`：把整个效果库暴露为 MCP 工具，AI 可直接检索与取码 |

## 目录结构

```
motion-studio/          # 动效工作室（线上产品，纯静态单页）
  index.html            # 应用主体（效果库 + 组装台 + AI 生成）
  library.json          # 310 条效果数据（由构建脚本导出）
mcp-server/             # MCP stdio 服务（list_categories / search_effects / get_effect_code / build_assembly_prompt）
build_mega_reference.py # 总构建脚本：合并技能片段 + 扩展项 → ui-motion-mega-reference.html
cool_items.py           # 炫酷扩展片段源（第 8~22 类）
cool_items2.py          # 高级交互扩展片段源（第 23~30 类）
build_ui_collection.py  # 早期 133 种合集构建脚本
build_ai_reference.py   # AI 参考手册构建脚本
ui-motion-mega-reference.html   # 310 种全集参考手册（可直接发给 AI 看懂）
ui-motion-ai-reference.html     # 157 种 AI 友好手册
ui-motion-collection.html       # 133 种合集
css-loading-animations.html     # 41 种纯 CSS 加载动画
motion-tech-compare.html        # SVG / GSAP / scroll-driven 三技术对比
vip-page.html                   # 组装示例成品：音乐 App 会员购买页
```

## 更新流程（维护链）

1. 修改效果源：编辑 `cool_items*.py`（或技能片段源）
2. 重新构建：`python build_mega_reference.py`
3. 导出数据：从 mega 手册导出 `motion-studio/library.json`
4. 提交：`git commit`（每次更新一条记录，同步写 `CHANGELOG.md`）
5. 部署：WorkBuddy 里对 `motion-studio/` 目录重新发布

## 效果数据结构（library.json）

```json
{
  "version": "2026-12-19",
  "count": 310,
  "cats": [{"key": "01-buttons", "name": "按钮", "en": "Buttons", "color": "#6c8cff"}],
  "items": [{"id": "01-buttons/01", "cat": "01-buttons", "scene": "分清主次",
             "name": "主按钮", "en": "Primary Button", "desc": "…",
             "params": "", "kind": "skill", "code": "<!doctype html>…"}]
}
```

## 更新日志

见 [CHANGELOG.md](CHANGELOG.md)。
