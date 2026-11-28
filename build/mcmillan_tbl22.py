# -*- coding: utf-8 -*-
"""Bilingual HTML suppliers for Tables 22.1-22.3 of McMillan Chapter 22.

Transcribed from the authoritative page renders (PDF p.642 / p.644 / p.645,
printed p.621 / p.623 / p.624) and cross-checked against the OCR text layer at
work/mcmillan_raw.txt LF 25990-26008 and 26063-26099.

The public API is exactly ``html(num, lang)``; ``num`` is 1, 2 or 3 and
``lang`` is "en" or "vi".  Each call returns one complete HTML string: the
table built by ``mcmillan_common.table`` with a localized caption, followed by
the printed notes in a note block.  All numbers, units, frequency ranges,
standard designations and sub-group marks are kept verbatim in both languages.
"""

from mcmillan_common import table

# ---------------------------------------------------------------------------
# Table 22.1 - Limit vulnerable distances (printed p.621)
# ---------------------------------------------------------------------------

_CAP1 = {
    "en": "Table 22.1 · Limit vulnerable distances",
    "vi": "Bảng 22.1 · Giới hạn khoảng cách dễ tổn thương",
}

_HEAD1 = {
    "en": [
        "Type of transmission",
        "Maximum vulnerable Zone<br>Sub-group IIA (Note 1)",
        "Maximum vulnerable Zone<br>Sub-group IIB (Note 1)",
        "Maximum vulnerable Zone<br>Sub-group IIC (Note 1)",
    ],
    "vi": [
        "Kiểu truyền dẫn",
        "Vùng dễ tổn thương tối đa<br>Nhóm phụ IIA (Ghi chú 1)",
        "Vùng dễ tổn thương tối đa<br>Nhóm phụ IIB (Ghi chú 1)",
        "Vùng dễ tổn thương tối đa<br>Nhóm phụ IIC (Ghi chú 1)",
    ],
}

# Seven printed rows; the four columns are label, IIA, IIB, IIC.
_ROWS1_EN = [
    [
        "Low frequency and very low<br>frequency broadcast and<br>"
        "radio beacons (150–530 kHz)<br>and communication (530 kHz–1.6 MHz)<br>"
        "and communications<br>mobile (see Note 2) (1.8 MHz–430 MHz)<br>"
        "high frequency fixed and<br>mobile (see Note 3) (87 MHz–2.7 GHz)<br>"
        "transmissions (0.9 GHz–2 GHz)",
        "4.5 km", "5.5 km", "7.5 km",
    ],
    ["Medium frequency broadcast<br>(530 kHz–1.6 MHz)",
     "11.5 km", "14.5 km", "17.5 km"],
    ["High frequency broadcast", "9.0 km", "11.0 km", "14.0 km"],
    ["Amateur radio (fixed and<br>mobile) (1.8 MHz–430 MHz)",
     "0.75 km", "1.0 km", "1.1 km"],
    ["Very high frequency and ultra<br>high frequency fixed and<br>"
     "mobile (see Note 3) (87 MHz–2.7 GHz)",
     "0.2 km", "0.25 km", "0.3 km"],
    ["Tropospheric scatter<br>(0.9 GHz–2 GHz)", "1.0 km", "1.2 km", "1.5 km"],
    ["Civil and military radar (220 MHz–14 GHz)",
     "0.5 km", "1.5 km", "3.0 km"],
]

_ROWS1_VI = [
    [
        "Phát sóng tần số thấp và tần số rất thấp<br>"
        "và đèn hiệu vô tuyến (150–530 kHz)<br>"
        "và thông tin liên lạc (530 kHz–1.6 MHz)<br>"
        "và thông tin liên lạc di động (xem Ghi chú 2) (1.8 MHz–430 MHz)<br>"
        "thiết bị cố định và di động tần số cao (xem Ghi chú 3) (87 MHz–2.7 GHz)<br>"
        "truyền dẫn (0.9 GHz–2 GHz)",
        "4.5 km", "5.5 km", "7.5 km",
    ],
    ["Phát sóng tần số trung bình<br>(530 kHz–1.6 MHz)",
     "11.5 km", "14.5 km", "17.5 km"],
    ["Phát sóng tần số cao", "9.0 km", "11.0 km", "14.0 km"],
    ["Đài nghiệp dư (cố định và di động)<br>(1.8 MHz–430 MHz)",
     "0.75 km", "1.0 km", "1.1 km"],
    ["Tần số rất cao và tần số siêu cao,<br>cố định và di động "
     "(xem Ghi chú 3) (87 MHz–2.7 GHz)",
     "0.2 km", "0.25 km", "0.3 km"],
    ["Tán xạ tầng đối lưu<br>(0.9 GHz–2 GHz)", "1.0 km", "1.2 km", "1.5 km"],
    ["Rađa dân sự và quân đội (220 MHz–14 GHz)",
     "0.5 km", "1.5 km", "3.0 km"],
]

_NOTES1 = {
    "en": (
        "<b>Notes:</b>"
        "<p>1 These are the sub-groups against which apparatus is chosen for "
        "use in a particular hazardous area (BS/EN 60079-10).</p>"
        "<p>2 Citizens' band radio is strictly limited in transmit capability "
        "and thus does not produce a problem.</p>"
        "<p>3 FM and television broadcast transmitter aerials are designed to "
        "give a constant field strength of less than 1 V/m outside the "
        "transmitter area and thus do not create a problem – see Fig. 22.2.</p>"
    ),
    "vi": (
        "<b>Ghi chú:</b>"
        "<p>1 Đây là các nhóm phụ dựa theo đó thiết bị được chọn để sử dụng "
        "trong một khu vực nguy hiểm cụ thể (BS/EN 60079-10).</p>"
        "<p>2 Đài vô tuyến Citizens' band bị hạn chế nghiêm ngặt về khả năng "
        "phát nên do đó không gây ra vấn đề gì.</p>"
        "<p>3 Ăng ten của máy phát phát sóng FM và truyền hình được thiết kế "
        "để tạo cường độ trường không đổi nhỏ hơn 1 V/m bên ngoài khu vực "
        "máy phát và do đó không gây vấn đề gì – xem Hình 22.2.</p>"
    ),
}

# ---------------------------------------------------------------------------
# Table 22.2 - Maximum safe power thresholds for fixed plant (and cranes)
#             (printed p.623)
# ---------------------------------------------------------------------------

_CAP2 = {
    "en": "Table 22.2 · Maximum safe power thresholds for fixed plant (and cranes)",
    "vi": "Bảng 22.2 · Ngưỡng công suất an toàn tối đa cho thiết bị cố định (và cần cẩu)",
}

_HEAD2 = {
    "en": ["Apparatus sub-group", "Threshold power"],
    "vi": ["Nhóm phụ thiết bị", "Ngưỡng công suất"],
}

_ROWS2_EN = [
    ["IIA", "8 W – Averaged over any 100 µs period (800 µJ) (see Note 1)"],
    ["IIB", "4 W – Averaged over any 100 µs period (400 µJ) (see Note 1)"],
    ["IIC", "2 W – Averaged over any 20 µs period (40 µJ)"],
]

_ROWS2_VI = [
    ["IIA", "8 W – Trung bình trên bất kỳ chu kỳ 100 µs nào (800 µJ) (xem Ghi chú 1)"],
    ["IIB", "4 W – Trung bình trên bất kỳ chu kỳ 100 µs nào (400 µJ) (xem Ghi chú 1)"],
    ["IIC", "2 W – Trung bình trên bất kỳ chu kỳ 20 µs nào (40 µJ)"],
]

_NOTES2 = {
    "en": (
        "<b>Notes:</b>"
        "<p>1 The ignition sensitivity of cranes is greater (possibly because "
        "of the fact that they can be shown to be more efficient structures "
        "than fixed plant and they readily form variable loops) and this means "
        "that for sub-group IIA the ignition power is reduced to 6 W (600 µJ) "
        "and for IIB, 3.5 W (350 µJ).</p>"
        "<p>2 The times quoted are ignition times and the energy must be "
        "imparted in that time or ignition will not result.</p>"
    ),
    "vi": (
        "<b>Ghi chú:</b>"
        "<p>1 Độ nhạy đánh lửa của cần cẩu lớn hơn (có thể vì người ta có thể "
        "chứng minh rằng chúng là những cấu trúc hiệu quả hơn thiết bị cố định "
        "và dễ tạo thành các vòng thay đổi), nghĩa là đối với nhóm phụ IIA "
        "công suất đánh lửa giảm xuống còn 6 W (600 µJ) và đối với IIB là "
        "3.5 W (350 µJ).</p>"
        "<p>2 Thời gian nêu trên là thời gian đánh lửa và năng lượng phải được "
        "truyền vào trong thời gian đó, nếu không đánh lửa sẽ không xảy ra.</p>"
    ),
}

# ---------------------------------------------------------------------------
# Table 22.3 - Maximum safe energy thresholds for radar pulses
#             (printed p.624)
# ---------------------------------------------------------------------------

_CAP3 = {
    "en": "Table 22.3 · Maximum safe energy thresholds for radar pulses",
    "vi": "Bảng 22.3 · Ngưỡng năng lượng an toàn tối đa cho xung radar",
}

_HEAD3 = {
    "en": ["Apparatus sub-group", "Ignition energy threshold"],
    "vi": ["Nhóm phụ thiết bị", "Ngưỡng năng lượng đánh lửa"],
}

_ROWS3 = [["IIA", "7000 µJ"], ["IIB", "1000 µJ"], ["IIC", "200 µJ"]]

_NOTES3 = {
    "en": (
        "<b>Note:</b>"
        "<p>It will be noted that the energies quoted here are significantly "
        "larger than is the case for continuous transmissions. This is probably "
        "due to both the aerial extraction capability and the effective take up "
        "of energy by the flame kernel being affected by the fact that the "
        "energy is provided by a very short pulse duration (typically "
        "&lt;10 µs).</p>"
    ),
    "vi": (
        "<b>Ghi chú:</b>"
        "<p>Cần lưu ý rằng các năng lượng nêu ở đây lớn hơn đáng kể so với "
        "trường hợp truyền dẫn liên tục. Điều này có thể là do cả khả năng "
        "trích xuất của ăng ten lẫn sự hấp thụ hiệu quả năng lượng của hạt "
        "nhân ngọn lửa đều bị ảnh hưởng bởi thực tế là năng lượng được cung "
        "cấp trong một thời gian xung rất ngắn (thường &lt;10 µs).</p>"
    ),
}

_TABLES = {
    1: (_CAP1, _HEAD1, _ROWS1_EN, _ROWS1_VI, _NOTES1),
    2: (_CAP2, _HEAD2, _ROWS2_EN, _ROWS2_VI, _NOTES2),
    3: (_CAP3, _HEAD3, _ROWS3, _ROWS3, _NOTES3),
}


def html(num, lang):
    """Return the complete HTML for Table 22.<num> in language ``lang``."""
    caps, heads, en_rows, vi_rows, notes = _TABLES[num]
    if lang not in ("en", "vi"):
        raise ValueError("lang must be 'en' or 'vi'")
    rows = vi_rows if lang == "vi" else en_rows
    return table(heads[lang], rows, caps[lang]) + (
        '<div class="note">%s</div>' % notes[lang]
    )
