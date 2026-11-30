# -*- coding: utf-8 -*-
"""ABOK Unit 9 — Topic 9, Discrete and Sequencing Control.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 122-137
(printed pp. 117-132). Twelve figures, two selection tables, thirteen
references and both author bios are reproduced in EN and VI. No equations.
"""
from abok_common import h2, h3, h4, p, ul, note, refs, table, fig
import abokfig09 as F

PAGES_SRC = 16
BYLINE = "Bob Kretschmann and Jim Christensen · ISA, 2006 (2nd ed.)"
TITLE_EN = "Discrete and sequencing control"
TITLE_VI = "Điều khiển rời rạc và tuần tự"

REFERENCES = [
    "<i>The Automation, Systems, and Instrumentation Dictionary</i>. Fourth "
    "Edition. ISA, 2003.",
    "Coggan, D.A., Editor. <i>Fundamentals of Industrial Control</i>. Second "
    "Edition. Practical Guides for Measurement and Control Series. ISA, 2005.",
    "Hughes, Thomas A. <i>Programmable Controllers</i>. Fourth Edition. ISA, 2004.",
    "IEC 61131 – <i>Programmable Controllers</i>.",
    "IEC 61131-1 Ed. 2.0 en:2003. Part 1: <i>General information</i>.",
    "IEC 61131-2 Ed. 2.0 en:2003. Part 2: <i>Equipment requirements and tests</i>.",
    "IEC 61131-3 Ed. 2.0 en:2003. Part 3: <i>Programming languages</i>.",
    "IEC/TR 61131-4 Ed. 2.0 en:2004. Part 4: <i>User guidelines</i>.",
    "IEC 61131-5 Ed. 1.0 en:2000. Part 5: <i>Communications</i>.",
    "IEC 61131-7 Ed. 1.0 b:2000. Part 7: <i>Fuzzy control programming</i>.",
    "IEC/TR 61131-8 Ed. 2.0 en:2003. Part 8: <i>Guidelines for the application "
    "and implementation of programming languages</i>.",
    "John, Karl-Heinz and Michael Tiegelkamp. <i>IEC 61131-3: Programming "
    "Industrial Automation Systems – Concepts and Programming Languages, "
    "Requirements for Programming Systems, Aids to Decision-Making Tools</i>. "
    "Springer, 2001.",
    "Lewis, R.W. <i>Programming Industrial Control Systems Using IEC 1131-3</i>. "
    "Revised Edition. IEEE, 1998.",
]

# ---------------------------------------------------------------------------
# Table 9-1 — Main Processing Unit—Selection Criteria
# ---------------------------------------------------------------------------
TBL1_VI = [
    ("Bộ nhớ chương trình người dùng",
     "Tổ chức và kích thước của bộ nhớ chương trình ứng dụng người dùng"),
    ("Sao lưu bộ nhớ",
     "Nguồn dự phòng cho bộ nhớ dễ mất dữ liệu"),
    ("Cấu hình phần cứng hệ thống",
     "- Rack<br>- Cáp<br>- Bộ mở rộng bus<br>- Nguồn cung cấp<br>"
     "- Số mô-đun I/O cho mỗi loại<br>- Phân bổ bộ nhớ cho mỗi loại I/O<br>- v.v."),
    ("Ngôn ngữ lập trình được hỗ trợ",
     "- Ngôn ngữ được MPU hỗ trợ<br>- Tuân thủ chuẩn ngôn ngữ P.C.<br>"
     "- Cần lưu ý mọi khác biệt về đối tượng, lệnh, quy tắc ngữ nghĩa và cú pháp"),
    ("Thời gian quét",
     "Phép tính thời gian quét bao gồm:<br>- Quét<br>- Sử dụng bộ nhớ<br>"
     "- Truyền<br>- Thực thi chương trình<br>- Chẩn đoán chương trình của người dùng"),
    ("Xử lý bộ nhớ I/O",
     "tức là, dùng các thanh ghi ảnh I/O được cập nhật định kỳ, lệnh dạng "
     "“get/put”, chương trình điều khiển bằng ngắt và sự kiện, v.v. và ảnh hưởng "
     "của chúng đến thời gian đáp ứng của hệ thống, bao gồm khởi động lại "
     "(cold, warm, hot restart)"),
]

TBL1_EN = [
    ("User program memory",
     "The organization and size of user application program memory"),
    ("Memory back-up",
     "Power back-up for volatile memory"),
    ("System hardware configuration",
     "- Racks<br>- Cables<br>- Bus expanders<br>- Power supplies<br>"
     "- Number of I/O modules per type<br>- Memory allocation per I/O type<br>- etc."),
    ("Programming languages supported",
     "- Languages supported by the MPU<br>- Conformance to the P.C. language "
     "standard<br>- Any differences in objects, instructions, semantic and "
     "syntactic rules should be noted"),
    ("Scan time",
     "The calculation of scan time which includes:<br>- Scan<br>"
     "- Memory utilization<br>- Transfer<br>- Program execution<br>"
     "- User's program diagnostics"),
    ("I/O memory processing",
     "i.e., use of I/O image registers periodically refreshed, “get/put” type "
     "instructions, interrupt and event-driven programs, etc. and their effects "
     "on system response times, including restart (cold, warm, hot restart)"),
]

# ---------------------------------------------------------------------------
# Table 9-2 — Human-Machine Interface—Selection Criteria
# ---------------------------------------------------------------------------
TBL2_VI = [
    ("Kiểu",
     "1) Tích hợp trong PLC - dùng MPU và bộ nhớ của PLC, có thể hạn chế tính "
     "năng hiển thị và tính năng vận hành của PC<br>"
     "2) Thông minh - cho phép hiển thị và vận hành phong phú, có thể bao gồm "
     "hỗ trợ người vận hành"),
    ("Màn hình",
     "- Độ sáng<br>- Độ tương phản<br>- Kích thước màn hình<br>- Độ nét<br>"
     "- Độ phân giải<br>- Độ thuần màu<br>- Số ký tự<br>- Nhãn<br>"
     "- Màn hình cảm ứng<br>- Chuột<br>- Bóng lăn (rollerball)<br>"
     "- Thời gian làm mới màn hình<br>- Định dạng<br>- Cửa sổ<br>- Menu<br>"
     "- Hỗ trợ ngôn ngữ bản địa"),
    ("Bàn phím",
     "- Cảm giác khi gõ<br>- Tính công thái học<br>- Chuột, bóng lăn"),
    ("Kiểm soát truy cập",
     "- Người vận hành và/hoặc lập trình viên<br>"
     "- Mức bảo vệ bằng khóa cơ hoặc bằng phần mềm"),
    ("Báo động",
     "- Màn hình riêng<br>- Cửa sổ trên màn hình<br>- Điểm dữ liệu hoạt động<br>"
     "- Quản lý báo động"),
]

TBL2_EN = [
    ("Types",
     "1) Integrated in PLC - uses PLC-MPU and memory, may restrict display "
     "features and PC operating features<br>"
     "2) Intelligent - permits extensive displays and operating features, "
     "which may include operator support"),
    ("Display",
     "- Brightness<br>- Contrast<br>- Screen size<br>- Definition<br>"
     "- Resolution<br>- Color purity<br>- Number of characters<br>- Labels<br>"
     "- Touch screen<br>- Mouse<br>- Rollerball<br>- Display refresh time<br>"
     "- Formats<br>- Windows<br>- Menus<br>- Native language support"),
    ("Keyboard",
     "- Tactile feel<br>- Ergonomics<br>- Mouse, rollerball"),
    ("Access control",
     "- Operator and/or programmer<br>- Keylock or software protected levels"),
    ("Alarms",
     "- Separate display<br>- Screen windows<br>- Active data points<br>"
     "- Alarm management"),
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> điều khiển rời rạc · "
                "điều khiển tuần tự · PLC · IEC 61131 · chu trình quét · "
                "SFC · IL · ST · LD · FBD · giao diện người–máy · liên khóa · "
                "báo động · PADT")
    return ("<b>Key terms in this unit.</b> discrete control · sequential control · "
            "PLC · IEC 61131 · scan cycle · SFC · IL · ST · LD · FBD · "
            "human-machine interface · interlocks · alarms · PADT")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> PDF trang 122 mang số in 117, nên từ "
                "Chủ đề 9 trở đi trang in = trang PDF − 5 (Chủ đề 8 vẫn dùng − 6); "
                "các trang in 117–132 liền nhau, còn PDF trang 138 mang số in 133 và "
                "mở đầu Chủ đề 10. Đầu đề chạy là `BASIC DISCRETE, SEQUENCING, AND "
                "MANUFACTURING CONTROL – II`. Giữ nguyên đầu đề `9.4.4. Alarms` có "
                "dấu chấm cuối; cụm `human machine interface` ở 9.2.1 viết không có "
                "dấu gạch nối, trong khi `Human-Machine Interface` ở 9.4.5 có dấu. "
                "Phần 9.6.1 nói IEC 61131, Phần 3 “usually referred to as IEC 1131”, "
                "và tài liệu tham khảo Lewis cũng dùng `IEC 1131-3`. Giữ nguyên "
                "`ANSI/ISA-5.1-1984[R1992]`, `ISA-RP55.1-1975 [R1983]`, "
                "`ANSI/ISA-77.44.01 &amp;.02-1995` và `Manual over-ride`. Hình 9-4 "
                "in `contactor` và chú giải `Specifications , need` có dấu cách trước "
                "dấu phẩy; dấu cách sau ký tự đầu dòng cũng không nhất quán "
                "(`▪ alarm handling`, `▪trending`, `▪interlocks`, `▪diagnostics`, "
                "`▪key locks`). Giữ `PADT`, `P.C. language standard`, lệnh dạng "
                "“get/put”, `two out of three`, `on-line/off-line` và "
                "`C/C++, Java, FORTRAN, BASIC, Pascal, and ADA`. Mã nguồn trong các "
                "hình 9-6, 9-7, 9-10 và 9-11 dùng toán tử `&amp;` và `:=`, được giữ "
                "nguyên trong hình. Dấu câu tài liệu tham khảo được giữ nguyên, kể cả "
                "`IEC 61131 –`, `Ed. 1.0 b:2000`, `IEC/TR` và dấu gạch ngang trong "
                "nhan đề John/Tiegelkamp. Tiểu sử giữ `25-years`, `CANENA THC 01IS`, "
                "`NEMA 1-IS`, `1994-1997`, `two and one-half years`, "
                "`Holobloc, Inc.` và `Lynde Bradley Innovation Awards`.")
    return ("<b>Source quirks.</b> PDF p. 122 carries printed p. 117, so from Topic 9 "
            "onward printed page = PDF page − 5 (Topic 8 used − 6); printed pp. "
            "117-132 are continuous, and PDF p. 138 carries printed p. 133 and "
            "begins Topic 10. The running head is `BASIC DISCRETE, SEQUENCING, AND "
            "MANUFACTURING CONTROL – II`. The heading `9.4.4. Alarms` retains its "
            "trailing period; `human machine interface` in 9.2.1 is unhyphenated "
            "while `Human-Machine Interface` is used in 9.4.5. Section 9.6.1 says "
            "IEC 61131, Part 3 is “usually referred to as IEC 1131”, and the Lewis "
            "reference likewise uses `IEC 1131-3`. Retained as printed: "
            "`ANSI/ISA-5.1-1984[R1992]`, `ISA-RP55.1-1975 [R1983]`, "
            "`ANSI/ISA-77.44.01 &amp;.02-1995` and `Manual over-ride`. Figure 9-4 "
            "prints `contactor`, and its legend has `Specifications , need` with a "
            "space before the comma; bullet spacing after the leading glyph is "
            "also inconsistent (`▪ alarm handling`, `▪trending`, `▪interlocks`, "
            "`▪diagnostics`, `▪key locks`). Kept as printed: `PADT`, "
            "`P.C. language standard`, “get/put” type instructions, "
            "`two out of three`, `on-line/off-line`, and "
            "`C/C++, Java, FORTRAN, BASIC, Pascal, and ADA`. The code listings in "
            "Figures 9-6, 9-7, 9-10 and 9-11 use `&amp;` operators and `:=`, kept "
            "inside the figures. Reference punctuation is kept exactly, including "
            "`IEC 61131 –`, `Ed. 1.0 b:2000`, `IEC/TR` and the en dash in the "
            "John/Tiegelkamp title. The bios keep `25-years`, `CANENA THC 01IS`, "
            "`NEMA 1-IS`, `1994-1997`, `two and one-half years`, "
            "`Holobloc, Inc.` and `Lynde Bradley Innovation Awards`.")


def body_vi():
    b = [h2("9 — " + TITLE_VI, "9 — " + TITLE_EN)]
    b.append(h3("Chủ đề 9 — Điều khiển rời rạc và tuần tự",
                "Topic 9 — Discrete and Sequencing Control"))
    b.append(p("<i>Tác giả: Bob Kretschmann và Jim Christensen.</i>"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Khái niệm điều khiển rời rạc/tuần tự và hệ thống phần cứng",
        "Cấu trúc chức năng cơ bản của hệ thống bộ điều khiển lập trình được",
        "Mục tiêu điều khiển của người dùng và yêu cầu ứng dụng",
        "Lựa chọn hệ thống PLC",
        "Phần mềm, chương trình và ngôn ngữ lập trình",
    ]))

    b.append(h4("9.1 Giới thiệu", "9.1 Introduction"))
    b.append(p("Điều khiển rời rạc liên quan đến số lượng hữu hạn các trạng thái "
               "ổn định—những thiết bị như van bật/tắt, bơm và manifold. Người dùng "
               "quan tâm đến sự chuyển đổi có trật tự từ trạng thái này sang trạng "
               "thái khác, và đến việc một tình huống là bình thường hay bất thường."))
    b.append(p("Một khía cạnh liên quan của điều khiển trong các quá trình công nghiệp "
               "thông thường được gọi là điều khiển tuần tự. Với điều khiển tuần tự, "
               "một quá trình đi qua một chuỗi các trạng thái riêng biệt, thường được "
               "thực hiện bởi các hàm điều khiển rời rạc, nhưng đôi khi cũng bằng "
               "cách thao tác các đầu ra của quá trình và giám sát các đầu vào của "
               "quá trình."))
    b.append(p("Để giới thiệu phần này cho những kỹ sư mới đọc tài liệu này, dưới đây "
               "là các định nghĩa cơ bản, lấy từ Từ điển <i>Automation, Systems, and "
               "Instrumentation Dictionary</i> của ISA (2003):"))
    b.append(ul([
        "Điều khiển rời rạc – Điều khiển Bật/Tắt. Một trong hai giá trị đầu ra bằng không.",
        "Điều khiển tuần tự – Một lớp các hàm điều khiển quá trình công nghiệp trong "
        "đó mục tiêu của hệ thống điều khiển là đưa các đơn vị quá trình đi qua một "
        "chuỗi các trạng thái rời rạc (khác với điều khiển liên tục).",
    ]))

    b.append(h4("9.2 Khái niệm điều khiển rời rạc/tuần tự và hệ thống phần cứng",
                "9.2 Discrete/Sequential Control Concepts and Hardware Systems"))
    b.append(p("Một trong những phương tiện chính được ngành công nghiệp dùng để đạt "
               "được hoặc thực thi các phương pháp điều khiển rời rạc và tuần tự là "
               "bộ điều khiển (logic) lập trình được (PLC)."))
    b.append(p("Công nghệ này đã trở nên quan trọng đến mức Ủy ban Điện kỹ thuật Quốc tế "
               "(IEC) đã lập và duy trì tiêu chuẩn IEC 61131, gồm bảy phần mô tả, định "
               "nghĩa và cung cấp hướng dẫn ứng dụng cho PLC."))
    b.append(p("Trong tiêu chuẩn này, PLC được định nghĩa là:"))
    b.append(p("Hệ thống điện tử hoạt động số, được thiết kế để dùng trong môi trường "
               "công nghiệp, sử dụng bộ nhớ lập trình được để lưu trữ bên trong các "
               "lệnh hướng đến người dùng nhằm thực hiện các chức năng cụ thể như "
               "logic, tuần tự, định thời, đếm và số học, để điều khiển—thông qua các "
               "đầu vào và đầu ra số hoặc tương—nhiều loại máy hoặc quá trình. Cả PLC "
               "lẫn các thiết bị ngoại vi liên quan đều được thiết kế để có thể dễ "
               "dàng tích hợp vào một hệ thống điều khiển công nghiệp và dễ dàng được "
               "sử dụng trong mọi chức năng đã định."))
    b.append(p("Dưới đây là một định nghĩa cơ bản, lấy từ Từ điển <i>Automation, Systems, "
               "and Instrumentation Dictionary</i> của ISA (2003):"))
    b.append(ul([
        "PLC – Programmable Logic Controller – 1. Một bộ điều khiển, thường có nhiều "
        "đầu vào và đầu ra, chứa một chương trình có thể thay đổi "
        "(ANSI/ISA-5.1-1984[R1992]).",
    ]))

    b.append(h4("9.2.1 Bộ điều khiển logic lập trình được",
                "9.2.1 Programmable Logic Controllers"))
    b.append(p("Bộ điều khiển logic lập trình được (PLC) là những máy tính điều khiển "
               "tốc độ cao. Các đặc điểm điển hình của PLC là:"))
    b.append(ul([
        "CPU tốc độ cao",
        "Hệ thống I/O linh hoạt với các card chuyên dụng để xử lý điều khiển chuyển động",
        "Một giao diện human machine interface riêng biệt",
    ]))
    b.append(p("PLC theo truyền thống được lập trình bằng logic thang rơ le. Logic thang "
               "là một ngôn ngữ mạnh mẽ để xử lý điều khiển động cơ điện, nhưng dù nó "
               "thay thế điều khiển cứng dây truyền thống, nó vẫn có thể được xem là "
               "một ngôn ngữ lập trình cấp thấp. Việc bổ sung các phần tử tiên tiến hơn "
               "vào logic thang truyền thống có thể cho lập trình viên khả năng thiết "
               "kế các ứng dụng điều khiển phức tạp."))
    b.append(p("PLC mang đến một môi trường lập trình rất linh hoạt. Tuy nhiên, nó vẫn "
               "không cung cấp toàn bộ chức năng tích hợp sẵn của hệ thống điều khiển "
               "phân tán (DCS) về mặt chia sẻ thông tin quá trình qua thẻ và theo dõi "
               "chất lượng dữ liệu. PLC có tính năng dự phòng cho hầu hết các thành "
               "phần quan trọng (nguồn cung cấp, CPU, I/O). Tuy nhiên, việc khai thác "
               "các tính năng này thường đòi hỏi nhiều công sức hơn từ lập trình viên "
               "so với DCS. Hiện PLC được dùng cho điều khiển quy mô trung bình và lớn "
               "các biến quá trình tương tự."))

    b.append(h4("9.3 Cấu trúc chức năng cơ bản của hệ thống bộ điều khiển lập trình được",
                "9.3 Basic Functional Structure of a Programmable Controller System"))
    b.append(p("Cấu trúc chung với các thành phần chức năng chính trong một hệ thống bộ "
               "điều khiển lập trình được được minh họa trong các Hình 9-1, 9-2 và 9-3. "
               "Các chức năng này trao đổi với nhau và với các tín hiệu của "
               "máy/quá trình cần được điều khiển."))
    b.append(p("Hoạt động của hầu hết PLC gồm một chu trình lặp lại với bốn bước chính:"))
    b.append(ul([
        "1. Tất cả các đầu vào từ các giao diện thích hợp được quét, tạo ra một “ảnh” "
        "nhất quán của dữ liệu đầu vào điều khiển. Chúng đại diện cho các cảm biến hiện "
        "trường như công tắc, cảm biến tiệm cận, nhiệt độ, dữ liệu từ PLC khác, v.v.",
        "2. Một lần “quét” duy nhất được thực hiện trên chương trình điều khiển của "
        "người dùng, tính toán hoặc suy ra một “ảnh” mới của dữ liệu đầu ra điều "
        "khiển. Đồng thời, tất cả biến chương trình, bộ định thời, bộ đếm, v.v., đều "
        "được cập nhật.",
        "3. “Ảnh” mới của dữ liệu đầu ra điều khiển được chuyển đến các giao diện thích "
        "hợp để truyền tới các thiết bị điều khiển đích. Chúng đại diện cho các cơ cấu "
        "chấp hành hiện trường như rơ le, lệnh dẫn động động cơ, màn hình, dữ liệu tới "
        "PLC khác, v.v.",
        "4. Cuối cùng, các tác vụ “dọn dẹp” được thực hiện khi có thời gian. Chúng có "
        "thể bao gồm liên lạc với trạm người vận hành, một số liên lạc giám sát, các "
        "chương trình chẩn đoán, v.v.",
    ]))
    b.append(p("Sau khi hoàn tất việc “dọn dẹp”, chu trình lại lặp lại."))
    b.append(p("Có những biến thể của phương pháp này, nhưng nói chung nó đại diện cho "
               "toàn bộ quá trình."))
    b.append(p("Một số hệ thống bộ điều khiển lập trình được có bộ xử lý I/O và/hoặc "
               "truyền thông riêng cho phép chồng lấp việc quét chương trình người dùng "
               "với việc quét đầu vào (Bước 1) và đầu ra (Bước 3) cùng các chức năng "
               "truyền thông (Bước 4). Trong những trường hợp này, có thể cần cơ chế "
               "lập trình đặc biệt để đạt được tính đồng thời và đồng bộ giữa chương "
               "trình và các lần quét I/O, cũng như giữa chương trình và xử lý truyền "
               "thông."))
    b.append(p("Một đặc điểm khác của một số PLC là tích hợp hệ điều hành đa nhiệm. Như "
               "trong máy tính nói chung, hệ điều hành PLC đóng vai trò điều phối nhiều "
               "tài nguyên và khả năng phần cứng lẫn phần mềm của PLC. Việc tích hợp hệ "
               "điều hành đa nhiệm cho phép PLC về cơ bản thực thi nhiều phiên bản của "
               "chu trình hoạt động cơ bản nêu trên cùng một lúc, thay vì chỉ một "
               "phiên bản. Điều này mang lại sự linh hoạt và năng lực gia tăng đáng kể "
               "so với PLC dùng hệ điều hành đơn nhiệm."))
    b.append(p("Trong PLC tích hợp hệ điều hành đa nhiệm, có thể cần cơ chế để đạt được "
               "mức độ phối hợp và đồng bộ thích hợp giữa các phiên bản của chu trình "
               "hoạt động cơ bản. Ví dụ, kết quả của một tác vụ có thể ảnh hưởng đến "
               "quyết định của tác vụ khác—đặc biệt liên quan đến I/O."))
    b.append(fig(1, F.fig_f901()))
    b.append(fig(2, F.fig_f902()))
    b.append(fig(3, F.fig_f903()))

    b.append(h4("9.4 Mục tiêu điều khiển của người dùng và yêu cầu ứng dụng",
                "9.4 User's Control Objectives and Application Requirements"))
    b.append(p("Khi đã có mục tiêu và yêu cầu ứng dụng rõ ràng, các cuộc thảo luận với "
               "nhà cung cấp về bộ điều khiển trở nên dễ dàng hơn rất nhiều. Thông tin "
               "thiết kế này là thiết yếu và nên bao gồm mô tả chung về quá trình hoặc "
               "thiết bị cần điều khiển. Điều này giúp người dùng và nhà cung cấp hoặc "
               "nhà sản xuất thiết lập các yêu cầu và cân nhắc chung về thiết bị."))
    b.append(p("Các chủ đề chính nên được xem xét:"))
    b.append(ul([
        "quá trình cần điều khiển",
        "mục tiêu điều khiển của người dùng",
        "yêu cầu chung về điều khiển và vận hành",
        "cân nhắc về bảo vệ nhà máy và con người",
        "cân nhắc chung về lắp đặt và môi trường",
        "yêu cầu mở rộng và tích hợp",
        "cấu hình phần cứng và các quy định",
        "yêu cầu về tính sẵn sàng của hệ thống",
        "hệ quả của sự cố thiết bị",
        "yêu cầu về phụ tùng dự phòng",
        "dự phòng",
        "các tiêu chuẩn và quy định địa phương/quốc gia/quốc tế áp dụng",
        "yêu cầu về hiệu năng",
        "giao diện với các hệ thống khác",
        "bảo trì",
        "đấu dây cáp, định tuyến và đầu cuối",
        "quy định của công ty",
        "tài liệu: nội dung, định dạng",
        "yêu cầu về quy định/chứng nhận/phê duyệt",
        "tiến độ giao hàng và lắp đặt thiết bị",
        "trách nhiệm kỹ thuật: phần cứng, phần mềm, tài liệu, biện pháp bảo vệ, thử "
        "nghiệm, chạy thử",
        "các cân nhắc khác, khi cần thiết",
    ]))

    b.append(h4("9.4.1 Mô tả hệ thống của người dùng", "9.4.1 User System Description"))
    b.append(p("Phần này đề cập đến thông tin do người dùng trình bày cho nhà cung cấp, "
               "như các đường đứt nét trong Hình 9-4 cho thấy."))
    b.append(p("Người dùng phải cung cấp cho nhà cung cấp thông tin về kỹ thuật hệ "
               "thống hiện có, kể cả thông tin cập nhật về bất kỳ kỹ sư bên thứ ba nào. "
               "Nhà cung cấp cũng nên được biết về kỹ thuật của nhà máy—gồm cả kỹ thuật "
               "sản xuất và kỹ thuật bảo trì."))
    b.append(p("Mô tả hệ thống này nên xác định ngắn gọn mục tiêu của người dùng và "
               "cung cấp cho nhà cung cấp thông tin rõ ràng, liên quan đến vận hành, "
               "giám sát và cấu hình của mọi phần cứng và phần mềm. Ngoài ra, nên dùng "
               "tài liệu tương ứng như sơ đồ, bản vẽ và yêu cầu trình tự cùng định thời "
               "của tín hiệu (I/O) làm thông tin hỗ trợ."))
    b.append(fig(4, F.fig_f904()))

    b.append(h4("9.4.2 Đặc điểm hệ thống của người dùng",
                "9.4.2 User System Characteristics"))
    b.append(p("Đặc điểm hệ thống của người dùng bao gồm những vấn đề như:"))
    b.append(ul([
        "xử lý liên tục hoặc theo mẻ",
        "điều khiển vòng (PID)",
        "điều khiển phân tán",
        "thay đổi quá trình (hỗ trợ công thức)",
        "tải chương trình xuống",
        "tính tự chủ của các trạm địa phương",
        "yêu cầu về tính sẵn sàng của hệ thống",
        "tổng thời gian đáp ứng của hệ thống",
        "dự phòng",
        "đa nhiệm",
        "xử lý báo động",
        "▪trending",
        "giao diện người vận hành",
        "nhắc lệnh cho người vận hành",
        "giám sát từ xa",
        "Manual over-ride",
        "cân nhắc về bảo vệ/an toàn",
        "▪interlocks",
        "đặc tính động",
        "tính phi tuyến",
        "ủy quyền",
        "tắt máy bình thường",
        "khởi động lại tự động",
        "truyền dữ liệu",
        "thiết bị ngoại vi",
        "mạng (LAN, WAN)",
    ]))

    b.append(h4("9.4.3 Thông số hệ thống điều khiển",
                "9.4.3 Control System Parameters"))
    b.append(p("Các phần tử quan trọng của hệ thống điều khiển nên được xác định khi "
               "cần điều khiển quá trình. Điều này có thể bao gồm vận hành cụ thể của "
               "nhà máy và thiết bị, các biến và giá trị quá trình được phép cụ thể, "
               "giới hạn cho các hành động và phản ứng, v.v."))
    b.append(p("Các chủ đề khác cũng nên được xem xét, bao gồm:"))
    b.append(ul([
        "danh sách I/O",
        "cảm biến: loại, mức tín hiệu, yêu cầu về nguồn",
        "điều hòa tín hiệu",
        "đầu ra điều khiển: loại, yêu cầu về nguồn",
        "truyền/truy cập dữ liệu",
        "hiển thị địa phương/từ xa",
        "ghi nhật ký và lưu trữ",
        "tiêu chí chống nhiễu điện",
        "tính sẵn sàng của hệ thống",
        "dự phòng I/O: đơn hoặc biểu quyết (ví dụ two out of three)",
    ]))

    b.append(h4("9.4.4. Báo động", "9.4.4. Alarms"))
    b.append(p("Mô tả hệ thống của người dùng nên bao gồm các yêu cầu về báo động. Cần "
               "xác định khái niệm tổ chức, mức ưu tiên, hoạt động và hiển thị của báo "
               "động."))
    b.append(p("Các chủ đề chính khác cần xem xét gồm:"))
    b.append(ul([
        "phương pháp cảm nhận báo động",
        "xác định lỗi đầu tiên",
        "phân biệt lỗi",
        "màn hình báo động riêng",
        "báo động tại giao diện người–máy",
        "xác nhận báo động",
        "ghi nhật ký báo động",
    ]))

    b.append(h4("9.4.5 Giao diện người–máy", "9.4.5 Human-Machine Interface"))
    b.append(p("Yêu cầu về giao diện người–máy (HMI) gồm các cân nhắc về sự can thiệp "
               "của người vận hành, kiểm soát truy cập và sắp xếp an ninh."))
    b.append(p("Các chủ đề chính khác gồm:"))
    b.append(ul([
        "hiển thị đa trạm",
        "khu vực hiển thị chuyên biệt",
        "đồ họa động",
        "kiểm soát truy cập, ủy quyền và mật khẩu",
        "▪key locks",
        "khóa bằng phần mềm",
        "bàn phím, bóng lăn, chuột, màn hình cảm ứng, v.v.",
        "tính công thái học",
    ]))

    b.append(h4("9.4.6 Liên khóa, tuần tự", "9.4.6 Interlocks, Sequencing"))
    b.append(p("Liên khóa được dùng để sắp xếp việc điều khiển các máy hoặc thiết bị "
               "sao cho hoạt động của chúng phụ thuộc lẫn nhau, nhằm bảo đảm chúng "
               "được phối hợp đúng cách (ISA-RP55.1-1975 [R1983])."))
    b.append(p("Liên khóa có thể là:"))
    b.append(ul([
        "Một thiết bị vật lý, phần mở rộng hoặc chương trình phần mềm ngăn một hoạt "
        "động bắt đầu hoặc đổi chức năng cho đến khi một điều kiện hoặc tập hợp điều "
        "kiện được thỏa mãn;",
        "Một thiết bị, chẳng hạn công tắc, ngăn một thiết bị vận hành khi có nguy cơ;",
        "Một thiết bị dùng để chứng minh trạng thái vật lý của một điều kiện yêu cầu "
        "và cung cấp bằng chứng đó cho mạch điều khiển chính;",
        "Một thiết bị hoặc nhóm thiết bị (phần cứng hoặc phần mềm) được sắp xếp để "
        "cảm nhận điều kiện giới hạn hoặc vượt giới hạn, hoặc trình tự sự kiện không "
        "đúng. Để tránh điều kiện không mong muốn, chúng sẽ tắt thiết bị gây lỗi hoặc "
        "thiết bị liên quan, hoặc ngăn không cho thiết bị tiếp tục theo trình tự "
        "không đúng. (ANSI/ISA-77.44.01 &amp;.02-1995).",
    ]))
    b.append(p("Tương tự, tuần tự là việc sắp xếp thứ tự các sự kiện của toàn quá trình, "
               "sao cho một quá trình điều khiển hoàn thành đúng nhiệm vụ được giao "
               "trước khi bàn giao điều khiển cho quá trình tác vụ tiếp theo trong "
               "đường sự kiện tổng thể."))
    b.append(p("Các cân nhắc chính cho liên khóa và tuần tự gồm:"))
    b.append(ul([
        "yêu cầu vật lý của liên khóa",
        "các loại hệ thống cần được liên khóa",
        "hệ thống và liên lạc giữa các hệ thống",
        "yêu cầu đối với mạng dữ liệu.",
    ]))

    b.append(h4("9.4.7 Sự cố hệ thống", "9.4.7 System Outage"))
    b.append(p("Các chủ đề liên quan đến sự cố hệ thống gồm những nội dung sau:"))
    b.append(ul([
        "cấu hình nguồn cung cấp",
        "dự phòng hệ thống",
        "▪diagnostics",
        "chế độ hỏng",
        "mức hiển thị lỗi: hệ thống, mô-đun hoặc card",
        "khởi động lại: cold, hot hoặc warm",
        "bảo vệ con người và thiết bị.",
    ]))

    b.append(h4("9.5 Lựa chọn hệ thống PLC", "9.5 Selecting a PLC System"))
    b.append(h4("9.5.1 Bộ xử lý chính", "9.5.1 Main processing unit"))
    b.append(p("Người dùng nên tham khảo IEC 61131-1 và IEC 61131-2 để biết chi tiết "
               "liên quan, cũng như Bảng 9-1 để xem danh sách các cân nhắc khi lựa "
               "chọn."))
    b.append(table(["Tiêu chí", "Nhận xét và cân nhắc"], TBL1_VI,
                   "Bảng 9-1 · Tiêu chí lựa chọn bộ xử lý chính"))

    b.append(h4("9.5.2 Giao diện người–máy", "9.5.2 Human-Machine Interface"))
    b.append(p("Giao diện người–máy (HMI) nên được đặc tả và lựa chọn cẩn thận vì nó "
               "sẽ là cửa sổ của người vận hành tới hệ thống điều khiển của nhà máy. "
               "Nó cũng có thể là phương tiện truy cập để lập trình và chẩn đoán lỗi "
               "cho hệ thống PC. Các tiêu chí lựa chọn HMI được liệt kê trong Bảng 9-2."))
    b.append(table(["Tiêu chí", "Nhận xét và cân nhắc"], TBL2_VI,
                   "Bảng 9-2 · Tiêu chí lựa chọn giao diện người–máy"))

    b.append(h4("9.6 Phần mềm, chương trình và ngôn ngữ lập trình",
                "9.6 Software, Programs and Programming Languages"))
    b.append(p("Phần mềm là thuật ngữ chung chỉ một tập hợp các chương trình máy tính "
               "được thiết kế để thực hiện các tác vụ cụ thể."))
    b.append(p("Chương trình là một chuỗi các hành động mà máy tính thực hiện để đạt "
               "được một kết quả nhất định. Các hoạt động như “xác định vị trí”, “đọc”, "
               "“giải thích” và “thực thi lệnh” được lặp lại theo trình tự cho mỗi lệnh "
               "trong suốt chương trình."))
    b.append(p("Ngôn ngữ lập trình là một tập hợp các biểu diễn, quy ước và quy tắc "
               "dùng để truyền tải thông tin và lệnh tới máy tính. Ngôn ngữ của các mạch "
               "điện tử số bên trong máy tính gồm các mã nhị phân biểu diễn số, chữ cái, "
               "ký hiệu và lệnh mà con người dùng để đưa lệnh cho máy tính. Ngôn ngữ "
               "người dùng con người dùng phải được chuyển đổi thành mã số mà máy hiểu. "
               "Mã số này được gọi là ngôn ngữ máy."))
    b.append(p("Để tạo điều kiện liên lạc giữa con người và máy, cần có một ngôn ngữ "
               "cấp cao. Đó là một ngôn ngữ lập trình đa dụng như C/C++, Java, FORTRAN, "
               "BASIC, Pascal, và ADA. Các ngôn ngữ cấp này được tổ chức theo cách liên "
               "quan trực tiếp với cách con người giải quyết vấn đề. Một ngôn ngữ trung "
               "gian, gọi là ngôn ngữ Assembly, cũng được dùng để nối ngôn ngữ cấp cao "
               "với ngôn ngữ máy trong trình biên dịch chương trình, dù hiện nay điều "
               "đó trong suốt với người dùng."))
    b.append(p("Nhiều năm trước, lập trình viên có thể dùng ngôn ngữ assembly để viết "
               "chương trình bằng các viết tắt lệnh gọi là mnemonics. Chương trình sau "
               "đó được chuyển thành chương trình ngôn ngữ máy bằng một Assembler. Khi "
               "một cơ sở mua hệ thống điều khiển số, máy tính thường đã được lập trình "
               "sẵn để liên lạc bằng ngôn ngữ cấp cao. Một số hệ thống cũng được trang bị "
               "các chương trình viết sẵn cấu hình được cho các ứng dụng cụ thể. Các hệ "
               "thống này được gọi là hệ thống số cấu hình được. Chúng có thể dễ dàng "
               "được cấu hình bởi kỹ sư không có nền tảng máy tính chuyên biệt. Năng lực "
               "toàn diện của các hệ thống số cấu hình được bao gồm mọi chức năng điều "
               "khiển thông thường cộng thêm nhiều khả năng không dễ hiện thực bằng "
               "phần cứng tương tự, gồm feed-forward, bù dead-time và điều khiển đa biến."))
    b.append(p("Theo truyền thống, các hệ thống điều khiển được hiện thực bằng nhiều "
               "ngôn ngữ khác nhau, từ Assembler đến ngôn ngữ đa dụng như BASIC, "
               "FORTRAN hoặc C. Trong những năm qua, nhằm đơn giản hóa và nâng cao "
               "kinh nghiệm cùng hiệu quả của kỹ sư điều khiển, các ngôn ngữ lập trình "
               "riêng cho nhu cầu của lĩnh vực ứng dụng điều khiển quá trình công nghiệp "
               "đã được phát triển."))
    b.append(p("Các ngôn ngữ đó là:"))
    b.append(ul([
        "Logic thang rơ le. Ngôn ngữ lập trình này ban đầu là một phiên bản phần mềm "
        "của điều khiển logic cứng dây được hiện thực bằng rơ le cơ–điện. Nguồn gốc "
        "của ngôn ngữ này nằm ở điều khiển máy rời rạc. Logic thang đã phát triển rất "
        "nhiều từ khởi đầu để đưa vào nhiều phần tử điều khiển tinh vi, gồm biểu thức "
        "toán học (số nguyên và số thực), bộ điều khiển (PID) và thao tác Bảng. Ngôn "
        "ngữ logic thang rơ le theo truyền thống được dùng bởi bộ điều khiển logic lập "
        "trình được (PLC).",
        "Khối chức năng. Ngôn ngữ này là một biểu diễn phần mềm của các phần tử điều "
        "khiển quá trình tương tự cơ bản. Thành phần khối chức năng gồm: tỷ lệ, báo "
        "động, PID và nhiều phần tử khác. Ngôn ngữ khối chức năng được dùng trong bộ "
        "điều khiển một vòng và hệ thống điều khiển phân tán (DCS).",
    ]))
    b.append(p("Các yêu cầu ngày càng cao về tích hợp toàn nhà máy và mức độ tự động "
               "hóa hiện cần thiết trong vận hành công nghiệp đã phơi bày nhiều thiếu "
               "sót của ngôn ngữ logic thang và khối chức năng thông thường. Những "
               "hạn chế đó được tóm tắt như sau:"))
    b.append(ul([
        "Cách hiện thực ngôn ngữ khác nhau giữa các hệ thống.",
        "Khó tái sử dụng các phần tử phần mềm chuẩn (không có hướng đối tượng).",
        "Địa chỉ dữ liệu phức tạp dùng địa chỉ thực thay vì tên biến tượng trưng.",
        "Khó lập trình các hoạt động tuần tự.",
    ]))

    b.append(h4("9.6.1 Tính năng và ngôn ngữ lập trình IEC 61131",
                "9.6.1 IEC 61131 Features and Programming Languages"))
    b.append(p("Vì những khó khăn mà ngôn ngữ lập trình truyền thống gây ra cho điều "
               "khiển quá trình, Ủy ban Điện kỹ thuật Quốc tế (IEC) đã ủy nhiệm một "
               "tiêu chuẩn nhằm chuẩn hóa lập trình hệ thống điều khiển: IEC 61131, "
               "Phần 3 (thường được gọi là IEC 1131). Tiêu chuẩn này bao phủ mọi khía "
               "cạnh quan trọng của lập trình hệ thống điều khiển."))
    b.append(p("Tiêu chuẩn cho phép các cơ sở hiện thực kiến trúc phần mềm hiện đại, "
               "ví dụ: khối chức năng cấu trúc, định nghĩa các phần tử phần mềm tái "
               "sử dụng và tên biến tượng trưng."))
    b.append(p("Phần này của IEC 61131 quy định cú pháp và ngữ nghĩa của một bộ ngôn "
               "ngữ lập trình thống nhất cho PLC. Chúng gồm hai ngôn ngữ dạng văn bản,"))
    b.append(ul([
        "Instruction List (IL), và",
        "Structured Text (ST)",
    ]))
    b.append(p("và hai ngôn ngữ đồ họa,"))
    b.append(ul([
        "Ladder Diagram (LD)",
        "Function Block Diagram (FBD)",
    ]))
    b.append(p("Các phần tử Sequential Function Chart (SFC) được định nghĩa để cấu "
               "trúc tổ chức bên trong của chương trình bộ điều khiển lập trình được "
               "và các khối chức năng. Ngoài ra, các phần tử cấu hình được định nghĩa "
               "để hỗ trợ việc lắp đặt chương trình bộ điều khiển lập trình được vào "
               "hệ thống bộ điều khiển lập trình được."))
    b.append(p("Việc lựa chọn phần mềm và phần cứng là các thủ tục bổ trợ cho nhau và "
               "nên được đánh giá đồng thời trong quá trình lựa chọn hệ thống. Các ngôn "
               "ngữ lập trình PLC này, được định nghĩa trong IEC 61131-3, nhìn chung "
               "đều có sẵn cho phần cứng PLC."))

    b.append(h4("9.6.2 Biểu đồ trình tự chức năng (SFCs)",
                "9.6.2 Sequential Function Charts (SFCs)"))
    b.append(p("Biểu đồ trình tự chức năng (SFC) là một ngôn ngữ đồ họa dùng để mô tả "
               "hành vi tuần tự của một hệ thống điều khiển (xem Hình 9-5). Nó được dùng "
               "để xác định các trình tự điều khiển do thời gian và sự kiện thúc đẩy. "
               "SFC là một ngôn ngữ đồ họa cực kỳ hiệu quả để thể hiện cả các phần tuần "
               "tự cấp cao của chương trình điều khiển lẫn việc lập trình các trình tự "
               "cấp thấp, ví dụ để lập trình một giao diện tới thiết bị."))
    b.append(p("Các phần tử SFC được dùng để cấu trúc tổ chức bên trong nhằm thực hiện "
               "các chức năng điều khiển tuần tự, theo đó một tập hợp các bước và "
               "chuyển tiếp được phân chia và nối với nhau bằng các liên kết có hướng. "
               "Chỉ các khối chức năng và chương trình mới có thể được cấu trúc bằng "
               "những phần tử này."))
    b.append(p("Một chuyển tiếp là điều kiện tại đó quyền điều khiển đi từ bước này "
               "sang bước khác dọc theo liên kết có hướng tương ứng. Mỗi bước chuyển "
               "tiếp có một điều kiện chuyển tiếp liên quan, là kết quả của phép đánh "
               "giá một biểu thức Boolean duy nhất. Với mỗi bước có từ không trở lên "
               "các hành động liên quan."))
    b.append(p("Để biết thêm thông tin và chi tiết về ứng dụng mục tiêu tốt nhất "
               "(hướng dẫn người dùng), cũng như các tính năng/năng lực chính, xem tài "
               "liệu tham khảo IEC 61131-3, 2.6."))
    b.append(fig(5, F.fig_f905()))

    b.append(h4("9.6.3 Danh sách lệnh", "9.6.3 Instruction List"))
    b.append(p("Danh sách lệnh (IL) là một ngôn ngữ cấp thấp “giống assembler” dựa trên "
               "các ngôn ngữ danh sách lệnh tương tự được tìm thấy trong nhiều PLC hiện nay "
               "(xem Hình 9-6). Một chương trình Danh sách lệnh gồm một chuỗi các lệnh "
               "tương đối đơn giản. Cú pháp chính xác là bắt buộc, dù có thể chèn dòng "
               "trống giữa các lệnh. Mỗi dòng phải bắt đầu trên một dòng mới và chứa "
               "một toán tử, cùng các sửa đổi tùy chọn và, nếu cần cho phép toán, một "
               "hoặc nhiều toán hạng phải được phân cách bằng dấu phẩy."))
    b.append(p("Để biết thêm chi tiết về ứng dụng mục tiêu tốt nhất (hướng dẫn sử "
               "dụng), cũng như các tính năng/năng lực chính, xem tài liệu tham khảo "
               "IEC 61131-3, 3.2."))
    b.append(fig(6, F.fig_f906()))

    b.append(h4("9.6.4 Văn bản cấu trúc (ST)", "9.6.4 Structured Text (ST)"))
    b.append(p("Văn bản cấu trúc là một ngôn ngữ dạng văn bản cấp cao khuyến khích lập "
               "trình cấu trúc. Nó có cấu trúc ngôn ngữ (cú pháp) giống mạnh mẽ với "
               "Pascal và hỗ trợ nhiều hàm và toán tử chuẩn. Tiêu chuẩn IEC 61131-3 "
               "định nghĩa cú pháp chính thức của ST (xem Hình 9-7). Văn bản cấu trúc "
               "dựa trên diện mạo và cảm giác của ngôn ngữ lập trình phần mềm truyền "
               "thống."))
    b.append(p("Để biết thêm thông tin và chi tiết về ứng dụng mục tiêu tốt nhất "
               "(hướng dẫn người dùng), cũng như các tính năng/năng lực chính, xem tài "
               "liệu tham khảo IEC 61131-3, 3.3."))
    b.append(fig(7, F.fig_f907()))

    b.append(h4("9.6.5 Sơ đồ thang (LD)", "9.6.5 Ladder Diagram (LD)"))
    b.append(p("Sơ đồ thang là một ngôn ngữ đồ họa dựa trên sơ đồ thang rơ le truyền "
               "thống. Các sơ đồ biểu diễn dòng chảy của năng lượng. Ngôn ngữ này là "
               "ngôn ngữ được dùng phổ biến đầu tiên để lập trình PLC truyền thống (xem "
               "Hình 9-8). Tuy nhiên, ngôn ngữ sơ đồ thang của IEC cũng cho phép các "
               "khối chức năng và hàm do người dùng định nghĩa được nối với nhau để "
               "dùng trong thiết kế phân cấp."))
    b.append(p("Để biết thêm thông tin và chi tiết về ứng dụng mục tiêu tốt nhất "
               "(hướng dẫn người dùng), cũng như các tính năng/năng lực chính, xem tài "
               "liệu tham khảo IEC 61131-3, 4.2."))
    b.append(fig(8, F.fig_f908()))

    b.append(h4("9.6.6 Sơ đồ khối chức năng (FBD)",
                "9.6.6 Function Block Diagram (FBD)"))
    b.append(p("Sơ đồ khối chức năng là một ngôn ngữ đồ họa dùng để mô tả dòng tín hiệu "
               "và dữ liệu đi qua các khối chức năng, tức là các phần tử phần mềm tái "
               "sử dụng (xem Hình 9-9). FBD rất hữu ích để thể hiện sự kết nối giữa các "
               "thuật toán và logic của hệ thống điều khiển. Nó dựa trên diện mạo và "
               "cảm giác của sơ đồ logic truyền thống. Trong đó, các sơ đồ biểu diễn "
               "dòng dữ liệu. Sơ đồ khối chức năng là một mạng mà các nút là phiên bản "
               "khối chức năng, hàm được biểu diễn đồ họa (thủ tục), biến, hằng và nhãn."))
    b.append(p("Để biết thêm thông tin và chi tiết về ứng dụng mục tiêu tốt nhất "
               "(hướng dẫn người dùng), cũng như các tính năng/năng lực chính, xem tài "
               "liệu tham khảo IEC 61131-3, 4.3.1."))
    b.append(fig(9, F.fig_f909()))

    b.append(h4("9.6.7 Tính tương thích của các ngôn ngữ 61131",
                "9.6.7 Compatibility of 61131 Languages"))
    b.append(p("IEC 61131-3 tính đến các hướng tiến hóa khác nhau của bộ điều khiển "
               "lập trình được ở Bắc Mỹ, châu Âu và Nhật Bản, cũng như sự đa dạng "
               "rộng lớn của các ứng dụng bộ điều khiển lập trình được trong công "
               "nghiệp hiện đại."))
    b.append(p("Các Hình 9-10, 9-11 và 9-12 dưới đây cho thấy việc áp dụng các ngôn ngữ "
               "LD, ST và FBD để hiện thực một chức năng đơn giản về thực thi và giám "
               "sát lệnh. Nhìn chung, một chức năng mong muốn có thể được lập trình "
               "bằng bất kỳ ngôn ngữ IEC nào. Vì vậy, ngôn ngữ có thể được chọn tùy theo "
               "mức độ phù hợp của nó đối với từng ứng dụng cụ thể. Và điều này chứng "
               "minh sự tương thích lẫn nhau của các ngôn ngữ."))
    b.append(p("Việc lập trình các thiết bị điều khiển rời rạc cho chức năng điều "
               "khiển liên tục được đề cập trong một chủ đề trước đó của sách."))
    b.append(fig(10, F.fig_f910()))
    b.append(fig(11, F.fig_f911()))
    b.append(fig(12, F.fig_f912()))

    b.append(h4("9.6.8 Phần mềm hệ thống", "9.6.8 System Software"))
    b.append(p("Các chủ đề chính nên được xem xét gồm:"))
    b.append(ul([
        "cấu trúc lập trình/ngôn ngữ lập trình",
        "PADT",
        "truy cập vào chương trình điều khiển: phương thức truy cập, ủy quyền",
        "tài liệu",
        "công cụ kỹ thuật hỗ trợ bằng máy tính",
        "cấu hình on-line/off-line.",
    ]))

    b.append(h4("9.7 Tài liệu tham khảo", "9.7 References"))
    b.append(refs(REFERENCES))

    b.append(h4("Về các tác giả", "About the Authors"))
    b.append(p("<b>Robert J. Kretschmann</b> có 25-years tại Rockwell Automation, bao "
               "gồm kinh nghiệm tự động hóa công nghiệp trong phát triển sản phẩm, "
               "nghiên cứu tiên tiến và tư vấn nội bộ. Ông có thêm năm năm kinh nghiệm "
               "trong viễn thông và các công việc khác cho Không quân Hoa Kỳ. Các hoạt "
               "động tiêu chuẩn gồm: Nhóm Tư vấn Đo lường và Điều khiển Quá trình "
               "Công nghiệp IEC TC65, Tư vấn Kỹ thuật; Tư vấn Kỹ thuật IEC USNC cho "
               "SC17B, Thiết bị đóng cắt và điều khiển điện áp thấp; Đồng Tư vấn Kỹ "
               "thuật IEC USNC cho SC65B, Thiết bị; Nhóm Công tác NEMA THSC 17 – Thiết "
               "bị điều khiển mạch; CANENA THC 01IS; Chủ trì IEC TC65/SC65B/WG7 Bộ "
               "điều khiển logic lập trình; Chủ tịch Tiểu ban 22, NEMA 1-IS Programmable "
               "Controllers; Ủy ban Điều phối Tiêu chuẩn IEEE 22, Chất lượng điện – "
               "1994-1997; và Tiểu ban 15, NEMA 1-IS Industrial Proximity &amp; Presence "
               "Sensors. Là thành viên của cả ISA và IEEE, Kretschmann có nhiều bằng "
               "sáng chế của Hoa Kỳ. Ông thường xuyên giảng bài, viết và biên tập sách "
               "cùng các bài báo."))
    b.append(p("<b>James Christensen</b> nghỉ hưu từ Rockwell Automation vào tháng "
               "Tư năm 2005 sau 23 năm công tác. Tại Rockwell, ông dẫn đầu việc phát "
               "triển Tiêu chuẩn IEC 61131-3 về Ngôn ngữ lập trình cho Bộ điều khiển "
               "lập trình được, đã trở thành tiêu chuẩn toàn cầu cho phân khúc thị "
               "trường tự động hóa và điều khiển này. Ông cũng dẫn đầu phát triển "
               "tiêu chuẩn IEC 61499, thế hệ kế tiếp của IEC 61131-3 cho thế hệ tự "
               "động hóa và điều khiển công nghiệp tiếp theo. Phần mềm Function Block "
               "Development Kit (FBDK) của ông là bộ công cụ phần mềm đầu tiên tuân "
               "thủ IEC 61499 được sử dụng quốc tế. Trước khi gia nhập Rockwell, ông "
               "làm việc two and one-half years tại Bộ phận Điều khiển Điện tử của "
               "Texas Instruments và ba năm tại Strider Systems, Inc. Ông cũng làm "
               "việc tám năm trong đội ngũ giảng viên của Đại học Oklahoma, kết thúc "
               "bằng vị trí Phó Giáo sư được bổ nhiệm vĩnh viễn về Kỹ thuật Hóa học; một "
               "năm với tư cách Nghiên cứu sinh Sau tiến sĩ Quỹ Ford tại Thayer School "
               "of Engineering của Dartmouth College; và hai năm làm trợ lý nghiên cứu "
               "tại Phòng thí nghiệm Năng lượng Mặt trời của Đại học Wisconsin. "
               "Christensen hiện là Chủ tịch của Holobloc, Inc., một công ty có trụ sở "
               "tại Ohio cung cấp công cụ phần mềm, tư vấn và đào tạo để áp dụng Tiêu "
               "chuẩn IEC 61499. Những thành tựu tiên phong trong ứng dụng lập trình "
               "hướng đối tượng đã mang lại cho ông giải Rockwell International "
               "Engineer of the Year và Lynde Bradley Innovation Awards năm 1991. Ông "
               "đã viết hơn 30 bài báo và chương sách, cũng như trình bày các bài giảng "
               "được mời và diễn thuyết chính. Ông là thành viên của ISA và IEEE."))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("9 — " + TITLE_EN, "9 — " + TITLE_EN)]
    b.append(h3("Topic 9 — Discrete and Sequencing Control",
                "Topic 9 — Discrete and Sequencing Control"))
    b.append(p("<i>By Bob Kretschmann and Jim Christensen.</i>"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Discrete/Sequential Control Concepts and Hardware Systems",
        "Basic Functional Structure of a Programmable Controller System",
        "User's Control Objectives and Application Requirements",
        "Selecting a PLC System",
        "Software, Programs, and Programming Languages",
    ]))

    b.append(h4("9.1 Introduction", "9.1 Introduction"))
    b.append(p("Discrete control is concerned with finite numbers of stable "
               "states—devices such as on/off valves, pumps and manifolds. The "
               "interest of the user is in an orderly transition from one state to "
               "the other, and whether a situation is normal or abnormal."))
    b.append(p("A related aspect of control in common industrial processes is known "
               "as sequential control. With sequential control, a process moves "
               "through a succession of distinct states, usually carried out by "
               "discrete control functions, but also occasionally by manipulating "
               "process outputs and monitoring process inputs."))
    b.append(p("To introduce this section for new engineers reading this, here are "
               "basic definitions, taken from ISA's <i>Automation, Systems, and "
               "Instrumentation Dictionary</i> (2003):"))
    b.append(ul([
        "Discrete control – On/Off control. One of the two output values is equal "
        "to zero.",
        "Sequential control – A class of industrial process control functions in "
        "which the objective of the control systems is to sequence the process "
        "units through a series of discrete states (as distinct from continuous "
        "control).",
    ]))

    b.append(h4("9.2 Discrete/Sequential Control Concepts and Hardware Systems",
                "9.2 Discrete/Sequential Control Concepts and Hardware Systems"))
    b.append(p("One of the principal means used by industry to achieve or execute "
               "discrete and sequential control methodologies is the programmable "
               "(logic) controller (PLC)."))
    b.append(p("This technology has become so important that the International "
               "Electrotechnical Committee (IEC) created and maintains the standard "
               "IEC 61131, comprised of seven parts that describe, define, and "
               "provide application guidance for PLCs."))
    b.append(p("In this standard, a PLC is defined as:"))
    b.append(p("Digitally operating electronic system, designed for use in an "
               "industrial environment, which uses a programmable memory for the "
               "internal storage of user-oriented instructions for implementing "
               "specific functions such as logic, sequencing, timing, counting and "
               "arithmetic, to control, through digital or analog inputs and "
               "outputs, various types of machines or processes. Both the PLC and "
               "its associated peripherals are designed so that they can be easily "
               "integrated into an industrial control system and easily used in all "
               "their intended functions."))
    b.append(p("Here is a basic definition, taken from ISA's <i>Automation, Systems, "
               "and Instrumentation Dictionary</i> (2003):"))
    b.append(ul([
        "PLC – Programmable Logic Controller – 1. A controller, usually with "
        "multiple inputs and outputs, that contains an alterable program "
        "(ANSI/ISA-5.1-1984[R1992]).",
    ]))

    b.append(h4("9.2.1 Programmable Logic Controllers",
                "9.2.1 Programmable Logic Controllers"))
    b.append(p("Programmable logic controllers (PLCs) are high-speed control "
               "computers. Typical features of a PLC are:"))
    b.append(ul([
        "a high-speed CPU",
        "flexible I/O systems with specialized cards for handling motion control",
        "a separate human machine interface",
    ]))
    b.append(p("PLCs were traditionally programmed using relay ladder logic. Ladder "
               "logic is a powerful language for handling electrical motor control, "
               "but though it replaces traditional hardwired control, it can be "
               "considered a low-level programming language. Adding more advanced "
               "elements to traditional ladder logic can give the programmer the "
               "power to design complex control applications."))
    b.append(p("The PLC offers a very flexible programming environment. However, it "
               "still does not offer all the built-in functionality of a distributed "
               "control system (DCS) in terms of sharing process information through "
               "tags and tracking data quality. PLCs offer redundancy features for "
               "most critical components (power supply, CPU, I/O). However, "
               "exploiting these features typically requires more effort from "
               "programmers than a DCS requires. PLCs are now used for medium- and "
               "large-size control of analog process variables."))

    b.append(h4("9.3 Basic Functional Structure of a Programmable Controller System",
                "9.3 Basic Functional Structure of a Programmable Controller System"))
    b.append(p("The general structure with main functional components in a "
               "programmable controller system is illustrated in the Figures 9-1, "
               "9-2 and 9-3. These functions communicate with each other and with "
               "the signals of the machine/process to be controlled."))
    b.append(p("The operation of most PLCs consists of a repeated cycle of four "
               "major steps."))
    b.append(ul([
        "1. All inputs from appropriate interfaces are scanned, providing a "
        "consistent “image” of control input data. These represent field sensors "
        "such as switches, proximities, temperatures, data from other PLCs, etc.",
        "2. A single “scan” is made of the user's control program, calculating or "
        "deriving a new “image” of control output data. At the same time all "
        "program variables, timers, counters, etc., are updated.",
        "3. The new “image” of control output data is transferred to the "
        "appropriate interfaces for transfer to the target control devices. These "
        "represent field actuators such as relays, motor drive commands, displays, "
        "data to other PLCs, etc.",
        "4. Finally, “housekeeping” tasks are performed on a time available "
        "basis. These may include communication with operator stations, some "
        "supervisory communication, diagnostics routines, etc.",
    ]))
    b.append(p("After completion of the “housekeeping” the cycle repeats."))
    b.append(p("There are variations on this method, but, in general, this "
               "represents the overall process."))
    b.append(p("Some programmable controller systems with separate I/O and/or "
               "communications processors provide for overlapping the scanning of "
               "the user program with the scanning of the inputs (Step 1) and "
               "outputs (Step 3) and communication functions (Step 4). In these "
               "cases, special programming mechanisms may be needed to achieve "
               "concurrency and synchronization between the program and I/O scans, "
               "and between the program and communications processing."))
    b.append(p("A further feature of some PLCs is the incorporation of a "
               "multi-tasking operating system. As in general computing, the PLC "
               "operating system serves to coordinate the multitude of hardware "
               "and software resources and capabilities of the PLC. The "
               "incorporation of a multi-tasking operating system serves to allow "
               "the PLC to essentially execute multiple instances of the basic "
               "operation cycle described above, rather than a single instance, at "
               "the same time. This affords much increased flexibility and "
               "capability over a single-tasking operating system PLC."))
    b.append(p("In PLCs incorporating multi-tasking operating systems, mechanisms "
               "may be needed to achieve appropriate levels of task coordination "
               "and synchronization between the multiple instances of the basic "
               "operating cycle. As an example, one task's results may affect "
               "another task's decisions—especially with regard to I/O."))
    b.append(fig(1, F.fig_f901()))
    b.append(fig(2, F.fig_f902()))
    b.append(fig(3, F.fig_f903()))

    b.append(h4("9.4 User's Control Objectives and Application Requirements",
                "9.4 User's Control Objectives and Application Requirements"))
    b.append(p("With clear objectives and application requirements in mind, "
               "discussions with the vendor about controllers become immeasurably "
               "easier. This design information is essential and should include a "
               "general description of the process or equipment to be controlled. "
               "This will enable the user and the vendor or manufacturer to "
               "establish general equipment requirements and considerations."))
    b.append(p("Major topics that should be considered:"))
    b.append(ul([
        "process to be controlled",
        "user control objectives",
        "general control and operation requirements",
        "plant and personnel protection considerations",
        "general installation and environmental considerations",
        "expansion and integration requirements",
        "hardware configuration and regulations",
        "system availability requirements",
        "equipment breakdown implications",
        "spare parts requirements",
        "redundancy",
        "applicable local/national/international standards and regulations",
        "performance requirements",
        "interface to other systems",
        "maintenance",
        "cable wiring, routing and termination",
        "company regulations",
        "documentation: content, format",
        "regulatory/certification/approval requirements",
        "delivery and equipment installation schedule",
        "engineering responsibility: hardware, software, documentation, "
        "protective measures, testing, commissioning",
        "other considerations, as required",
    ]))

    b.append(h4("9.4.1 User System Description", "9.4.1 User System Description"))
    b.append(p("This subclause refers to information to be presented to the vendor "
               "by the user as shown by the dashed lines in Figure 9-4."))
    b.append(p("The user must provide the vendor information about the existing "
               "system engineering, including current information about any "
               "third-party engineer. The vendor should be apprised of plant "
               "engineering, as well—both production engineering and maintenance "
               "engineering."))
    b.append(p("This system description should succinctly define the user's "
               "objective and give the vendor clear and relevant information "
               "concerning operations, monitoring, and configuration of any "
               "hardware and software. Additionally, corresponding documentation, "
               "such as diagrams, drawings, and signal (I/O) sequence and timing "
               "requirements should be used as support."))
    b.append(fig(4, F.fig_f904()))

    b.append(h4("9.4.2 User System Characteristics",
                "9.4.2 User System Characteristics"))
    b.append(p("User system characteristics include such matters as:"))
    b.append(ul([
        "continuous or batch processing",
        "loop (PID) control",
        "distributed control",
        "changing of process (recipe supporting)",
        "downloading",
        "autonomy of local stations",
        "system availability requirements",
        "total system response time",
        "redundancy",
        "multitasking",
        "alarm handling",
        "▪trending",
        "operator interface",
        "operator prompt",
        "remote supervision",
        "manual over-ride",
        "protection/safety considerations",
        "▪interlocks",
        "dynamic characteristics",
        "non-linearities",
        "authorization",
        "normal shutdown",
        "automatic restart",
        "data communication",
        "peripherals",
        "networks (LAN, WAN)",
    ]))

    b.append(h4("9.4.3 Control System Parameters",
                "9.4.3 Control System Parameters"))
    b.append(p("Important elements of the control system should be defined when "
               "process control is required. This can include the specific "
               "operation of the plant and equipment, the specific allowable "
               "process variables and values, the limits for actions and "
               "reactions, etc."))
    b.append(p("Other topics, that should also be considered, include:"))
    b.append(ul([
        "I/O listing",
        "sensors: types, signal level, power requirements",
        "signal conditioning",
        "control outputs: types, power requirements",
        "data transfer/access",
        "local/remote display",
        "logging and archiving",
        "electrical interference rejection criteria",
        "system availability",
        "I/O redundancy: single or voting (e.g. two out of three)",
    ]))

    b.append(h4("9.4.4. Alarms", "9.4.4. Alarms"))
    b.append(p("The user's system description should include alarm requirements. "
               "The organization concept, priority, alarm operation and display "
               "should be defined."))
    b.append(p("Other major topics to be considered include:"))
    b.append(ul([
        "alarm sensing methods",
        "first fault identification",
        "fault discrimination",
        "dedicated alarm display",
        "alarm at man-machine interface",
        "alarm acknowledgment",
        "alarm logging",
    ]))

    b.append(h4("9.4.5 Human-Machine Interface", "9.4.5 Human-Machine Interface"))
    b.append(p("Human-machine interface (HMI) requirements include considerations "
               "for operator intervention, access control, and security "
               "arrangements."))
    b.append(p("Other major topics include:"))
    b.append(ul([
        "multistation display",
        "dedicated display areas",
        "dynamic graphics",
        "access control, authorization and passwords",
        "▪key locks",
        "software locks",
        "keyboard, track ball, mouse, touch screen, etc.",
        "ergonomics",
    ]))

    b.append(h4("9.4.6 Interlocks, Sequencing", "9.4.6 Interlocks, Sequencing"))
    b.append(p("Interlocks are used to arrange the control of machines or devices "
               "so their operation is interdependent, in order to assure they are "
               "coordinated properly (ISA-RP55.1-1975 [R1983])."))
    b.append(p("Interlocks may be:"))
    b.append(ul([
        "A physical device, equipment, or software routine that prevents an "
        "operation from beginning or changing function until some condition or "
        "set of conditions is fulfilled;",
        "A device, such as a switch, that prevents a piece of equipment from "
        "operating when a hazard exits;",
        "A device used to prove the physical state of a required condition and "
        "to furnish that proof to the primary control circuit;",
        "A device or group of devices (hardware or software) that are arranged "
        "so to sense a limit or off-limit condition or an improper sequence of "
        "events. To avoid an undesirable condition, they then shut down the "
        "offending or related piece of equipment or prevent it from proceeding "
        "in an improper sequence. (ANSI/ISA-77.44.01 &amp;.02-1995).",
    ]))
    b.append(p("In a similar fashion, sequencing is the ordering of overall "
               "process events, such that one control process properly completes "
               "its assigned task before handing off control to the next task "
               "process in the overall event path."))
    b.append(p("Major considerations for the interlocks and sequencing include:"))
    b.append(ul([
        "physical requirements of interlock",
        "types of systems to be interlocked",
        "systems and system communication",
        "requirements for data network.",
    ]))

    b.append(h4("9.4.7 System Outage", "9.4.7 System Outage"))
    b.append(p("Topics relating to system outage include the following:"))
    b.append(ul([
        "power supply configuration",
        "system back-up",
        "▪diagnostics",
        "failure mode",
        "failure display levels: system, module, or card",
        "restart: cold, hot, or warm",
        "protection of personnel and equipment.",
    ]))

    b.append(h4("9.5 Selecting a PLC System", "9.5 Selecting a PLC System"))
    b.append(h4("9.5.1 Main processing unit", "9.5.1 Main processing unit"))
    b.append(p("The user should refer to IEC 61131-1 and IEC 61131-2 for relevant "
               "details, as well as Table 9-1 for a listing of selection "
               "considerations."))
    b.append(table(["Criteria", "Comments and considerations"], TBL1_EN,
                   "Table 9-1 · Main Processing Unit—Selection Criteria"))

    b.append(h4("9.5.2 Human-Machine Interface", "9.5.2 Human-Machine Interface"))
    b.append(p("The human-machine interface (HMI) should be carefully specified "
               "and selected because it will be the operator's window to the "
               "plant control system. It may also be the access facility for "
               "programming and fault diagnosis for the PC system. Selection "
               "criteria for HMI are listed in Table 9-2."))
    b.append(table(["Criteria", "Comments and considerations"], TBL2_EN,
                   "Table 9-2 · Human-Machine Interface—Selection Criteria"))

    b.append(h4("9.6 Software, Programs and Programming Languages",
                "9.6 Software, Programs and Programming Languages"))
    b.append(p("Software is a general term that designates a set of computer "
               "programs designed to carry out specific tasks."))
    b.append(p("A program is a series of actions that a computer takes to achieve "
               "a certain result. Activities such as “locate,” “read,” "
               "“interpret,” and “execute the instruction” are repeated in "
               "sequence for each instruction throughout the program."))
    b.append(p("A programming language is a set of representations, conventions, "
               "and rules used to convey information and instructions to the "
               "computer. The language of the digital electronic circuits inside "
               "the computer is comprised of the binary codes that represent the "
               "numbers, letters, symbols, and commands used by humans to give "
               "instructions to the computer. The language the human user uses "
               "must be converted into digital codes that the machine understands. "
               "This digital code is called machine language."))
    b.append(p("To facilitate communication between humans and machines, a "
               "high-level language is required. This is a general-purpose "
               "programming language such as C/C++, Java, FORTRAN, BASIC, Pascal, "
               "and ADA. These high-level languages are organized in a way that "
               "is directly related to the way humans solve problems. An "
               "intermediate language, called Assembly language, is also used to "
               "bridge the high level language with the machine language in the "
               "program compiler, although nowadays this is transparent to the "
               "user."))
    b.append(p("Many years ago, a programmer might have used assembly language to "
               "write a program using instruction abbreviations called "
               "mnemonics. The program was then converted into a machine-language "
               "program using an Assembler. When a facility purchases the digital "
               "control system, the computer is usually preprogrammed to "
               "communicate in a high-level language. Some systems are also "
               "equipped with configurable prewritten programs for specific "
               "applications. These systems are referred to as a configurable "
               "digital system. They can be easily configured by engineers "
               "without specialized computer backgrounds. The global capability "
               "of these configurable digital systems includes all conventional "
               "control system functions plus many capabilities not easily "
               "implemented using analog hardware, including feed-forward, "
               "dead-time compensation, and multi-variable control."))
    b.append(p("Traditionally, control systems have been implemented using a wide "
               "variety of languages from Assembler to general-purpose language "
               "such as BASIC, FORTRAN, or C. Over the intervening years, in an "
               "effort to simplify and enhance the control engineers experience "
               "and effectiveness, programming languages specific to the needs "
               "of the industrial process control application space have been "
               "developed."))
    b.append(p("These languages are:"))
    b.append(ul([
        "Relay ladder logic. This programming language was initially a software "
        "rendition of the hardwired logic control that was implemented using "
        "electromechanical relays. The roots of this language lie in discrete "
        "machine control. Ladder logic has evolved extensively from its origins "
        "to incorporate many sophisticated control elements, including "
        "mathematical expressions (integer and real), controllers (PID), and "
        "Table manipulation. The relay ladder logic language is traditionally "
        "used by programmable logic controllers (PLC).",
        "Function block. This language is a software representation of basic "
        "analog process control elements. Function block components include: "
        "scaling, alarming, PID, and many others. The function block language "
        "is used in single-loop controllers and distributed control systems "
        "(DCS).",
    ]))
    b.append(p("The increasing demands of complete plant integration and the high "
               "level of automation now required by industrial operations have "
               "revealed many deficiencies in the conventional relay ladder and "
               "function block languages. Those shortcomings can be summarized "
               "as follows:"))
    b.append(ul([
        "Language implementations vary between different systems.",
        "It is difficult to reuse standard software elements (no object orientation).",
        "Complex data addressing using real address instead of symbolic variable names.",
        "It is difficult to program sequence operation.",
    ]))

    b.append(h4("9.6.1 IEC 61131 Features and Programming Languages",
                "9.6.1 IEC 61131 Features and Programming Languages"))
    b.append(p("Because of the difficulties traditional programming languages pose "
               "for process control, the International Electrotechnical Commission "
               "(IEC) commissioned a standard to help standardize control system "
               "programming: IEC 61131, Part 3 (usually referred to as IEC 1131). "
               "It covers all important aspects of control systems programming."))
    b.append(p("The standard allows facilities to implement modern software "
               "architectures, for example: structured functional blocks, the "
               "definition of reusable software elements, and symbolic variable "
               "names."))
    b.append(p("This part of IEC 61131 specifies the syntax and semantics of a "
               "unified suite of programming languages for PLCs. These consist of "
               "two textual languages,"))
    b.append(ul([
        "Instruction List (IL), and",
        "Structured Text (ST)",
    ]))
    b.append(p("and two graphical languages,"))
    b.append(ul([
        "Ladder Diagram (LD)",
        "Function Block Diagram (FBD)",
    ]))
    b.append(p("Sequential Function Chart (SFC) elements are defined for "
               "structuring the internal organization of programmable controller "
               "programs and function blocks. Also, configuration elements are "
               "defined which support the installation of programmable controller "
               "programs into programmable controller systems."))
    b.append(p("The selection of software and hardware are complementary "
               "procedures and should be concurrently evaluated during system "
               "selection procedures. These PLC programming languages, defined "
               "within IEC 61131-3, are generally available for PLC hardware."))

    b.append(h4("9.6.2 Sequential Function Charts (SFCs)",
                "9.6.2 Sequential Function Charts (SFCs)"))
    b.append(p("Sequential function chart (SFC) is a graphical language for "
               "depicting the sequential behavior of a control system (see Figure "
               "9-5). It is used to define control sequences that are time and "
               "event-driven. SFC is an extremely effective graphical language for "
               "expressing both the high-level sequential parts of a control "
               "program and for programming low-level sequences, for example, to "
               "program an interface to a device."))
    b.append(p("The SFC elements are used to structure the internal organization "
               "to perform sequential control functions in order to partition a "
               "set of steps and transitions that are connected by directed links. "
               "Only function blocks and programs can be structured using these."))
    b.append(p("A transition is the condition where the control passes from one "
               "step to another, along the corresponding directed link. Each "
               "transition step has an associated transition condition which is "
               "the result of evaluation by a single Boolean expression. "
               "Associated with each step will be zero or more actions."))
    b.append(p("For further information and additional details on best target "
               "applications (user guidance), as well as key features/capabilities, "
               "see reference IEC 61131-3, 2.6."))
    b.append(fig(5, F.fig_f905()))

    b.append(h4("9.6.3 Instruction List", "9.6.3 Instruction List"))
    b.append(p("Instruction list (IL) is a low-level “assembler-like” language "
               "that is based on similar instruction list languages found in a "
               "wide range of today's PLCs (see Figure 9-6). An Instruction List "
               "program is composed of a series of relatively simple "
               "instructions. Precise syntax is required, although blank lines "
               "may be inserted between instructions. Each line must begin on a "
               "new line and contain an operator, along with optional modifiers, "
               "and, if necessary to the operation, one or more operands that "
               "must be separated by commas."))
    b.append(p("For additional details on best target applications (use guidance), "
               "as well as key features/capabilities, see reference IEC 61131-3, "
               "3.2."))
    b.append(fig(6, F.fig_f906()))

    b.append(h4("9.6.4 Structured Text (ST)", "9.6.4 Structured Text (ST)"))
    b.append(p("Structured text is a high-level textual language that encourages "
               "structured programming. It has a language structure (syntax) that "
               "strongly resembles Pascal and supports a wide range of standard "
               "functions and operators. The IEC 61131-3 standard defines ST's "
               "formal syntax (see Figure 9-7). Structured text is based on "
               "traditional software programming language look and feel."))
    b.append(p("For further information and additional details on best target "
               "applications (user guidance), as well as key features/capabilities, "
               "see reference IEC 61131-3, 3.3."))
    b.append(fig(7, F.fig_f907()))

    b.append(h4("9.6.5 Ladder Diagram (LD)", "9.6.5 Ladder Diagram (LD)"))
    b.append(p("Ladder diagram is a graphical language that is based on "
               "traditional relay ladder diagrams. Diagrams represent power "
               "flow. This language was the first commonly used language to "
               "program traditional PLCs (see Figure 9-8). However, the IEC "
               "ladder diagram language also allows user-defined function blocks "
               "and functions to be interconnected so they can be used in a "
               "hierarchical design."))
    b.append(p("For further information and additional details on best target "
               "applications (user guidance), as well as key features/capabilities, "
               "see reference IEC 61131-3, 4.2."))
    b.append(fig(8, F.fig_f908()))

    b.append(h4("9.6.6 Function Block Diagram (FBD)",
                "9.6.6 Function Block Diagram (FBD)"))
    b.append(p("Function block diagram is a graphical language for depicting "
               "signal and data flows through function blocks that is, reusable "
               "software elements (see Figure 9-9). FBD is very useful for "
               "expressing the interconnection of control system algorithms and "
               "logic. It is based on the look and feel of the traditional logic "
               "diagram. In it, the diagrams represent data flow. The function "
               "block diagram is a network in which the nodes are function block "
               "instances, graphically represented functions (procedures), "
               "variables, literals, and labels."))
    b.append(p("For further information and additional details on best target "
               "applications (user guidance), as well as key features/capabilities, "
               "see reference IEC 61131-3, 4.3.1."))
    b.append(fig(9, F.fig_f909()))

    b.append(h4("9.6.7 Compatibility of 61131 Languages",
                "9.6.7 Compatibility of 61131 Languages"))
    b.append(p("IEC 61131-3 takes into account the different courses of evolution "
               "of programmable controllers in North America, Europe, and Japan, "
               "and the wide variety of applications of programmable controllers "
               "in modern industry."))
    b.append(p("Figure 9-10, 9-11, and 9-12 below show the application of the LD, "
               "ST, and FBD languages to implement a simple command execution and "
               "monitoring function. In general, a desired functionality can be "
               "programmed in any one of the IEC languages. Hence, languages can "
               "be chosen depending on their suitability for each particular "
               "application. And, this demonstrates the mutual compatibility of "
               "the languages."))
    b.append(p("Programming discrete control devices for continuous control "
               "functionality is covered under an earlier topic in the book."))
    b.append(fig(10, F.fig_f910()))
    b.append(fig(11, F.fig_f911()))
    b.append(fig(12, F.fig_f912()))

    b.append(h4("9.6.8 System Software", "9.6.8 System Software"))
    b.append(p("Major topics to be considered include:"))
    b.append(ul([
        "programming structure/programming language",
        "PADT",
        "access to control programs: access methods, authorization",
        "documentation",
        "computer aided engineering tools",
        "on-line/off-line configuration.",
    ]))

    b.append(h4("9.7 References", "9.7 References"))
    b.append(refs(REFERENCES))

    b.append(h4("About the Authors", "About the Authors"))
    b.append(p("<b>Robert J. Kretschmann</b>'s 25-years at Rockwell Automation "
               "include industrial automation experience in product development, "
               "advanced research, and internal consulting. He has five additional "
               "years of experience in telecommunications and other work for the "
               "U.S. Air Force. Standards activities include: IEC TC65 "
               "Industrial-Process Measurement and Control Advisory Group, "
               "Technical Advisor; IEC USNC Technical Advisor for SC17B, Low "
               "Voltage Switchgear and Controlgear; IEC USNC Co-Technical Advisor "
               "for SC65B, Devices; NEMA THSC 17 Working Group – Control Circuit "
               "Device; CANENA THC 01IS; IEC Convenor TC65/SC65B/WG7 "
               "Programmable Logic Controllers; NEMA 1-IS Programmable Controllers "
               "Sub-Committee 22, Chairman; IEEE Standards Coordinating Committee "
               "22, Power Quality – 1994-1997; and NEMA 1-IS Industrial Proximity "
               "&amp; Presence Sensors Sub-Committee 15. A member of both ISA and "
               "IEEE, Kretschmann holds multiple U.S. patents. He frequently "
               "lectures, writes, and edits books and papers."))
    b.append(p("<b>James Christensen</b> retired from Rockwell Automation in April "
               "2005 after a 23-year career. At Rockwell, he led development of the "
               "IEC 61131-3 Standard for Programming Languages for Programmable "
               "Controllers, which has become the global standard for this segment "
               "of the automation and control market. He also led development of "
               "the IEC 61499 standard, the successor to IEC 61131-3 for the next "
               "generation of industrial automation and control. His Function "
               "Block Development Kit (FBDK) software is the first, "
               "internationally used IEC 61499-compliant software tool kit. "
               "Before joining Rockwell, he worked two and one-half years with the "
               "Electronic Controls Division of Texas Instruments and three years "
               "with Strider Systems, Inc. He also was employed for eight years on "
               "the faculty of the University of Oklahoma, culminating in a "
               "tenured position as Associate Professor of Chemical Engineering; "
               "one year as a Ford Foundation Postdoctoral Fellow at Thayer School "
               "of Engineering of Dartmouth College; and two years as a research "
               "assistant at the Solar Energy Laboratory of the University of "
               "Wisconsin. Christensen is currently President of Holobloc, Inc., "
               "an Ohio-based corporation providing software tools, consulting "
               "and training for the application of IEC Standard 61499. His "
               "achievements in pioneering applications of object-oriented "
               "programming earned him the Rockwell International Engineer of the "
               "Year and Lynde Bradley Innovation Awards in 1991. He has written "
               "over 30 papers and book chapters, as well as delivered invited "
               "lectures and keynote addresses. He is a member of ISA and IEEE."))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
