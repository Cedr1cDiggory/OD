# OD4 网页制作交接说明（给新的 Codex）

> 适用项目：兔兔鸭国际英语 OD 互动课件  
> 项目根目录：`D:\OD\OD\OD`  
> 本文目的：即使没有任何历史聊天记录，也能继续按 OD1、OD2、OD3 已确定的规范制作 OD4 Unit 1–18。

## 一、最省事的使用方法

开始 OD4 时，把知识清单 Word 放进项目，然后将下面整段复制给新的 Codex。方括号里的内容按实际情况替换。

```text
请通读项目 D:\OD\OD\OD，先完整阅读根目录 Agents.md 和 OD4_CODEX_HANDOFF.md，再开始工作。不要依赖任何旧聊天记录。

我要制作 OD4 Unit [1–18 / 指定单元]。知识清单 Word 已放在 [填写路径；如果已经分别放入 content/od4/unit-XX，也请说明]。

请严格研究并继承现有 OD3 页面，重点参考：
- public/units/od3/unit-01/index.html
- public/units/od3/unit-07/index.html
- public/units/od3/unit-11/index.html
- public/units/od3/unit-18/index.html
同时对照 OD2 的完整 Grammar、Challenge、Writing、Wrap-Up 和底部导航格式。

请按以下要求直接完成，不要只给方案：

1. 先检查现有文件和工作区改动，保留用户已有修改；把原始 Word、提取文本、内嵌图片和生成图片原稿归档到 content/od4/unit-XX，正式网页只放在 public/units/od4/unit-XX。
2. 每个 Unit 必须保持标准七段式：
   1 Key Vocabulary
   2 Knowledge List Guide
   3 Mind Map Workshop
   4 Grammar and Expression
   5 Challenge Practice
   6 Writing Task
   7 Wrap-Up
3. 顶部学习地图只保留 Words、Reading、Grammar、Writing。
4. Unit 内教学内容使用英文。词汇部分绝对不要出现中文释义；需要完整的词汇活动、Check Answers、Start Over 和即时反馈，不能只放词表。
5. 从知识清单提取 Reading、Grammar、Writing 等文字内容。主要由文字、表格或题目构成的 Word 截图要转成 HTML，不要把整张文字截图嵌进网页。
6. Mind Map Workshop 的辅助内容只保留 Words、Story、Big Question 三张卡，以及 “Try this retell” 范例。不要增加 Reading Anchors、Key Events 等其它复述模块。
7. 我还没有提供准确 Reading 原文截图的单元，不要自行生成复述导图，也不要用不准确的临时图替代。先完成其它内容并保留正确的第三段结构；等我提供 Reading 页面后，再根据原文生成 1:1 或 4:3 导图并插入。
8. Grammar 内容不能过少。至少包括规则、结构公式、多个例句、Watch Out、4 道左右的语法小练习，并对齐 OD2/OD3 的完整度。
9. Challenge Practice 要比 OD3 适当更难，使用 5–6 道需要推理、证据判断、语法纠错、信息整合或实际应用的题目，避免只考单词识别。每题只能有一个明确正确答案。
10. Writing 必须提取范文文字、写作提示和句型框架；学生最终在纸上写，不添加 textarea、canvas 或网页手写板。
11. 给每个 Writing 范文生成一张 4:3 儿童绘本风配图，画面只帮助理解范文大意，不能出现标题、标签、句子或大量文字。使用 ImageGen 逐张生成，目视检查后保存原始 PNG 到 content/od4/unit-XX/writing-generated.png，再转换为 public/units/od4/unit-XX/assets/images/writing-model.webp。
12. [单词图现在是否生成：是/否]。如果“是”，按词义生成无文字的少儿教材风词汇图，检查每个词是否表达准确，原稿与提示词放 content，网页优化图放 assets/images/vocabulary.webp；如果“否”，目前只整理英文词汇文本，等我后续明确要求再生成。
13. 字体必须与 OD1、OD2 严格一致：标题 Baloo 2，正文 Nunito，中文仅作系统兜底。检查所有新增卡片、Reading/retell 文本、按钮和图注，不能意外回退成 serif 或系统默认字体。
14. Wrap-Up、页脚和底部按钮严格对齐 OD2/OD3。底部快捷按钮固定为 Back to Top、Words、Practice、Paper Draft；其下显示居中的 “OD4 Unit X · Title”。
15. 页面必须适配 iPad、触屏和手机，无横向滚动。拖拽活动同时提供“点击词语，再点击投放区”的替代操作，并支持键盘与 aria-live 反馈。
16. 开发期间请暂时把已完成的 OD4 单元入口设为可直接预览，并明确记录哪些权限改动需要正式上线前恢复；不要影响 OD1–OD3 的权限。
17. 完成后更新 public/levels/od-level-4.html 的真实标题和链接，运行结构、资源、JS、桌面端、iPad 和手机端验收。发现问题直接修复后再汇报。

交付时请列出：已完成单元、尚缺 Reading 原图的单元、生成并保存的图片、权限改动、运行的校验及结果。不要只说“已完成”。
```

## 二、如果要分批做，推荐这样发消息

### 第一阶段：知识清单与主体网页

```text
OD4 Unit 1–5 的知识清单已经更新。请阅读 Agents.md 和 OD4_CODEX_HANDOFF.md，提取内容并完成七段式网页。单词只提取英文文本，暂时不生成单词图；Reading 复述导图也先不要生成，我之后提供准确 Reading 页面。Grammar 要完整，Challenge 难度要高于 OD3，Writing 范文先提取并生成无大段文字的 4:3 配图。完成后插入网页并开放这些单元的开发预览入口。
```

### 第二阶段：生成单词图

```text
现在为 OD4 Unit 1–5 的 Key Vocabulary 生成对应词汇图。请先研究 OD2、OD3 的词汇图排列与网页活动格式。图片本身不要出现单词、中文、标签或大量文字；逐张检查词义是否准确，保存原始 PNG、提示词和网页 WebP，然后插入对应 Unit，补齐完整词汇互动练习。
```

### 第三阶段：逐单元提供 Reading 原文

把准确 Reading 页面截图附在消息里，然后发送：

```text
这是 OD4 Unit X 的完整 Reading 原文。请先逐页准确读取人物、顺序、原因、结果、关键信息和 Big Question，再生成一张 1:1 或 4:3 的儿童复述思维导图。风格参考 OD1–OD3 已有 mind map，但画面要适合本篇文章，不要做成长竖图，不要堆大段文字。生成后保存到项目并插入 Unit X 的 Mind Map Workshop。该部分只保留 Words、Story、Big Question 和 Try this retell，同时检查复述文字与原文一致。
```

### 第四阶段：最终验收与恢复权限

```text
OD4 内容与 Reading 图片已经齐全。请做 Unit 1–18 的最终统一验收：字体、七段结构、词汇无中文、导图比例、Grammar 完整度、Challenge 难度、Writing 配图、Wrap-Up、底部导航、所有资源路径、交互脚本、iPad 和手机响应式。修复所有问题后，把 OD4 权限恢复为 Unit 1–3 Free Trial、Unit 4–18 Member Access，并给出验收结果。
```

## 三、项目现状与参考文件

截至 2026-08-09：

- OD1、OD2、OD3 各有 18 个正式 Unit 页面。
- `public/units/od4/` 目前只有 `.gitkeep`，OD4 页面尚未开始。
- `public/levels/od-level-4.html` 目前 Unit 1–3 显示 Coming soon，Unit 4–18 指向解锁页。
- 全局项目规范在 `Agents.md`；新的 Codex 必须先完整阅读。
- Canonical Unit 路径：`public/units/od4/unit-{01-18}/index.html`。
- 当前结构校验器已经支持 `od1` 到 `od4`：`tools/validate_units.py`。
- 可参考的 OD3 批量构建脚本：
  - `tools/build_od3_units_01_05.py`
  - `tools/build_od3_units_06_10.py`
  - `tools/build_od3_units_11_18.py`
- Word 提取工具：`tools/extract_docx.py`。
- 内联 JS 语法检查：`tools/check_unit_inline_js.js`。

不要机械复制旧页面内容。可以复用结构、CSS、组件和交互方式，但每个 OD4 Unit 的词汇、阅读、语法、练习与写作必须来自该单元自己的知识清单和 Reading 原文。

## 四、固定页面结构

每个页面的 `<h2>` 必须严格按下面顺序出现，不能多一段或少一段：

1. `1 Key Vocabulary`
2. `2 Knowledge List Guide`
3. `3 Mind Map Workshop`
4. `4 Grammar and Expression`
5. `5 Challenge Practice`
6. `6 Writing Task`
7. `7 Wrap-Up`

顶部学习地图固定为：

- `Words`
- `Reading`
- `Grammar`
- `Writing`

Listening、Speaking、Communicate、Word Study、Project 等内容如有价值，应并入上述七段中的相应位置，不要扩成第八、第九个完整模块。纯听力原文、听力题和重复性口语材料默认不进入主页面。

## 五、知识清单的内容映射

| 知识清单内容 | OD4 网页处理方式 |
| --- | --- |
| Unit 标题、主题、学习目标 | Hero 标题与一句简洁英文 Goal |
| 主词汇、主短语 | `1 Key Vocabulary`，只显示英文，不加中文释义 |
| Reading Skill、主旨、结构、人物、步骤、事实 | `2 Knowledge List Guide` 的短卡与关键点 |
| Reading 原文与 Big Question | 用于 `3 Mind Map Workshop` 的导图和复述文本 |
| Grammar 规则、句型、易错点 | `4 Grammar and Expression`，转成 HTML 规则卡与练习 |
| 阅读、语法、知识应用题 | `5 Challenge Practice`，提高综合难度 |
| Writing 范文、写作要求、句型 | `6 Writing Task` 的范文、提示、frames 与纸质提交说明 |
| Can-do 目标 | `7 Wrap-Up` 的 Words / Reading / Grammar / Writing 自检 |
| 纯文字截图、表格截图、横线作文区 | 提取为 HTML，不直接嵌图 |
| 真正服务识图的词汇图 | 可优化后放入网页 |
| Reading 思维导图 | 必须依据用户提供的准确 Reading 原文制作 |

## 六、每个模块的明确标准

### 1 Key Vocabulary

- 图片与词汇文字分离，生成图片中不写单词。
- 网页只使用英文词汇和英文分类说明，不显示中文意思。
- 不能只有静态词表，必须有完整活动。
- 推荐活动：分类、匹配、语义分组或情境判断。
- 必须提供 `Check Answers`、`Start Over`、剩余数量和正确/错误反馈。
- 支持鼠标拖拽、触屏点击投放和键盘操作。

### 2 Knowledge List Guide

- 把 Reading Skill、文章结构、线索、顺序、因果或对比转成 3–5 张短卡。
- 句子应能帮助学生进入原文，但不要把整篇 Reading 复制到这里。
- 所有文字显式继承 Nunito，避免某些列表或 Reading anchors 回退为其它字体。
- 不使用整页教材截图充当正文。

### 3 Mind Map Workshop

复述区只允许以下四部分：

1. `Words`
2. `Story`
3. `Big Question`
4. `Try this retell`

其中前三项是辅助卡，第四项是一段可朗读的复述范例。不要再增加 Reading Anchors、Key Events、Sequence、Details 等重复模块。

导图标准：

- 依据用户提供的完整、准确 Reading 页面生成。
- 推荐比例 `1:1` 或 `4:3`。
- 不做长竖图，避免网页滚动过长。
- 画面以人物、场景、顺序和核心关系为主，文字只保留必要关键词。
- 生成后检查拼写、事件顺序、人物关系和结局。
- 原始 PNG 放在 `content/od4/unit-XX/`，网页副本放在 `assets/images/mind-map.webp`。

### 4 Grammar and Expression

不能只写两三句说明。推荐至少包含：

- 3–4 张规则卡。
- 3–4 个结构公式或 sentence patterns。
- 4 个以上与本课主题相关的例句。
- 1 个 `Watch Out!` 易错提醒。
- 4 道左右可检查、可重置的语法题。
- 1 个真实表达句型或使用场景。

语法内容必须来自知识清单；可以补充解释和例句，但不能改变目标语法。

### 5 Challenge Practice

OD4 应明显高于单纯识词，建议每单元 5–6 题，并覆盖多种能力：

- 根据多条线索推断结论。
- 判断哪条证据最支持主旨。
- 识别因果、顺序、对比或人物动机。
- 在新情境中使用目标语法。
- 修正语法或表达错误。
- 综合两处信息作答。

每题只能有一个明确正确答案。错误选项要有迷惑性但不能产生歧义。检查后用绿/红状态提示，重置后清除全部状态。

### 6 Writing Task

- 从知识清单提取 Writing goal、范文、提示和句型框架。
- 范文必须是 HTML 文本，不能藏在图片里。
- 每篇范文配一张 `4:3` 插画，帮助小朋友理解大意。
- 插画禁止标题、标签、对白、大量文字、水印和品牌。
- 插画不能代替范文，只作为视觉辅助。
- 最终写作在纸上完成，网页只给 `Paper Handwriting` / 提交老师提示。
- 不添加 `textarea`、`canvas`、Undo、Clear Draft 等网页书写功能。

### 7 Wrap-Up

- 视觉对齐 OD2/OD3：明亮蓝色大卡片、白色标题、半透明白色目标胶囊。
- 使用 Words / Reading / Grammar / Writing 四类自检内容。
- 约 4 条简洁的 `I can ...`，必须与当前 Unit 实际内容一致。
- 不再新增普通 Wrap Up section。

## 七、字体、尺寸与底部格式

### 字体

必须统一：

```css
--body-font:'Nunito','Baloo 2','PingFang SC','Microsoft YaHei',sans-serif;
--display-font:'Baloo 2',sans-serif;
```

- Hero、小节标题、Wrap-Up 标题：Baloo 2，`font-weight: 900`。
- 正文、按钮、卡片、Reading/retell 文字：Nunito，通常 `font-weight: 800`。
- 禁止局部回退到 Times New Roman、serif 或未定义的浏览器默认字体。

### 页面与图片

- 页面最大宽度约 `900px`，居中。
- 兼容 `viewport-fit=cover` 和 safe-area。
- 词汇图、Writing 图默认 `4:3`；思维导图 `1:1` 或 `4:3`。
- 图片使用 `object-fit: contain` 或合理的 `cover`，不能拉伸变形。
- 手机端所有 grid 收为单列或合理的两列，禁止横向滚动。

### 底部

底部快捷按钮固定为：

```text
Back to Top | Words | Practice | Paper Draft
```

按钮下方显示：

```text
OD4 Unit X · Unit Title
```

对齐 `public/units/od3/unit-01/index.html` 的 `.footer-nav` 和 `.course-footer`。

## 八、文件与图片归档规范

每个 Unit 推荐交付结构：

```text
content/od4/unit-XX/
├─ OD4-UnitX 知识清单.docx
├─ OD4-UnitX 知识清单_extracted/
│  ├─ content.md
│  └─ images/
├─ image-prompts.md
├─ vocabulary-generated.png       # 如果已生成
├─ mind-map-generated.png         # Reading 原文提供后生成
└─ writing-generated.png

public/units/od4/unit-XX/
├─ index.html
└─ assets/images/
   ├─ vocabulary.webp             # 如果已生成
   ├─ mind-map.webp               # Reading 原文提供后生成
   └─ writing-model.webp
```

规则：

- `content/` 保存原始材料、提取结果、生成原稿和提示词。
- `public/` 只保存网页实际加载的优化资源。
- 不从网页引用 `content/`、`*_extracted/`、Word、PDF 或 `source-pages/`。
- ImageGen 生成图片后要复制进项目，不能只留在临时生成目录。
- 推荐把运行时图片转换成 WebP，Writing 图统一约 `1280×960`。
- 不删除 ImageGen 原始生成文件；项目中另外保存一份规范命名的原稿。

## 九、推荐制作流程

### 步骤 1：审计项目

1. 阅读 `Agents.md` 和本文。
2. 检查 Git 工作区，保留用户已有修改。
3. 检查 OD4 知识清单数量、命名、是否已归档。
4. 阅读至少 3–4 个 OD3 代表页面，不只看一个模板。
5. 检查 OD4 Level 页当前权限状态。

### 步骤 2：提取 Word

示例：

```bash
python tools/extract_docx.py "content/od4/unit-01/OD4-Unit1 知识清单.docx"
```

逐单元人工核对提取结果。自动提取的 `content.md` 只是原始归档，不能未经筛选直接灌入网页。

### 步骤 3：建立 OD4 渲染数据

推荐参考 OD3 的三个 build 脚本，为 OD4 新建可重复运行的构建脚本，例如：

```text
tools/build_od4_units_01_06.py
tools/build_od4_units_07_12.py
tools/build_od4_units_13_18.py
```

每个 Unit 的结构化数据至少包含：标题、目标、词汇及分类、Reading skill、Reading points、复述辅助、Grammar、Challenge、Writing 范文、frames、can-do。

不要让构建脚本覆盖人工已经修正的独特内容；运行前先检查现有文件和差异。

### 步骤 4：先完成文本与互动

即使 Reading 导图还没提供，也可以完成：

- Hero 与学习地图。
- Vocabulary 英文文本和互动。
- Knowledge List Guide。
- Mind Map Workshop 的准确辅助文本（材料足够时）。
- Grammar 与语法练习。
- Challenge。
- Writing 文字、frames 和纸质提交提示。
- Wrap-Up、底部导航和页脚。

不要放“临时示意图”冒充最终 Reading 导图。

### 步骤 5：生成并落地图片

所有生成图都要执行：

1. 为每个资产写独立 prompt。
2. 使用 ImageGen 生成。
3. 逐张目视检查语义、人物、数量、拼写和是否出现不应有的文字。
4. 原始 PNG 保存到 `content/od4/unit-XX/`。
5. 转换网页 WebP 并保存到 `public/units/od4/unit-XX/assets/images/`。
6. 实际插入 HTML，不要只生成不引用。
7. 在网页中检查自然尺寸、比例和裁切。

### 步骤 6：开发期入口

用户明确要求开发期可预览时：

- 把已完成 OD4 Unit 的卡片更新为真实标题和真实 Unit 链接。
- 可以暂时把 Unit 4–18 从 locked 改为 ready/preview，方便设计验收。
- 在交付说明中记录临时权限改动。
- 正式上线前按用户要求恢复 Unit 1–3 Free Trial、Unit 4–18 Member Access。
- 不要顺手改变 OD1、OD2、OD3 权限。

### 步骤 7：验收

先做自动校验，再做真实浏览器验收。

## 十、必做校验

### 页面结构与本地资源

```bash
python tools/validate_units.py
```

该工具会检查：

- `viewport-fit=cover`。
- 七个标准标题及顺序。
- 禁止网页手写控件。
- 本地 `src` / `href` 是否存在。
- `content/` 原始材料是否误入正式 Unit 目录。

### 内联 JavaScript

单页示例：

```bash
node tools/check_unit_inline_js.js public/units/od4/unit-01/index.html
```

批量检查时，把全部 OD4 `index.html` 路径传给脚本。

### 内容残留检查

```bash
rg -n "source-pages|_extracted|\.docx|\.pdf" public/units/od4 -g "*.html"
rg -n "<h2" public/units/od4/unit-01/index.html
rg -n "writing-model|mind-map|vocabulary" public/units/od4/unit-01/index.html
```

还要人工检查：

- Vocabulary 是否出现中文释义。
- Reading 复述是否只有 Words / Story / Big Question / Try this retell。
- Grammar 是否完整。
- Challenge 是否有足够难度且答案唯一。
- Writing 图是否真正对应范文且无大段文字。
- Wrap-Up 与底部格式是否统一。
- 图片是否实际加载、没有变形。

### 浏览器尺寸

至少抽查：

- 桌面端：约 `1280×720`。
- iPad：约 `1024×1366` 或横屏尺寸。
- 手机端：约 `390×844`。

每种尺寸检查：无横向溢出、文字不重叠、按钮可点击、图片比例正常、字体一致。还要实际完成一次 Vocabulary、Grammar 和 Challenge 的检查与重置流程。

## 十一、禁止事项

- 不要给词汇加中文意思。
- 不要把整页教材文字截图作为主要内容。
- 不要在 Reading 原文不完整时编造复述导图。
- 不要把复述区扩成超过指定四项的复杂模块。
- 不要让 Grammar 只有几句简单说明。
- 不要让 Challenge 只考机械识词。
- 不要在生成图片里堆文字。
- 不要生成图片后忘记保存到项目或忘记插入网页。
- 不要使用网页手写板代替纸质写作。
- 不要出现字体局部不一致。
- 不要把 Unit 页面做成营销页、后台或长海报。
- 不要修改 OD1–OD3 的权限与内容，除非用户明确要求。
- 不要覆盖用户未提交或与当前任务无关的修改。
- 不要只汇报计划；获得材料后应直接实现、验证和修复。

## 十二、最终交付清单

新的 Codex 在结束 OD4 任务前，应明确报告：

- [ ] 已完成哪些 Unit。
- [ ] 哪些 Unit 仍缺准确 Reading 页面或思维导图。
- [ ] 18 个页面是否都符合七段结构。
- [ ] Vocabulary 是否全部无中文。
- [ ] Grammar 是否达到完整标准。
- [ ] Challenge 是否已提高难度并验证唯一答案。
- [ ] Writing 范文图片是否全部生成、归档、优化并插入。
- [ ] Reading 导图是否均来自用户提供的准确原文。
- [ ] OD4 Level 页链接和标题是否更新。
- [ ] 开发期权限是否开启，正式权限是否需要恢复。
- [ ] `validate_units.py` 是否通过。
- [ ] 所有 OD4 内联 JS 是否通过语法检查。
- [ ] 桌面、iPad、手机浏览器验收是否通过。
- [ ] 所有生成图片是否实际保存在项目文件夹。

只要新的 Codex 完整读取 `Agents.md` 与本文，并按第一节的主提示执行，就不需要原账号中的历史聊天记录。
