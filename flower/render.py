# -*- coding: utf-8 -*-
"""flower 渲染模块：知识卡、练习纸与示意页（HTML/SVG，字符串拼接 + html.escape）。"""

import html
from typing import List, Sequence

from . import data
from .data import Question

_CSS = (
    "body{font-family:'PingFang SC','Microsoft YaHei',sans-serif;max-width:920px;"
    "margin:20px auto;padding:0 16px;color:#333;}"
    "h1{color:#3a6b35;}"
    "h2{color:#3a6b35;border-left:4px solid #6ba85f;padding-left:8px;margin-top:28px;}"
    ".cards{display:flex;flex-wrap:wrap;gap:12px;}"
    ".card{border:1px solid #d8e8d0;border-radius:8px;padding:10px 14px;width:264px;"
    "background:#f8fcf6;box-sizing:border-box;}"
    ".card h3{margin:0 0 6px;color:#2f7d2a;}"
    ".card p{margin:4px 0;font-size:14px;line-height:1.6;}"
    ".note{color:#888;font-size:13px;}"
    ".sheet-head{text-align:center;}"
    ".meta{color:#555;}"
    ".question{margin:14px 0;padding:10px;border:1px solid #ddd;border-radius:6px;}"
    ".question .no{font-weight:bold;margin-right:6px;}"
    ".blank{color:#999;letter-spacing:2px;}"
    ".page-break{page-break-before:always;}"
    "@media print{.page-break{page-break-before:always;}}"
    "svg{width:100%;height:auto;border:1px solid #e5e5e5;border-radius:8px;background:#fafef8;}"
)


def _page(title: str, body: str) -> str:
    """组装完整 HTML 页面，标题与正文文本均经 html.escape。"""
    parts = [
        "<!DOCTYPE html>",
        '<html lang="zh-CN">',
        "<head>",
        '<meta charset="utf-8">',
        "<title>%s</title>" % html.escape(title),
        "<style>",
        _CSS,
        "</style>",
        "</head>",
        "<body>",
        body,
        "</body>",
        "</html>",
    ]
    return "\n".join(parts)


def render_cards() -> str:
    """生成花、果实与种子知识卡 HTML（结构、传粉受精、种子、传播方式）。"""
    body_parts: List[str] = []
    body_parts.append('<h1>花、果实与种子知识卡</h1>')
    body_parts.append('<p class="note">数据为初中生物教学简化内容</p>')

    body_parts.append('<h2>花的结构</h2>')
    body_parts.append('<div class="cards">')
    for name, func in data.STRUCTURE:
        body_parts.append('<div class="card">')
        body_parts.append('<h3>%s</h3>' % html.escape(name))
        body_parts.append('<p>功能：%s</p>' % html.escape(func))
        body_parts.append('</div>')
    body_parts.append('</div>')

    body_parts.append('<h2>传粉与受精</h2>')
    body_parts.append('<div class="cards">')
    for name, steps in data.PROCESSES:
        body_parts.append('<div class="card">')
        body_parts.append('<h3>%s</h3>' % html.escape(name))
        body_parts.append('<p>%s</p>' % html.escape(steps))
        body_parts.append('</div>')
    body_parts.append('</div>')

    body_parts.append('<h2>种子的结构</h2>')
    body_parts.append('<div class="cards">')
    for name, func in data.SEED_PARTS:
        body_parts.append('<div class="card">')
        body_parts.append('<h3>%s</h3>' % html.escape(name))
        body_parts.append('<p>功能：%s</p>' % html.escape(func))
        body_parts.append('</div>')
    body_parts.append('</div>')

    body_parts.append('<h2>果实与种子传播</h2>')
    body_parts.append('<div class="cards">')
    for name, func in data.FRUIT_PARTS:
        body_parts.append('<div class="card">')
        body_parts.append('<h3>%s</h3>' % html.escape(name))
        body_parts.append('<p>功能：%s</p>' % html.escape(func))
        body_parts.append('</div>')
    for name, example in data.DISPERSAL:
        body_parts.append('<div class="card">')
        body_parts.append('<h3>%s</h3>' % html.escape(name))
        body_parts.append('<p>例子：%s</p>' % html.escape(example))
        body_parts.append('</div>')
    body_parts.append('</div>')

    return _page("花、果实与种子知识卡", "\n".join(body_parts))


def render_sheet(questions: Sequence[Question], answers: bool) -> str:
    """生成 A4 练习纸 HTML，answers 为 True 时附带参考答案页。"""
    body_parts: List[str] = []
    body_parts.append('<div class="sheet-head">')
    body_parts.append('<h1>花、果实与种子练习纸</h1>')
    body_parts.append('<p class="meta">姓名：__________　日期：__________　得分：__________</p>')
    body_parts.append('</div>')
    body_parts.append('<p class="note">数据为初中生物教学简化内容</p>')
    for i, q in enumerate(questions, 1):
        body_parts.append('<div class="question">')
        body_parts.append('<p><span class="no">%d.</span>%s</p>' % (i, html.escape("%s　%s" % (q.kind, q.text))))
        body_parts.append('<p class="blank">答：＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿</p>')
        body_parts.append('</div>')
    if answers:
        body_parts.append('<div class="page-break"></div>')
        body_parts.append('<h2>参考答案</h2>')
        for i, q in enumerate(questions, 1):
            body_parts.append('<p><span class="no">%d.</span>%s</p>' % (i, html.escape(q.answer)))
    return _page("花、果实与种子练习纸", "\n".join(body_parts))


def render_demo() -> str:
    """生成花结构剖面示意（SVG）与种子萌发示意页。"""
    svg_parts = [
        '<svg viewBox="0 0 800 560" xmlns="http://www.w3.org/2000/svg">',
        '<text x="200" y="30" font-size="18" text-anchor="middle" fill="#3a6b35">%s</text>' % html.escape("花的结构剖面示意"),
        # 花瓣（花冠）
        '<ellipse cx="110" cy="150" rx="55" ry="24" fill="#f6c7d0" stroke="#d98"/>',
        '<ellipse cx="150" cy="110" rx="50" ry="22" fill="#f6c7d0" stroke="#d98"/>',
        '<ellipse cx="205" cy="95" rx="50" ry="22" fill="#f6c7d0" stroke="#d98"/>',
        '<ellipse cx="265" cy="110" rx="50" ry="22" fill="#f6c7d0" stroke="#d98"/>',
        '<ellipse cx="290" cy="150" rx="55" ry="24" fill="#f6c7d0" stroke="#d98"/>',
        '<text x="200" y="70" font-size="13" text-anchor="middle" fill="#a55">%s</text>' % html.escape("花冠（花瓣）"),
        # 花萼
        '<path d="M70,300 L95,220 L105,240 L115,215 L125,240 L135,215 L145,240 L155,220 L165,250 L170,300 Z" fill="#8fbf6a" stroke="#5a8"/>',
        '<text x="120" y="330" font-size="12" text-anchor="middle" fill="#4a7">%s</text>' % html.escape("花萼"),
        # 雄蕊：花药 + 花丝
        '<line x1="160" y1="180" x2="150" y2="260" stroke="#7a7" stroke-width="3"/>',
        '<ellipse cx="163" cy="172" rx="14" ry="9" fill="#e8c86a" stroke="#b98"/>',
        '<line x1="240" y1="180" x2="250" y2="260" stroke="#7a7" stroke-width="3"/>',
        '<ellipse cx="237" cy="172" rx="14" ry="9" fill="#e8c86a" stroke="#b98"/>',
        '<text x="300" y="165" font-size="13" text-anchor="start" fill="#776">%s</text>' % html.escape("雄蕊（花药+花丝）"),
        # 雌蕊：柱头 + 花柱 + 子房
        '<circle cx="200" cy="165" r="9" fill="#cfe8c0" stroke="#5a8"/>',
        '<line x1="200" y1="174" x2="200" y2="240" stroke="#5a8" stroke-width="4"/>',
        '<ellipse cx="200" cy="262" rx="42" ry="26" fill="#dff0d4" stroke="#4a7"/>',
        '<circle cx="185" cy="258" r="7" fill="#9bc78a"/>',
        '<circle cx="205" cy="268" r="7" fill="#9bc78a"/>',
        '<circle cx="215" cy="252" r="7" fill="#9bc78a"/>',
        '<text x="200" y="316" font-size="13" text-anchor="middle" fill="#3a7">%s</text>' % html.escape("雌蕊：柱头、花柱、子房（含胚珠）"),
        # 种子萌发示意（右侧）
        '<text x="600" y="30" font-size="18" text-anchor="middle" fill="#3a6b35">%s</text>' % html.escape("种子萌发示意"),
        '<ellipse cx="600" cy="200" rx="46" ry="30" fill="#e8d9b0" stroke="#a97"/>',
        '<text x="600" y="196" font-size="12" text-anchor="middle" fill="#665">%s</text>' % html.escape("种皮"),
        '<text x="600" y="214" font-size="12" text-anchor="middle" fill="#665">%s</text>' % html.escape("胚"),
        '<path d="M600,230 C598,280 596,310 588,340" stroke="#5a8" stroke-width="5" fill="none"/>',
        '<text x="560" y="360" font-size="12" text-anchor="middle" fill="#3a7">%s</text>' % html.escape("胚根→根"),
        '<path d="M600,170 C602,130 598,110 592,92" stroke="#5a8" stroke-width="5" fill="none"/>',
        '<text x="545" y="80" font-size="12" text-anchor="middle" fill="#3a7">%s</text>' % html.escape("胚芽→茎和叶"),
        '<path d="M580,150 L560,120 L590,128 Z" fill="#8fbf6a" stroke="#5a8"/>',
        '<path d="M620,150 L640,120 L610,128 Z" fill="#8fbf6a" stroke="#5a8"/>',
        '<text x="600" y="440" font-size="13" text-anchor="middle" fill="#333">%s</text>' % html.escape(
            "种子萌发时胚根先突破种皮发育成根，胚芽发育成茎和叶"),
        "</svg>",
    ]
    body_parts: List[str] = ['<h1>花的结构与种子萌发示意</h1>']
    body_parts.append('<p class="note">数据为初中生物教学简化内容</p>')
    body_parts.append("\n".join(svg_parts))
    body_parts.append(
        "<p>花由花萼、花冠、雄蕊（花药+花丝）、雌蕊（柱头+花柱+子房）与花托组成；"
        "传粉后花粉萌发形成花粉管伸入子房，精子进入胚珠完成受精；"
        "受精后子房发育成果实、胚珠发育成种子。种子萌发时胚根先突破种皮发育成根，胚芽发育成茎和叶。</p>"
    )
    return _page("花的结构与种子萌发示意", "\n".join(body_parts))
