# -*- coding: utf-8 -*-
"""ABOK Unit 5 — Topic 5, Analog Communications.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 70-82
(printed pp. 61-73). Nine figures, four tables, Equation 5-1, two references
and both author bios are reproduced in EN and VI.
"""
from abok_common import h2, h3, h4, p, ul, ol, note, refs, eq, table, fig
import abokfig05 as F

PAGES_SRC = 13
BYLINE = "Richard Caro and Lawrence (Larry) M. Thompson · ISA, 2006 (2nd ed.)"
TITLE_EN = "Analog communications"
TITLE_VI = "Truyền thông tương tự"

EQ1 = "Quantization Error: Q = Full scale / No. of bits"

TABLE1 = [
    ("1", "1", "1", "1", "0.9375", "15/16", ""),
    ("1", "1", "1", "0", "0.8750", "14/16", "7/8"),
    ("1", "1", "0", "1", "0.8125", "13/16", ""),
    ("1", "1", "0", "0", "0.7500", "12/16", "3/4"),
    ("1", "0", "1", "1", "0.6875", "11/16", ""),
    ("1", "0", "1", "0", "0.6250", "10/16", "5/8"),
    ("1", "0", "0", "1", "0.5625", "9/16", ""),
    ("1", "0", "0", "0", "0.5000", "8/16", "1/2"),
    ("0", "1", "1", "1", "0.4375", "7/16", ""),
    ("0", "1", "1", "0", "0.3750", "6/16", "3/8"),
    ("0", "1", "0", "1", "0.3125", "5/16", ""),
    ("0", "1", "0", "0", "0.2500", "4/16", "1/4"),
    ("0", "0", "1", "1", "0.1875", "3/16", ""),
    ("0", "0", "1", "0", "0.1250", "2/16", "1/8"),
    ("0", "0", "0", "1", "0.0625", "1/16", ""),
    ("0", "0", "0", "0", "0.0000", "0", ""),
]
TABLE2 = [
    ("8", "0.00391"),
    ("10", "0.00097"),
    ("12", "0.00024"),
    ("14", "0.00006"),
    ("16", "0.000015"),
]
TABLE3 = [
    ("1111", "+ 7/8"), ("1110", "+ 6/8"), ("1101", "+ 5/8"), ("1100", "+ 4/8"),
    ("1011", "+ 3/8"), ("1010", "+ 2/8"), ("1001", "+ 1/8"), ("1000", "+ 0/8"),
    ("0111", "- 1/8"), ("0110", "- 2/8"), ("0101", "- 3/8"), ("0100", "- 4/8"),
    ("0011", "- 5/8"), ("0010", "- 6/8"), ("0001", "- 7/8"), ("0000", "- 8/8"),
]
TABLE4 = [
    ("1111", "0111", "+ 7/8"), ("1110", "0110", "+ 6/8"),
    ("1101", "0101", "+ 5/8"), ("1100", "0100", "+ 4/8"),
    ("1011", "0011", "+ 3/8"), ("1010", "0010", "+ 2/8"),
    ("1001", "0001", "+ 1/8"), ("1000", "0000", "0/8"),
    ("0111", "1111", "- 1/8"), ("0110", "1110", "- 2/8"),
    ("0101", "1101", "- 3/8"), ("0100", "1100", "- 4/8"),
    ("0011", "1011", "- 5/8"), ("0010", "1010", "- 6/8"),
    ("0001", "1001", "- 7/8"), ("0000", "1000", "- 8/8"),
]

REFERENCES = [
    "ANSI/ISA-50.1-1982 (R2002) – Compatibility of Analog Signals for Electronic Industrial "
    "Process Instruments.",
    "ANSI/ISA-5.1-1984 (R1992) – Instrumentation Symbols and Identification.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> tự tác động · truyền khí nén · live zero · "
                "4–20 mA DC · vòng hai dây · I/P · HART · triệt tiêu số không · nâng số không · "
                "wet leg · voice channel · A/D · D/A · mã nhị phân tự nhiên · số bù hai · "
                "định lượng · R-2R · xấp xỉ liên tiếp · flash")
    return ("<b>Key terms in this unit.</b> self-actuating · pneumatic transmission · live zero · "
            "4-20 mA DC · two-wire loop · I/P · HART · zero suppression · zero elevation · "
            "wet leg · voice channel · A/D · D/A · natural binary · two's complement · "
            "quantization · R-2R · successive approximation · flash")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> PDF trang 70 mang số in 61, nên từ Chủ đề 5 trở "
                "đi trang in = trang PDF − 9 (Chủ đề 4 còn dùng − 10); trang in 60 và trang in 74 "
                "đều không có trong tệp. Phương trình 5-1 in mẫu số là “No. of bits” chứ không phải "
                "số mũ của 2; giữ nguyên cách viết đó. Bảng 5-3 cho 0000 = -8/8, trong khi tiêu đề "
                "Bảng 5-4 viết “Twos Complement” thiếu dấu apostrophe còn nhan đề lại viết “Two's "
                "Complement”. Thân bài trích tiêu chuẩn 1975 là “ANSI/ISA S50.1-1975” và "
                "“ANSI/ISA-50.00.01-1975 [R2002]”, nhưng danh mục ghi “ANSI/ISA-50.1-1982 (R2002)”. "
                "Giữ nguyên “3 KHz”, “error inherent”, ±5 V/±10 V, ghi chú “Switch = 1, 5V” của "
                "hình 5-7, 4–6 V, 90 VDC ngắt 20 lần mỗi giây và 600 ohm (500 ở vài nơi).")
    return ("<b>Source quirks.</b> PDF p. 70 carries printed p. 61, so from Topic 5 onward "
            "printed page = PDF page − 9 (Topic 4 used − 10); printed pp. 60 and 74 are both "
            "absent from the file. Equation 5-1 prints “No. of bits” as the denominator rather "
            "than a power of two; the wording is retained. Table 5-3 maps 0000 to -8/8, and "
            "the Table 5-4 header says “Twos Complement” without an apostrophe while its "
            "caption says “Two's Complement.” The body cites the 1975 standard as "
            "“ANSI/ISA S50.1-1975” and “ANSI/ISA-50.00.01-1975 [R2002],” while the reference "
            "list gives “ANSI/ISA-50.1-1982 (R2002).” Retained as printed: “3 KHz,” "
            "“error inherent,” ±5 V/±10 V, the Figure 5-7 note “Switch = 1, 5V,” 4-6 V, "
            "90 VDC interrupted 20 times a second, and 600 ohms (500 in some cases).")


def body_vi():
    b = [h2("5 — " + TITLE_VI, "5 — " + TITLE_EN)]
    b.append(h3("Chủ đề 5 — Truyền thông tương tự", "Topic 5 — Analog Communications"))
    b.append(p("<i>Tác giả: Richard Caro và Lawrence (Larry) M. Thompson.</i>"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul(["Tín hiệu khí nén", "Tín hiệu dòng điện", "Triệt tiêu và nâng số không",
                 "Các loại tín hiệu khác", "Chuyển đổi tương tự–số và số–tương tự"]))

    b.append(h4("5.1 Giới thiệu", "5.1 Introduction"))
    b.append(p("Những thiết bị điều khiển quy trình sớm nhất là cơ khí: cảm biến nối trực tiếp với "
               "cơ cấu điều khiển, rồi cơ cấu đó nối trực tiếp với van điều khiển. Thường có đồng "
               "hồ chỉ thị để kĩ thuật viên đọc giá trị biến quy trình. Các thiết bị này vẫn còn "
               "dùng đến nay, gọi là bộ điều khiển tự tác động hoặc thường gọi tắt là bộ điều chỉnh "
               "(regulator)."))
    b.append(p("Nhiều bộ điều khiển cơ khí khai thác tính chất vật lí của một chất lỏng để tác động "
               "phần tử cuối. Hệ thống chứa chất lỏng có thể dùng giãn nở nhiệt vừa để cảm nhận "
               "nhiệt độ vừa để vận hành van; sự thay đổi áp suất quy trình cũng có thể dẫn truyền "
               "cơ học hoặc qua hệ thống chứa chất lỏng để vận hành van. Đây là bộ điều khiển tỉ lệ, "
               "có thể chỉnh hệ số khuếch đại qua liên kết cơ khí hoặc lợi thế cơ khí khác. Chúng "
               "ta nay biết rằng chúng có thể có sai số bù (offset)."))
    b.append(fig(1, F.fig_f501()))

    b.append(h4("5.2 Tín hiệu khí nén", "5.2 Pneumatic Signals"))
    b.append(p("Dù bộ điều khiển tự tác động thường rẻ, ngành sớm nhận ra rằng người vận hành sẽ "
               "giám sát và điều khiển dễ dàng và an toàn hơn nếu giá trị biến quy trình được đưa "
               "đến nơi thuận tiện và được bảo vệ. Cần truyền giá trị đo từ cảm biến tại hiện "
               "trường tới bảng điều khiển từ xa. Cơ chế ra đời là áp suất không khí từ 3 đến 15 "
               "pound trên inch vuông (psig), gọi là truyền khí nén. Tiêu chuẩn quốc tế châu Âu "
               "dùng 20 đến 100 kiloPascal (kPa), rất gần với cùng mức áp suất. Dùng 3 psi (hoặc "
               "20 kPa) thay vì zero để phát hiện mất nguồn khí cụ; chọn 15 psi (100 kPa) cho 100% "
               "vì vẫn thấp hơn đáng kể áp suất danh định của nguồn cấp, phục vụ chẩn đoán."))
    b.append(p("Tuy nhiên người vận hành vẫn phải ra hiện trường để đổi giá trị đặt. Giải pháp là "
               "đặt bộ điều khiển trong thiết bị hiển thị lắp ở bảng điều khiển, dùng rơ le tính "
               "toán khí nén; tổ chức cũng bảo trì bộ điều khiển đặt bảng dễ hơn thiết bị ngoài "
               "hiện trường. Đầu ra bộ điều khiển cũng nằm trong dải 3–15 psi và được dẫn tới van "
               "điều khiển — tất yếu lắp trên đường ống tại hiện trường. Van vận hành bằng cơ cấu "
               "khí nén hoặc mô tơ lực dùng khí áp suất cao."))
    b.append(p("Sau khi có bộ điều khiển khí nén, các nhà cung cấp sáng tạo thêm tích phân và vi "
               "phân vào tỉ lệ ban đầu để đáp ứng nhanh hơn và sửa sai số bù. Kỹ sư cũng chế tạo "
               "bộ định vị van khí nén để điều khiển phản hồi đơn giản cho vị trí van. Hàng ngàn "
               "thiết bị, bộ điều khiển và van khí nén vẫn hoạt động sau hơn 50 năm truyền tín hiệu "
               "điện và cả trong kỉ nguyên số. Ngoại trừ một vài quy trình chế tạo chất khí và "
               "chất lỏng cực nguy hiểm như ete, thiết bị khí nén không còn tăng trưởng. Nhiều hệ "
               "thống đang được hiện đại hóa sang tín hiệu điện hoặc thẳng tới truyền và điều "
               "khiển số. Dù rất tin cậy, khí nén khá tốn kém khi phải nối cảm biến, bộ điều khiển "
               "và phần tử cuối bằng ống không rò; bảo trì thường xuyên để sửa ống và làm sạch dầu "
               "từ máy nén khí cùng gel silica từ máy sấy."))
    b.append(fig(2, F.fig_f502()))

    b.append(h4("5.3 Tín hiệu dòng điện", "5.3 Current Signals"))
    b.append(p("Giải pháp thay truyền khí nén được quyết định vào những năm 1960 là tín hiệu một "
               "chiều (DC) tương tự nhỏ, có thể truyền xa trên dây dẫn tiết diện nhỏ mà không cần "
               "khuếch đại. Dù đa số nhà cung cấp đồng ý dải 4 đến 20 milliampere (mA) là tốt nhất, "
               "một nhà vẫn đòi 10 đến 50 mA vì thiết bị của họ không đủ nhạy ở dải thấp. Tiêu "
               "chuẩn ANSI/ISA S50.1-1975 đầu tiên (nay là ANSI/ISA-50.00.01-1975 [R2002] – "
               "Compatibility of Analog Signals for Electronic Industrial Process Instruments) "
               "dùng 4–20 mA DC, có phương án thay thế 10–50 mA. Cuối cùng nhà đó đổi công nghệ và "
               "chấp nhận 4–20 mA; phương án 10–50 mA bị loại ở bản 1982."))
    b.append(p("Có nhiều giải thích cho việc chọn 4 mA ở đầu dải: đó là live zero để chứng minh "
               "thiết bị hiện trường còn hoạt động, đồng thời cung cấp công suất điện tối thiểu "
               "để cấp nguồn cho thiết bị. Chọn tín hiệu dòng biết thêm hai lợi ích: cùng một cặp "
               "dây vừa truyền tín hiệu vừa cấp điện cho cảm biến, và trong giới hạn điện trở "
               "tổng, dòng không đổi theo chiều dài dây như tín hiệu điện áp. Dùng hai dây cho cả "
               "tín hiệu và nguồn giảm chi phí lắp đặt. Một số thiết bị cần nhiều năng lượng hơn "
               "và được gọi là tự cấp nguồn, nghĩa là lấy nguồn từ chỗ khác ngoài đường 4–20 mA."))
    b.append(fig(3, F.fig_f503()))
    b.append(p("Vì điện trở 250 ohm thường được dùng ở đầu vào bộ điều khiển để tạo tín hiệu 1–5 V, "
               "điện trở thấp này làm giảm ảnh hưởng nhiễu. Dù tín hiệu truyền là 4–20 mA, van vẫn "
               "thường vận hành bằng khí áp suất cao vì đó là công nghệ kinh tế và đáp ứng nhanh "
               "nhất để dịch vị trí van. Cần dùng đầu ra 4–20 mA để điều chế khí áp suất cao. Đó có "
               "thể là bộ chuyển đổi 4–20 mA sang 3–15 psi (hoặc 20–100 kPa), thường gọi là bộ "
               "chuyển đổi I/P, rồi tới bộ định vị khí nén. Tuy nhiên thường phép chuyển đổi diễn "
               "ra ngay trong bộ định vị điện tử dùng phản hồi từ chính van và điều chế khí áp "
               "suất cao để đạt vị trí bộ điều khiển yêu cầu."))
    b.append(p("Tín hiệu 4–20 mA được tạo bởi máy phát hiện trường hoặc bộ điều khiển đóng vai trò "
               "bộ điều chỉnh dòng hoặc điện trở thay đổi trong mạch. Vòng hai dây từ nguồn DC qua "
               "máy phát vì thế có điện trở tổng tối đa để tổng sụt áp không vượt nguồn, danh định "
               "24 V. Một sụt áp là điện trở đặt qua bộ điều khiển tương tự hoặc card I/O đầu vào "
               "tương tự của bộ ghép kênh số. Thiết bị khác cũng có thể mắc nối tiếp trong cùng "
               "vòng hai dây miễn tổng điện trở không vượt khoảng 800 ohm."))
    b.append(fig(4, F.fig_f504()))
    b.append(p("Dù công việc xây dựng chuẩn truyền số đã bắt đầu từ 20 năm trước, 4–20 mA DC vẫn "
               "chiếm ưu thế ở cả nhà máy mới và nhà máy cải tạo vì hiện là phương pháp truyền "
               "chính của giao thức HART (Highway Addressable Remote Transducer). HART dùng kênh "
               "tương tự 4–20 mA cho biến chính, thường là giá trị đo, và truyền mọi dữ liệu khác "
               "trên các kênh tín hiệu số."))
    b.append(p("Vì là tín hiệu liên tục, truyền điện tử tương tự vẫn là cách nhanh nhất đưa giá trị "
               "đo tới bộ điều khiển, đặc biệt khi cơ chế đo tự điều chế dòng đầu ra như thiết bị "
               "dẫn động bằng mô tơ lực. Ngay cả máy phát hiện trường hiện đại dùng bộ chuyển đổi "
               "số thì độ trễ tạo tín hiệu tương tự vẫn rất nhỏ so với động học quy trình. Đo, "
               "truyền liên tục và bộ điều khiển điện tử tương tự không chịu lỗi lấy mẫu (aliasing) "
               "có thể có trong truyền và điều khiển số lấy mẫu. Thiết kế nhà máy thường được ghi "
               "trên sơ đồ quy trình và thiết bị (P&amp;ID), thể hiện điểm đo biến, vị trí van và "
               "kết nối giữa thiết bị với hệ điều khiển; kí hiệu cho kết nối đó theo ISA-5.1-1984 "
               "(R1992) – Instrumentation Symbols and Identification."))

    b.append(h4("5.4 Triệt tiêu và nâng số không", "5.4 Suppression and Elevation of Zero"))
    b.append(p("Dù không liên quan trực tiếp đến tín hiệu tương tự, ý nghĩa của số không là đặc tính "
               "của phép đo. Ở đây 0% luôn là 4 mA, nhưng 0% đại diện cho cái gì? Nếu là zero thật "
               "— 0 psi, 0 gpm, 0 áp suất đo hoặc 0 mức — phép đo gọi là zero based, với 0% = 0 "
               "(giá trị đo) = 4 mA."))
    b.append(p("Ngược lại, khi dùng áp suất để xác định mức trong bình hở, cảm biến thường nằm cao "
               "hơn đáy bình một đoạn. Không nên để cảm biến hở ra, nên một khoảng phía trên cảm "
               "biến được gọi là 0% của mức, nghĩa là có áp suất dương tại máy phát nhưng được "
               "hiệu chỉnh là 0%. Ví dụ mức rỗng nằm 10 inch trên cảm biến: dù máy phát thực đo 10 "
               "inch nước, điểm 4 mA (0%) được đặt tại đó. Đó là triệt tiêu số không vì zero thật "
               "bị đẩy xuống dưới số không của thiết bị."))
    b.append(p("Nếu bình chịu áp và dùng máy phát áp suất chênh để đo mức chất lỏng ngưng tụ, dùng "
               "wet leg ở phía thấp (hoặc gioăng từ xa, hiện thay thế phần lớn wet leg). Hình 5-5 "
               "minh họa đơn giản. Áp suất trên wet leg nối với cổng thấp lớn hơn áp suất cổng cao; "
               "khi đó gọi là áp suất âm. Đặt 0% (4 mA) của thiết bị để áp suất âm đó thành zero "
               "là nâng số không. Nhớ đơn giản: đặt zero thiết bị ở giá trị dương là triệt tiêu số "
               "không; ở giá trị âm là nâng số không; ở zero là zero based."))
    b.append(fig(5, F.fig_f505()))

    b.append(h4("5.5 Các tín hiệu khác", "5.5 Other Signals"))
    b.append(h4("5.5.1 Tín hiệu điều khiển chuyển động", "5.5.1 Motion Control Signals"))
    b.append(p("Có chuẩn truyền thông khác dùng tín hiệu tương tự, nhất là tín hiệu vào I/O tương "
               "tự của PLC. Điều khiển chuyển động thường dùng ±5 V hoặc ±10 V để biểu thị cả "
               "hướng và vận tốc; tuỳ số trục mà xác định vị trí và các thông số vật lí khác."))

    b.append(h4("5.5.2 Kênh thoại", "5.5.2 Voice Channel"))
    b.append(p("Khi xuất hiện liên kết truyền thông trong hệ thống phân cấp mạng điều khiển, có "
               "một thời gian người ta dùng kênh thoại; đến nay vẫn phổ biến trong SCADA. Kênh "
               "thoại là biểu diễn điện tương tự của giọng nói qua một cặp dây, tín hiệu điện "
               "thoại."))
    b.append(p("Xét trường hợp xấu nhất, kênh thoại được thiết kế để truyền thông tin, không phải "
               "để trung thực âm thanh. Nó bắt đầu ở 300 Hz (tần số giọng nói dưới 300 Hz không "
               "đóng góp nhiều vào thông tin) và giới hạn trên 3000 Hz (tần số cao hơn tăng chất "
               "lượng nhưng không tăng thông tin). Vì vậy dải thông là 3 KHz. Do giới hạn dưới "
               "300 Hz, tín hiệu số lưu quá lâu ở một mức không đi trực tiếp qua kênh này — đây là "
               "lý do cần modem (modulator–demodulator) khi truyền số qua kênh thoại."))
    b.append(p("Tín hiệu điện trên kênh này rất đa dạng. Giọng nói thường đo bằng dbm (dB so với "
               "miliwatt), nhưng pin thoại thông thường khi nhấc máy khoảng 4–6 V. Chuông reo là "
               "90 VDC bị ngắt khoảng 20 lần mỗi giây. Ngoài trở kháng thiết kế 600 ohm (500 ở "
               "một số nơi) và dải thông, yêu cầu biên độ tín hiệu do đơn vị vận hành quyết định."))

    b.append(h4("5.6 Chuyển đổi tương tự–số và số–tương tự",
                "5.6 Analog-to-Digital and Digital-to-Analog Conversion"))
    b.append(p("Bộ điều khiển điện tử hiện đại là số. Dù một số máy phát và hầu hết bộ điều khiển "
               "hệ thống truyền dữ liệu số, phép đo trong công nghiệp vẫn diễn ra trong thế giới "
               "liên tục — thế giới tương tự của đo lường. Để thiết bị số giao tiếp và điều khiển "
               "thiết bị tương tự cần chuyển đổi A/D và D/A. Có nhiều phương pháp; phần này nêu "
               "một số kĩ thuật phổ biến."))

    b.append(h4("5.6.1 Mã nhị phân", "5.6.1 Binary Codes"))
    b.append(p("Chuyển đổi tương tự–số liên quan đến mã hóa. Bộ chuyển đổi A/D đầu ra và D/A đầu "
               "vào các mã khác nhau; muốn hiểu chuyển đổi phải hiểu mã. Hệ nhị phân có thể dùng "
               "dạng tự nhiên: nếu 0 nhị phân biểu thị điện áp dương nhỏ nhất và 1 nhị phân biểu "
               "thị điện áp dương lớn nhất thì gọi là nhị phân tự nhiên."))

    b.append(h4("5.6.1.1 Nhị phân tự nhiên", "5.6.1.1 Natural Binary"))
    b.append(p("Nhị phân tự nhiên còn gọi là unipolar vì chỉ biểu thị điện áp (hoặc dòng) một cực, "
               "ví dụ 0 đến +5 V. Hệ nhị phân với các giá trị 0 đến 15 (0 đến F hex) là nhị phân "
               "tự nhiên nếu dùng cho 0 đến một giá trị dương. Trong nhiều ứng dụng công nghiệp "
               "dùng dạng phân số của số nhị phân; Bảng 5-1 minh họa mã phân số bốn bit."))
    b.append(table(["MSB", "B2", "B1", "LSB", "Decimal", "Fractional", ""], TABLE1,
                   "Bảng 5-1 · Giá trị nhị phân tự nhiên"))
    b.append(p("Nếu số bốn bit biểu thị 0 đến 1 V hoặc 0 đến 100% thang đo, vốn có sai số "
               "<i>error inherent</i> là 1/16 hay 0.0625. Luôn có sai số một bit có ý nghĩa thấp "
               "nhất (LSB) khi chọn 0 là giá trị nhị phân zero và thang tương ứng với phân số nhị "
               "phân. Ở bất kì điểm nào của dải đầu vào A/D có một giá trị không đổi giữa các mã "
               "(ở đây ±0.0625 V); đó là sai số nhỏ nhất với số bit đã dùng. Trong hệ thực sai số "
               "được xác định theo Phương trình 5-1."))
    b.append(eq(EQ1, "5-1"))
    b.append(p("Ở đây Q là sai số lượng hóa hay nhiễu lượng hóa, độ bất định của phép đo do quá "
               "trình chuyển đổi. Cách duy nhất để giảm sai số là tăng số bit. Bảng 5-2 liệt kê "
               "số bit thường gặp trong hệ công nghiệp."))
    b.append(table(["Bits in Conversion Word", "± (Error)"], TABLE2,
                   "Bảng 5-2 · Kích thước từ chuyển đổi thường gặp"))
    b.append(p("Nói chung thang đo được chuẩn hóa ở 0 đến +5 V hoặc 0 đến +10 V cho bộ chuyển đổi "
               "unipolar."))

    b.append(h4("5.6.1.2 Mã lưỡng cực", "5.6.1.2 Bipolar Codes"))
    b.append(p("Nếu cần biểu thị giá trị ±, dùng mã lưỡng cực. Giá trị lưỡng cực chuẩn là ±2,5 V, "
               "±5,0 V và ±10,0 V. Có thể dùng nhị phân straight hoặc tự nhiên bằng cách cho trạng "
               "thái toàn zero biểu thị giá trị âm nhất và trạng thái toàn one biểu thị giá trị "
               "dương nhất. Bảng 5-3 cho mã nhị phân tự nhiên lưỡng cực bốn bit."))
    b.append(table(["Natural Binary", "Fraction"], TABLE3,
                   "Bảng 5-3 · Mã hóa nhị phân tự nhiên lưỡng cực"))
    b.append(p("Khi dùng nhị phân tự nhiên cho giá trị lưỡng cực, giá trị giữa 1000 biểu thị 0. Vì "
               "vậy 1000 là độ lệch so với 0000; đó là lí do nhị phân tự nhiên được gọi là mã offset "
               "binary khi dùng cho giá trị lưỡng cực. Dù có nhiều mã khác, số bù hai phổ biến nhất "
               "trong hệ máy tính."))
    b.append(table(["Natural Binary", "Twos Complement", "Decimal"], TABLE4,
                   "Bảng 5-4 · Số bù hai"))
    b.append(p("Một số điểm cần lưu ý về số bù hai: giá trị zero biểu thị bằng 0 nhị phân; cộng số "
               "dương với số âm tương ứng (ví dụ +2/8 và −2/8) cho 0 kèm một lần nhớ. Thực chất số "
               "bù hai là hệ nhị phân offset với bit có ý nghĩa cao nhất bị đảo. Hầu hết máy tính "
               "thực hiện số học bằng số bù hai, nên cách dùng này dễ hiểu."))

    b.append(h4("5.6.2 Chuyển đổi số–tương tự", "5.6.2 Digital-to-Analog Conversion"))
    b.append(p("Chuyển đổi số–tương tự được xét trước vì hầu hết bộ A/D xấp xỉ liên tiếp dùng một "
               "bộ D/A làm tham chiếu, bên trong hoặc bên ngoài. Nhiều kĩ thuật đã được dùng để "
               "đổi giá trị số sang điện áp hoặc dòng; hầu hết bộ chuyển đổi hiện đại là loại song "
               "song, nghĩa là chuyển toàn bộ các bit cùng lúc."))

    b.append(h4("5.6.2.1 Mạng điện trở trọng số", "5.6.2.1 Weighted Resistor Networks"))
    b.append(p("Một phương pháp phổ biến trong mạch rời hoặc mạch tích hợp lai dùng mạng điện trở "
               "trọng số như Hình 5-6. Các khoá ở trạng thái ON hoặc OFF; điện trở hạn dòng có "
               "trọng số nhị phân. Khoá ON khi có điện áp dương (bit 1), OFF khi 0 V (bit 0). Nếu "
               "áp dụng số tự nhiên “1 0 0 0” với 1 là MSB, khoá nối R bật, các khoá còn lại tắt; "
               "điện áp đầu ra là VREF/2 vì R bằng R — đúng với “1000” là ½ thang đo trong mã tự "
               "nhiên bốn bit."))
    b.append(p("Mỗi bit có điện trở gấp đôi điện trở trước đó. Vì các dòng được cộng, khi nhiều hơn "
               "một điện trở bật chỉ cần cộng các giá trị dòng để có đầu ra."))
    b.append(fig(6, F.fig_f506()))

    b.append(h4("5.6.2.2 Mạng R-2R", "5.6.2.2 R-2R Networks"))
    b.append(p("Một phương pháp D/A thường gặp khác dùng mạng điện trở chỉ với hai giá trị, gọi là "
               "thang R-2R. Phương pháp này chủ yếu đi với bộ A/D xấp xỉ liên tiếp và rất phù hợp "
               "chế tạo mạch tích hợp vì chỉ cần hai giá trị điện trở. Hình 5-7 chỉ vẽ thang ba bit "
               "cho đơn giản. Phân tích hoạt động thực chất là bài tập về định luật Ohm: hai điện "
               "trở bằng nhau mắc song song cho điện trở tương đương một nửa; 2R song song 2R cho R."))
    b.append(fig(7, F.fig_f507()))

    b.append(h4("5.6.2.3 Các xét khác", "5.6.2.3 Other Considerations"))
    b.append(p("Dù dùng phương pháp nào, đầu ra không liên tục mà là chuỗi mức, chuyển mỗi khi có "
               "giá trị nhị phân mới đưa vào bộ D/A. Để làm mượt chuyển tiếp, tín hiệu đầu ra được "
               "trung bình theo thời gian (tích phân) bằng bộ lọc thông thấp hoặc thiết bị tích "
               "phân. Đầu ra tích phân chỉ là xấp xỉ, nhưng càng nhiều bit thì càng gần biểu diễn "
               "nhị phân. Tốc độ thay đổi giữa các mức càng thấp — nghĩa là tần số tín hiệu càng "
               "thấp — đầu ra càng phản ánh chính xác giá trị nhị phân."))

    b.append(h4("5.6.3 Chuyển đổi tương tự–số", "5.6.3 Analog-to-Digital Conversion"))
    b.append(p("Ba loại chuyển đổi được xét ở đây là tích phân, xấp xỉ liên tiếp và chuyển đổi song "
               "song."))

    b.append(h4("5.6.3.1 Tích phân", "5.6.3.1 Integrating"))
    b.append(p("Một phương pháp thường gặp cho tín hiệu tần số thấp — bao gồm hầu hết biến quy trình "
               "công nghiệp — là kiểu tích phân. Hiện có hai kĩ thuật: dual slope và voltage to "
               "frequency."))

    b.append(h4("5.6.3.2 Xấp xỉ liên tiếp", "5.6.3.2 Successive Approximation"))
    b.append(p("Xấp xỉ liên tiếp là một trong những kĩ thuật A/D dùng rộng rãi nhất. So với phương "
               "pháp tích phân nó phức tạp hơn và có nhược điểm mất một số tổ hợp mã nếu thiết kế "
               "không cẩn thận, nhưng rất nhanh. Mạch tích hợp hiện đại đạt gần 500.000 lần chuyển "
               "đổi mỗi giây với chi phí thấp. Sơ đồ khối cơ bản ở Hình 5-8 có D/A làm tham chiếu; "
               "bộ chuyển đổi dùng nguyên lí chia đôi nhị phân để ra ít quyết định nhất nhằm định "
               "vị một số ngẫu nhiên trong dải của nó."))
    b.append(p("Quá trình diễn ra như sau: tín hiệu đi qua mạch điều hòa, bộ suy giảm và giới hạn "
               "biên độ, cùng bộ lọc thông thấp giới hạn tần số trên — yếu tố quyết định hoạt động "
               "đúng của bộ chuyển đổi. Tín hiệu sau đó tới một cổng của bộ so sánh; cổng kia nối "
               "với D/A. Khi bắt đầu, thanh ghi điều khiển thời gian cấp cho D/A giá trị nhị phân "
               "bằng ½ thang đo. Nếu điện áp vào cao hơn tham chiếu, đầu ra bộ so sánh là 1; nếu "
               "thấp hơn là 0. Sau đó lặp với giá trị mới cho từng bit tiếp theo để tiệm cận dần "
               "giá trị thật."))
    b.append(p("Xung lấy mẫu — tần số đóng cắt mạch sample-and-hold — phải ít nhất gấp đôi tần số "
               "cao nhất dự kiến, có thể cao hơn nhiều, để bảo đảm ít nhất hai mẫu trên mỗi chu "
               "kì. Suy ra tốc độ bit bằng số bit nhân với tốc độ lấy mẫu."))
    b.append(fig(8, F.fig_f508()))

    b.append(h4("5.6.3.3 Chuyển đổi flash (song song)", "5.6.3.3 Flash (Parallel) Conversion"))
    b.append(p("Hình 5-9 minh họa chuyển đổi song song, còn gọi là flash — phương pháp A/D nhanh "
               "nhất. Tốc độ chỉ bị giới hạn bởi thời gian ổn định của bộ so sánh và độ trễ cổng "
               "của mạch giải mã. Một tham chiếu chính xác được chia áp giữa các bộ so sánh. Số bộ "
               "so sánh cần là 2 nâng số bit trừ đi 1 (bộ flash tám bit cần 255 bộ so sánh). Vì con "
               "số đó lớn ngay cả với mạch tích hợp hiện đại, người ta ghép bộ bốn bit (mỗi bộ 15 "
               "so sánh) với nhược điểm chậm hơn một chút. Công nghệ đã hạ giá flash đến mức cạnh "
               "tranh được với xấp xỉ liên tiếp mà vẫn giữ tốc độ rất cao."))
    b.append(fig(9, F.fig_f509()))

    b.append(h4("5.7 Tài liệu tham khảo", "5.7 References"))
    b.append(refs(REFERENCES))

    b.append(h4("Về các tác giả", "About the Authors"))
    b.append(p("<b>Richard “Dick” Caro</b> là CEO của CMC Associates, công ty tư vấn chiến lược "
               "kinh doanh và dịch vụ chuyên nghiệp tại Acton, Mass. Trước CMC, ông là Phó Chủ tịch "
               "ARC Advisory Group ở Dedham, Mass. Ông là Chủ tịch ISA SP50 và từng là Chủ tịch Ủy "
               "ban Tiêu chuẩn Fieldbus của IEC. Trước ARC, ông là Quản lí cao cấp tại Arthur D. "
               "Little, Inc. ở Cambridge, Mass.; ông sáng lập Autech Data Systems và làm Giám đốc "
               "Tiếp thị tại ModComp. Những năm 1970 Foxboro tuyển ông ở cả vị trí phát triển và "
               "tiếp thị. Ông có BS và MS về kĩ thuật hóa học cùng MBA."))
    b.append(p("<b>Lawrence (Larry) M. Thompson</b> là Tổng Giám đốc và chủ sở hữu của Electronic "
               "Systems: development and training company (EsdatCo), công ty đào tạo và phát triển "
               "tại Waco, Texas. Ông là giảng viên phụ trợ của ISA hơn 20 năm, đã giữ nhiều vị trí "
               "từ kĩ thuật viên đến giám sát kĩ thuật thử nghiệm trong các khía cạnh tự động hóa "
               "và truyền thông. Là cựu chiến binh 20 năm của USAF, chủ yếu làm việc với thiết bị "
               "mã hóa điện tử, ông tập trung sự nghiệp vào tự động hóa và máy tính. Ông có bằng "
               "BAAS về công nghệ tại Tarleton State University và là tác giả của một số cuốn sách "
               "ISA, gồm Industrial Data Communications và Basic Electricity and Electronics for "
               "Control, Fundamentals and Applications."))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("5 — " + TITLE_EN, "5 — " + TITLE_EN)]
    b.append(h3("Topic 5 — Analog Communications", "Topic 5 — Analog Communications"))
    b.append(p("<i>By Richard Caro and Lawrence (Larry) M. Thompson.</i>"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul(["Pneumatic Signals", "Current Signals", "Suppression and Elevation of Zero",
                 "Other Types of Signals", "Analog-to-Digital and Digital-to-Analog Conversion"]))

    b.append(h4("5.1 Introduction", "5.1 Introduction"))
    b.append(p("The earliest process control instruments were mechanical devices in which the "
               "sensor was directly coupled to the control mechanism, which in turn was directly "
               "coupled to the control valve. A dial indicator was usually provided so the "
               "technician could read the process variable. These devices are still used today "
               "and are called self-actuating controllers, or often simply regulators."))
    b.append(p("Many mechanical controllers exploit a physical property of a fluid to operate the "
               "final control element. A fluid-filled system can use thermal expansion both to "
               "sense temperature and operate a control valve; process pressure changes can be "
               "routed mechanically or through filled systems to operate a valve. Such controllers "
               "are proportional, with gain adjustment through mechanical linkages or other "
               "mechanical advantage. We now know they can exhibit some offset error."))
    b.append(fig(1, F.fig_f501()))

    b.append(h4("5.2 Pneumatic Signals", "5.2 Pneumatic Signals"))
    b.append(p("Although self-actuating controllers are usually low cost, the industry soon "
               "recognized that operators could monitor and control more easily and safely if the "
               "process variable were indicated in a convenient, protected place. The variable had "
               "to be communicated from the field sensor to a remote operator panel. The mechanism "
               "chosen was air pressure from 3 to 15 pounds per square inch gauge (psig), called "
               "pneumatic transmission. European standardization used 20 to 100 kiloPascals (kPa), "
               "very close to the same pressures. Using 3 psi (20 kPa) instead of zero detects "
               "instrument-air failure. The 15 psi (100 kPa) value for 100% is well below nominal "
               "air-supply pressure for diagnostic purposes."))
    b.append(p("The operator still had to go into the field to change setpoint, so the controller "
               "was built into the display unit at the operator panel using pneumatic computing "
               "relays. Panel-mounted controllers were also easier to service. Controller output "
               "was likewise 3 to 15 psi and piped to a valve necessarily mounted on process "
               "piping in the field, operated by a pneumatic actuator or force motor using "
               "higher-pressure air."))
    b.append(p("Innovative suppliers added integral and derivative action to the original "
               "proportional control for faster response and offset correction; engineers created "
               "pneumatic valve positioners for simple feedback control of valve position. "
               "Thousands of pneumatic instruments, controllers and valves remain in use more than "
               "50 years after electronic transmission became commercial, and well into the "
               "digital age. Except for a few processes making extremely hazardous gases and "
               "liquids such as ether, pneumatic instrumentation is no longer growing. Many "
               "systems are being modernized to electronic or directly to digital transmission "
               "and control. Although highly reliable, pneumatics is relatively expensive to "
               "interconnect with leak-free tubing, and needs frequent maintenance to repair "
               "tubing and clean instruments of entrained compressor oil and silica gel from air "
               "dryers."))
    b.append(fig(2, F.fig_f502()))

    b.append(h4("5.3 Current Signals", "5.3 Current Signals"))
    b.append(p("The replacement for pneumatic transmission was decided in the 1960s: a small "
               "analog direct current (DC) signal usable over considerable distances on small-gauge "
               "wiring without amplification. Most suppliers agreed that 4 to 20 milliamp (mA) was "
               "probably best, but one insisted on 10 to 50 mA because its equipment was not "
               "sensitive enough at the lower range. The first ANSI/ISA S50.1-1975 standard (now "
               "ANSI/ISA-50.00.01-1975 [R2002] – Compatibility of Analog Signals for Electronic "
               "Industrial Process Instruments) specified 4-20 mA DC with a 10-50 mA alternative. "
               "Eventually that supplier changed technology and accepted 4-20 mA; the alternative "
               "was removed in the 1982 edition."))
    b.append(p("There are different explanations for choosing 4 mA at the low end: it provides a "
               "live zero to prove the field instrument is operating and supplies the minimum "
               "electrical power needed to energize it. A current signal allows power and signal "
               "on the same wire pair, and within overall resistance limits current does not vary "
               "with wire length as voltage would. Two wires for both signal and power reduce "
               "installation cost. Some field instruments need too much energy and are said to be "
               "self-powered from a source other than the 4-20 mA line."))
    b.append(fig(3, F.fig_f503()))
    b.append(p("Because a 250-ohm resistor is typically used at the controller input to generate "
               "1–5 V, that low impedance reduces noise effects. Although the transmitted signal "
               "is 4–20 mA, the control valve is most often operated by high-pressure air as the "
               "most economic and responsive way to move the valve. The 4–20 mA output must "
               "modulate that air. It may simply be a 4–20 mA to 3–15 psi (or 20–100 kPa) converter "
               "— commonly an I/P converter — feeding a pneumatic positioner. More often the "
               "conversion occurs in an electronic valve positioner that uses valve feedback and "
               "modulates high-pressure air to achieve the position demanded by the 4–20 mA output."))
    b.append(p("The 4–20 mA signal is produced by the field transmitter or controller acting as a "
               "current regulator or variable resistor. The two-wire loop from the DC source "
               "through the transmitter therefore has a maximum total resistance so total voltage "
               "drop cannot exceed the nominally 24 V source. One drop is the resistor across the "
               "analog controller or the analog input I/O card of a multiplexer in a digital "
               "system. Other instruments may be wired in series in the same loop as long as total "
               "resistance stays below about 800 ohms."))
    b.append(fig(4, F.fig_f504()))
    b.append(p("Even 20 years after work began on a digital data transmission standard, 4–20 mA "
               "DC still dominates new and revamped installations because it is the primary "
               "transmission method for Highway Addressable Remote Transducer (HART) protocol. "
               "HART uses the 4–20 mA analog channel for the primary variable, usually the process "
               "measurement, and sends all other data on its digital channels."))
    b.append(p("Because it is continuous, analog electronic transmission remains the fastest way "
               "to transmit a measured variable to a controller, especially when the measurement "
               "mechanism itself continuously modulates output current as in force-motor devices. "
               "Even modern field transmitters using inherent digital transducers have analog "
               "delays very small compared with process dynamics. Continuous measurement, "
               "transmission and analog controllers are unaffected by signal aliasing errors "
               "possible in sampled digital transmission and control. Plant design is usually "
               "documented on process and instrumentation diagrams (P&amp;IDs) showing where the PV "
               "is measured, where valves are located and how instruments connect to the control "
               "system; ISA-5.1-1984 (R1992) – Instrumentation Symbols and Identification covers "
               "the graphic representation of those connections."))

    b.append(h4("5.4 Suppression and Elevation of Zero", "5.4 Suppression and Elevation of Zero"))
    b.append(p("Although not directly about the analog signal, what zero means is a characteristic "
               "of the measurement. Here 0% is always 4 mA; what does 0% represent? If it is true "
               "zero — 0 psi, 0 gpm flow, 0 gage pressure or 0 fill level — the measurement is "
               "zero based, with 0% = 0 (measurement value) = 4 mA."))
    b.append(p("When pressure determines level in an open tank, the sensor is usually some distance "
               "above the tank bottom. It is best not to uncover the sensor, so a distance above "
               "it is called 0% fill: there is positive pressure at the transmitter but it is "
               "calibrated as 0%. If empty level is 10 inches above the sensor, the transmitter "
               "actually measures 10 inches of water yet the 4 mA (0%) point is set there. This is "
               "zero suppression because true zero pressure is suppressed below instrument zero."))
    b.append(p("For a pressurized tank and a differential-pressure transmitter measuring a "
               "condensing fluid, use a wet leg on the low side (or remote seals, which have "
               "mostly replaced it), as Figure 5-5 illustrates. Pressure on the wet leg connected "
               "to the low side exceeds pressure on the high side; this is a negative pressure. "
               "Setting 0% (4 mA) to represent that negative pressure as zero elevates true zero. "
               "The rule is simple: instrument zero set to a positive value is zero suppression; "
               "to a negative value, zero elevation; to zero, zero based."))
    b.append(fig(5, F.fig_f505()))

    b.append(h4("5.5 Other Signals", "5.5 Other Signals"))
    b.append(h4("5.5.1 Motion Control Signals", "5.5.1 Motion Control Signals"))
    b.append(p("Other communication standards use analog signals, particularly inputs to PLC "
               "analog I/O. Motion controls typically use ±5 V or ±10 V to indicate both direction "
               "and velocity; depending on the number of axes, position and other physical metrics "
               "can be determined."))

    b.append(h4("5.5.2 Voice Channel", "5.5.2 Voice Channel"))
    b.append(p("With communication links into the control network hierarchy came, at least for a "
               "while, the voice channel, still widely used in SCADA. It is the analog telephone "
               "electrical representation of a voice transmitted over a pair of wires."))
    b.append(p("In the worst case the voice channel was designed to pass intelligence, not fidelity. "
               "It starts at 300 Hz (lower voice frequencies do not materially contribute to "
               "intelligence) and is limited to 3000 Hz (higher frequencies add quality, not "
               "intelligence), giving a pass band of 3 KHz. Because of the 300 Hz lower limit, "
               "digital signals that stay at one value cannot pass in raw form over this common "
               "electrical circuit; a modem (modulator-demodulator) is required for digital "
               "operation over a voice channel."))
    b.append(p("Electrical signals on this channel vary widely. Voice conversation is generally "
               "measured in dbm (dB relative to a milliwatt), but the typical off-hook voice battery "
               "is about 4–6 V. Ringing is 90 VDC interrupted about 20 times a second. Apart from "
               "a design impedance of 600 ohms (500 in some cases) and the pass band, amplitude "
               "requirements are determined by the operational unit."))

    b.append(h4("5.6 Analog-to-Digital and Digital-to-Analog Conversion",
                "5.6 Analog-to-Digital and Digital-to-Analog Conversion"))
    b.append(p("Modern electronic controllers are digital. Although some transmitters and most "
               "system controllers communicate digitally, industrial measurements operate in a "
               "continuous world — the analog world of measurement. For a digital device to "
               "communicate with and control analog devices, analog-to-digital (A/D) and "
               "digital-to-analog (D/A) conversions are required. Methods vary; this section "
               "outlines some prevalent techniques."))

    b.append(h4("5.6.1 Binary Codes", "5.6.1 Binary Codes"))
    b.append(p("Analog-digital conversions involve coding. A/D outputs and D/A inputs use different "
               "codes, so understanding conversion requires understanding the code. The binary "
               "system can be used in natural format: if binary 0 represents the least positive "
               "voltage and binary 1 the most positive voltage, the coding is natural binary."))

    b.append(h4("5.6.1.1 Natural Binary", "5.6.1.1 Natural Binary"))
    b.append(p("Natural binary is also called unipolar because it represents voltages or currents "
               "of one polarity, for example 0 to +5 V. A binary system representing 0 to 15 "
               "(0 to F hex) is natural binary when mapped to 0 and some positive value. Many "
               "industrial settings use fractional binary numbers; Table 5-1 shows a four-bit "
               "fractional code."))
    b.append(table(["MSB", "B2", "B1", "LSB", "Decimal", "Fractional", ""], TABLE1,
                   "Table 5-1 · Natural Binary Values"))
    b.append(p("If a four-bit number represents 0 to 1 volt or 0 to 100 percent of full scale, "
               "there is an <i>error inherent</i> in the representation: 1/16 or 0.0625. There is "
               "always one least significant bit (LSB) error when 0 is chosen as binary zero and "
               "the scale corresponds to binary fractions. At any part of the A/D input range "
               "there is a constant value between digital codes (±0.0625 V here), the smallest "
               "error possible with that number of bits. In real systems the error is determined "
               "by Equation 5-1."))
    b.append(eq(EQ1, "5-1"))
    b.append(p("Here Q is quantization error or quantization noise, the measurement uncertainty "
               "caused by conversion. The only way to reduce it is to increase the number of bits. "
               "Table 5-2 lists bit numbers found in industrial systems."))
    b.append(table(["Bits in Conversion Word", "± (Error)"], TABLE2,
                   "Table 5-2 · Common Conversion Word Sizes"))
    b.append(p("Generally full scale is standardized at 0 to +5 volts or 0 to +10 volts for "
               "unipolar converters."))

    b.append(h4("5.6.1.2 Bipolar Codes", "5.6.1.2 Bipolar Codes"))
    b.append(p("To represent ± values, use bipolar coding. Standard bipolar values are ±2.5 V, "
               "±5.0 V and ±10.0 V. Straight or natural binary can represent them by letting all "
               "zeros be the most negative value and all ones the most positive. Table 5-3 shows "
               "four-bit natural binary bipolar coding."))
    b.append(table(["Natural Binary", "Fraction"], TABLE3,
                   "Table 5-3 · Bipolar Coding using Natural Binary"))
    b.append(p("With natural binary for bipolar values, the halfway value 1000 represents zero. "
               "Thus 1000 is the offset from binary 0000; this is why natural binary is called "
               "offset binary for bipolar values. Although many codes exist, two's complement is "
               "most common in computer-driven systems."))
    b.append(table(["Natural Binary", "Twos Complement", "Decimal"], TABLE4,
                   "Table 5-4 · Two's Complement"))
    b.append(p("Several points about two's-complement coding: zero is represented by 0 binary; "
               "adding a positive number and the same negative number (for example +2/8 and "
               "-2/8) gives zero with a carry. Two's complement is essentially offset natural "
               "binary with the most significant bit inverted. Most binary computers perform "
               "arithmetic with two's complement, so its use is understandable."))

    b.append(h4("5.6.2 Digital-to-Analog Conversion", "5.6.2 Digital-to-Analog Conversion"))
    b.append(p("D/A conversion is discussed first because most successive-approximation A/D "
               "converters use a D/A converter, internal or external, as a reference. Many "
               "techniques convert digital values to voltage or current. Almost all contemporary "
               "converters are parallel, converting all bits simultaneously to the voltage or "
               "current value."))

    b.append(h4("5.6.2.1 Weighted Resistor Networks", "5.6.2.1 Weighted Resistor Networks"))
    b.append(p("One popular method in discrete or hybrid integrated circuits uses a weighted "
               "resistor network, shown in Figure 5-6. Switches are on or off and the "
               "current-limiting resistors have binary weight. A positive voltage turns a switch "
               "ON (one state) and 0 V turns it OFF (zero state). Applying natural binary "
               "“1 0 0 0” with 1 as MSB turns on the switch connected to R; output is VREF/2 because "
               "R equals R — as expected for “1000” being half full scale in four-bit natural binary."))
    b.append(p("Each bit has a resistor twice the preceding one. Because currents are summed, "
               "when more than one resistor is on the output is found by adding current values."))
    b.append(fig(6, F.fig_f506()))

    b.append(h4("5.6.2.2 R-2R Networks", "5.6.2.2 R-2R Networks"))
    b.append(p("Another common D/A method uses a resistive network with only two values, the R-2R "
               "ladder. It is used mainly with successive-approximation A/D converters and suits "
               "integrated construction because only two resistance values are needed. Figure 5-7 "
               "shows a three-bit ladder for simplicity. Its operation is essentially Ohm's law: "
               "two equal resistors in parallel give half the value, so 2R in parallel with 2R "
               "gives R."))
    b.append(fig(7, F.fig_f507()))

    b.append(h4("5.6.2.3 Other Considerations", "5.6.2.3 Other Considerations"))
    b.append(p("Whatever the method, output is not continuous but a series of levels switching "
               "whenever a new binary value enters the D/A. To smooth switching transients, output "
               "is averaged over time (integrated) with a low-pass filter or integrating device. "
               "The integrated output approximates the binary representation; more bits give a "
               "closer approximation. The lower the rate of change between levels — the lower the "
               "signal frequency — the more accurately output represents the binary value."))

    b.append(h4("5.6.3 Analog-to-Digital Conversion", "5.6.3 Analog-to-Digital Conversion"))
    b.append(p("Three conversion types are discussed: integrating, successive approximation and "
               "parallel conversion."))

    b.append(h4("5.6.3.1 Integrating", "5.6.3.1 Integrating"))
    b.append(p("A common method for low-frequency signals, including most industrial process "
               "variables, is the integrating type. Two techniques are in use: dual slope and "
               "voltage to frequency."))

    b.append(h4("5.6.3.2 Successive Approximation", "5.6.3.2 Successive Approximation"))
    b.append(p("Successive approximation is one of the most widely used A/D techniques. Compared "
               "with integrating methods it is complex and can lose code combinations if poorly "
               "designed, but it is very fast: modern IC designs approach 500,000 conversions per "
               "second inexpensively. The basic block diagram in Figure 5-8 uses a D/A as reference; "
               "the converter applies binary division to make the fewest decisions needed to "
               "locate a random number in its range."))
    b.append(p("Operation is as follows. The signal passes through conditioning circuits, an "
               "attenuator and amplitude limiter, plus a low-pass filter that limits upper "
               "frequency and is crucial to proper operation. It is gated to one leg of a "
               "comparator whose other leg is driven by the D/A. At start of conversion the timing "
               "and control register feeds the D/A the binary half-full-scale value. If input "
               "exceeds reference, comparator output is 1; otherwise it is 0. The process repeats "
               "for each successive bit, approximating the input more closely."))
    b.append(p("The sample clock, the frequency at which sample-and-hold switches, must be at least "
               "twice the highest expected frequency, possibly much more, to ensure at least two "
               "samples per waveform. The bit rate is the number of bits times the sample rate."))
    b.append(fig(8, F.fig_f508()))

    b.append(h4("5.6.3.3 Flash (Parallel) Conversion", "5.6.3.3 Flash (Parallel) Conversion"))
    b.append(p("Figure 5-9 shows parallel conversion, also known as flash — the fastest A/D method. "
               "Speed is limited only by comparator settling time and decoder gate propagation. "
               "A precision reference is divided between comparators. The number required is one "
               "less than two raised to the number of bits: an eight-bit flash converter needs 255 "
               "comparators. Even for modern ICs that is large, so four-bit converters (15 "
               "comparators each) are combined at the cost of slightly slower operation. Technology "
               "has made flash converters competitive with successive approximation while keeping "
               "very high speed."))
    b.append(fig(9, F.fig_f509()))

    b.append(h4("5.7 References", "5.7 References"))
    b.append(refs(REFERENCES))

    b.append(h4("About the Authors", "About the Authors"))
    b.append(p("<b>Richard “Dick” Caro</b> is CEO of CMC Associates, a business strategy and "
               "professional services firm in Acton, Mass. Before CMC he was Vice President of ARC "
               "Advisory Group in Dedham, Mass. He is Chairman of ISA SP50 and formerly of the IEC "
               "(International Electrotechnical Committee) Fieldbus Standards Committees. Before "
               "ARC he was Senior Manager with Arthur D. Little, Inc., in Cambridge, Mass.; he "
               "founded Autech Data Systems and was Director of Marketing at ModComp. In the 1970s "
               "Foxboro employed him in development and marketing. He holds a BS and MS in "
               "chemical engineering and an MBA."))
    b.append(p("<b>Lawrence (Larry) M. Thompson</b> is General Manager and Owner of Electronic "
               "Systems: development and training company (EsdatCo), a training and development "
               "company in Waco, Texas. An adjunct instructor for ISA for more than 20 years, Larry "
               "has held positions from technician through test engineering supervisor in "
               "automation and communications. A 20-year USAF veteran, primarily in Electronic "
               "Encryption Equipment, he has focused on automation and computing. Thompson holds "
               "a BAAS in technology from Tarleton State University and is the author of several "
               "ISA books, including Industrial Data Communications and Basic Electricity and "
               "Electronics for Control, Fundamentals and Applications."))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
