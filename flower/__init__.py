# -*- coding: utf-8 -*-
"""初中生物：花、果实与种子知识工具。

包含花的结构（花萼、花冠、雄蕊（花药+花丝）、雌蕊（柱头+花柱+子房）、花托）、
传粉与受精过程（花粉→柱头→花粉管→胚珠受精）、种子结构（种皮/胚芽/胚轴/胚根/子叶）、
果实结构与果实种子的传播方式（风/动物/水/弹射），
并提供四选一测验、A4 练习纸与 HTML 知识卡/示意页生成。
本包中的生物知识均为教学简化内容。
"""

from .data import (
    DISPERSAL,
    FRUIT_PARTS,
    PROCESSES,
    Question,
    QuizItem,
    SEED_PARTS,
    STRUCTURE,
    make_questions,
    make_quiz,
    normalize_process,
    normalize_seed_part,
    process_info,
    seed_part_info,
)
from .render import render_cards, render_demo, render_sheet

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "STRUCTURE",
    "PROCESSES",
    "SEED_PARTS",
    "DISPERSAL",
    "FRUIT_PARTS",
    "QuizItem",
    "Question",
    "normalize_process",
    "normalize_seed_part",
    "process_info",
    "seed_part_info",
    "make_quiz",
    "make_questions",
    "render_cards",
    "render_sheet",
    "render_demo",
]
