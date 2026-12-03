# -*- coding: utf-8 -*-
"""Shared data for FII Unit 8 (Flapper-Nozzle System)."""
from fii_common import eq, note

PAGES_SRC = 10
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Flapper-Nozzle System"
TITLE_VI = "Hệ thống Vòi phun–Cánh van"

HI_EN = [
    "Principle of operation.",
    "Displacement measurement.",
    "Reverse acting pneumatic relay.",
    "Current-to-pressure (I–P) converter.",
    "Differential pressure transmitter.",
]
HI_VI = [
    "Nguyên lý hoạt động.",
    "Đo dịch chuyển.",
    "Rơ le khí nén tác động ngược.",
    "Bộ chuyển đổi dòng sang áp (I–P).",
    "Bộ truyền áp suất chênh.",
]

EQ = [
    "G<sub>s</sub> = G<sub>s,0</sub> + K<sub>sf</sub> p<sub>0,p</sub>",
    "G<sub>u,s</sub> = G<sub>u,0</sub> + K<sub>np</sub> p<sub>0,p</sub> "
    "+ K<sub>nx</sub> x<sub>i,p</sub>",
    "G<sub>u</sub> = G<sub>u,0</sub> + (∂G<sub>u</sub>/∂p<sub>0</sub>)p<sub>0,p</sub> "
    "+ (∂G<sub>u</sub>/∂x<sub>i</sub>)x<sub>i,p</sub>",
    "p<sub>0</sub>V = MpRT<sub>0</sub>",
    "(G<sub>s,0</sub> + K<sub>sf</sub> p<sub>0,p</sub>)dt − "
    "(G<sub>u,0</sub> + K<sub>np</sub> p<sub>0,p</sub> + K<sub>nx</sub> x<sub>i,p</sub>)dt "
    "= dM = (V/RT)dp<sub>0</sub>",
    "(K<sub>np</sub> − K<sub>sf</sub>)p<sub>0,p</sub> + K<sub>nx</sub>x<sub>i,p</sub> "
    "= (V/RT) dp<sub>0,p</sub>/dt",
    "K = −K<sub>nx</sub>/(K<sub>np</sub> − K<sub>sf</sub>)",
    "τ = V/[RT(K<sub>np</sub> − K<sub>sf</sub>)]",
    "(τs + 1)p<sub>0,p</sub> = K x<sub>i,p</sub>",
    "p<sub>0,p</sub>/x<sub>i,p</sub> = K/(τs + 1)",
    "V<sub>o</sub>/V<sub>i</sub> = 1/[1 + R<sub>o</sub>/R<sub>i</sub> "
    "+ s C R<sub>o</sub>]",
    "(8.1) Q<sub>1</sub> = (πd<sub>1</sub><sup>2</sup>/4) "
    "C<sub>d1</sub>√[2(P<sub>s</sub> − P<sub>o</sub>)/ρ]",
    "(8.2) Q<sub>2</sub> = πd<sub>2</sub> x C<sub>d2</sub>√[2P<sub>o</sub>/ρ]",
    "P<sub>o</sub>/P<sub>s</sub> = 1/[1 + 16(d<sub>2</sub><sup>2</sup>x<sup>2</sup>/d<sub>1</sub><sup>4</sup>)]",
    "P<sub>n</sub> = P<sub>o</sub>/P<sub>s</sub>, "
    "x<sub>n</sub> = d<sub>2</sub>x/d<sub>1</sub><sup>2</sup>",
    "P<sub>n</sub> = 1/(1 + 16x<sub>n</sub><sup>2</sup>); "
    "at x<sub>n</sub> = 0.144, P<sub>n</sub> = 0.75 and dP<sub>n</sub>/dx<sub>n</sub> = −2.59",
    "p<sub>o</sub> = k(p<sub>1</sub> − p<sub>2</sub>) = "
    "(A<sub>b1</sub>l<sub>1</sub>)/(A<sub>b2</sub>l<sub>2</sub>)(p<sub>1</sub> − p<sub>2</sub>)",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "vòi phun–cánh van · bộ chuyển dịch sang áp suất · buồng áp suất · "
                "điểm lấy áp · tiết lưu cố định · tiết lưu tải · độ nhạy tĩnh · "
                "đường đặc tính · bộ truyền áp suất chênh · cân bằng lực · rơ le khí nén · "
                "bộ chuyển đổi dòng sang áp · áp suất dẫn · I/P áp điện</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> flapper–nozzle "
            "system · displacement-to-pressure converter · back chamber · fixed "
            "restriction · load restriction · static sensitivity · first-order system · "
            "force balance differential pressure transmitter · reverse acting air relay · "
            "current-to-pressure converter · pilot pressure · piezo-ceramic bender nozzle</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 145 là trang mở đầu chương mang số 8. Chương có 13 hình, "
            "17 dòng phương trình trình bày riêng và 9 tiêu đề `h4`. Lớp văn bản "
            "đảo thứ tự mục tiêu học tập và làm rối các biểu thức (8.1)–(8.2), "
            "nên bản dựng sắp xếp lại theo thứ tự in và khôi phục ký hiệu từ nhãn "
            "hình. Giữ nguyên các cách diễn đạt `discharge co-efficient`, "
            "`Slop = Knx`, `from a electronic controller`, `pressure indication in "
            "pressure gauge g2`, `nullifies the benefits` và `23 to 115 psi`. "
            "Không có ký tự CJK, dấu &amp; trần, từ cấm tiếng Tây Ban Nha hay dấu "
            "tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.145 is the "
        "chapter opener carrying chapter number 8. The chapter has 13 figures, "
        "17 displayed equation lines and 9 `h4` headings. The text layer scrambles "
        "the learning objectives and garbles Eqs. (8.1)–(8.2); the build restores "
        "printed order and reconstructs notation from the figure labels. Keep the "
        "printed expressions `discharge co-efficient`, `Slop = Knx`, "
        "`from a electronic controller`, `pressure indication in pressure gauge "
        "g2`, `nullifies the benefits` and `23 to 115 psi`. Every ampersand is "
        "escaped. There are no CJK characters, no bare ampersands, no Spanish guard "
        "hits and no Vietnamese leakage into the English prose."
    )


def _eqs(b, *idxs):
    for i in idxs:
        b.append(eq(EQ[i]))
