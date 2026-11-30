# -*- coding: utf-8 -*-
"""ABOK Unit 6 — Topic 6, Control System Documentation.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 83-96
(printed pp. 75-88). Thirteen figures, no numbered tables or equations,
two references and the author bio are reproduced in EN and VI.
"""
from abok_common import h2, h3, h4, p, ul, ol, note, refs, eq, table, fig
import abokfig06 as F

PAGES_SRC = 14
BYLINE = "Fred Meier · ISA, 2006 (2nd ed.)"
TITLE_EN = "Control system documentation"
TITLE_VI = "Tài liệu hệ thống điều khiển"

REFERENCES = [
    "<i>The Automation, Systems, and Instrumentation Dictionary</i>, 4th edition "
    "(ISA, 2003), p. 273; p. 299 for the loop-diagram definition.",
    "Frederick A. Meier and Clifford A. Meier, <i>Instrumentation and Control System "
    "Documentation</i> (ISA, 2004).",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> tài liệu điều khiển · PFD · P&amp;ID · "
                "đánh số vòng · danh mục thiết bị · phiếu đặc tả · logic nhị phân · "
                "mặt bằng vị trí · chi tiết lắp đặt · sơ đồ vòng · tiêu chuẩn bắt buộc · "
                "tiêu chuẩn đồng thuận · hướng dẫn vận hành · A&amp;C")
    return ("<b>Key terms in this unit.</b> control documentation · PFD · P&amp;ID · loop "
            "numbering · instrument list · specification form · binary logic · location plan · "
            "installation detail · loop diagram · mandatory standard · consensus standard · "
            "operating instruction · A&amp;C")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> PDF trang 83 mang số in 75, nên Chủ đề 6 tiếp tục "
                "dùng trang in = trang PDF − 9. Chủ đề 7 bắt đầu tại PDF trang 97 / trang in 89, "
                "vì đơn vị này kết thúc tại PDF trang 96 / trang in 88; trang in 89 là trang mở đầu "
                "không có số folio. Bài dùng A&amp;C thay vì I&amp;C như trong sách của Meier. Giữ "
                "nguyên các cách viết `ISA-5.1-1984-(R1992)`, `ISA-5.2-1976-(R1992)`, dấu cách sau "
                "dấu gạch chéo trong `Distributed Control/ Shared Display`, `ISA-20-1981` cạnh "
                "`TR20.00.01-2001`, `Ibid., pg. 299`, `0.9 @ 60 F`, `90–150 F`, `24Vdc`, "
                "`50 PSI 4 PSI`, `© 1981 ISA`, `LATER`, `BY PIPING` / `BY INSTR`, "
                "`ES 115V 60HZ 2W CKT.18` và `FRESH FEED FLOW CONTROL TO UNIT 3`.")
    return ("<b>Source quirks.</b> PDF p. 83 carries printed p. 75, so Topic 6 keeps printed "
            "page = PDF page − 9. Topic 7 starts at PDF p. 97 / printed p. 89, so this unit ends "
            "at PDF p. 96 / printed p. 88; printed p. 89 is a chapter opener without a folio. "
            "The text uses A&amp;C rather than the I&amp;C of the Meiers' book. Retained as "
            "printed: `ISA-5.1-1984-(R1992)`, `ISA-5.2-1976-(R1992)`, the space after the slash "
            "in `Distributed Control/ Shared Display`, `ISA-20-1981` beside `TR20.00.01-2001`, "
            "`Ibid., pg. 299`, `0.9 @ 60 F`, `90–150 F`, `24Vdc`, `50 PSI 4 PSI`, `© 1981 ISA`, "
            "`LATER`, `BY PIPING` / `BY INSTR`, `ES 115V 60HZ 2W CKT.18` and `FRESH FEED FLOW "
            "CONTROL TO UNIT 3`.")


def body_vi():
    b = [h2("6 — " + TITLE_VI, "6 — " + TITLE_EN)]
    b.append(h3("Chủ đề 6 — Tài liệu hệ thống điều khiển",
                "Topic 6 — Control System Documentation"))
    b.append(p("<i>Tác giả: Fred Meier.</i>"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul(["Lý do cần tài liệu", "Các loại tài liệu", "Sơ đồ dòng quá trình (PFD)",
                 "Sơ đồ đường ống và thiết bị (P&amp;ID)", "Đánh số vòng", "Danh mục thiết bị",
                 "Phiếu đặc tả", "Sơ đồ logic", "Mặt bằng vị trí", "Chi tiết lắp đặt",
                 "Sơ đồ vòng", "Tiêu chuẩn và quy định", "Tiêu chuẩn bắt buộc",
                 "Tiêu chuẩn đồng thuận", "Hướng dẫn vận hành"]))

    b.append(h4("6.1 Lý do cần tài liệu", "6.1 Reasons for Documentation"))
    b.append(p("Tài liệu dùng để xác định hệ thống điều khiển hiện đại đã phát triển trong suốt "
               "50 năm qua. Mục đích của nó là truyền đạt hiệu quả và rõ ràng cho người đọc có "
               "kiến thức chuyên môn đủ thông tin để kết quả là một nhà máy vận hành được, sản "
               "xuất đúng sản phẩm mong muốn. Các tài liệu được mô tả ở đây là một bộ điển hình "
               "dùng trong thiết kế nhà máy quá trình liên tục; một số tài liệu cũng được dùng "
               "cho các dạng quá trình khác. Bộ điển hình này không nhất thiết là bộ chuẩn: thiết "
               "kế có thể không có đủ mọi loại, hoặc có thêm tài liệu không được mô tả ở đây."))
    b.append(p("Hầu hết hình minh họa và nhiều đoạn mô tả trong phần này đã được ISA xuất bản năm "
               "2004 trong <i>Instrumentation and Control System Documentation</i> của Frederick "
               "A. Meier và Clifford A. Meier; cuốn sách đó có thêm nhiều hình và giải thích chi "
               "tiết hơn. ISA là viết tắt của The Instrumentation, Systems, and Automation "
               "Society. Vì vậy bài này dùng thuật ngữ tự động hóa và điều khiển (A&amp;C) thay vì "
               "đo lường và điều khiển (I&amp;C) trong sách của hai tác giả Meier, để chỉ các kỹ "
               "sư và người thiết lập tài liệu hệ thống điều khiển."))

    b.append(h4("6.2 Các loại tài liệu", "6.2 Types of Documentation"))
    b.append(p("Phần này mô tả và cho các bản vẽ điển hình của: sơ đồ dòng quá trình (PFD), sơ đồ "
               "đường ống và thiết bị (P&amp;ID), đánh số vòng, danh mục thiết bị, phiếu đặc tả, "
               "sơ đồ logic, mặt bằng vị trí (bản vẽ vị trí thiết bị), chi tiết lắp đặt, sơ đồ "
               "vòng, tiêu chuẩn và quy định, cùng hướng dẫn vận hành."))
    b.append(p("Hình 6-1 là một trình tự phát triển tài liệu có thể có. Thông tin từ tài liệu này "
               "được dùng để xây dựng tài liệu kế tiếp. Khoảng thời gian có thể là ngày, tuần hoặc "
               "tháng, nhưng trình tự vẫn giữ nguyên. Không phải tài liệu nào cũng chỉ do nhóm "
               "tự động hóa và điều khiển (A&amp;C) phát triển hoặc sử dụng; tuy nhiên nhóm này "
               "đóng góp vào và dùng thông tin của chúng trong thiết kế nhà máy."))
    b.append(fig(1, F.fig_f601()))

    b.append(h4("6.3 Sơ đồ dòng quá trình (PFD)", "6.3 Process Flow Diagram (PFD)"))
    b.append(p("PFD xác định một quá trình theo sơ đồ. PFD có giá trị nhất với nhà máy hóa chất "
               "quá trình liên tục. PFD cho thấy nhà máy có thể tạo ra cái gì và với số lượng "
               "bao nhiêu, mô tả và số lượng nguyên liệu cần thiết, sản phẩm phụ tạo ra, các điều "
               "kiện quá trình quan trọng — áp suất, nhiệt độ và lưu lượng — thiết bị cần thiết "
               "và đường ống chính. Kỹ sư quá trình thường là người lập PFD. Một số PFD có chứa "
               "các thành phần A&amp;C cơ bản, quan trọng hoặc có chi phí cao. Không có tiêu "
               "chuẩn ISA riêng cho PFD, nhưng ISA-5.1-1984 (R1992) và ISA-5.3-1983 có chứa ký "
               "hiệu có thể dùng để thể hiện thành phần A&amp;C."))
    b.append(p("Hình 6-2 là PFD đơn giản của bình tách D-001, tách chất lỏng khỏi dòng khí ẩm. "
               "Nhà máy quá trình theo mẻ có thể cấu hình thiết bị theo nhiều cách khi nguyên "
               "liệu và thông số quá trình thay đổi. Một công thức hay công thức mẻ được lập cho "
               "từng sản phẩm, và có thể có một PFD cho mỗi công thức."))
    b.append(fig(2, F.fig_f602()))

    b.append(h4("6.4 Sơ đồ đường ống và thiết bị (P&amp;ID)",
                "6.4 Piping and Instrument Diagrams (P&amp;ID)"))
    b.append(p("Trong công nghiệp quá trình, P&amp;ID được hiểu rộng rãi là tài liệu chính dùng "
               "để xác định quá trình — thiết bị, đường ống và mọi thành phần A&amp;C. Theo định "
               "nghĩa của ISA, P&amp;ID “show the interconnection of process equipment and "
               "instrumentation used to control the process”. P&amp;ID được phát triển theo từng "
               "bước bởi các chuyên ngành thiết kế khác nhau khi dự án tiến triển. Thông tin do "
               "một chuyên ngành đưa vào được chuyên ngành khác dùng làm cơ sở thiết kế."))
    b.append(p("P&amp;ID trong Hình 6-3 được phát triển từ PFD trong Hình 6-2. P&amp;ID bổ sung "
               "định nghĩa hệ thống điều khiển bằng ký hiệu ISA-5.1 và ISA-5.3. Có hai vòng điện "
               "tử thuộc hệ thống điều khiển phân tán có màn hình chia sẻ (DCS): FRC-100 là vòng "
               "lưu lượng có điều khiển và ghi, còn LIC-100 là vòng mức có điều khiển và chỉ "
               "thị. PIC-100 là vòng khí nén lắp tại hiện trường có điều khiển và chỉ thị. Trên "
               "bảng điều khiển tại hiện trường có nhiều công tắc và đèn, gồm HS và ZL-400, HS "
               "và HL-401, HS và HL-402. P&amp;ID cũng chứa thêm chi tiết đường ống và thiết bị "
               "cơ khí."))
    b.append(fig(3, F.fig_f603()))

    b.append(h4("6.4.1 Đánh số vòng", "6.4.1 Loop Numbering"))
    b.append(p("Mọi thành phần A&amp;C đều được định danh bằng chữ cái và số tag. Tất cả thiết "
               "bị trong một vòng có cùng số tag nhưng khác chữ cái định danh. Hình 6-4 gồm "
               "LT-100 là máy phát điện tử lắp hiện trường, LI-100 là đồng hồ chỉ thị điện tử "
               "lắp hiện trường, LIC-100 là bộ điều khiển mức thuộc DCS, LY-100 là bộ chuyển đổi "
               "dòng điện sang khí nén (I/P) và LV-100 là van bướm điều khiển khí nén."))
    b.append(p("ISA-5.1 nêu rằng số vòng có thể song song, nghĩa là dùng một chuỗi số mới cho mỗi "
               "biến quá trình, hoặc tuần tự, nghĩa là dùng một chuỗi số duy nhất cho mọi biến. "
               "Hình 6-3 dùng đánh số song song: vòng lưu lượng FRC-100, vòng mức LIC-100 và vòng "
               "nhiệt độ TI-100. Các đồng hồ mức, áp suất và nhiệt kế đều bắt đầu từ 1: LG-1, "
               "PI-1, TI-1. Hình 6-5 cho thấy tag có thể xác định vị trí hoặc dịch vụ của vòng; "
               "có thể dùng các hệ thống khác gắn thiết bị với P&amp;ID, một thiết bị hoặc một "
               "vị trí cụ thể."))
    b.append(fig(4, F.fig_f604()))
    b.append(fig(5, F.fig_f605()))

    b.append(h4("6.5 Danh mục thiết bị", "6.5 Instrument Lists"))
    b.append(p("Danh mục thiết bị (hay chỉ số thiết bị) là danh sách chữ và số của mọi thành phần "
               "có tag. Mỗi tag tham chiếu đến bản vẽ và tài liệu liên quan của thiết bị đó. Hình "
               "6-6 là danh sách một phần gồm các thiết bị mức trên D-001 — bình D-001: LG-1 là "
               "đồng hồ mức, LT-100 là máy phát mức và LI-100 là chỉ thị mức, đều lấy từ P&amp;ID "
               "Hình 6-3. Ngoài ra, danh sách còn cho thấy các thiết bị trên P&amp;ID khác không "
               "được đưa vào đây. Hình 6-6 có sáu cột cho P&amp;ID, Phiếu đặc tả, Số yêu cầu, "
               "Mặt bằng vị trí, Chi tiết lắp đặt và Bản vẽ đường ống."))
    b.append(p("Danh mục thiết bị do nhóm A&amp;C phát triển. Không có tiêu chuẩn ISA xác định "
               "danh mục này. Với sự xuất hiện của thiết kế có sự trợ giúp của máy tính, danh mục "
               "có thể chứa rất nhiều cột cho các mục đích khác nhau trong thiết kế, xây dựng và "
               "vận hành dự án."))
    b.append(fig(6, F.fig_f606()))

    b.append(h4("6.6 Phiếu đặc tả", "6.6 Specification Forms"))
    b.append(p("Nhóm A&amp;C xác định các thiết bị có tag để nhà cung cấp có thể báo giá và cung "
               "cấp đúng thiết bị. Một phiếu đặc tả (hay bảng dữ liệu) được điền cho từng thiết "
               "bị. Với LT-100 từ Hình 6-3, ký hiệu P&amp;ID xác định đây là máy phát mức điện "
               "tử dạng dịch chuyển. Hình 6-7 là phiếu hoàn chỉnh theo ISA-20-1981, "
               "<i>Specification Forms for Process Measurement of Control Instruments, Primary "
               "Elements and Control Valves</i>. Có nhiều biến thể; hầu hết nhà thầu thiết kế và "
               "một số nhà cung cấp có bộ riêng, còn ISA có bộ mới hơn trong báo cáo kỹ thuật "
               "TR20.00.01-2001."))
    b.append(p("Mục đích của mọi phiếu là giúp nhóm A&amp;C tổ chức thông tin cần thiết để "
               "xác định đầy đủ và chính xác thành phần điều khiển, để nhà cung cấp có thể báo giá "
               "và giao hàng. Việc lập phiếu do nhóm A&amp;C thực hiện và chiếm một phần đáng kể "
               "công sức của nhóm."))
    b.append(fig(7, F.fig_f607()))

    b.append(h4("6.7 Sơ đồ logic", "6.7 Logic Diagrams"))
    b.append(p("Điều khiển quá trình liên tục được thể hiện rõ trên P&amp;ID, nhưng điều khiển "
               "bật/tắt cần cách trình bày khác. Sơ đồ logic là một dạng trình bày đó. ISA định "
               "nghĩa bộ ký hiệu trong ISA-5.2-1976 (R1992), <i>Binary Logic Diagrams for Process "
               "Operations</i>. Các ký hiệu AND, OR, NOT và MEMORY (FLIP-FLOP) kèm giải thích "
               "được cho trong Hình 6-8 và Hình 6-9. Có thể dùng bộ ký hiệu và phương pháp khác: "
               "mô tả bằng văn bản, sơ đồ ladder hoặc sơ đồ phần tử điện."))
    b.append(p("Một số người thiết kế lập Đặc tả chức năng hoặc Mô tả vận hành để ghi lại toàn bộ "
               "hệ thống; các tài liệu này thường mô tả điều khiển bật/tắt của quá trình. Mạch "
               "khởi động máy bơm trong Hình 6-10 được cho cả dạng logic ISA và dạng sơ đồ phần "
               "tử."))
    b.append(fig(8, F.fig_f608()))
    b.append(fig(9, F.fig_f609()))
    b.append(fig(10, F.fig_f610()))

    b.append(h4("6.8 Mặt bằng vị trí (bản vẽ vị trí thiết bị)",
                "6.8 Location Plans (Instrument Location Drawings)"))
    b.append(p("Không có tiêu chuẩn ISA định nghĩa Mặt bằng vị trí hay Bản vẽ vị trí thiết bị. "
               "Các mặt bằng này cho thấy vị trí và cao độ của thành phần điều khiển trên bản vẽ "
               "mặt bằng của nhà máy. Hình 6-11 là một cách tiếp cận: bản vẽ cho thấy vị trí và "
               "cao độ gần đúng của thiết bị có tag trong P&amp;ID Hình 6-3, nguồn khí và ống "
               "liên kết cần thiết để hoàn thành vòng khí nén. Cách khác có thể bổ sung thông tin "
               "ống dẫn, cáp, phụ kiện và hộp nối. Mặt bằng do nhóm A&amp;C hoặc nhóm điện phát "
               "triển, được dùng trong xây dựng và sau này bởi nhân viên bảo trì để tìm thiết bị."))
    b.append(fig(11, F.fig_f611()))

    b.append(h4("6.9 Chi tiết lắp đặt", "6.9 Installation Details"))
    b.append(p("Chi tiết lắp đặt xác định yêu cầu lắp đặt đúng các thiết bị có tag. Chúng thể hiện "
               "kết nối quá trình, ống khí nén hoặc ống dẫn điện, cách bọc cách nhiệt và chống "
               "đông lạnh, và phương pháp đỡ. Không có tiêu chuẩn ISA định nghĩa chi tiết lắp đặt, "
               "nhưng các thư viện chi tiết đã được các nhà thầu thiết kế, nhà cung cấp thiết bị "
               "A&amp;C, chủ nhà máy, nhà thầu lắp đặt và cá nhân thiết lập và duy trì. Tất cả "
               "đều nhằm lắp đặt thành công, dù cách đạt được có thể khác nhau."))
    b.append(p("Hình 6-12 là một cách tiếp cận, kèm danh mục vật liệu để mua vật tư lắp đặt và hỗ "
               "trợ nhân viên lắp đặt. Chi tiết có thể do nhóm A&amp;C lập trong giai đoạn thiết "
               "kế, nhưng đôi khi do bên lắp đặt trong xây dựng hoặc nhà cung cấp thiết bị cho dự "
               "án lập."))
    b.append(fig(12, F.fig_f612()))

    b.append(h4("6.10 Sơ đồ vòng", "6.10 Loop Diagrams"))
    b.append(p("Từ điển của ISA định nghĩa Sơ đồ vòng là “a schematic representation of a complete "
               "hydraulic, electric, magnetic or pneumatic circuit”; mạch đó được gọi là một "
               "vòng. Hình 6-4 là một ví dụ điển hình. ISA-5.4-1991, <i>Instrument Loop Diagrams"
               "</i>, trình bày sáu sơ đồ điển hình, hai cho khí nén, hai cho điện tử và hai cho "
               "điều khiển phân tán (DCS); mỗi loại có một sơ đồ chỉ gồm mục tối thiểu và một sơ "
               "đồ có thêm mục tùy chọn."))
    b.append(p("Hình 6-13 là sơ đồ vòng của vòng lưu lượng điện tử FIC-301. Sơ đồ vòng không phải "
               "lúc nào cũng có trong bộ hồ sơ thiết kế. Một số chủ nhà máy không tin rằng chúng "
               "đáng với chi phí khá lớn. Sơ đồ có thể do nhà cung cấp A&amp;C chính của dự án, "
               "nhà thầu lắp đặt hoặc nhân sự vận hành, bảo trì hay kỹ thuật của chủ nhà máy lập. "
               "Đôi khi chúng chỉ được lập khi cần sau khi nhà máy đã chạy."))
    b.append(fig(13, F.fig_f613()))

    b.append(h4("6.11 Tiêu chuẩn và quy định", "6.11 Standards and Regulations"))
    b.append(p("Tiêu chuẩn và quy định gồm hai nhóm chính: yêu cầu bắt buộc do luật liên bang, "
               "tiểu bang và địa phương thiết lập, và tiêu chuẩn đồng thuận do các tổ chức chuyên "
               "môn và ngành nghề xây dựng. Cả hai đều ảnh hưởng trực tiếp đến cách nhóm A&amp;C "
               "xác định, lắp đặt và ghi lại hệ thống điều khiển."))

    b.append(h4("6.11.1 Tiêu chuẩn bắt buộc", "6.11.1 Mandatory Standards"))
    b.append(p("Luật liên bang, tiểu bang và địa phương thiết lập các yêu cầu bắt buộc: quy tắc, "
               "luật, quy định và các yêu cầu tương tự. Cục Quản lý Thực phẩm và Dược phẩm ban "
               "hành Thực hành sản xuất tốt (GMP). Hiệp hội Phòng cháy chữa cháy Quốc gia ban "
               "hành Tiêu chuẩn 70, Quy tắc Điện Quốc gia (NEC). Chính phủ Hoa Kỳ quản lý khoảng "
               "50.000 tiêu chuẩn bắt buộc. Cơ quan Quản lý An toàn và Sức khỏe Nghề nghiệp "
               "(OSHA) ban hành nhiều quy định, trong đó có tài liệu 29 CFR 1910.119, "
               "<i>Process Safety Management of Highly Hazardous Chemicals</i> (PSM). Có ba đoạn "
               "trong PSM liệt kê tài liệu cần có khi xử lý một số vật liệu nguy hiểm; một số tài "
               "liệu đó cần có đóng góp từ nhóm A&amp;C của nhà máy."))

    b.append(h4("6.11.2 Tiêu chuẩn đồng thuận", "6.11.2 Consensus Standards"))
    b.append(p("Tiêu chuẩn đồng thuận gồm thực hành khuyến nghị, tiêu chuẩn và tài liệu khác do "
               "các hiệp hội chuyên môn và tổ chức ngành nghề xây dựng. Tiêu chuẩn ISA được nhóm "
               "A&amp;C dùng nhiều nhất. Các tiêu chuẩn liên quan gồm ISA-5.1-1984-(R1992) định "
               "nghĩa ký hiệu thiết bị, ISA-5.2-1976-(R1992) cung cấp ký hiệu bổ sung cho sơ đồ "
               "logic, và ISA-5.3-1983 chứa ký hiệu hữu ích cho DCS. Các yếu tố chính của ISA-5.3 "
               "hiện đã nằm trong ISA-5.1 và ISA-5.3 sẽ bị thu hồi trong tương lai."))
    b.append(p("ISA-5.4 <i>Instrument Loop Diagrams</i> bổ sung ký hiệu và sáu sơ đồ vòng điển "
               "hình. ISA-5.5 <i>Graphic Symbols for Process Displays</i> thiết lập bộ ký hiệu "
               "dùng trong màn hình quá trình. ISA-20-1981 và báo cáo kỹ thuật "
               "ISA TR20.00.01-2001 hướng dẫn phiếu đặc tả. ANSI/ISA-84.00.01-2004 xác định yêu "
               "cầu cho hệ thống an toàn chức năng trong công nghiệp quá trình; "
               "ANSI/ISA-88.01-1995 cho thấy mối quan hệ giữa các mô hình và thuật ngữ điều khiển "
               "theo mẻ. Ngoài ISA còn có Viện Dầu khí Hoa Kỳ, Hiệp hội Kỹ sư Cơ khí Hoa Kỳ, "
               "Hiệp hội Nhà sản xuất Điện Quốc gia, Thực hành Ngành công nghiệp Quá trình và "
               "Hiệp hội Kỹ thuật Giấy và Bột giấy."))

    b.append(h4("6.12 Hướng dẫn vận hành", "6.12 Operating Instructions"))
    b.append(p("Hướng dẫn vận hành là cần thiết để vận hành một nhà máy phức tạp. Chúng có thể chỉ "
               "vài trang mô tả cách vận hành một bộ phận, hoặc một bộ sách đầy đủ bao phủ toàn bộ "
               "cơ sở. Chúng có thể nằm trong đặc tả chức năng hoặc mô tả vận hành. Không có tiêu "
               "chuẩn ISA hỗ trợ việc lập hướng dẫn này. Chúng do nhóm dự án, quá trình, điện và "
               "A&amp;C lập trong thiết kế, hoặc do nhân sự vận hành của chủ nhà máy lập. Hướng "
               "dẫn hỗ trợ người vận hành và nhân viên khác trong chế độ bình thường và bất "
               "thường, gồm khởi động, dừng máy và vận hành khẩn cấp."))
    b.append(p("OSHA yêu cầu quy trình vận hành cho mọi cơ sở xử lý hóa chất nguy hiểm, được xác "
               "định trong 29 CFR 1910.119(d) về Thông tin an toàn quá trình, 29 CFR 1910.119(f) "
               "về Quy trình vận hành và 29 CFR 1910.119(l) về Quản lý thay đổi. Với nhiều loại "
               "chế biến thực phẩm và sản xuất dược phẩm, Cục Quản lý Thực phẩm và Dược phẩm ban "
               "hành Thực hành sản xuất tốt."))

    b.append(h4("Tài liệu tham khảo", "References"))
    b.append(refs(REFERENCES))

    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>Fred Meier</b> có sự nghiệp kỹ thuật và quản lý kỹ thuật kéo dài 50 năm. Ông là "
               "thành viên tích cực của ISA hơn 40 năm, có bằng ME từ Viện Công nghệ Stevens và "
               "MBA từ Đại học Rutgers, cùng giấy phép Kỹ sư Chuyên nghiệp tại Hoa Kỳ và Canada. "
               "Fred và con trai Clifford là tác giả của <i>Instrumentation and Control System "
               "Documentation</i> do ISA xuất bản năm 2004. Ông và vợ Jean sống tại Chapel Hill, "
               "Bắc Carolina."))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("6 — " + TITLE_EN, "6 — " + TITLE_EN)]
    b.append(h3("Topic 6 — Control System Documentation",
                "Topic 6 — Control System Documentation"))
    b.append(p("<i>By Fred Meier.</i>"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul(["Reasons for documentation", "Types of documentation",
                 "Process Flow Diagram (PFD)", "Piping and Instrument Diagrams (P&amp;ID)",
                 "Loop numbering", "Instrument lists", "Specification forms",
                 "Logic diagrams", "Location plans", "Installation details",
                 "Loop diagrams", "Standards and regulations", "Mandatory standards",
                 "Consensus standards", "Operating instructions"]))

    b.append(h4("6.1 Reasons for Documentation", "6.1 Reasons for Documentation"))
    b.append(p("The documentation used to define modern control systems has evolved over the "
               "past 50 years. Its purpose is to impart, efficiently and clearly, to a "
               "knowledgeable viewer enough information so that the result is an operating plant "
               "producing the desired product. The documents described here form a typical set "
               "for use in the design of a continuous process plant. Some are also used in other "
               "process types. The typical set is not necessarily a standard set: a design may "
               "omit some of the described documents or include documents not described here."))
    b.append(p("All of the illustrations and much of the description in this section were "
               "published in 2004 by ISA in <i>Instrumentation and Control System Documentation</i> "
               "by Frederick A. Meier and Clifford A. Meier. That book includes many more "
               "illustrations and much more explanation. ISA is the abbreviation for The "
               "Instrumentation, Systems, and Automation Society. For this reason this section "
               "uses the term automation and control (A&amp;C), rather than instrument and "
               "control (I&amp;C) used in the Meiers' book, for the engineers and designers "
               "developing control system documentation."))

    b.append(h4("6.2 Types of Documentation", "6.2 Types of Documentation"))
    b.append(p("Descriptions and typical sketches are included for process flow diagrams (PFD), "
               "piping and instrument diagrams (P&amp;ID), loop numbering, instrument lists, "
               "specification forms, logic diagrams, location plans (instrument location "
               "drawings), installation details, loop diagrams, standards and regulations, and "
               "operating instructions."))
    b.append(p("Figure 6-1 illustrates a possible sequence for document development. Information "
               "from one document is used to develop succeeding documents. The time intervals "
               "might be days, weeks, or months, but the sequence remains the same. The documents "
               "listed are not all developed or used solely by a typical automation and control "
               "group (A&amp;C). However, the A&amp;C group contributes to, and uses, the "
               "information contained in them during plant design."))
    b.append(fig(1, F.fig_f601()))

    b.append(h4("6.3 Process Flow Diagram (PFD)", "6.3 Process Flow Diagram (PFD)"))
    b.append(p("A Process Flow Diagram defines a process schematically. PFDs are most valuable "
               "for continuous process chemical plants. The PFD shows what and how much of each "
               "product a plant might make; descriptions and quantities of the raw materials "
               "necessary; by-products produced; critical process conditions — pressures, "
               "temperatures, and flows; necessary equipment; and major process piping. Process "
               "engineers frequently produce PFDs. Some PFDs include basic, important, or "
               "high-cost A&amp;C components. There is no ISA standard for PFDs, but "
               "ISA-5.1-1984 (R1992) and ISA-5.3-1983 contain symbols that can be used to show "
               "A&amp;C components."))
    b.append(p("Figure 6-2 shows a simple PFD of a knockout drum that separates liquid from a wet "
               "gas stream. Batch process plants may configure their equipment in various ways "
               "as raw materials and process parameters change. A control recipe, or formula, is "
               "developed for each product, and a PFD may be developed for each recipe."))
    b.append(fig(2, F.fig_f602()))

    b.append(h4("6.4 Piping and Instrument Diagrams (P&amp;ID)",
                "6.4 Piping and Instrument Diagrams (P&amp;ID)"))
    b.append(p("The acronym P&amp;ID is widely understood within the process industries to mean "
               "the principal document used to define the process — the equipment, piping, and "
               "all A&amp;C components. ISA's dictionary definition says that P&amp;IDs “show the "
               "interconnection of process equipment and instrumentation used to control the "
               "process.” P&amp;IDs are developed in steps by members of the various design "
               "disciplines as a project proceeds. Information placed on a P&amp;ID by one "
               "discipline is used by other disciplines as the basis for their design."))
    b.append(p("The P&amp;ID in Figure 6-3 has been developed from the PFD in Figure 6-2. It "
               "includes the control system definition using symbols from ISA-5.1 and ISA-5.3. "
               "There are two electronic loops that are part of the shared display/distributed "
               "control system (DCS): FRC-100, a flow loop with control and recording capability, "
               "and LIC-100, a level loop with control and indicating capability. There is one "
               "field-mounted pneumatic loop, PIC-100, with control and indication. Several "
               "switches and lights are on a local field-mounted panel, including HS and ZL-400, "
               "HS and HL-401, and HS and HL-402. The P&amp;ID now includes more piping and "
               "mechanical equipment details."))
    b.append(fig(3, F.fig_f603()))

    b.append(h4("6.4.1 Loop Numbering", "6.4.1 Loop Numbering"))
    b.append(p("Letter designations and tag numbers identify all A&amp;C components. All devices "
               "in a loop have the same tag number but different letter designations. Figure 6-4 "
               "consists of LT-100, a field-mounted electronic transmitter; LI-100, a "
               "field-mounted electronic indicator; LIC-100, a level controller that is part of "
               "the DCS; LY-100, a current-to-pneumatic (I/P) converter; and LV-100, a pneumatic "
               "butterfly control valve."))
    b.append(p("ISA-5.1 states that loop numbers may be parallel, requiring a new number sequence "
               "for each process variable, or serial, using a single numeric sequence for all "
               "process variables. Figure 6-3 uses a parallel numbering system: flow loop "
               "FRC-100, level loop LIC-100 and temperature loop TI-100. The level gauges, "
               "pressure gauges and thermometers all are numbered starting with 1: LG-1, PI-1, "
               "TI-1. Figure 6-5 shows how tag marks may also identify loop location or service. "
               "Other numbering systems tie instruments to a P&amp;ID, a piece of equipment or a "
               "location."))
    b.append(fig(4, F.fig_f604()))
    b.append(fig(5, F.fig_f605()))

    b.append(h4("6.5 Instrument Lists", "6.5 Instrument Lists"))
    b.append(p("The Instrument List, or instrument index, is an alphanumeric listing of all "
               "tag-marked components. Each tag mark references the relevant drawings and "
               "documents for that device. Figure 6-6 is a partial listing that includes the "
               "level devices on D-001, the knockout drum: LG-1, level gauge; LT-100, level "
               "transmitter; and LI-100, level indicator, all from the P&amp;ID in Figure 6-3. "
               "The list also shows instruments on other P&amp;IDs not included here. Figure 6-6 "
               "has six columns for P&amp;ID, specification form, request number, location plan, "
               "installation detail and piping drawing."))
    b.append(p("The Instrument List is developed by the A&amp;C group. There is no ISA standard "
               "defining an Instrument List. With the advent of computer-aided design techniques, "
               "the list may contain a large number of columns for various uses during project "
               "design, construction, and operation."))
    b.append(fig(6, F.fig_f606()))

    b.append(h4("6.6 Specification Forms", "6.6 Specification Forms"))
    b.append(p("The A&amp;C group defines the tag-marked devices so suppliers may quote and "
               "supply the correct device. A Specification Form, or data sheet, is filled out for "
               "each device. Looking at LT-100 from Figure 6-3, the P&amp;ID symbol defines it as "
               "an electronic displacement-type level transmitter. Figure 6-7 is the completed "
               "form from ISA-20-1981, <i>Specification Forms for Process Measurement of Control "
               "Instruments, Primary Elements and Control Valves</i>. There are many variations. "
               "Most engineering contractors have developed a set, some control component "
               "suppliers have their set, and ISA has a newer set in technical report "
               "TR20.00.01-2001."))
    b.append(p("The purpose of all forms is to aid the A&amp;C group in organizing the "
               "information needed to fully and accurately define control components so they may "
               "be quoted on, and supplied, by vendors. Specification Forms are filled out by "
               "the A&amp;C group, and their development is a significant part of the group's "
               "effort."))
    b.append(fig(7, F.fig_f607()))

    b.append(h4("6.7 Logic Diagrams", "6.7 Logic Diagrams"))
    b.append(p("Continuous process control is shown clearly on P&amp;IDs. Different presentations "
               "are needed for on/off control, and Logic Diagrams are one form of these "
               "presentations. ISA's set of symbols is defined in ISA-5.2-1976(R1992), "
               "<i>Binary Logic Diagrams for Process Operations</i>. The ISA symbols AND, OR, NOT "
               "and MEMORY (FLIP-FLOP), with explanations of their meaning, are shown in Figures "
               "6-8 and 6-9. Other sets of symbols and other methods may be used to document "
               "on/off control: text descriptions, ladder diagrams, or electrical elementaries."))
    b.append(p("Some designers develop a Functional Specification or Operation Description to "
               "document the entire system. These documents usually include a description of the "
               "on/off control of the process. A motor start circuit is shown in Figure 6-10 in "
               "ISA logic form and also by an elementary diagram."))
    b.append(fig(8, F.fig_f608()))
    b.append(fig(9, F.fig_f609()))
    b.append(fig(10, F.fig_f610()))

    b.append(h4("6.8 Location Plans (Instrument Location Drawings)",
                "6.8 Location Plans (Instrument Location Drawings)"))
    b.append(p("There is no ISA standard that defines a Location Plan or an Instrument Location "
               "Drawing. Location Plans show the location and elevation of control components on "
               "plan drawings of a plant. Figure 6-11 shows one approach. It gives the "
               "approximate location and elevation of the tag-marked devices included on the "
               "P&amp;ID in Figure 6-3, air supplies for the devices, and interconnection tubing "
               "needed to complete the pneumatic loop. Other approaches might include conduit "
               "and cabling information and fitting and junction box information. Location Plans "
               "are developed by the A&amp;C or electrical groups. They are used during "
               "construction and by maintenance personnel after the plant is built to locate the "
               "various devices."))
    b.append(fig(11, F.fig_f611()))

    b.append(h4("6.9 Installation Details", "6.9 Installation Details"))
    b.append(p("Installation Details define the requirements to correctly install the "
               "tag-marked devices. They show process connections, pneumatic tubing, or conduit "
               "connections, insulation and winterizing requirements, and support methods. There "
               "is no ISA Standard that defines Installation Details. However, libraries of "
               "Installation Details have been developed and maintained by engineering "
               "contractors, A&amp;C device suppliers, some plant owners, installation "
               "contractors, and some individual designers. They all have the same aim — "
               "successful installation — although they may differ in the details."))
    b.append(p("Figure 6-12 shows one approach. This drawing includes a material list to aid in "
               "procuring installation materials and assisting installation personnel. "
               "Installation Details may be developed by the A&amp;C group during the design "
               "phase. However, they are sometimes developed by the installer during "
               "construction or by an equipment supplier for the project."))
    b.append(fig(12, F.fig_f612()))

    b.append(h4("6.10 Loop Diagrams", "6.10 Loop Diagrams"))
    b.append(p("ISA's dictionary defines a Loop Diagram as “a schematic representation of a "
               "complete hydraulic, electric, magnetic or pneumatic circuit.” The circuit is "
               "called a loop; for a typical loop see Figure 6-4. ISA-5.4-1991, <i>Instrument "
               "Loop Diagrams</i>, presents six typical loop diagrams, two each for pneumatic, "
               "electronic and distributed control (DCS). One of each type shows the minimum "
               "items required, and the other shows additional optional items."))
    b.append(p("Figure 6-13 is a Loop Diagram for electronic flow loop FIC-301. Loop Diagrams are "
               "not always included in a design package. Some plant owners do not believe they "
               "are worth their cost, which is significant. Loop Diagrams are sometimes produced "
               "by the principal project A&amp;C supplier, the installation contractor, or by "
               "the plant owner's operations, maintenance, or engineering personnel. Sometimes "
               "they are produced on an “as needed” basis after the plant is running."))
    b.append(fig(13, F.fig_f613()))

    b.append(h4("6.11 Standards and Regulations", "6.11 Standards and Regulations"))
    b.append(p("Standards and regulations fall into two broad groups: mandatory requirements "
               "established by federal, state, and local laws, and consensus standards developed "
               "by professional societies and industry organizations. Both directly affect how "
               "the A&amp;C group defines, installs and documents a control system."))

    b.append(h4("6.11.1 Mandatory Standards", "6.11.1 Mandatory Standards"))
    b.append(p("Federal, state, and local laws establish mandatory requirements: codes, laws, "
               "regulations, requirements, and so on. The Food and Drug Administration issues "
               "Good Manufacturing Practices. The National Fire Protection Association issues "
               "Standard 70, the National Electric Code (NEC). The United States government "
               "manages about 50,000 mandatory standards. The Occupational Safety and Health "
               "Administration (OSHA) issues many regulations including government document "
               "29 CFR 1910.119, <i>Process Safety Management of Highly Hazardous Chemicals</i> "
               "(PSM). There are three paragraphs in the PSM which list documents required if "
               "certain hazardous materials are handled. Some of these documents require input "
               "from the plant A&amp;C group."))

    b.append(h4("6.11.2 Consensus Standards", "6.11.2 Consensus Standards"))
    b.append(p("Consensus Standards include recommended practices, standards, and other documents "
               "developed by professional societies and industry organizations. The standards "
               "developed by ISA are the ones used most often by A&amp;C personnel. Relevant ISA "
               "standards include ISA-5.1-1984-(R1992), which defines symbols for A&amp;C devices; "
               "ISA-5.2-1976-(R1992), which provides additional symbols used on Logic Diagrams; "
               "and ISA-5.3-1983, which contains symbols useful for DCS definition. The key "
               "elements of ISA-5.3 are now included in ISA-5.1, and ISA-5.3 will be withdrawn "
               "in the future."))
    b.append(p("ISA-5.4 <i>Instrument Loop Diagrams</i> includes additional symbols and six "
               "typical instrument loop diagrams. ISA-5.5 <i>Graphic Symbols for Process "
               "Displays</i> establishes a set of symbols used in process display. "
               "ISA-20-1981 and ISA TR20.00.01-2001 cover specification forms. "
               "ANSI/ISA-84.00.01-2004 defines the requirements for safe systems in the process "
               "industry, and ANSI/ISA-88.01-1995 shows the relationships between batch-control "
               "models and terminology. In addition to ISA, other organizations develop "
               "documents to guide professionals, including the American Petroleum Institute, "
               "American Society of Mechanical Engineers, National Electrical Manufacturers "
               "Association, Process Industry Practice, and Technical Association of the Pulp "
               "and Paper Industry."))

    b.append(h4("6.12 Operating Instructions", "6.12 Operating Instructions"))
    b.append(p("Operating Instructions are necessary to operate a complex plant. They range from "
               "a few pages describing how to operate one part of a plant to a complete set of "
               "books covering the operation of all parts of a facility. They might be included "
               "in a functional specification or an operating description. There is no ISA "
               "standard to aid in developing Operating Instructions. They might be prepared by "
               "a group of project, process, electrical and A&amp;C personnel during plant "
               "design. Some owners prefer plant operations personnel to prepare these "
               "documents. The Operating Instructions guide plant operators and other personnel "
               "during normal and abnormal plant operation, including start-up, shutdown, and "
               "emergency operation."))
    b.append(p("OSHA requires operating procedures for all installations handling hazardous "
               "chemicals. Its requirements are defined in government document 29 CFR 1910.119(d) "
               "Process Safety Information, 29 CFR 1910.119(f) Operating Procedures, and 29 CFR "
               "1910.119(l) Management of Change. For many types of food processing and drug "
               "manufacturing, the Food and Drug Administration issues Good Manufacturing "
               "Practices."))

    b.append(h4("References", "References"))
    b.append(refs(REFERENCES))

    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>Fred Meier's</b> career in engineering and engineering management spans 50 "
               "years. He has been an active member of ISA for more than 40 years. He has earned "
               "an ME from Stevens Institute of Technology and an MBA from Rutgers University and "
               "has held Professional Engineer licences in the United States and in Canada. Fred "
               "and Clifford are authors of <i>Instrumentation and Control System "
               "Documentation</i> published by ISA in 2004. He and his wife Jean live in Chapel "
               "Hill, NC."))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
