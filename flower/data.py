# -*- coding: utf-8 -*-
"""flower 核心数据模块：花的结构、传粉与受精、种子结构、果实与传播方式。

本模块内置初中生物（花、果实与种子）教学知识，数据均为教学简化内容。
模块加载时校验各分类名称互不重复且字段非空。
"""

import random
from dataclasses import dataclass
from typing import List, Sequence, Tuple


@dataclass
class QuizItem:
    """四选一测验题目。"""

    question: str
    options: List[str]
    answer: int
    explanation: str


@dataclass
class Question:
    """练习纸题目。"""

    kind: str
    text: str
    answer: str


STRUCTURE: List[Tuple[str, str]] = [
    (
        "花萼",
        "位于花的最外层，多为绿色，由萼片组成，主要起保护作用，保护未开放的花蕾（花芽）。",
    ),
    (
        "花冠",
        "位于花萼内侧，由花瓣组成，色彩鲜艳，主要作用是吸引昆虫等传粉者帮助传粉。",
    ),
    (
        "雄蕊",
        "花的雄性生殖器官，由花药和花丝两部分组成，花药产生花粉，花丝支撑花药。",
    ),
    (
        "花药",
        "雄蕊顶端膨大的囊状结构，内含花粉囊，能产生和散出花粉，是传粉的物质来源。",
    ),
    (
        "花丝",
        "雄蕊下部细长的柄状结构，支撑花药，使花药位置较高，利于花粉散发与传播。",
    ),
    (
        "雌蕊",
        "花的雌性生殖器官，由柱头、花柱和子房组成，是接受花粉并孕育果实与种子的部位。",
    ),
    (
        "柱头",
        "雌蕊顶端，常膨大并有黏液，用于接受花粉，是传粉过程中花粉的落点。",
    ),
    (
        "花柱",
        "柱头与子房之间细长的部分，花粉萌发的花粉管沿花柱向下生长，进入子房。",
    ),
    (
        "子房",
        "雌蕊基部膨大的部分，内含胚珠；受精后子房发育成果实，胚珠发育成种子。",
    ),
    (
        "花托",
        "花柄顶端膨大的部分，花萼、花冠、雄蕊、雌蕊各部位着生其上，起支撑与连接作用。",
    ),
]

PROCESSES: List[Tuple[str, str]] = [
    (
        "传粉",
        "花粉从花药散发出来，落到雌蕊柱头上的过程。分为自花传粉（花粉落到同一朵花的柱头上）"
        "与异花传粉（花粉落到另一朵花的柱头上）；昆虫、风力等可以帮助传粉。",
    ),
    (
        "受精",
        "花粉落到柱头上后受黏液刺激萌发形成花粉管，花粉管沿花柱伸入子房到达胚珠；"
        "精子沿花粉管进入胚珠与卵细胞结合形成受精卵，完成受精。"
        "受精后子房发育成果实，胚珠发育成种子。",
    ),
]

SEED_PARTS: List[Tuple[str, str]] = [
    (
        "种皮",
        "种子最外面的保护结构，保护胚不受损伤，并防止水分过度散失。",
    ),
    (
        "胚",
        "种子的主要结构，由胚芽、胚轴、胚根和子叶组成，是新植物体的幼体，是种子最重要的部分。",
    ),
    (
        "胚芽",
        "位于胚的上端，将来发育成茎和叶。",
    ),
    (
        "胚轴",
        "连接胚芽与胚根的部分，将来发育成连接根和茎的部位。",
    ),
    (
        "胚根",
        "位于胚的下端，将来发育成根。",
    ),
    (
        "子叶",
        "胚的一部分，双子叶植物的子叶储存或转运营养物质供种子萌发利用，"
        "单子叶植物由胚乳提供营养，子叶较小。",
    ),
]

DISPERSAL: List[Tuple[str, str]] = [
    (
        "风力传播",
        "如蒲公英、柳树的果实或种子具有毛状结构，可随风飘散到远处。",
    ),
    (
        "动物传播",
        "如苍耳的果实有倒刺可挂在动物皮毛上被带走，樱桃等肉果被动物取食后，种子随粪便传播。",
    ),
    (
        "水力传播",
        "如椰子、莲的果实能漂浮在水面上，随水流漂到新的地方生根发芽。",
    ),
    (
        "弹射传播",
        "如豌豆、油菜的果实在成熟时突然开裂，把种子弹射出去。",
    ),
]

FRUIT_PARTS: List[Tuple[str, str]] = [
    (
        "果皮",
        "果实最外层的结构，保护种子，并帮助果实和种子传播。",
    ),
    (
        "种子",
        "果实内由胚珠发育而成的结构，是繁殖后代的主要器官，由种皮和胚组成。",
    ),
]

_QUIZ_POOL: List[QuizItem] = [
    QuizItem("花的最外层、多为绿色的保护结构是（ ）。",
             ["花萼", "花冠", "子房", "花托"], 0,
             "花萼位于花的最外层，多呈绿色，起保护花蕾的作用。"),
    QuizItem("花的哪些部位组成雄蕊？",
             ["花药和花丝", "柱头和花柱", "子房和胚珠", "花瓣和花萼"], 0,
             "雄蕊由花药和花丝组成，花药产生花粉。"),
    QuizItem("雄蕊中能产生花粉的结构是（ ）。",
             ["花丝", "花药", "柱头", "子房"], 1,
             "花药是雄蕊顶端膨大的囊状结构，内含花粉囊，能产生花粉。"),
    QuizItem("雌蕊由哪些部分组成？",
             ["花药、花丝、花托", "柱头、花柱、子房", "花瓣、花萼、花托", "胚芽、胚轴、胚根"], 1,
             "雌蕊由柱头、花柱和子房组成。"),
    QuizItem("雌蕊中接受花粉的部位是（ ）。",
             ["花药", "花丝", "柱头", "子房"], 2,
             "柱头位于雌蕊顶端，用于接受花粉。"),
    QuizItem("受精后子房发育成（ ）。",
             ["种子", "果实", "花粉", "花瓣"], 1,
             "受精后子房发育成果实，胚珠发育成种子。"),
    QuizItem("花冠的主要作用是（ ）。",
             ["保护花蕾", "吸引传粉者", "产生花粉", "支撑花药"], 1,
             "花冠色彩鲜艳，主要吸引昆虫等传粉者帮助传粉。"),
    QuizItem("花丝的作用是（ ）。",
             ["产生花粉", "接受花粉", "支撑花药", "保护花蕾"], 2,
             "花丝支撑花药，使花药位置较高，利于花粉散发。"),
    QuizItem("花柱位于（ ）之间。",
             ["柱头与子房", "花药与花丝", "花瓣与花萼", "花托与花柄"], 0,
             "花柱是柱头与子房之间细长的部分，花粉管沿其向下生长。"),
    QuizItem("花萼的主要功能是（ ）。",
             ["产生花粉", "接受花粉", "保护花蕾", "传播种子"], 2,
             "花萼位于最外层，保护未开放的花蕾。"),
    QuizItem("胚珠位于（ ）内。",
             ["花药", "子房", "柱头", "花丝"], 1,
             "子房内含胚珠，胚珠受精后发育成种子。"),
    QuizItem("花的各部位着生在其上的结构是（ ）。",
             ["花托", "花萼", "花冠", "子房"], 0,
             "花托是花柄顶端膨大的部分，花萼、花冠、雄蕊、雌蕊着生其上。"),
    QuizItem("花粉落到雌蕊柱头上的过程称为（ ）。",
             ["受精", "传粉", "萌发", "结果"], 1,
             "花粉落到柱头上是传粉，精子与卵细胞结合才是受精。"),
    QuizItem("花粉落到同一朵花的柱头上，属于（ ）。",
             ["自花传粉", "异花传粉", "人工授粉", "风力传粉"], 0,
             "花粉落到同一朵花的柱头上称为自花传粉。"),
    QuizItem("花粉萌发后形成的结构是（ ）。",
             ["胚珠", "子房", "花粉管", "花丝"], 2,
             "花粉落到柱头后萌发形成花粉管，沿花柱伸入子房。"),
    QuizItem("受精发生在（ ）中。",
             ["胚珠", "花药", "柱头", "花瓣"], 0,
             "精子沿花粉管进入胚珠与卵细胞结合，受精发生在胚珠内。"),
    QuizItem("花粉管沿什么结构伸入子房？",
             ["花药", "花丝", "花柱", "花托"], 2,
             "花粉管沿花柱向下生长，到达子房中的胚珠。"),
    QuizItem("受精后胚珠发育成（ ）。",
             ["果实", "种子", "花粉", "花冠"], 1,
             "受精后胚珠发育成种子，子房发育成果实。"),
    QuizItem("下列属于异花传粉特点的是（ ）。",
             ["花粉落到本花柱头", "花粉落到另一朵花的柱头", "不需要传粉者", "只发生在同一朵花内"], 1,
             "异花传粉指花粉传到另一朵花的柱头上。"),
    QuizItem("昆虫在传粉中主要帮助（ ）。",
             ["产生花粉", "运送花粉", "形成果实", "保护种子"], 1,
             "昆虫采蜜时把花粉从一朵花带到另一朵花，帮助异花传粉。"),
    QuizItem("种子最外面的保护结构是（ ）。",
             ["胚芽", "种皮", "胚根", "子叶"], 1,
             "种皮保护胚并防止水分过度散失。"),
    QuizItem("新植物体的幼体是（ ）。",
             ["种皮", "胚", "果皮", "胚乳"], 1,
             "胚是种子的主要结构，是新植物体的幼体。"),
    QuizItem("胚由哪些部分组成？",
             ["胚芽、胚轴、胚根、子叶", "种皮、胚芽、胚轴", "果皮、胚根、子叶", "胚芽、胚根、胚乳"], 0,
             "胚由胚芽、胚轴、胚根和子叶组成。"),
    QuizItem("胚芽将来发育成（ ）。",
             ["根", "茎和叶", "果实", "种子"], 1,
             "胚芽位于胚的上端，发育成茎和叶。"),
    QuizItem("胚根将来发育成（ ）。",
             ["根", "茎", "叶", "花"], 0,
             "胚根位于胚的下端，发育成根。"),
    QuizItem("连接胚芽与胚根的部分是（ ）。",
             ["种皮", "子叶", "胚轴", "胚乳"], 2,
             "胚轴连接胚芽与胚根，发育成连接根和茎的部位。"),
    QuizItem("双子叶植物储存营养物质供种子萌发利用的是（ ）。",
             ["胚乳", "子叶", "种皮", "胚芽"], 1,
             "双子叶植物的子叶储存或转运营养物质供萌发利用。"),
    QuizItem("种子的主要结构，由胚芽等部分组成的是（ ）。",
             ["胚", "果皮", "胚乳", "花托"], 0,
             "胚由胚芽、胚轴、胚根、子叶组成，是种子最重要的部分。"),
    QuizItem("种子萌发时首先突破种皮发育成根的是（ ）。",
             ["胚芽", "胚轴", "胚根", "子叶"], 2,
             "胚根最先突破种皮，发育成根。"),
    QuizItem("蒲公英的果实和种子依靠什么传播？",
             ["风力", "水力", "动物", "弹射"], 0,
             "蒲公英果实种子有毛状结构，可随风飘散。"),
    QuizItem("苍耳果实有倒刺，依靠什么传播？",
             ["风力", "动物", "水力", "弹射"], 1,
             "苍耳果实倒刺挂在动物皮毛上被带到远处。"),
    QuizItem("椰子的果实依靠什么传播？",
             ["风力", "动物", "水力", "弹射"], 2,
             "椰子果实能漂浮在水面，随水流漂到新的地方。"),
    QuizItem("豌豆成熟时果皮突然开裂把种子弹出，属于（ ）。",
             ["风力传播", "动物传播", "水力传播", "弹射传播"], 3,
             "豌豆、油菜果实成熟开裂，把种子弹射出去。"),
    QuizItem("樱桃等肉果被动物取食后，种子靠什么传播？",
             ["风力", "动物（随粪便排出）", "水力", "弹射"], 1,
             "动物取食肉果后，种子随粪便排出而传播到远处。"),
    QuizItem("柳树的种子具有毛状结构，适合（ ）。",
             ["风力传播", "弹射传播", "动物传播", "水力传播"], 0,
             "柳树种子有毛状结构，可随风飘散。"),
    QuizItem("果实由（ ）组成。",
             ["果皮和种子", "种皮和胚", "花瓣和花萼", "柱头和子房"], 0,
             "果实由果皮和种子组成，果皮保护种子。"),
]

KINDS: List[str] = ["结构填空", "过程排序", "部位功能配对", "传播方式判断"]

_QUESTION_POOL: List[Question] = [
    Question("结构填空", "花的最外层、多为绿色的结构是（ ），主要起保护作用。", "花萼"),
    Question("结构填空", "雄蕊由（ ）和（ ）两部分组成。", "花药；花丝"),
    Question("结构填空", "雌蕊由（ ）、（ ）和（ ）三部分组成。", "柱头；花柱；子房"),
    Question("结构填空", "雌蕊中接受花粉的部位是（ ）。", "柱头"),
    Question("结构填空", "子房内含（ ），受精后子房发育成（ ）。", "胚珠；果实"),
    Question("结构填空", "花柄顶端膨大、花的各部位着生其上的结构是（ ）。", "花托"),
    Question("结构填空", "花冠色彩鲜艳，主要作用是（ ）。", "吸引传粉者（帮助传粉）"),
    Question("结构填空", "胚珠受精后发育成（ ），子房发育成（ ）。", "种子；果实"),
    Question("过程排序", "传粉过程的第一步是（ ）散发出来，落到（ ）上。", "花粉；柱头"),
    Question("过程排序", "花粉落到柱头上后萌发形成（ ），沿花柱伸入（ ）。", "花粉管；子房"),
    Question("过程排序", "受精时，精子沿花粉管进入（ ），与（ ）结合形成受精卵。", "胚珠；卵细胞"),
    Question("过程排序", "受精完成后，胚珠发育成（ ），子房发育成（ ）。", "种子；果实"),
    Question("过程排序", "传粉分为自花传粉与（ ）两种。", "异花传粉"),
    Question("过程排序", "按先后顺序写出受精过程的关键环节：花粉萌发→（ ）→精子进入胚珠→（ ）。",
             "花粉管伸入子房；形成受精卵"),
    Question("过程排序", "异花传粉中，花粉依靠（ ）或风力等到达另一朵花的柱头。", "昆虫"),
    Question("过程排序", "花粉落在柱头上后，受黏液刺激（ ）形成花粉管。", "萌发"),
    Question("部位功能配对", "（ ）将来发育成茎和叶。", "胚芽"),
    Question("部位功能配对", "（ ）将来发育成根。", "胚根"),
    Question("部位功能配对", "（ ）连接胚芽与胚根，将来发育成连接根和茎的部位。", "胚轴"),
    Question("部位功能配对", "（ ）储存或转运营养物质，供种子萌发利用。", "子叶"),
    Question("部位功能配对", "（ ）保护胚并防止水分过度散失。", "种皮"),
    Question("部位功能配对", "胚由胚芽、（ ）、胚根和子叶组成。", "胚轴"),
    Question("部位功能配对", "（ ）是新植物体的幼体，是种子最重要的部分。", "胚"),
    Question("部位功能配对", "（ ）是果实最外层的结构，保护种子。", "果皮"),
    Question("传播方式判断", "蒲公英的果实种子依靠（ ）传播。", "风力"),
    Question("传播方式判断", "苍耳果实依靠（ ）传播。", "动物"),
    Question("传播方式判断", "椰子果实依靠（ ）传播。", "水力"),
    Question("传播方式判断", "豌豆果实成熟开裂，依靠（ ）传播。", "弹射"),
    Question("传播方式判断", "樱桃等肉果被动物取食后，种子随（ ）传播到远处。", "粪便"),
    Question("传播方式判断", "柳树种子有毛状结构，适合（ ）传播。", "风力"),
    Question("传播方式判断", "莲的果实能漂浮水面，依靠（ ）传播。", "水力"),
    Question("传播方式判断", "果实和种子传播的意义是（ ）。", "扩大分布范围、繁衍后代"),
]


def _validate_entries(entries: Sequence[Tuple[str, ...]], label: str) -> None:
    """校验条目名称互不重复且所有字段非空，违规抛中文 ValueError。"""
    if not entries:
        raise ValueError("%s不能为空" % label)
    names = [entry[0] for entry in entries]
    if len(names) != len(set(names)):
        raise ValueError("%s名称存在重复" % label)
    for entry in entries:
        for field in entry:
            if not isinstance(field, str) or not field.strip():
                raise ValueError("%s存在空字段" % label)


def _validate_quiz_pool() -> None:
    """校验题目池：选项 4 个、互不相同、答案索引合法且答案包含在选项中。"""
    for item in _QUIZ_POOL:
        if not item.question or not item.explanation:
            raise ValueError("题目文本不能为空")
        if len(item.options) != 4:
            raise ValueError("题目选项必须为 4 个")
        if len(set(item.options)) != 4:
            raise ValueError("题目选项必须互不相同")
        if isinstance(item.answer, bool) or not isinstance(item.answer, int) or item.answer < 0 or item.answer > 3:
            raise ValueError("题目答案索引必须为 0..3")
        if item.options[item.answer] not in item.options:
            raise ValueError("题目答案必须包含在选项中")


_validate_entries(STRUCTURE, "花的结构")
_validate_entries(PROCESSES, "传粉与受精过程")
_validate_entries(SEED_PARTS, "种子结构")
_validate_entries(DISPERSAL, "传播方式")
_validate_entries(FRUIT_PARTS, "果实结构")
_validate_quiz_pool()


def normalize_process(text: str) -> str:
    """归一化过程名称（传粉/受精），未知名称抛中文 ValueError 并列出可选值。"""
    if not isinstance(text, str):
        raise ValueError("过程名称必须是字符串")
    name = text.strip()
    options = "、".join([entry[0] for entry in PROCESSES])
    if not name:
        raise ValueError("过程名称不能为空，可选：%s" % options)
    for entry in PROCESSES:
        if entry[0] == name:
            return entry[0]
    raise ValueError("未知的过程名称：%s，可选：%s" % (name, options))


def normalize_seed_part(text: str) -> str:
    """归一化种子部位名称，未知名称抛中文 ValueError 并列出可选值。"""
    if not isinstance(text, str):
        raise ValueError("种子部位名称必须是字符串")
    name = text.strip()
    options = "、".join([entry[0] for entry in SEED_PARTS])
    if not name:
        raise ValueError("种子部位名称不能为空，可选：%s" % options)
    for entry in SEED_PARTS:
        if entry[0] == name:
            return entry[0]
    raise ValueError("未知的种子部位名称：%s，可选：%s" % (name, options))


def process_info(name: str) -> Tuple[str, str]:
    """返回指定过程（传粉/受精）的（名称、步骤说明）。"""
    normalized = normalize_process(name)
    for entry in PROCESSES:
        if entry[0] == normalized:
            return entry
    raise ValueError("未找到过程：%s" % normalized)


def seed_part_info(name: str) -> Tuple[str, str]:
    """返回指定种子部位的（名称、功能）。"""
    normalized = normalize_seed_part(name)
    for entry in SEED_PARTS:
        if entry[0] == normalized:
            return entry
    raise ValueError("未找到种子部位：%s" % normalized)


def _check_count(count: int) -> int:
    """校验 count 在 1..30，违规抛中文 ValueError。"""
    if isinstance(count, bool) or not isinstance(count, int):
        raise ValueError("count 必须是整数")
    if count < 1 or count > 30:
        raise ValueError("count 必须在 1 到 30 之间，实际为 %s" % count)
    return count


def _check_seed(seed: int) -> int:
    """校验 seed 在 0..2**31-1，违规抛中文 ValueError。"""
    if isinstance(seed, bool) or not isinstance(seed, int):
        raise ValueError("seed 必须是整数")
    if seed < 0 or seed > 2 ** 31 - 1:
        raise ValueError("seed 必须在 0 到 2**31-1 之间，实际为 %s" % seed)
    return seed


def make_quiz(count: int, seed: int) -> List[QuizItem]:
    """按 seed 生成 count 道四选一题目，同 seed 结果一致。"""
    count = _check_count(count)
    seed = _check_seed(seed)
    rng = random.Random(seed)
    return list(rng.sample(_QUIZ_POOL, count))


def make_questions(count: int, seed: int) -> List[Question]:
    """按 seed 生成 count 道练习纸题目，题目类型混合分布。"""
    count = _check_count(count)
    seed = _check_seed(seed)
    rng = random.Random(seed)
    pool = list(_QUESTION_POOL)
    chosen: List[Question] = []
    if count >= len(KINDS):
        for kind in KINDS:
            candidates = [q for q in pool if q.kind == kind]
            picked = rng.choice(candidates)
            chosen.append(picked)
            pool.remove(picked)
        chosen.extend(rng.sample(pool, count - len(KINDS)))
    else:
        chosen.extend(rng.sample(pool, count))
    return chosen
