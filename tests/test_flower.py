# -*- coding: utf-8 -*-
"""flower 单元测试：仅使用 unittest，覆盖数据完整性、归一化、查询、题目、
渲染与 CLI 契约。测试产物均写入临时目录，不留在仓库。"""

import contextlib
import html.parser
import io
import os
import tempfile
import unittest
from typing import List, Optional, Tuple

import flower
from flower import data, render
from flower.cli import main


class _BalanceParser(html.parser.HTMLParser):
    """校验常见标签开闭平衡的 HTML 解析器。"""

    VOID_TAGS = {"meta", "br", "link", "img", "hr"}

    def __init__(self) -> None:
        html.parser.HTMLParser.__init__(self, convert_charrefs=True)
        self.stack: List[str] = []

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, str]]) -> None:
        if tag not in self.VOID_TAGS:
            self.stack.append(tag)

    def handle_endtag(self, tag: str) -> None:
        if tag in self.VOID_TAGS:
            return
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()
        elif tag in self.stack:
            self.stack.remove(tag)


def _parse_html(text: str) -> _BalanceParser:
    parser = _BalanceParser()
    parser.feed(text)
    parser.close()
    return parser


def _run_main(argv: List[str]) -> Tuple[int, str, str]:
    """执行 main 并返回（退出码、stdout、stderr）。"""
    out = io.StringIO()
    err = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = main(argv)
    return code, out.getvalue(), err.getvalue()


class TestDataIntegrity(unittest.TestCase):
    """数据完整性：名称互不重复且字段非空。"""

    def test_structure_names_unique(self) -> None:
        names = [entry[0] for entry in data.STRUCTURE]
        self.assertEqual(len(names), len(set(names)))

    def test_structure_fields_non_empty(self) -> None:
        for entry in data.STRUCTURE:
            for field in entry:
                self.assertTrue(isinstance(field, str) and field.strip())

    def test_structure_at_least_six(self) -> None:
        self.assertGreaterEqual(len(data.STRUCTURE), 6)

    def test_structure_expected_parts(self) -> None:
        names = [entry[0] for entry in data.STRUCTURE]
        for expected in ("花萼", "花冠", "雄蕊", "雌蕊", "花托"):
            self.assertIn(expected, names)

    def test_structure_contains_anther_filament(self) -> None:
        names = [entry[0] for entry in data.STRUCTURE]
        self.assertIn("花药", names)
        self.assertIn("花丝", names)

    def test_structure_contains_pistil_parts(self) -> None:
        names = [entry[0] for entry in data.STRUCTURE]
        for expected in ("柱头", "花柱", "子房"):
            self.assertIn(expected, names)

    def test_structure_each_has_function(self) -> None:
        for entry in data.STRUCTURE:
            self.assertTrue(len(entry[1]) >= 10)
            self.assertTrue(entry[1].endswith("。"))

    def test_processes_names_unique(self) -> None:
        names = [entry[0] for entry in data.PROCESSES]
        self.assertEqual(len(names), len(set(names)))

    def test_processes_fields_non_empty(self) -> None:
        for entry in data.PROCESSES:
            for field in entry:
                self.assertTrue(isinstance(field, str) and field.strip())

    def test_processes_expected(self) -> None:
        names = [entry[0] for entry in data.PROCESSES]
        for expected in ("传粉", "受精"):
            self.assertIn(expected, names)

    def test_seed_parts_names_unique(self) -> None:
        names = [entry[0] for entry in data.SEED_PARTS]
        self.assertEqual(len(names), len(set(names)))

    def test_seed_parts_fields_non_empty(self) -> None:
        for entry in data.SEED_PARTS:
            for field in entry:
                self.assertTrue(isinstance(field, str) and field.strip())

    def test_seed_parts_expected(self) -> None:
        names = [entry[0] for entry in data.SEED_PARTS]
        for expected in ("种皮", "胚", "胚芽", "胚轴", "胚根", "子叶"):
            self.assertIn(expected, names)

    def test_dispersal_names_unique(self) -> None:
        names = [entry[0] for entry in data.DISPERSAL]
        self.assertEqual(len(names), len(set(names)))

    def test_dispersal_fields_non_empty(self) -> None:
        for entry in data.DISPERSAL:
            for field in entry:
                self.assertTrue(isinstance(field, str) and field.strip())

    def test_dispersal_at_least_four(self) -> None:
        self.assertGreaterEqual(len(data.DISPERSAL), 4)

    def test_dispersal_expected_ways(self) -> None:
        names = [entry[0] for entry in data.DISPERSAL]
        for expected in ("风力传播", "动物传播", "水力传播", "弹射传播"):
            self.assertIn(expected, names)

    def test_fruit_parts_non_empty(self) -> None:
        self.assertTrue(data.FRUIT_PARTS)
        for entry in data.FRUIT_PARTS:
            for field in entry:
                self.assertTrue(isinstance(field, str) and field.strip())

    def test_fruit_parts_expected(self) -> None:
        names = [entry[0] for entry in data.FRUIT_PARTS]
        for expected in ("果皮", "种子"):
            self.assertIn(expected, names)

    def test_validate_entries_duplicate_raises(self) -> None:
        with self.assertRaises(ValueError):
            data._validate_entries([("a", "b"), ("a", "c")], "测试")

    def test_validate_entries_empty_field_raises(self) -> None:
        with self.assertRaises(ValueError):
            data._validate_entries([("a", "  ")], "测试")

    def test_validate_entries_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            data._validate_entries([], "测试")


class TestNormalize(unittest.TestCase):
    """名称归一化与未知名称报错。"""

    def test_normalize_process_pollination(self) -> None:
        self.assertEqual(data.normalize_process("传粉"), "传粉")

    def test_normalize_process_fertilization(self) -> None:
        self.assertEqual(data.normalize_process("受精"), "受精")

    def test_normalize_process_unknown_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.normalize_process("不存在的过程")

    def test_normalize_process_error_lists_options(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            data.normalize_process("结果")
        message = str(ctx.exception)
        self.assertIn("可选", message)
        for opt in ("传粉", "受精"):
            self.assertIn(opt, message)

    def test_normalize_process_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.normalize_process("")

    def test_normalize_process_whitespace(self) -> None:
        self.assertEqual(data.normalize_process("  传粉  "), "传粉")

    def test_normalize_process_non_string_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.normalize_process(123)

    def test_normalize_seed_part_known(self) -> None:
        for name in ("种皮", "胚", "胚芽", "胚轴", "胚根", "子叶"):
            self.assertEqual(data.normalize_seed_part(name), name)

    def test_normalize_seed_part_unknown_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.normalize_seed_part("胚乳")

    def test_normalize_seed_part_error_lists_options(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            data.normalize_seed_part("果皮")
        message = str(ctx.exception)
        self.assertIn("可选", message)
        for opt in ("种皮", "胚芽", "胚根", "子叶"):
            self.assertIn(opt, message)

    def test_normalize_seed_part_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.normalize_seed_part("   ")

    def test_normalize_seed_part_non_string_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.normalize_seed_part(None)


class TestLookup(unittest.TestCase):
    """传粉受精过程与种子部位查询。"""

    def test_process_info_pollination(self) -> None:
        entry = data.process_info("传粉")
        self.assertEqual(entry[0], "传粉")

    def test_process_info_pollination_contains_pollen(self) -> None:
        entry = data.process_info("传粉")
        self.assertIn("花粉", entry[1])
        self.assertIn("柱头", entry[1])

    def test_process_info_fertilization(self) -> None:
        entry = data.process_info("受精")
        self.assertEqual(entry[0], "受精")

    def test_process_info_fertilization_contains_tube(self) -> None:
        entry = data.process_info("受精")
        self.assertIn("花粉管", entry[1])
        self.assertIn("胚珠", entry[1])

    def test_process_info_unknown_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.process_info("开花")

    def test_seed_part_info_embryo(self) -> None:
        entry = data.seed_part_info("胚")
        self.assertEqual(entry[0], "胚")
        self.assertIn("胚芽", entry[1])

    def test_seed_part_info_seed_coat(self) -> None:
        entry = data.seed_part_info("种皮")
        self.assertEqual(entry[0], "种皮")
        self.assertIn("保护", entry[1])

    def test_seed_part_info_plumule(self) -> None:
        entry = data.seed_part_info("胚芽")
        self.assertIn("茎和叶", entry[1])

    def test_seed_part_info_radicle(self) -> None:
        entry = data.seed_part_info("胚根")
        self.assertIn("根", entry[1])

    def test_seed_part_info_axis(self) -> None:
        entry = data.seed_part_info("胚轴")
        self.assertIn("胚芽", entry[1])
        self.assertIn("胚根", entry[1])

    def test_seed_part_info_cotyledon(self) -> None:
        entry = data.seed_part_info("子叶")
        self.assertIn("营养", entry[1])

    def test_seed_part_info_unknown_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.seed_part_info("胚乳")


class TestQuiz(unittest.TestCase):
    """四选一题目生成。"""

    def test_quiz_count_one(self) -> None:
        items = data.make_quiz(1, 1)
        self.assertEqual(len(items), 1)

    def test_quiz_count_thirty(self) -> None:
        items = data.make_quiz(30, 1)
        self.assertEqual(len(items), 30)

    def test_quiz_count_zero_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.make_quiz(0, 1)

    def test_quiz_count_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.make_quiz(-3, 1)

    def test_quiz_count_over_thirty_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.make_quiz(31, 1)

    def test_quiz_count_bool_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.make_quiz(True, 1)

    def test_quiz_seed_reproducible(self) -> None:
        first = data.make_quiz(10, 7)
        second = data.make_quiz(10, 7)
        self.assertEqual(
            [item.question for item in first],
            [item.question for item in second],
        )

    def test_quiz_seed_zero_ok(self) -> None:
        items = data.make_quiz(5, 0)
        self.assertEqual(len(items), 5)

    def test_quiz_seed_max_ok(self) -> None:
        items = data.make_quiz(5, 2 ** 31 - 1)
        self.assertEqual(len(items), 5)

    def test_quiz_seed_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.make_quiz(5, -1)

    def test_quiz_seed_over_max_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.make_quiz(5, 2 ** 31)

    def test_quiz_seed_bool_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.make_quiz(5, False)

    def test_quiz_options_four(self) -> None:
        for item in data.make_quiz(10, 1):
            self.assertEqual(len(item.options), 4)

    def test_quiz_options_distinct(self) -> None:
        for item in data.make_quiz(30, 1):
            self.assertEqual(len(set(item.options)), 4)

    def test_quiz_answer_index_valid(self) -> None:
        for item in data.make_quiz(30, 1):
            self.assertGreaterEqual(item.answer, 0)
            self.assertLess(item.answer, 4)

    def test_quiz_answer_in_options(self) -> None:
        for item in data.make_quiz(30, 1):
            self.assertIn(item.options[item.answer], item.options)

    def test_quiz_fields_non_empty(self) -> None:
        for item in data.make_quiz(30, 1):
            self.assertTrue(item.question.strip())
            self.assertTrue(item.explanation.strip())
            for opt in item.options:
                self.assertTrue(opt.strip())

    def test_quiz_different_seeds_differ(self) -> None:
        first = [item.question for item in data.make_quiz(8, 1)]
        second = [item.question for item in data.make_quiz(8, 2)]
        self.assertNotEqual(first, second)

    def test_quiz_returns_quizitem(self) -> None:
        for item in data.make_quiz(5, 3):
            self.assertIsInstance(item, data.QuizItem)

    def test_quiz_covers_four_topics(self) -> None:
        text = "".join([item.question for item in data.make_quiz(30, 1)])
        self.assertIn("雄蕊", text)
        self.assertIn("受精", text)
        self.assertIn("胚", text)
        self.assertIn("传播", text)


class TestQuestions(unittest.TestCase):
    """练习纸题目生成。"""

    def test_questions_count_one(self) -> None:
        self.assertEqual(len(data.make_questions(1, 1)), 1)

    def test_questions_count_thirty(self) -> None:
        self.assertEqual(len(data.make_questions(30, 1)), 30)

    def test_questions_count_zero_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.make_questions(0, 1)

    def test_questions_count_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.make_questions(-1, 1)

    def test_questions_count_over_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.make_questions(31, 1)

    def test_questions_seed_reproducible(self) -> None:
        first = [(q.kind, q.text, q.answer) for q in data.make_questions(10, 5)]
        second = [(q.kind, q.text, q.answer) for q in data.make_questions(10, 5)]
        self.assertEqual(first, second)

    def test_questions_seed_zero_ok(self) -> None:
        self.assertEqual(len(data.make_questions(6, 0)), 6)

    def test_questions_seed_max_ok(self) -> None:
        self.assertEqual(len(data.make_questions(6, 2 ** 31 - 1)), 6)

    def test_questions_seed_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.make_questions(6, -2)

    def test_questions_seed_over_raises(self) -> None:
        with self.assertRaises(ValueError):
            data.make_questions(6, 2 ** 31)

    def test_questions_mixed_kinds(self) -> None:
        kinds = {q.kind for q in data.make_questions(8, 1)}
        self.assertEqual(kinds, set(data.KINDS))

    def test_questions_kinds_valid(self) -> None:
        for q in data.make_questions(10, 1):
            self.assertIn(q.kind, data.KINDS)

    def test_questions_kinds_expected(self) -> None:
        for expected in ("结构填空", "过程排序", "部位功能配对", "传播方式判断"):
            self.assertIn(expected, data.KINDS)

    def test_questions_answers_non_empty(self) -> None:
        for q in data.make_questions(20, 2):
            self.assertTrue(q.answer.strip())

    def test_questions_text_non_empty(self) -> None:
        for q in data.make_questions(20, 2):
            self.assertTrue(q.text.strip())

    def test_questions_kind_subset_when_small(self) -> None:
        for q in data.make_questions(2, 9):
            self.assertIn(q.kind, data.KINDS)


class TestRender(unittest.TestCase):
    """HTML/SVG 渲染与转义。"""

    def test_cards_parseable(self) -> None:
        parser = _parse_html(render.render_cards())
        self.assertEqual(parser.stack, [])

    def test_cards_contains_structure_names(self) -> None:
        html_text = render.render_cards()
        for name in ("花萼", "花冠", "雄蕊", "花药", "花丝", "雌蕊", "柱头", "花柱", "子房", "花托"):
            self.assertIn(name, html_text)

    def test_cards_contains_process_names(self) -> None:
        html_text = render.render_cards()
        for name in ("传粉", "受精"):
            self.assertIn(name, html_text)

    def test_cards_contains_seed_names(self) -> None:
        html_text = render.render_cards()
        for name in ("种皮", "胚芽", "胚轴", "胚根", "子叶"):
            self.assertIn(name, html_text)

    def test_cards_contains_dispersal_names(self) -> None:
        html_text = render.render_cards()
        for name in ("风力传播", "动物传播", "水力传播", "弹射传播"):
            self.assertIn(name, html_text)

    def test_sheet_parseable(self) -> None:
        questions = data.make_questions(8, 1)
        parser = _parse_html(render.render_sheet(questions, False))
        self.assertEqual(parser.stack, [])

    def test_sheet_contains_question_text(self) -> None:
        questions = data.make_questions(8, 1)
        html_text = render.render_sheet(questions, False)
        for q in questions:
            self.assertIn(q.text[:6], html_text)

    def test_sheet_no_answer_page_by_default(self) -> None:
        html_text = render.render_sheet(data.make_questions(8, 1), False)
        self.assertNotIn("参考答案", html_text)

    def test_sheet_with_answers_page(self) -> None:
        questions = data.make_questions(8, 1)
        html_text = render.render_sheet(questions, True)
        self.assertIn("参考答案", html_text)
        for q in questions:
            self.assertIn(q.answer[:4], html_text)

    def test_sheet_escapes_dynamic_text(self) -> None:
        bad = data.Question("结构填空", '<script>alert("x")</script>', '<b>答案</b>')
        html_text = render.render_sheet([bad], True)
        self.assertNotIn("<script>", html_text)
        self.assertIn("&lt;script&gt;", html_text)
        self.assertIn("&lt;b&gt;", html_text)

    def test_demo_parseable(self) -> None:
        parser = _parse_html(render.render_demo())
        self.assertEqual(parser.stack, [])

    def test_demo_contains_svg(self) -> None:
        html_text = render.render_demo()
        self.assertIn("<svg", html_text)
        self.assertIn("</svg>", html_text)

    def test_demo_contains_flower_labels(self) -> None:
        html_text = render.render_demo()
        for label in ("花冠", "花萼", "雄蕊", "雌蕊", "子房", "柱头", "花柱"):
            self.assertIn(label, html_text)

    def test_demo_contains_germination_labels(self) -> None:
        html_text = render.render_demo()
        for label in ("种子萌发", "胚根", "胚芽", "种皮"):
            self.assertIn(label, html_text)


class TestCLI(unittest.TestCase):
    """CLI 契约：退出码、stdout 与 stderr。"""

    def test_main_structure_code_zero(self) -> None:
        code, _, _ = _run_main(["structure"])
        self.assertEqual(code, 0)

    def test_main_structure_output(self) -> None:
        _, out, _ = _run_main(["structure"])
        for keyword in ("花萼", "花冠", "雄蕊", "雌蕊", "子房", "花托"):
            self.assertIn(keyword, out)

    def test_main_process_code_zero(self) -> None:
        code, _, _ = _run_main(["process", "--name", "传粉"])
        self.assertEqual(code, 0)

    def test_main_process_output(self) -> None:
        _, out, _ = _run_main(["process", "--name", "受精"])
        for keyword in ("受精", "花粉管", "胚珠"):
            self.assertIn(keyword, out)

    def test_main_process_unknown_code_two(self) -> None:
        code, _, _ = _run_main(["process", "--name", "开花"])
        self.assertEqual(code, 2)

    def test_main_process_unknown_stderr_chinese(self) -> None:
        _, _, err = _run_main(["process", "--name", "开花"])
        self.assertIn("错误：", err)
        self.assertIn("可选", err)

    def test_main_seed_code_zero(self) -> None:
        code, _, _ = _run_main(["seed", "--name", "胚"])
        self.assertEqual(code, 0)

    def test_main_seed_output(self) -> None:
        _, out, _ = _run_main(["seed", "--name", "胚芽"])
        for keyword in ("胚芽", "茎和叶"):
            self.assertIn(keyword, out)

    def test_main_seed_unknown_code_two(self) -> None:
        code, _, _ = _run_main(["seed", "--name", "胚乳"])
        self.assertEqual(code, 2)

    def test_main_seed_unknown_stderr_chinese(self) -> None:
        _, _, err = _run_main(["seed", "--name", "胚乳"])
        self.assertIn("错误：", err)
        self.assertIn("可选", err)

    def test_main_fruit_code_zero(self) -> None:
        code, _, _ = _run_main(["fruit"])
        self.assertEqual(code, 0)

    def test_main_fruit_output(self) -> None:
        _, out, _ = _run_main(["fruit"])
        for keyword in ("果皮", "种子", "风力传播", "动物传播", "水力传播", "弹射传播"):
            self.assertIn(keyword, out)

    def test_main_quiz_code_zero(self) -> None:
        code, _, _ = _run_main(["quiz", "--count", "5", "--seed", "1"])
        self.assertEqual(code, 0)

    def test_main_quiz_output_has_answer(self) -> None:
        _, out, _ = _run_main(["quiz", "--count", "5", "--seed", "1"])
        self.assertIn("答案", out)
        self.assertIn("A.", out)

    def test_main_quiz_invalid_count_code_two(self) -> None:
        code, _, err = _run_main(["quiz", "--count", "0", "--seed", "1"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_quiz_invalid_seed_code_two(self) -> None:
        code, _, err = _run_main(["quiz", "--count", "5", "--seed", "-1"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_cards_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "cards.html")
            code, _, _ = _run_main(["cards", "-o", target])
            self.assertEqual(code, 0)
            self.assertTrue(os.path.exists(target))
            with open(target, "r", encoding="utf-8") as f:
                self.assertIn("知识卡", f.read())

    def test_main_cards_output_parseable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "cards.html")
            _run_main(["cards", "-o", target])
            with open(target, "r", encoding="utf-8") as f:
                parser = _parse_html(f.read())
            self.assertEqual(parser.stack, [])

    def test_main_cards_bad_path_code_two(self) -> None:
        code, _, err = _run_main(["cards", "-o", "/nonexistent_dir_flower/x.html"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_sheet_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "sheet.html")
            code, _, _ = _run_main(["sheet", "--count", "8", "--seed", "1", "-o", target])
            self.assertEqual(code, 0)
            self.assertTrue(os.path.exists(target))

    def test_main_sheet_answers_flag(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "sheet.html")
            code, _, _ = _run_main(["sheet", "--count", "8", "--seed", "1", "-o", target, "--answers"])
            self.assertEqual(code, 0)
            with open(target, "r", encoding="utf-8") as f:
                self.assertIn("参考答案", f.read())

    def test_main_sheet_bad_path_code_two(self) -> None:
        code, _, err = _run_main(["sheet", "-o", "/nonexistent_dir_flower/x.html"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_sheet_invalid_count_code_two(self) -> None:
        code, _, err = _run_main(["sheet", "--count", "99", "-o", "/tmp/flower_sheet.html"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_demo_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "demo.html")
            code, _, _ = _run_main(["demo", "-o", target])
            self.assertEqual(code, 0)
            self.assertTrue(os.path.exists(target))
            with open(target, "r", encoding="utf-8") as f:
                self.assertIn("<svg", f.read())

    def test_main_demo_bad_path_code_two(self) -> None:
        code, _, err = _run_main(["demo", "-o", "/nonexistent_dir_flower/x.html"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_help_exits_zero(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(SystemExit) as ctx:
                main(["--help"])
        self.assertEqual(ctx.exception.code, 0)

    def test_main_no_command_exits_two(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as ctx:
                    main([])
        self.assertEqual(ctx.exception.code, 2)

    def test_main_cards_missing_output_exits_two(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as ctx:
                    main(["cards"])
        self.assertEqual(ctx.exception.code, 2)


class TestMeta(unittest.TestCase):
    """版本与导出 API。"""

    def test_version(self) -> None:
        self.assertEqual(flower.__version__, "0.1.0")

    def test_exports_available(self) -> None:
        for name in flower.__all__:
            self.assertTrue(hasattr(flower, name), name)

    def test_quizitem_fields(self) -> None:
        item = data.QuizItem("q", ["a", "b", "c", "d"], 0, "e")
        self.assertEqual(item.question, "q")
        self.assertEqual(item.answer, 0)
        self.assertEqual(item.explanation, "e")

    def test_question_fields(self) -> None:
        q = data.Question("kind", "text", "answer")
        self.assertEqual(q.kind, "kind")
        self.assertEqual(q.text, "text")
        self.assertEqual(q.answer, "answer")


if __name__ == "__main__":
    unittest.main()
