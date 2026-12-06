# -*- coding: utf-8 -*-
"""flower 命令行入口（结果走 stdout，错误走 stderr）。"""

import argparse
import sys
from typing import Optional, Sequence

from . import data
from . import render


def _ensure_utf8_console() -> None:
    """尝试将 stdout/stderr 重设为 utf-8 编码，失败则忽略。"""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (ValueError, OSError, AttributeError):
            pass


def _write_file(path: str, content: str) -> None:
    """以 utf-8 写入文件，OSError 转成中文 ValueError。"""
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
    except OSError as exc:
        raise ValueError("无法写入文件 %s：%s" % (path, exc))


def _print_structure() -> None:
    """输出花的结构（各部位含功能）。"""
    print("花的结构（至少六个部位，各含功能）")
    for name, func in data.STRUCTURE:
        print("%s：%s" % (name, func))
    print("注：雄蕊由花药与花丝组成，雌蕊由柱头、花柱与子房组成，子房内含胚珠。")


def _print_process(name: str) -> None:
    """输出传粉或受精过程说明。"""
    entry = data.process_info(name)
    n, steps = entry
    print("过程：%s" % n)
    print("说明：%s" % steps)


def _print_seed(name: str) -> None:
    """输出种子结构说明（部位含功能）。"""
    entry = data.seed_part_info(name)
    n, func = entry
    print("种子部位：%s" % n)
    print("功能：%s" % func)


def _print_fruit() -> None:
    """输出果实结构（果皮与种子）与果实种子的传播方式。"""
    print("果实与种子")
    print("果实由果皮和种子组成，是植物繁衍后代的重要结构：")
    for name, func in data.FRUIT_PARTS:
        print("%s：%s" % (name, func))
    print("果实和种子的传播方式：")
    for name, example in data.DISPERSAL:
        print("%s：%s" % (name, example))
    print("果实和种子传播到新的环境，有利于植物扩大分布范围、繁衍后代。")


def _print_quiz(count: int, seed: int) -> None:
    """输出四选一测验。"""
    items = data.make_quiz(count, seed)
    for i, item in enumerate(items, 1):
        print("%d. %s" % (i, item.question))
        for j, opt in enumerate(item.options):
            letter = chr(ord("A") + j)
            print("   %s. %s" % (letter, opt))
        answer_letter = chr(ord("A") + item.answer)
        print("   （答案：%s）%s" % (answer_letter, item.explanation))


def _run(args: argparse.Namespace) -> int:
    """根据解析后的参数执行对应子命令。"""
    command = args.command
    if command == "structure":
        _print_structure()
    elif command == "process":
        _print_process(args.name)
    elif command == "seed":
        _print_seed(args.name)
    elif command == "fruit":
        _print_fruit()
    elif command == "quiz":
        _print_quiz(args.count, args.seed)
    elif command == "cards":
        _write_file(args.output, render.render_cards())
        print("已生成卡片页：%s" % args.output)
    elif command == "sheet":
        questions = data.make_questions(args.count, args.seed)
        _write_file(args.output, render.render_sheet(questions, args.answers))
        print("已生成练习纸：%s" % args.output)
    elif command == "demo":
        _write_file(args.output, render.render_demo())
        print("已生成示意页：%s" % args.output)
    else:
        raise ValueError("未知子命令：%s" % command)
    return 0


def main(argv: Optional[Sequence[str]] = None) -> int:
    """命令行入口：成功返回 0，输入非法或写文件失败返回 2。"""
    _ensure_utf8_console()
    parser = argparse.ArgumentParser(
        prog="flower",
        description="初中生物：花、果实与种子知识工具（结构、传粉受精、种子、果实传播）",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("structure", help="输出花的结构（各部位含功能）")
    p_process = sub.add_parser("process", help="输出传粉与受精过程说明")
    p_process.add_argument("--name", required=True, help="过程名称：传粉/受精")
    p_seed = sub.add_parser("seed", help="输出种子结构说明")
    p_seed.add_argument("--name", required=True, help="种子部位名：种皮/胚/胚芽/胚轴/胚根/子叶")
    sub.add_parser("fruit", help="输出果实结构（果皮与种子）与传播方式")
    p_quiz = sub.add_parser("quiz", help="四选一测验")
    p_quiz.add_argument("--count", type=int, default=10, help="题目数量（1..30）")
    p_quiz.add_argument("--seed", type=int, default=1, help="随机种子（0..2**31-1）")
    p_cards = sub.add_parser("cards", help="生成花结构与种子结构知识卡 HTML")
    p_cards.add_argument("-o", "--output", required=True, help="输出 HTML 文件路径")
    p_sheet = sub.add_parser("sheet", help="生成 A4 练习纸 HTML")
    p_sheet.add_argument("--count", type=int, default=8, help="题目数量（1..30）")
    p_sheet.add_argument("--seed", type=int, default=1, help="随机种子（0..2**31-1）")
    p_sheet.add_argument("-o", "--output", required=True, help="输出 HTML 文件路径")
    p_sheet.add_argument("--answers", action="store_true", help="附带参考答案页")
    p_demo = sub.add_parser("demo", help="生成花结构与种子萌发示意 HTML")
    p_demo.add_argument("-o", "--output", required=True, help="输出 HTML 文件路径")
    args = parser.parse_args(argv)
    try:
        return _run(args)
    except (TypeError, ValueError) as exc:
        print("错误：%s" % exc, file=sys.stderr)
        return 2
