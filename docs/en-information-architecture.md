# Latinshift `/en/` 信息架构 + 10 页清单 + 互动工具需求

> 2026-12-22 · E3 主线。目标：拉丁/罗曼语—英语词源对照 + 音变规则的可机读数据集 + 互动工具 + 英文页。
> 依据：`一人公司/23-E3-小关键词验证-2026-12-18.md`（B 簇竞争最弱、A 簇需求直接、C/D 第二梯队）。
> 量级均待上线后 Search Console 核实；本文件是判断，不是事实。

## 0. 架构原则

- URL 全部挂在 `latinshift.com/en/` 下（不买新域名；hreflang 与现有中文页互指）。
- 每页一个主关键词，长尾词写进 H2/表格，不做关键词堆砌。
- 每页必须有 **1 个可截图资产**（规则表 / 对照表 / 口诀盒）。
- 每页可追溯：结论带规则编号 + 数据集版本 + DOI；不写"查不到出处"的断定。
- 联盟位每页最多 1 个，场景相关才放（italki / Lingopie / Babbel）。
- 先后顺序：先 B 簇（竞争最弱），再 A 簇（需求更直接）；C/D 簇 90 天内不做独立页。

## 1. 页面清单（10 页 + 1 工具）

| # | URL | 主关键词 | 簇 | 可截图资产 | 内链 | 优先级 |
|---|---|---|---|---|---|---|
| 1 | `/en/latin-to-spanish-sound-changes/` | latin to spanish sound changes | B | 西语音变规则总表（R1–R9 哪些作用于西语 + 例词） | 2,3,4,5,6,工具 | P0 |
| 2 | `/en/latin-to-french-sound-changes/` | latin to french sound changes | B | 法语：吞辅音表（-ct-→-it-, 元音间 t/d 脱落）+ 民间层/学得层双列 | 1,4,5,6,7 | P1 |
| 3 | `/en/latin-to-italian-sound-changes/` | latin to italian sound changes | B | 意大利语"最保守"证据表（保留 -tt-、chi-、d） | 1,2,4,6 | P1 |
| 4 | `/en/latin-to-portuguese-sound-changes/` | latin to portuguese sound changes | B | 葡语：ch- / lh / -it- 与鼻音对照表 | 1,2,3,6 | P1 |
| 5 | `/en/latin-f-to-spanish-h/` | why does latin f become h in spanish | B | f→h 条件表（变 / 不变 / 学得例外）21 条例词 | 1,6,7 | P0 |
| 6 | `/en/latin-sound-changes-list/` | latin sound changes list / vulgar latin sound changes | B | 九条规则 + R0/L0 全表（R1–R9 一览，带例词、条数） | 1–5,工具 | P0 |
| 7 | `/en/latin-root-facere/` | latin root facere / fac words / fac fec fy | A | 三套词干表：fac- / -fic- / -fect- + 8 词 | 6,1,8,9,10 | P0 |
| 8 | `/en/latin-root-capere/` | latin root capere / capere words | A | 词干表 cap- / -cip- / -cept- + 例词 | 6,7,9,10 | P1 |
| 9 | `/en/latin-root-mittere/` | latin root mittere / mittere words | A | 词干表 mitt-/miss- + 前缀表 | 6,7,8,10 | P1 |
| 10 | `/en/latin-root-dicere/` | latin root dicere / dicere words | A | 词干表 dic-/dict- + 例词 | 6,7,8,9 | P1 |
| 工具 | `/en/tools/sound-change-applier/` | latin to french sound change applier | B/A 入口 | 输入一个拉丁词 → 6 语结果 + 命中规则 | 全部 | P1 |

说明：A 簇的 4 个词根按"数据里有干净词条"选，写作前先查 `dataset/*.tsv` 有没有对应行；没有的不用，不编。

## 2. 页面模板（每页 8 段）

1. **H1**：包含主关键词，说人话（不是"Latin Root Facere | Best Guide 2026"）。
2. **Direct answer**：前 60 词给出问题的短答案（目标：被 AI 摘要/精选片段引用）。
3. **The pattern at a glance**：可截图表格或口诀盒。
4. **Evidence / examples**：逐词/逐规则展开，数字与形式来自数据集。
5. **Why it happened**：历史原因（民间层 vs 学得层 / 音变条件）。
6. **Exceptions & limits**：诚实的边界（词形相似不等于同源等）。
7. **Try it / practice**：链到互动工具；每页最多 1 个联盟位（场景相关：italki / Lingopie / Babbel）。
8. **Sources & method**：Latinshift Dataset v3.1.0（版本 DOI 10.5281/zenodo.24991467）+ 公开词源资料；作者、更新日期、母语审阅状态。

Schema：Article + FAQPage（2–3 个真问题）可选；不加假 review。

## 3. 互动工具：Sound Change Applier

- **URL**：`/en/tools/sound-change-applier/`
- **做什么**：输入拉丁词（形如 `noctem`、`factum`、`facere`，也接受词典形 `nox` 的提示）→ 输出：
  - 意/西/法/葡 形式 + 音标；
  - 英语/德语 对应 + 关系标签（书面借词/转借词/同源…）；
  - 命中规则（R1–R9 / R0 / L0）+ 一句白话解释；
  - 指向对应规则页/词根页的链接。
- **数据**：从 183 条数据集生成静态 JSON；**确定性查找，不调 AI**（保证与数据集一致、可核对）。
- **未命中**：显示"不在 183 条样本里"+ 推荐最接近的规则页；留"建议补词"表单（邮箱可选）。
- **技术**：沿用 `拉丁语/build.py` 风格；新 `build_en.py` 读同一份 TSV → 生成 `/en/` 页面 + `en-tool.json`。
- **验收**：`noctem` → es noche / it notte / fr nuit / pt noite，rule R2；`facere` → hacer / fare / faire / fazer，rule R1；`factum` → hecho / fatto / fait / feito，rule R2。
- **指标**：工具页访问、查询次数、未命中列表（反哺下一批词条/页面）。

## 4. 需要 Henry 批准（C 级）

- `/en/` 页面上线（Cloudflare Pages 部署）。
- 数据集 + eval 公开（GitHub / HuggingFace）。
- 联盟账号申请：italki、Lingopie、Babbel。

## 5. 数据文档 QA（2026-12-22 已修）

`data/README.md` 与 `数据集说明.md` 已按 183 条更新：README 补 R7–R9 与版本说明；数据集说明修正计数（R0 30、英语 42/92/3/35、德语 30/6/12/104）、删"152"、补 3.1.1 变更行与 DOI 说明。另发现：Zenodo 归档的 v3.1.0 zip 是 180 条；当前工作版 183 条是 12-10、12-22 新增 `abolere`、`illum`、`unum` 三条，标为 3.1.1（待归档）。`数据集说明-zenodo.txt/html` 保持 3.1.0 原文不动。

## 6. 上线与公开（2026-12-22）

- Cloudflare Pages（项目 `latin`）已部署：`/en/` 首页 + 5 个页面（facere、latin-f-to-spanish-h、latin-to-spanish-sound-changes、latin-sound-changes-list、sound-change-applier 工具）；sitemap 已合并 6 个英文 URL。
- GitHub 公开仓库：`explorerhan/latinshift-dataset`（数据集 + evals）。
- HuggingFace：待登录（本机无 token）。
