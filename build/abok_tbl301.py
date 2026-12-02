# -*- coding: utf-8 -*-
"""ABOK Unit 30 (Custom Software) - Table 30-1.

Transcribed from `work/abok_ch30_brief.md`, which was checked against the
page render `work/abok_p376.png`. Printed quirks are kept: `Java Script`
with a space, `Visual Basic.net` with a lowercase `n`, `C# (C-Sharp)`,
`W3C standard web browser` and the terminal period in the Visual Basic
comment.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import abok_common  # noqa: E402

HEAD_EN = ["Programming Language", "Platform", "Comments"]
HEAD_VI = ["Ngôn ngữ lập trình", "Nền tảng", "Ghi chú"]

ROWS_EN = [
    ["C", "Windows, Linux, Embedded",
     "Detailed system programming and drivers"],
    ["C++", "Windows, Linux, Embedded",
     "Object-oriented programming for systems and drivers"],
    ["Java", "Windows, Sun, Linux",
     "Simplified form of C++; requires Java Virtual Machine (JVM)"],
    ["Java Script", "Windows, Linux",
     "Web page scripting language"],
    ["C# (C-Sharp)", "Windows",
     "Microsoft version of Java, requires C# class library or the "
     ".NET engine, supports the ActiveX environment"],
    ["Visual Basic.net", "Windows",
     "A visual programming environment for Windows based on use of the "
     ".NET engine, supports ActiveX environment."],
    ["HTML, XHTML", "W3C standard web browser",
     "Universal graphical display construction language"],
    ["XML/DTD", "Any web browser or database",
     "Universal system-independent tagged data language"],
]

ROWS_VI = [
    ["C", "Windows, Linux, Embedded",
     "Lập trình hệ thống chi tiết và trình điều khiển"],
    ["C++", "Windows, Linux, Embedded",
     "Lập trình hướng đối tượng cho hệ thống và trình điều khiển"],
    ["Java", "Windows, Sun, Linux",
     "Dạng đơn giản hóa của C++; yêu cầu Java Virtual Machine (JVM)"],
    ["Java Script", "Windows, Linux",
     "Ngôn ngữ kịch bản cho trang web"],
    ["C# (C-Sharp)", "Windows",
     "Phiên bản của Microsoft dành cho Java, yêu cầu thư viện lớp C# "
     "hoặc công cụ .NET, hỗ trợ môi trường ActiveX"],
    ["Visual Basic.net", "Windows",
     "Môi trường lập trình trực quan cho Windows dựa trên việc sử dụng "
     "công cụ .NET, hỗ trợ môi trường ActiveX."],
    ["HTML, XHTML", "W3C standard web browser",
     "Ngôn ngữ phổ dụng để xây dựng màn hình đồ họa"],
    ["XML/DTD", "Any web browser or database",
     "Ngôn ngữ dữ liệu có thẻ độc lập với hệ thống phổ dụng"],
]

CAP = {
    "vi": "Bảng 30-1 · Các ngôn ngữ lập trình hiện đại cho hệ thống tự động hóa",
    "en": "Table 30-1 · Modern Programming Languages for Automation Systems",
}


def programming_languages(lang):
    """Table 30-1: eight printed rows plus the header."""
    vi = lang == "vi"
    return abok_common.table(HEAD_VI if vi else HEAD_EN,
                             ROWS_VI if vi else ROWS_EN,
                             CAP[lang])
