# obsidian-kb-architect

> 一个 Claude / Claude Code **Skill**:从零帮小白搭出一套"从知道到能交付"的 Obsidian 个人知识库架构。

小白最常见的困境是——**囤了一堆笔记,却从没变成能用的东西**。这个 skill 不教你怎么记单条笔记,
而是先把**骨架**搭对:分层目录、命名/标签/可信度规范、模板、导航地图、结晶工作流。让你的知识库
从第一天起就朝着"能交付产出"生长,而不是变成收藏夹坟场。

> 只负责**架构**;不含具体的素材转录/萃取(ingest)细则。

## 核心理念

**素材 ≠ 知识 ≠ 产出。** 三层知识流:

```
01 原始素材(别人的话) → 02 概念 / 03 方法论(你的判断) → 04 个人产出(文章/产品/课程)
                    90 MOC 横向导航   ·   99 系统 底层支撑
```

判断知识库健不健康只看一件事:**`04 产出`是否在持续长东西**。

## 八层架构

| 目录 | 作用 |
|---|---|
| `00-Inbox·收件箱` | 未分类临时入口 |
| `01-Sources·原始素材` | 别人的原话/语料(忠实记录) |
| `02-Concepts·概念` | 你提炼的原子概念(一概念一文件) |
| `03-Methodologies·方法论` | 可操作的步骤 / SOP |
| `04-Personal·个人` | 你的产出与复盘(终点) |
| `05-Toolkit·工具集` | 提示词 / 技能 / 工具 |
| `90-MOCs·知识地图` | 导航索引(每领域一张地图) |
| `99-系统` | 模板 / 脚本 / 日志 |

## 安装

### Claude Code
把整个目录放到 skills 目录:

```bash
git clone https://github.com/zhuzhenbo127/obsidian-kb-architect.git
mkdir -p ~/.claude/skills
cp -r obsidian-kb-architect ~/.claude/skills/
```

然后在 Claude Code 里说:「帮我从零搭一个 Obsidian 知识库」即可触发。

### 直接用脚本(不装 skill 也行)

```bash
python3 scripts/bootstrap.py "~/我的知识库" --domains "一人公司,内容创作,认知与思维"
```

一条命令生成完整分层目录 + 模板 + 导航种子文件。产物用 Obsidian「打开文件夹」即可。

## 目录

```
obsidian-kb-architect/
├── SKILL.md                    # skill 主体:理念 + 搭建流程
├── scripts/bootstrap.py        # 一键生成骨架
├── templates/                  # 5 类笔记模板(Templater 兼容)
│   ├── concept-概念.md
│   ├── source-语料笔记.md
│   ├── methodology-方法论.md
│   ├── crystallization-研究结晶.md
│   ├── moc-知识地图.md
│   └── daily-每日笔记.md
└── references/
    ├── ARCHITECTURE.md         # 架构与设计哲学详解
    └── CONVENTIONS.md          # frontmatter / 命名 / 标签 / 可信度规范
```

## 配套 Obsidian 插件(推荐)

- **Templater** — 让模板里的日期/标题变量生效。
- **Dataview** — 让 MOC 里的动态查询(自动列出某领域所有概念)生效。

## 五条设计原则

1. **三层知识流** — 素材 ≠ 知识 ≠ 产出。
2. **原子化 + 双链** — 一概念一文件,靠 `[[链接]]` 织网,不靠深层文件夹。
3. **忠实萃取** — `01` 是别人的话(记来源),`02/03` 才是你的判断,引用要标注归属。
4. **可信度分级 + 可溯源** — `待挑战 → 待验证 → 已验证`,并指回出处。
5. **结晶工作流** — 每次研究后沉淀成资产,"不写 = 这次的杠杆为零"。

## License

MIT
