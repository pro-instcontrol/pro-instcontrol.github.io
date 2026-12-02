# -*- coding: utf-8 -*-
"""Reliability (ABOK Unit 19) — four bilingual tables.

Transcribed from work/abok_ch19_survey.md (authoritative table data) and
formatted to work/abok_ch19_brief.md. Printed codes and values are kept
verbatim in both languages: Fail-Danger, Fail-Safe, Annunciation, No Effect,
the `50% Fail-Safe / 50% Fail-Danger` split, trailing asterisk markers, and
the 1oo1 / 1oo2 / 2oo2 / 1oo1D / 2oo3 / 2oo2D / 1oo2D architecture codes with
their unit and output-switch counts. Only descriptive cells are translated.
The printed footnote `* unpredictable - assume worst case` is retained in
both languages as a caption suffix for Tables 19-2 and 19-3.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import abok_common  # noqa: E402


_FN = '<span class="fn">* unpredictable - assume worst case</span>'


# -------------------------------------------------------------- Table 19-1
HEAD_TX_EN = ["Instrument Failure Mode", "SIF Failure Mode"]
HEAD_TX_VI = ["Chế độ hỏng của thiết bị", "Chế độ hỏng của SIF"]

ROWS_TX_EN = [
    ["Frozen output", "Fail-Danger"],
    ["Output to upper limit", "Fail-Safe"],
    ["Output to lower limit", "Fail-Danger"],
    ["Diagnostic failure", "Annunciation"],
    ["Communication failure", "No Effect"],
    ["Drifting / erratic output", "Fail-Danger"],
]

ROWS_TX_VI = [
    ["Đầu ra bị đông cứng", "Fail-Danger"],
    ["Đầu ra về giới hạn trên", "Fail-Safe"],
    ["Đầu ra về giới hạn dưới", "Fail-Danger"],
    ["Lỗi chẩn đoán", "Annunciation"],
    ["Lỗi truyền thông", "No Effect"],
    ["Đầu ra trôi / dao động không ổn định", "Fail-Danger"],
]

CAP_TX = {
    "vi": "Bảng 19-1 · Phân loại chế độ hỏng của bộ phát",
    "en": "Table 19-1 · Transmitter Failure Mode Categories",
}


# -------------------------------------------------------------- Table 19-2
HEAD_PL_EN = ["Instrument Failure Mode", "SIF Failure mode"]
HEAD_PL_VI = ["Chế độ hỏng của thiết bị", "Chế độ hỏng của SIF"]

ROWS_PL_EN = [
    ["Input stuck High", "Fail-Danger"],
    ["Input stuck low", "Fail-Safe"],
    ["Input circuit oscillates", "Fail-Danger*"],
    ["Output stuck high", "Fail-Danger"],
    ["Output stuck low", "Fail-Safe"],
    ["Improper CPU execution", "50% Fail-Safe / 50% Fail-Danger"],
    ["Memory transient failure", "50% Fail-Safe / 50% Fail-Danger"],
    ["Memory permanent failure", "50% Fail-Safe / 50% Fail-Danger"],
    ["Power supply low (out of tolerance)", "Fail-Danger*"],
    ["Power supply high (out of tolerance)", "Fail-Danger*"],
    ["Power supply zero", "Fail-Safe"],
    ["Diagnostic timer failure", "Annunciation"],
    ["Loss of communication link", "No Effect"],
    ["Display panel failed", "No Effect"],
]

ROWS_PL_VI = [
    ["Đầu vào kẹt ở mức cao", "Fail-Danger"],
    ["Đầu vào kẹt ở mức thấp", "Fail-Safe"],
    ["Mạch đầu vào dao động", "Fail-Danger*"],
    ["Đầu ra kẹt ở mức cao", "Fail-Danger"],
    ["Đầu ra kẹt ở mức thấp", "Fail-Safe"],
    ["CPU thực thi không đúng", "50% Fail-Safe / 50% Fail-Danger"],
    ["Lỗi thoáng qua của bộ nhớ", "50% Fail-Safe / 50% Fail-Danger"],
    ["Lỗi vĩnh viễn của bộ nhớ", "50% Fail-Safe / 50% Fail-Danger"],
    ["Nguồn cấp thấp (ngoài dung sai)", "Fail-Danger*"],
    ["Nguồn cấp cao (ngoài dung sai)", "Fail-Danger*"],
    ["Nguồn cấp bằng không", "Fail-Safe"],
    ["Lỗi bộ định thời chẩn đoán", "Annunciation"],
    ["Mất liên kết truyền thông", "No Effect"],
    ["Bảng hiển thị hỏng", "No Effect"],
]

CAP_PL = {
    "vi": "Bảng 19-2 · Phân loại chế độ hỏng của PLC<br>" + _FN,
    "en": "Table 19-2 · PLC Failure Mode Categories<br>" + _FN,
}


# -------------------------------------------------------------- Table 19-3
HEAD_FE_EN = ["Instrument Failure Mode", "SIF Failure mode"]
HEAD_FE_VI = ["Chế độ hỏng của thiết bị", "Chế độ hỏng của SIF"]

ROWS_FE_EN = [
    ["Solenoid plunger stuck", "Fail-Danger"],
    ["Solenoid coil burnout", "Fail-Safe"],
    ["Actuator shaft failure", "Fail-Danger*"],
    ["Actuator seal failure", "Fail-Safe"],
    ["Actuator spring failure", "Fail-Danger"],
    ["Actuator structure failure - air", "Fail-Safe"],
    ["Actuator structure failure - binding", "Fail-Danger*"],
    ["Valve shaft failure", "Fail-Danger*"],
    ["Valve external seal failure", "No Effect"],
    ["Valve internal seal damage", "Fail-Danger"],
    ["Valve ball stuck in position", "Fail-Danger"],
]

ROWS_FE_VI = [
    ["Piston solenoid bị kẹt", "Fail-Danger"],
    ["Cuộn dây solenoid cháy", "Fail-Safe"],
    ["Hỏng trục bộ truyền động", "Fail-Danger*"],
    ["Hỏng gioăng bộ truyền động", "Fail-Safe"],
    ["Hỏng lò xo bộ truyền động", "Fail-Danger"],
    ["Hỏng kết cấu bộ truyền động - khí nén", "Fail-Safe"],
    ["Hỏng kết cấu bộ truyền động - kẹt", "Fail-Danger*"],
    ["Hỏng trục van", "Fail-Danger*"],
    ["Hỏng gioăng ngoài của van", "No Effect"],
    ["Hư hỏng gioăng trong của van", "Fail-Danger"],
    ["Bi van bị kẹt ở vị trí", "Fail-Danger"],
]

CAP_FE = {
    "vi": "Bảng 19-3 · Phân loại chế độ hỏng của phần tử cuối<br>" + _FN,
    "en": "Table 19-3 · Final Element Failure Mode Categories<br>" + _FN,
}


# -------------------------------------------------------------- Table 19-4
HEAD_AR_EN = ["Architecture", "Number of units", "Output Switches", "Objective"]
HEAD_AR_VI = ["Cấu trúc", "Số đơn vị", "Công tắc đầu ra", "Mục tiêu"]

ROWS_AR_EN = [
    ["1oo1", "1", "1", "Base unit"],
    ["1oo2", "2", "2", "High Safety"],
    ["2oo2", "2", "2", "Maintain output"],
    ["1oo1D", "1", "2", "High Safety"],
    ["2oo3", "3", "6", "Safety and Availability"],
    ["2oo2D", "2", "4", "Safety and Availability"],
    ["1oo2D", "2", "4", "Safety and Availability"],
]

ROWS_AR_VI = [
    ["1oo1", "1", "1", "Đơn vị cơ sở"],
    ["1oo2", "2", "2", "An toàn cao"],
    ["2oo2", "2", "2", "Duy trì đầu ra"],
    ["1oo1D", "1", "2", "An toàn cao"],
    ["2oo3", "3", "6", "An toàn và khả năng sẵn có"],
    ["2oo2D", "2", "4", "An toàn và khả năng sẵn có"],
    ["1oo2D", "2", "4", "An toàn và khả năng sẵn có"],
]

CAP_AR = {
    "vi": "Bảng 19-4 · Cấu trúc dự phòng thông dụng",
    "en": "Table 19-4 · Common Redundant Architectures",
}


def transmitter(lang):
    """Table 19-1: transmitter failure modes, six data rows."""
    vi = lang == "vi"
    return abok_common.table(HEAD_TX_VI if vi else HEAD_TX_EN,
                             ROWS_TX_VI if vi else ROWS_TX_EN,
                             CAP_TX[lang])


def plc(lang):
    """Table 19-2: PLC failure modes, 14 data rows plus the printed footnote."""
    vi = lang == "vi"
    return abok_common.table(HEAD_PL_VI if vi else HEAD_PL_EN,
                             ROWS_PL_VI if vi else ROWS_PL_EN,
                             CAP_PL[lang])


def final_element(lang):
    """Table 19-3: final element failure modes, 11 data rows plus footnote."""
    vi = lang == "vi"
    return abok_common.table(HEAD_FE_VI if vi else HEAD_FE_EN,
                             ROWS_FE_VI if vi else ROWS_FE_EN,
                             CAP_FE[lang])


def architectures(lang):
    """Table 19-4: common redundant architectures, seven data rows."""
    vi = lang == "vi"
    return abok_common.table(HEAD_AR_VI if vi else HEAD_AR_EN,
                             ROWS_AR_VI if vi else ROWS_AR_EN,
                             CAP_AR[lang])
