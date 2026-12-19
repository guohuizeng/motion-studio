#!/usr/bin/env node
/**
 * 动效资源库 MCP Server（stdio）
 * 数据源：library.json（310 种 UI 动效，每条含元数据与完整可运行单文件代码）
 * 工具：list_categories / search_effects / get_effect_code / build_assembly_prompt
 */
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const __dirname = dirname(fileURLToPath(import.meta.url));
const LIB = JSON.parse(readFileSync(join(__dirname, "library.json"), "utf-8"));
const CAT_NAME = Object.fromEntries(LIB.cats.map(c => [c.key, c.name]));

const FRAMEWORK = `你是「动效组装专家」。请根据【用户需求】与【选中效果清单】，把选中的网页动效组合成一个可直接运行的完整单文件 HTML。

【执行步骤】
1. 逐条理解每个选中效果的实现原理、触发方式与关键参数（时长 / 缓动 / 交互目标）。
2. 规划页面：为每个效果分配角色（背景氛围 / 主角视觉 / 交互反馈 / 装饰点缀）；若某个效果与需求明显不符，可以不使用，但必须在落位说明里解释原因。
3. 冲突协调：多个效果若争抢同一资源（同一鼠标事件、同一 canvas、滚动监听、光标样式），必须合并处理或错开触发；动效要有主次节奏，不要全部同时抢眼。
4. 风格决策：需求未指定配色 / 风格时，根据场景与选中效果推导一个统一主题（如深色高级感、明快活泼、科技感），全局统一配色变量（如 --accent），并在落位说明中写明选择理由。
5. 组装实现：保留每个效果的核心动效逻辑，把占位内容替换为符合【用户需求】的真实内容；全部效果尊重 prefers-reduced-motion 降级。
6. 自检：语法正确、无外部依赖（除非需求明确允许 CDN）、双击可直接打开、移动端视口不崩；只使用【选中效果清单】里的效果，不要引入清单之外的动效或编造不存在的效果。

【输出格式】（顺序固定）
1) 完整单文件 HTML（不要省略任何代码）。
2) 「效果落位说明」——紧随代码之后、给用户看的简体中文说明，逐效果输出，格式：
   效果名（编号）→ 用在页面哪个位置 / 承担什么角色 → 为什么这样安排（一句话）→ 如何调整（强度 / 速度 / 配色 / 开关，给出具体改动点）。
   被弃用的效果也要列出并解释原因；若做了风格决策，在说明开头用一行交代主题与理由。`;

function meta(it) {
  return { id: it.id, name: it.name, en: it.en, cat: it.cat, catName: CAT_NAME[it.cat] || it.cat, scene: it.scene, desc: it.desc, params: it.params || "", codeKB: Math.round(it.code.length / 102.4) / 10 };
}

const server = new McpServer({ name: "motion-library", version: "1.0.0" });

server.tool("list_categories", "列出动效库全部分类及各类条目数", {}, async () => {
  const lines = LIB.cats.map(c => {
    const n = LIB.items.filter(i => i.cat === c.key).length;
    return n ? `${c.key}  ${c.name}（${c.en}）· ${n} 种` : null;
  }).filter(Boolean);
  return { content: [{ type: "text", text: `动效库 v${LIB.version}，共 ${LIB.count} 种，${lines.length} 大类：\n` + lines.join("\n") }] };
});

server.tool("search_effects", "按关键词搜索动效（匹配名称/英文/描述/编号），返回元数据不含代码", {
  query: z.string().describe("关键词，如：液态玻璃、烟花、磁吸、cursor"),
  cat: z.string().optional().describe("限定分类 key（先调 list_categories 获取），如 22-glass"),
  limit: z.number().optional().describe("最多返回条数，默认 10")
}, async ({ query, cat, limit }) => {
  const q = query.trim().toLowerCase();
  let pool = LIB.items.filter(i => !cat || i.cat === cat);
  const hits = pool.filter(i =>
    (i.name + " " + i.en + " " + i.desc + " " + i.scene + " " + i.id).toLowerCase().includes(q));
  const top = hits.slice(0, limit || 10);
  const text = top.length
    ? `命中 ${hits.length} 条，返回前 ${top.length} 条（用 get_effect_code + 编号取完整代码）：\n\n` +
      top.map(i => `· ${i.name}（${i.en}）｜编号 ${i.id}｜${i.scene}\n  ${i.desc}${i.params ? "\n  参数：" + i.params : ""}`).join("\n\n")
    : "没有命中，建议换关键词或调 list_categories 浏览分类。";
  return { content: [{ type: "text", text }] };
});

server.tool("get_effect_code", "按编号取一个动效的完整可运行单文件代码", {
  id: z.string().describe("效果编号，来自 search_effects 的 id，如 22-glass/01-liquid-glass")
}, async ({ id }) => {
  const it = LIB.items.find(i => i.id === id);
  if (!it) return { content: [{ type: "text", text: "未找到编号 " + id + "，请用 search_effects 确认。" }] };
  const m = meta(it);
  return { content: [{ type: "text", text:
    `【${m.name}（${m.en}）】编号 ${m.id}｜${m.scene}｜约 ${m.codeKB}KB\n说明：${m.desc}${m.params ? "\n关键参数：" + m.params : ""}\n\n完整可运行单文件：\n\`\`\`html\n${it.code}\n\`\`\`` }] };
});

server.tool("build_assembly_prompt", "把用户选中的若干效果 + 需求，装配成带组装框架的结构化提示词（含每个效果的完整代码）", {
  ids: z.array(z.string()).describe("选中效果编号数组，如 ['22-glass/01-liquid-glass','17-cursor/03-magnetic-ring']"),
  requirement: z.string().optional().describe("用户需求描述，如：做一个音乐 App 会员购买页")
}, async ({ ids, requirement }) => {
  const its = ids.map(id => LIB.items.find(i => i.id === id)).filter(Boolean);
  if (!its.length) return { content: [{ type: "text", text: "编号都没命中，请先 search_effects。" }] };
  const missed = ids.filter(id => !LIB.items.some(i => i.id === id));
  let p = FRAMEWORK + `\n\n【用户需求】\n` + (requirement || "（用户未填写，请自行设计一个能充分展示这些效果的示例场景页面）")
    + `\n\n【选中效果清单】共 ${its.length} 个\n\n`;
  its.forEach((it, n) => {
    p += `━━ 效果 ${n + 1}：${it.name}（${it.en}）\n编号：${it.id} ｜ 分类：${it.scene}\n说明：${it.desc}\n${it.params ? "关键参数：" + it.params + "\n" : ""}完整参考实现：\n\`\`\`html\n${it.code}\n\`\`\`\n\n`;
  });
  if (missed.length) p += `（以下编号未命中，已忽略：${missed.join(", ")}）\n`;
  return { content: [{ type: "text", text: p }] };
});

const transport = new StdioServerTransport();
await server.connect(transport);
