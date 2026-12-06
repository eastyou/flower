# flower

[![CI](https://github.com/eastyou/flower/actions/workflows/ci.yml/badge.svg)](https://github.com/eastyou/flower/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9%2B-brightgreen.svg)](pyproject.toml)

初中生物（花、果实与种子）知识工具：覆盖花的结构、传粉与受精、种子的结构、果实结构与果实种子的传播方式，提供四选一测验、A4 练习纸与 HTML 知识卡/示意页。零第三方依赖，仅用 Python 标准库。本工具中的生物知识均为教学简化内容，仅用于初中生物教学。

## 特性

- 花的结构：花萼、花冠、雄蕊（花药+花丝）、雌蕊（柱头+花柱+子房）、花托等至少六个部位，各含功能
- 传粉与受精过程：花粉传到柱头，萌发花粉管伸入子房，精子进入胚珠与卵细胞结合完成受精
- 种子结构：种皮、胚（胚芽、胚轴、胚根、子叶），各部位含功能与萌发去向
- 果实结构与传播方式：果皮与种子；风、动物、水、弹射四种传播方式及例子
- 四选一测验与 A4 练习纸，同一随机种子结果可复现
- 知识卡、练习纸（可附参考答案）与 SVG 示意页（花结构剖面 + 种子萌发）导出
- 所有 HTML/SVG 文本经 html.escape 转义，输出可被 html.parser 解析

## 安装

```bash
pip install .
```

## 使用

```bash
python3 -m flower structure
```

真实输出：

```
花的结构（至少六个部位，各含功能）
花萼：位于花的最外层，多为绿色，由萼片组成，主要起保护作用，保护未开放的花蕾（花芽）。
花冠：位于花萼内侧，由花瓣组成，色彩鲜艳，主要作用是吸引昆虫等传粉者帮助传粉。
雄蕊：花的雄性生殖器官，由花药和花丝两部分组成，花药产生花粉，花丝支撑花药。
花药：雄蕊顶端膨大的囊状结构，内含花粉囊，能产生和散出花粉，是传粉的物质来源。
花丝：雄蕊下部细长的柄状结构，支撑花药，使花药位置较高，利于花粉散发与传播。
雌蕊：花的雌性生殖器官，由柱头、花柱和子房组成，是接受花粉并孕育果实与种子的部位。
柱头：雌蕊顶端，常膨大并有黏液，用于接受花粉，是传粉过程中花粉的落点。
花柱：柱头与子房之间细长的部分，花粉萌发的花粉管沿花柱向下生长，进入子房。
子房：雌蕊基部膨大的部分，内含胚珠；受精后子房发育成果实，胚珠发育成种子。
花托：花柄顶端膨大的部分，花萼、花冠、雄蕊、雌蕊各部位着生其上，起支撑与连接作用。
注：雄蕊由花药与花丝组成，雌蕊由柱头、花柱与子房组成，子房内含胚珠。
```

```bash
python3 -m flower process --name 受精
```

真实输出：

```
过程：受精
说明：花粉落到柱头上后受黏液刺激萌发形成花粉管，花粉管沿花柱伸入子房到达胚珠；精子沿花粉管进入胚珠与卵细胞结合形成受精卵，完成受精。受精后子房发育成果实，胚珠发育成种子。
```

```bash
python3 -m flower seed --name 胚
```

真实输出：

```
种子部位：胚
功能：种子的主要结构，由胚芽、胚轴、胚根和子叶组成，是新植物体的幼体，是种子最重要的部分。
```

```bash
python3 -m flower fruit
```

真实输出：

```
果实与种子
果实由果皮和种子组成，是植物繁衍后代的重要结构：
果皮：果实最外层的结构，保护种子，并帮助果实和种子传播。
种子：果实内由胚珠发育而成的结构，是繁殖后代的主要器官，由种皮和胚组成。
果实和种子的传播方式：
风力传播：如蒲公英、柳树的果实或种子具有毛状结构，可随风飘散到远处。
动物传播：如苍耳的果实有倒刺可挂在动物皮毛上被带走，樱桃等肉果被动物取食后，种子随粪便传播。
水力传播：如椰子、莲的果实能漂浮在水面上，随水流漂到新的地方生根发芽。
弹射传播：如豌豆、油菜的果实在成熟时突然开裂，把种子弹射出去。
果实和种子传播到新的环境，有利于植物扩大分布范围、繁衍后代。
```

```bash
python3 -m flower quiz --count 2 --seed 5
```

真实输出：

```
1. 花粉管沿什么结构伸入子房？
   A. 花药
   B. 花丝
   C. 花柱
   D. 花托
   （答案：C）花粉管沿花柱向下生长，到达子房中的胚珠。
2. 胚由哪些部分组成？
   A. 胚芽、胚轴、胚根、子叶
   B. 种皮、胚芽、胚轴
   C. 果皮、胚根、子叶
   D. 胚芽、胚根、胚乳
   （答案：A）胚由胚芽、胚轴、胚根和子叶组成。
```

```bash
python3 -m flower cards -o cards.html
python3 -m flower sheet --count 8 --seed 1 -o sheet.html --answers
python3 -m flower demo -o demo.html
```

以上命令生成知识卡、练习纸（附参考答案页）与示意页 HTML 文件，退出码为 0。

### 参数

| 子命令 | 参数 | 说明 | 默认值 |
| ------ | ---- | ---- | ------ |
| structure | 无 | 输出花的结构（各部位含功能） | - |
| process | `--name` | 过程名称：传粉/受精 | 必填 |
| seed | `--name` | 种子部位名：种皮/胚/胚芽/胚轴/胚根/子叶 | 必填 |
| fruit | 无 | 输出果实结构（果皮与种子）与传播方式 | - |
| quiz | `--count` `--seed` | 四选一题目数量（1..30）、随机种子（0..2**31-1） | 10 / 1 |
| cards | `-o, --output` | 知识卡 HTML 输出路径 | 必填 |
| sheet | `--count` `--seed` `-o, --output` `--answers` | 练习纸题目数量、随机种子、输出路径、附带参考答案 | 8 / 1 / 必填 / 关 |
| demo | `-o, --output` | 示意页 HTML 输出路径 | 必填 |

### 退出码

| 退出码 | 含义 |
| ------ | ---- |
| 0 | 执行成功 |
| 2 | 输入非法（如未知名称、count/seed 越界）或写文件失败，错误信息在 stderr，以「错误：」开头 |

## 作为库使用

```python
from flower import (
    STRUCTURE,
    PROCESSES,
    SEED_PARTS,
    process_info,
    seed_part_info,
    make_quiz,
    make_questions,
    render_cards,
    render_sheet,
)

# 查询花的结构部位
for name, func in STRUCTURE:
    print(name, func)

# 查询传粉与受精过程
entry = process_info("传粉")  # (名称, 步骤说明)

# 查询种子部位功能
part = seed_part_info("胚根")  # (名称, 功能)

# 生成四选一题目（同 seed 结果一致）
items = make_quiz(count=10, seed=1)
for item in items:
    print(item.question, item.options, item.answer, item.explanation)

# 生成练习纸题目并渲染 HTML
questions = make_questions(count=8, seed=1)
html_text = render_sheet(questions, answers=True)

# 渲染知识卡
cards_html = render_cards()
```

## 开发与测试

测试使用 unittest，共 128 个测试用例，覆盖数据完整性（名称互不重复且字段非空）、名称归一化、传粉受精与种子部位查询、题目生成（边界、种子复现、选项互异、四类知识覆盖）、HTML/SVG 渲染解析与 CLI 契约（退出码、stderr 错误信息）。

```bash
python3 -m unittest discover -s tests -v
```

## License

[MIT](LICENSE) © 2026 eastyou
