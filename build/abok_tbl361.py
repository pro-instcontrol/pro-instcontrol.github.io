# -*- coding: utf-8 -*-
"""ABOK Unit 36 (Project Management and Execution) - Table 36-1.

Transcribed from `work/abok_ch36_figures.md` and verified against the printed
page. The table has 18 rows per language: one header row, one subheader row,
12 contract rows, three footnote rows and one trailing blank row. Ratings,
contract-type codes and footnote text are retained verbatim in both
languages; headers, subheader labels and project constraints are translated.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import abok_common  # noqa: E402

HEAD_EN = ["Contract Type", "(Seller)", "(Shared)", "(Buyer)",
           "Project Constraint"]
HEAD_VI = ["Loại hợp đồng", "(Người bán)", "(Chia sẻ)", "(Người mua)",
           "Ràng buộc dự án"]

ROWS_EN = [
    ["", "Profit", "Quality", "Cost", ""],
    ["Cost-Plus", "0 / 1", "0 / *", "3 / #", "Content"],
    ["Cost-Plus", "0 / 1", "2 / *", "2 / #", "Schedule"],
    ["T&amp;M", "0 / 2", "0 / *", "3 / #", "Content"],
    ["T&amp;M", "0 / 2", "2 / *", "2 / #", "Schedule"],
    ["T&amp;M, NTE", "1 / 2", "0 / *", "1 / #", "Content"],
    ["T&amp;M, NTE", "3 / 2", "2 / *", "1 / #", "Schedule"],
    ["T&amp;M, NTE", "3 / 2", "2 / *", "1 / #", "Cost"],
    ["T&amp;M, NTE", "3 / 2", "3 / *", "1 / #", "Cost &amp; Schedule"],
    ["Lump Sum", "1 / 3", "0 / *", "3 / #", "Content"],
    ["Lump Sum", "3 / 3", "2 / *", "2 / #", "Schedule"],
    ["Lump Sum", "3 / 3", "2 / *", "0 / #", "Cost"],
    ["Lump Sum", "3 / 3", "3 / *", "0 / #", "Cost &amp; Schedule"],
    ["* High quality is the reward for all parties in all cases...",
     "", "", "", ""],
    ["# Low cost is the reward in all cases for the Buyer...",
     "", "", "", ""],
    ["( ) Indicates concerned party: Seller, or Buyer", "", "", "", ""],
    ["", "", "", "", ""],
]

ROWS_VI = [
    ["", "Lợi nhuận", "Chất lượng", "Chi phí", ""],
    ["Cost-Plus", "0 / 1", "0 / *", "3 / #", "Nội dung"],
    ["Cost-Plus", "0 / 1", "2 / *", "2 / #", "Tiến độ"],
    ["T&amp;M", "0 / 2", "0 / *", "3 / #", "Nội dung"],
    ["T&amp;M", "0 / 2", "2 / *", "2 / #", "Tiến độ"],
    ["T&amp;M, NTE", "1 / 2", "0 / *", "1 / #", "Nội dung"],
    ["T&amp;M, NTE", "3 / 2", "2 / *", "1 / #", "Tiến độ"],
    ["T&amp;M, NTE", "3 / 2", "2 / *", "1 / #", "Chi phí"],
    ["T&amp;M, NTE", "3 / 2", "3 / *", "1 / #", "Chi phí &amp; Tiến độ"],
    ["Lump Sum", "1 / 3", "0 / *", "3 / #", "Nội dung"],
    ["Lump Sum", "3 / 3", "2 / *", "2 / #", "Tiến độ"],
    ["Lump Sum", "3 / 3", "2 / *", "0 / #", "Chi phí"],
    ["Lump Sum", "3 / 3", "3 / *", "0 / #", "Chi phí &amp; Tiến độ"],
    ["* High quality is the reward for all parties in all cases...",
     "", "", "", ""],
    ["# Low cost is the reward in all cases for the Buyer...",
     "", "", "", ""],
    ["( ) Indicates concerned party: Seller, or Buyer", "", "", "", ""],
    ["", "", "", "", ""],
]

CAP = {
    "vi": "Bảng 36-1: Phân tích rủi ro/phần thưởng",
    "en": "Table 36-1: Risk/Reward Analysis",
}


def risk_reward(lang):
    """Table 36-1: Risk/Reward Analysis, 5 columns and 18 rows."""
    vi = lang == "vi"
    return abok_common.table(HEAD_VI if vi else HEAD_EN,
                             ROWS_VI if vi else ROWS_EN,
                             caption=CAP[lang])
