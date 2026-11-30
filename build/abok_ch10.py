# -*- coding: utf-8 -*-
"""ABOK Unit 10 — Topic 10, Motor and Drive Control.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 138-157
(printed pp. 133-152). Eighteen figures, two numbered equations and nine
references are reproduced in EN and VI. No tables.
"""
from abok_common import h2, h3, h4, p, ul, note, refs, table, fig
import abokfig10 as F

PAGES_SRC = 20
BYLINE = "Dave Polka · ISA, 2006 (2nd ed.)"
TITLE_EN = "Motor and drive control"
TITLE_VI = "Điều khiển động cơ và truyền động"

E1 = "N = (120 × F) / P − Slip"
E2 = "HP = (T × N) / 5252"


def eq(body, num=""):
    """Local mirror of the shared equation helper (keeps the import list fixed)."""
    if not num:
        return '<div class="eq">%s</div>' % body
    return '<div class="eq"><span class="n">(%s)</span>%s</div>' % (num, body)


REFERENCES = [
    "Polka, Dave. Motors &amp; Drives – A Practical Technology Guide. ISA, 2003.",
    "Polka, Dave. What is a VFD? Training Notes, P/N Training Notes 01-US-00. "
    "ABB Inc., June 2001. pp. 1-3.",
    "“Power Transmission Design.” 1993 Guide to PT Products. Penton Publishing "
    "Inc., 1993. pp. A151-A155, A183, A235-A237, A270-A273, A337-A339.",
    "Oliver, James A., prepared by, in cooperation with James N. Poole and "
    "Tejindar P. Singh, P.E., principal investigator. Adjustable Speed Drives – "
    "Application Guide. JARSCO Engineering Corp., December 1992. [Prepared for "
    "Electric Power Research Institute. Marek J. Samoty, EPRI Project Manager.] "
    "pp. 46-47.",
    "Ebasco Services Inc. and EA-Mueller Inc. Adjustable Speed Drive Applications "
    "Guidebook, January 1990. [Prepared for Bonneville Power Administration] "
    "pp. 28–29, 32–33, 36-37.",
    "ABB, Inc. Drive Operations, ST-223-1, Basics of Polyphase AC Motors, "
    "Reference Information, October 1998. pp. 6-29.",
    "U.S. Electrical Motors, Division of Emerson Electric Co. DC Motors Home "
    "Study Course/No. HSC616-124. 1993. pp.12-18, 20-27.",
    "Carrow, Robert S. Electronic Drives. Tab Books – a division of McGraw-Hill "
    "Companies Inc., 1996. pp. 96-100, 201-207, 254-255.",
    "Patrick, Dale R. and Stephen W. Fardo. Rotating Electrical Machines and "
    "Power Systems. Second Edition. The Fairmont Press Inc., 1997. pp. 122, "
    "249-250, 287-290, 296-297.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> động cơ một chiều · cổ góp · "
                "từ thông · bộ truyền động tốc độ thay đổi · VFD · PWM · IGBT · "
                "SCR · V/Hz · vector thông lượng · điều khiển mô-men trực tiếp · "
                "DTC™ · phanh tái sinh · PLC · fieldbus")
    return ("<b>Key terms in this unit.</b> DC motor · commutator · magnetic flux · "
            "adjustable speed drive · VFD · PWM · IGBT · SCR · V/Hz · flux vector · "
            "direct torque control · DTC™ · regenerative braking · PLC · fieldbus")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Độ lệch không đổi so với Chủ đề 9 là "
                "−5: PDF trang 138 mang số in 133, các trang in 133–152 liền nhau, "
                "và PDF trang 158 / trang in 153 mở đầu Chủ đề 11. Đầu đề chạy là "
                "`BASIC DISCRETE, SEQUENCING, AND MANUFACTURING CONTROL – II` ở "
                "trang chẵn và `Chapter 10: Motor and Drive Control` ở trang lẻ. "
                "Đầu đề `10.9. Automation and the Use of VFDs` giữ nguyên dấu chấm "
                "cuối được in. Đầu đề `10.8.3` xuống dòng sau `Flux Vector,` và tiếp "
                "bằng `Sensorless Vector, Torque Controlled)`; giữ nguyên dấu phẩy "
                "và toàn bộ ngoặc đơn. Cách ghi nhiệt độ không thống nhất: "
                "`40oC (104oF)`, `105o C`, `130oC`, `155oC`, `180oC` và `360o` dùng "
                "chữ o thường, trong khi ví dụ về động cơ bước in dấu độ thật là "
                "`90°`. Giữ nguyên: `1/Speed2` ở 10.2.2, `500%`, `250-300%`, "
                "`5-10%`, `3-to-5%`, `5-to-13%`, `3% to 20%`, `&lt;1%`, `25 µs`, "
                "`10 msec`, `0.5 Hz`, `3kHz to 16kHz`, `650-680 Volts (460VAC unit)` "
                "và `7.67 V/Hz`. Mục 10.4.4 trích `NEMA MG1, Part 31`, còn 10.4.5 in "
                "`NEMA MG-1, Part 31`. Danh sách thông số tên động cơ DC in "
                "`Amps/Field &amp; Armature`. Giữ nguyên: `keyway` / `keyseat`, "
                "`IGBT's` trong Hình 10-14, `DTC™`, `E2PROMs`, `flash PROMs`, "
                "`start-up assistant`, `soft keys`, `macros`, "
                "`PID (proportional-integral-derivative)`, `I/O`, `PDAs` và "
                "`TCP and IP addresses`. Hình 10-9 dùng chữ Hy Lạp `ψ` và chữ `x` "
                "thường trong `T = c (ψs x ψr)`; Hình 10-16 in `Torque and Flux "
                "actual valves` (không phải `values`), và Hình 10-18 in "
                "`Feedback to Drive (A12)` nhưng `Set Point (Ai1)`. Dấu câu tài liệu "
                "tham khảo được giữ nguyên, gồm `Motors &amp; Drives –`, "
                "`P/N Training Notes 01-US-00`, `pp. 1-3`, "
                "`pp. A151-A155, A183, ...`, `pp. 28–29, 32-33, 36-37` với một dấu "
                "gạch ngang giữa các dấu gạch nối, `pp.12-18` không có dấu cách, và "
                "`Tab Books – a division of McGraw-Hill Companies Inc.`. Mọi dấu "
                "&amp; được thoát thành `&amp;` trong HTML và SVG; không có ký tự "
                "CJK, không có từ cấm tiếng Tây Ban Nha và không có dấu tiếng Việt "
                "lọt vào phần tiếng Anh.")
    return ("<b>Source quirks.</b> The offset is unchanged from Unit 9 at −5: PDF "
            "p. 138 carries printed p. 133, printed pp. 133–152 are continuous, "
            "and PDF p. 158 / printed p. 153 begins Topic 11. The running heads "
            "are `BASIC DISCRETE, SEQUENCING, AND MANUFACTURING CONTROL – II` on "
            "even pages and `Chapter 10: Motor and Drive Control` on odd pages. "
            "The heading `10.9. Automation and the Use of VFDs` keeps its printed "
            "trailing period. The `10.8.3` heading wraps after `Flux Vector,` and "
            "continues `Sensorless Vector, Torque Controlled)`; the comma and the "
            "full parenthetical are retained. Temperature notation is "
            "inconsistent: `40oC (104oF)`, `105o C`, `130oC`, `155oC`, `180oC` and "
            "`360o` use a lowercase letter o, while the stepper example prints a "
            "real degree sign in `90°`. Retained verbatim: `1/Speed2` in 10.2.2, "
            "`500%`, `250-300%`, `5-10%`, `3-to-5%`, `5-to-13%`, `3% to 20%`, "
            "`&lt;1%`, `25 µs`, `10 msec`, `0.5 Hz`, `3kHz to 16kHz`, "
            "`650-680 Volts (460VAC unit)` and `7.67 V/Hz`. Section 10.4.4 cites "
            "`NEMA MG1, Part 31` but 10.4.5 prints `NEMA MG-1, Part 31`. The DC "
            "nameplate list prints `Amps/Field &amp; Armature`. Kept as printed: "
            "`keyway` / `keyseat`, `IGBT's` in Figure 10-14, `DTC™`, `E2PROMs`, "
            "`flash PROMs`, `start-up assistant`, `soft keys`, `macros`, "
            "`PID (proportional-integral-derivative)`, `I/O`, `PDAs` and "
            "`TCP and IP addresses`. Figure 10-9 uses Greek `ψ` and a lowercase "
            "`x` in `T = c (ψs x ψr)`; Figure 10-16 prints `Torque and Flux actual "
            "valves` (not `values`), and Figure 10-18 prints `Feedback to Drive "
            "(A12)` but `Set Point (Ai1)`. Reference punctuation is kept exactly, "
            "including `Motors &amp; Drives –`, `P/N Training Notes 01-US-00`, "
            "`pp. 1-3`, `pp. A151-A155, A183, ...`, `pp. 28–29, 32-33, 36-37` with "
            "one en dash amid hyphens, `pp.12-18` with no space, and "
            "`Tab Books – a division of McGraw-Hill Companies Inc.`. Every literal "
            "ampersand is escaped as `&amp;` in HTML and SVG; there are no CJK "
            "characters, no Spanish guard hits and no Vietnamese leakage into the "
            "English prose.")


def body_vi():
    b = [h2("10 — " + TITLE_VI, "10 — " + TITLE_EN)]
    b.append(h3("Chủ đề 10 — Điều khiển động cơ và truyền động",
                "Topic 10 — Motor and Drive Control"))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Động cơ một chiều và các nguyên lý hoạt động của chúng",
        "Các loại động cơ một chiều",
        "Động cơ xoay chiều và các nguyên lý hoạt động của chúng",
        "Các loại động cơ xoay chiều",
        "Chọn đúng động cơ",
        "Bộ truyền động tốc độ thay đổi (DC điện tử)",
        "Bộ truyền động tốc độ thay đổi (AC điện tử)",
        "Tự động hóa và việc sử dụng VFD",
    ]))

    b.append(h4("10.1 Giới thiệu", "10.1 Introduction"))
    b.append(p("Để thực sự hiểu tự động hóa thời đại hiện nay, điều thiết yếu là phải "
               "nghiên cứu các nguyên lý về động cơ và bộ truyền động điện tử. Bộ "
               "truyền động là thiết bị điều khiển động cơ. Hai thành phần này tương "
               "tác với nhau để cung cấp mô-men xoắn, tốc độ và công suất (HP) cần "
               "thiết để vận hành ứng dụng."))

    b.append(h4("10.2 Động cơ một chiều và các nguyên lý hoạt động của chúng",
                "10.2 DC Motors and Their Principles of Operation"))
    b.append(p("Trong bất kỳ động cơ một chiều (DC) nào cũng có hai mạch cơ bản: phần "
               "rô-to (thiết bị quay) và phần từ trường (bộ phận cố định có các cuộn "
               "dây). Hai thành phần này tương tác từ tính với nhau để tạo ra chuyển "
               "động quay của phần rô-to. Cả phần rô-to lẫn phần từ trường là hai mạch "
               "riêng biệt và nằm cạnh nhau về mặt vật lý, nhằm thúc đẩy sự tương tác "
               "từ tính."))
    b.append(p("Phần rô-to (IA) có một bộ phận không thể tách rời gọi là “cổ góp” (xem "
               "Hình 10-1). Cổ góp đóng vai trò như một công tắc điện, liên tục thay "
               "đổi cực tính của từ thông để đảm bảo luôn có lực “đẩy” sinh ra. Phần "
               "rô-to quay như kết quả của chuyển động “đẩy” do từ thông của rô-to "
               "tạo ra, đối kháng với từ thông do cuộn dây từ trường (IF) tạo ra."))
    b.append(p("Việc nối điện áp vào phần rô-to được thực hiện thông qua các “chổi "
               "than.” Chổi than được làm bằng vật liệu carbon luôn tiếp xúc với các "
               "tấm cổ góp của rô-to. Các chổi than thường được giữ bằng lò xo để tạo "
               "áp lực không đổi lên các tấm cổ góp."))
    b.append(fig(1, F.fig_f1001()))

    b.append(h4("10.2.1 Điều khiển tốc độ", "10.2.1 Control of Speed"))
    b.append(p("Tốc độ của động cơ DC là hệ quả trực tiếp của điện áp rô-to được "
               "áp dụng. Phần từ trường nhận điện áp từ một nguồn cung cấp riêng, đôi "
               "khi được gọi là “bộ kích từ trường.” Bộ kích này cung cấp công suất "
               "cho từ trường, từ đó sinh ra dòng điện và từ thông. Trong điều kiện "
               "bình thường, từ trường được giữ ở cường độ cực đại, cho phép cuộn dây "
               "từ trường phát triển dòng điện và từ thông cực đại (gọi là “vùng rô-"
               "to”). Cách duy nhất để điều khiển tốc độ là thay đổi điện áp rô-to."))

    b.append(h4("10.2.2 Điều khiển mô-men xoắn", "10.2.2 Control of Torque"))
    b.append(p("Trong một số điều kiện nhất định, mô-men xoắn của động cơ không đổi khi "
               "vận hành dưới tốc độ cơ sở. Tuy nhiên, khi vận hành trong vùng suy "
               "yếu từ trường, mô-men xoắn giảm theo tỷ lệ nghịch với 1/Speed2. Nếu "
               "từ thông từ trường được giữ không đổi, cũng như hằng số thiết kế của "
               "động cơ, thì mô-men xoắn tỷ lệ thuận với dòng điện rô-to. Tải càng lớn "
               "động cơ phải chịu thì dòng điện rô-to tiêu thụ càng lớn."))

    b.append(h4("10.2.3 Kiểu vỏ bọc và phương pháp làm mát",
                "10.2.3 Enclosure Types and Cooling Methods"))
    b.append(p("Trong hầu hết các trường hợp, để động cơ có thể phát triển mô-men xoắn "
               "đầy đủ ở tốc độ dưới 50%, cần có một quạt gió bổ sung để làm mát động "
               "cơ. Các kiểu vỏ bọc thường gặp nhất trong các ứng dụng công nghiệp "
               "tiêu chuẩn là:"))
    b.append(ul([
        "DPFG (Drip-proof - Fully Guarded) — Kiểu vỏ bọc này tự thông gió và không có "
        "phương tiện làm mát bên ngoài. Hầu hết thiết kế DPFG có thể tạo ra 100% mô-"
        "men xoắn định mức xuống đến 50% tốc độ cơ sở (xem Hình 10-2).",
        "TENV (Totally Enclosed Non-Ventilated) — Kiểu vỏ bọc này không có làm mát bên "
        "ngoài nhưng dùng quạt bên trong để lưu thông không khí trong động cơ. Loại "
        "động cơ này có khả năng cung cấp 100% mô-men xoắn xuống đến 10 hoặc 5% tốc "
        "độ cơ sở.",
        "TEFC (Totally Enclosed Fan Cooled) — Kiểu vỏ bọc này có quạt lắp bên ngoài "
        "trên trục ở đầu cổ góp. Luồng không khí là hệ quả trực tiếp của tốc độ động "
        "cơ, điều này cũng có nghĩa là kiểu vỏ bọc này không phù hợp cho các ứng dụng "
        "tốc độ thấp.",
    ]))
    b.append(fig(2, F.fig_f1002()))

    b.append(h4("10.2.4 Bảo vệ và thông số định mức",
                "10.2.4 Protection and Ratings"))
    b.append(ul([
        "Nhiệt độ môi trường - Khuyến nghị điển hình là điều kiện môi trường của động "
        "cơ không vượt quá 40oC (104oF). Động cơ được dùng liên tục ở nhiệt độ cao hơn "
        "sẽ cần cấp cách điện có độ tăng nhiệt thấp hơn. Các cấp cách điện chính đề "
        "cập đến độ bền cơ học và độ bền điện môi, gồm: A (cấp thấp nhất), B, F và H "
        "(cấp cao nhất).",
        "Điều kiện quá nhiệt - Đưa động cơ vào tình trạng quá tải là một nguyên nhân "
        "gây quá nhiệt. Nhiệt độ cao bên trong động cơ gây ứng suất giãn nở trong lớp "
        "cách điện của dây dẫn, dẫn đến các vết nứt, lần lượt có thể gây nhiễm bẩn và "
        "cuối cùng làm hỏng dây dẫn.",
        "Thông số định mức trên tên - Các thông số định mức điển hình trên tên động cơ "
        "DC là: Frame, HP, Amps/Field &amp; Armature, Base/Max Speed. Các thông số bổ "
        "sung gồm: kiểu vỏ bọc, kiểu bộ điều chỉnh nhiệt, định mức môi trường, số "
        "catalog và số serial, và mức đánh giá tốc độ, chế độ làm việc.",
    ]))

    b.append(h4("10.3 Các loại động cơ một chiều", "10.3 DC Motor Types"))

    b.append(h4("10.3.1 Quấn nối tiếp", "10.3.1 Series Wound"))
    b.append(p("Động cơ DC quấn nối tiếp có cuộn dây rô-to và cuộn dây từ trường được "
               "nối trong một mạch nối tiếp. Mô-men xoắn khởi động có thể cao tới 500% "
               "của định mức tải đầy đủ. Mô-men xoắn khởi động cao là kết quả của việc "
               "cuộn dây từ trường được vận hành dưới điểm bão hòa. Tăng tải sẽ gây "
               "tăng tương ứng cả dòng điện rô-to và dòng điện cuộn từ trường, nghĩa "
               "là từ thông của cả hai cùng tăng lên. Mô-men xoắn trong động cơ DC "
               "tăng theo bình phương của giá trị dòng điện. So với động cơ quấn song "
               "song, động cơ quấn nối tiếp tạo ra mức tăng mô-men xoắn lớn hơn cho "
               "cùng một mức tăng dòng điện."))

    b.append(h4("10.3.2 Quấn song song (shunt)", "10.3.2 Parallel (Shunt) Wound"))
    b.append(p("Động cơ DC quấn song song có cuộn dây rô-to và cuộn dây từ trường được "
               "nối song song (xem Hình 10-3)."))
    b.append(p("Loại động cơ này cần hai nguồn cung cấp—một cho rô-to và một cho cuộn "
               "dây từ trường. Mô-men xoắn khởi động có thể đạt 250-300% định mức mô-"
               "men xoắn tải đầy đủ, trong một thời gian ngắn. Điều chỉnh tốc độ (dao "
               "động tốc độ do tải) được chấp nhận trong nhiều trường hợp, nằm trong "
               "khoảng 5-10% tốc độ tối đa, khi vận hành từ bộ truyền động DC."))
    b.append(fig(3, F.fig_f1003()))

    b.append(h4("10.3.3 Quấn hỗn hợp", "10.3.3 Compound Wound"))
    b.append(p("Động cơ DC quấn hỗn hợp về cơ bản là sự kết hợp của cấu hình quấn song "
               "song và quấn nối tiếp. Loại động cơ này mang lại mô-men xoắn khởi động "
               "cao của động cơ quấn nối tiếp và khả năng điều chỉnh tốc độ không đổi "
               "(ổn định tốc độ) dưới một tải nhất định. Đặc tính mô-men xoắn và tốc độ "
               "là kết quả của việc đặt một phần mạch cuộn dây từ trường nối tiếp với "
               "mạch rô-to. Khi có tải, dòng điện qua cuộn dây nối tiếp tăng tương ứng, "
               "đồng thời làm tăng từ thông từ trường và tăng đầu ra mô-men xoắn."))

    b.append(h4("10.3.4 Nam châm vĩnh cửu", "10.3.4 Permanent Magnet"))
    b.append(p("Động cơ nam châm vĩnh cửu được chế tạo với rô-to và chổi than tiêu "
               "chuẩn, nhưng có nam châm vĩnh cửu thay cho cuộn dây từ trường shunt. "
               "Đặc tính tốc độ gần với đặc tính của động cơ DC quấn song song. Loại "
               "động cơ này dễ lắp đặt, chỉ cần hai đầu nối rô-to, và cũng dễ đảo "
               "chiều—chỉ cần đảo ngược các đầu nối tới rô-to. Dù loại động cơ này có "
               "khả năng mô-men xoắn khởi động rất tốt, khả năng điều chỉnh tốc độ kém "
               " hơn một chút so với động cơ quấn hỗn hợp. Mô-men xoắn đỉnh bị giới hạn "
               "ở mức khoảng 150%."))

    b.append(h4("10.4 Động cơ xoay chiều và các nguyên lý hoạt động của chúng",
                "10.4 AC Motors and Their Principles of Operation"))
    b.append(p("Tất cả động cơ xoay chiều (AC) đều có thể được phân loại thành động cơ "
               "một pha và động cơ đa pha (poly nghĩa là nhiều pha hoặc 3 pha). Trong "
               "các ứng dụng công nghiệp, động cơ cảm ứng 3 pha được dùng chủ yếu nhờ "
               "hiệu suất. Một động cơ công suất lớn hơn có thể được chế tạo trong một "
               "khung nhỏ hơn so với động cơ một pha."))
    b.append(p("Các bộ phận chính của động cơ cảm ứng AC là rô-to (phần tử quay) và stator "
               "(phần tử cố định sinh ra từ thông). Rô-to gồm các thanh đồng hoặc "
               "nhôm được nối với nhau ở hai đầu bằng các vòng đầu. Rô-to được lấp đầy "
               "bằng nhiều đĩa thép riêng lẻ gọi là “tấm mỏng (laminations).” Stator "
               "gồm các lõi cũng được chế tạo từ các tấm mỏng. Các tấm mỏng này được "
               "phủ sơn cách điện rồi hàn lại với nhau để tạo thành lõi (xem Hình "
               "10-4)."))
    b.append(p("Từ trường quay do dòng điện stator thiết lập cắt các thanh nhôm dẫn điện "
               "của lồng sóc trong rô-to. Điều này sinh ra điện áp trong các thanh đó, "
               "với dòng điện tương ứng chảy qua, thiết lập các cực bắc và nam trong "
               "rô-to. Mô-men xoắn (sự quay của rô-to) được tạo ra nhờ lực hút và lực "
               "đẩy giữa các cực này với các cực của từ trường stator quay."))
    b.append(p("Mỗi cặp cực từ trong Hình 10-5 được quấn theo cách cho phép từ trường "
               "của stator “quay.” Một stator 2 cực đơn giản như trong hình có ba cuộn "
               "dây trong mỗi nhóm cực. (Động cơ 2 cực sẽ có 2 cực × 3 pha = 6 cực vật "
               "lý.) Mỗi cuộn dây trong một nhóm cực được nối với một pha của nguồn "
               "điện 3 pha. Với nguồn 3 pha, dòng điện mỗi pha đạt giá trị cực đại vào "
               "những thời điểm khác nhau. Điều này được thể hiện bằng các giá trị cực "
               "đại và cực tiểu ở phần dưới của Hình 10-5."))
    b.append(fig(4, F.fig_f1004()))
    b.append(fig(5, F.fig_f1005()))

    b.append(h4("10.4.1 Điều khiển tốc độ", "10.4.1 Control of Speed"))
    b.append(p("Tốc độ của động cơ lồng sóc phụ thuộc vào tần số và số cực mà động cơ "
               "được quấn (Phương trình 10-1)."))
    b.append(eq(E1, "10-1"))
    b.append(p("N = Tốc độ trục (RPM)"))
    b.append(p("F = tần số của nguồn điện (Hertz)"))
    b.append(p("P = số cực Stator (cặp cực)"))
    b.append(p("Động cơ lồng sóc được chế tạo với độ trượt dao động từ khoảng 3% đến "
               "20%. Tốc độ “trượt” thực tế được gọi là Tốc độ cơ sở, tức là tốc độ "
               "của động cơ ở điện áp định mức, tần số định mức và tải định mức. "
               "Chiều quay của động cơ được đảo bằng cách đổi chỗ bất kỳ hai dây dẫn "
               "đầu vào của động cơ."))

    b.append(h4("10.4.2 Điều khiển mô-men xoắn và công suất (HP)",
                "10.4.2 Control of Torque and Horsepower (HP)"))
    b.append(p("HP tính đến “tốc độ” mà trục quay (Phương trình 10-2). Bằng cách sắp "
               "xếp lại phương trình, cũng có thể xác định giá trị tương ứng của mô-"
               "men xoắn."))
    b.append(eq(E2, "10-2"))
    b.append(p("T = Mô-men xoắn tính bằng lb-ft."))
    b.append(p("N = Tốc độ tính bằng RPM"))
    b.append(p("Số cực càng lớn trong động cơ thì mô-men xoắn phát triển càng lớn, với "
               "tốc độ cơ sở tương ứng thấp hơn. Với số cực nhỏ hơn, tình huống ngược "
               "lại sẽ đúng."))

    b.append(h4("10.4.3 Kiểu vỏ bọc và làm mát", "10.4.3 Enclosure Types and Cooling"))
    b.append(p("Các kiểu vỏ bọc động cơ AC phổ biến hơn là:"))
    b.append(ul([
        "Động cơ Open Drip-Proof Motor (ODP) - Kiểu vỏ bọc này được chế tạo sao cho "
        "các giọt chất lỏng hoặc chất rắn rơi vào máy theo phương thẳng đứng không thể "
        "xâm nhập vào máy.",
        "Động cơ Totally-Enclosed Non-Ventilated Motor (TENV) - Kiểu vỏ bọc này được "
        "bao kín hoàn toàn và không được trang bị làm mát từ các thiết bị bên ngoài.",
        "Động cơ Totally-Enclosed Fan-Cooled Motor (TEFC) - Kiểu vỏ bọc này có quạt "
        "lắp trên trục để thổi không khí làm mát qua khung bên ngoài (xem Hình 10-6).",
    ]))
    b.append(fig(6, F.fig_f1006()))

    b.append(h4("10.4.4 Bảo vệ", "10.4.4 Protection"))
    b.append(p("Để bảo vệ động cơ đầy đủ khỏi tình trạng quá tải kéo dài, người ta lắp "
               "các bộ quá tải cho động cơ, thường nằm trong cùng vỏ bọc với contactor "
               "3 pha (bộ khởi động động cơ). Các bộ quá tải này (OLs) hoạt động như "
               "“phần tử gia nhiệt”—nóng đến mức mở mạch và ngắt nguồn cơ khí. Có thể "
               "mua các bộ quá tải với thời gian được thiết kế sẵn trong phần tử. Bộ "
               "quá tải Class 10 cho phép dòng khởi động 600% trong 10 giây trước khi "
               "mở mạch. Class 20 cho phép 600% trong 20 giây, Class 30 là 30 giây."))
    b.append(p("Hệ cách điện là một nhóm vật liệu cách điện kết hợp với các dây dẫn và "
               "cấu trúc đỡ của động cơ. Các hệ cách điện được chia thành các cấp theo "
               "định mức nhiệt của hệ thống: Class A – (nhiệt độ đến 105o C), B – "
               "(nhiệt độ đến 130oC), F – (nhiệt độ đến 155oC), và H – (nhiệt độ đến "
               "180oC)."))
    b.append(p("Động cơ AC cũng có hệ cách điện điện áp trong các cuộn dây stator. Các "
               "cấp này được ký hiệu là Class B, F và H, chẳng hạn. Tiêu chuẩn MG1, "
               "Part 31 của Hiệp hội Nhà sản xuất Điện Quốc gia (NEMA) cho biết các "
               "cấp cách điện điện áp của động cơ liên quan đến việc sử dụng trên bộ "
               "truyền động AC."))

    b.append(h4("10.4.5 Thông số định mức", "10.4.5 Ratings"))
    b.append(p("Vì có nhiều yêu cầu mô-men xoắn khác nhau, NEMA đã thiết lập các “kiểu "
               "thiết kế” khác nhau để bao phủ hầu hết mọi ứng dụng. Các kiểu thiết kế "
               "này xem xét dòng khởi động và độ trượt, cũng như mô-men xoắn (xem Hình "
               "10-7)."))
    b.append(ul([
        "NEMA Design A – Loại động cơ này có đặc tính mô-men xoắn phá hủy cao so với "
        "động cơ NEMA Design B. Các động cơ này thường được thiết kế cho sử dụng riêng, "
        "với đặc tính trượt thường nhỏ hơn 5%.",
        "NEMA Design B – Loại động cơ này được thiết kế cho mục đích sử dụng chung và "
        "chiếm thị phần lớn nhất trong số động cơ cảm ứng được bán ra. Độ trượt điển "
        "hình của động cơ Design B là 3-to-5% hoặc nhỏ hơn.",
        "NEMA Design C – Loại động cơ này có mô-men xoắn khởi động cao, với dòng khởi "
        "động tương đối bình thường và độ trượt thấp. Loại tải áp dụng cho Design C là "
        "tải có giá trị khởi động (breakaway) cao khi khởi động.",
        "NEMA Design D – Loại động cơ này có mô-men xoắn khởi động cao, độ trượt cao, "
        "nhưng cũng có tốc độ tải đầy đủ thấp. Vì độ trượt cao (5-to-13%), tốc độ có "
        "thể dao động dễ dàng do thay đổi tải.",
        "NEMA Design E – Loại động cơ này được biết đến với hiệu suất cao và được dùng "
        "chủ yếu ở nơi yêu cầu mô-men xoắn khởi động thấp (ví dụ, quạt ly tâm và bơm).",
    ]))
    b.append(p("Cần lưu ý rằng trong thế giới động cơ có hai ký hiệu định mức—NEMA và "
               "IEC. Động cơ khung NEMA được dùng rộng rãi trong công nghiệp Hoa Kỳ. "
               "IEC là từ viết tắt của Ủy ban Điện kỹ thuật Quốc tế. Dù tiêu chuẩn NEMA "
               "và IEC dùng các thuật ngữ khác nhau, về cơ bản chúng tương tự nhau về "
               "định mức và trong nhiều trường hợp có thể thay thế cho nhau. Tiêu "
               "chuẩn NEMA có lẽ bảo thủ hơn, cho phép các cách giải thích trong thiết "
               "kế. Tiêu chuẩn IEC cụ thể và phân loại rõ ràng hơn. Tiêu chuẩn NEMA "
               "MG-1, Part 31 cho biết các động cơ vận hành trên bộ truyền động có "
               "điện áp 600V trở xuống phải có khả năng chịu điện áp đỉnh 1600V. Động "
               "cơ có độ bền cách điện 1200V hoặc 1000V không nên dùng với bộ truyền "
               "động AC, trừ khi có biện pháp phòng ngừa bổ sung."))
    b.append(fig(7, F.fig_f1007()))

    b.append(h4("10.5 Các loại động cơ xoay chiều", "10.5 AC Motor Types"))

    b.append(h4("10.5.1 Động cơ cảm ứng xoay chiều tiêu chuẩn",
                "10.5.1 Standard AC Induction"))
    b.append(p("Động cơ AC có thể được chia thành hai loại chính: không đồng bộ và "
               "đồng bộ. Động cơ cảm ứng có lẽ là loại phổ biến nhất của động cơ không "
               "đồng bộ (nghĩa là tốc độ phụ thuộc vào độ trượt). Tất cả động cơ tiêu "
               "chuẩn đều có một rãnh nhỏ hình chữ nhật, cắt dọc theo trục, gọi là "
               "“keyway” hoặc “keyseat.” Rãnh này chứa một miếng thép hình chữ nhật "
               "được cắt vát, gọi là “chìa (key),” được ép khít vào một khớp nối để tạo "
               "liên kết cơ khí (xem Hình 10-8)."))
    b.append(fig(8, F.fig_f1008()))

    b.append(h4("10.5.2 Rô-to quấn", "10.5.2 Wound Rotor"))
    b.append(p("Động cơ “rô-to quấn” có đặc tính tốc độ và mô-men xoắn có thể điều "
               "khiển. Các giá trị điện trở khác nhau được đưa vào mạch rô-to để đạt "
               "được nhiều hiệu năng khác nhau. Chúng thường được khởi động với một "
               "điện trở phụ được nối vào mạch rô-to. Điện trở sau đó được giảm để cho "
               "động cơ tăng tốc. Loại động cơ này có thể phát triển mô-men xoắn đáng "
               "kể, đồng thời hạn chế lượng dòng điện khi rô-to bị khóa."))

    b.append(h4("10.5.3 Động cơ đồng bộ", "10.5.3 Synchronous"))
    b.append(p("Hai loại động cơ đồng bộ là: không kích từ và kích từ DC. Nếu không có "
               "điều khiển điện tử phức tạp, loại động cơ này về bản chất là động cơ "
               "tốc độ cố định. Động cơ đồng bộ có thể được xem như một máy phát 3 pha, "
               "chỉ chạy ngược lại. DC được áp trực tiếp vào rô-to để tạo ra một từ "
               "trường điện từ quay, tương tác với các cuộn dây stator được cấp nguồn "
               "riêng để tạo ra chuyển động quay. Trên thực tế, động cơ đồng bộ có rất "
               "ít hoặc gần như không có mô-men xoắn khởi động. Phải dùng một thiết bị "
               "bên ngoài để khởi động ban đầu cho động cơ."))

    b.append(h4("10.5.4 Nhiều cực", "10.5.4 Multiple Pole"))
    b.append(p("Động cơ nhiều cực có thể được xem là động cơ “nhiều tốc độ.” Hầu hết "
               "động cơ nhiều cực là “hai tốc độ.” Về cơ bản, hộp dây dẫn sẽ chứa hai "
               "bộ cấu hình dây—một cho cuộn dây tốc độ thấp và một cho cuộn dây tốc độ "
               "cao. Các cuộn dây được đóng bằng tiếp điểm điện hoặc công tắc hai vị trí."))

    b.append(h4("10.5.5 Động cơ đặc biệt (Stepper và Vector)",
                "10.5.5 Specialty Motors (Stepper and Vector)"))
    b.append(p("Động cơ “stepper” là động cơ trong đó các xung điện được chuyển đổi "
               "thành các chuyển động cơ khí. Động cơ stepper quay theo các bước cố định "
               "mỗi khi nó được “bật xung.” Kích thước của bước, hay góc bước, được xác "
               "định bởi cấu trúc động cơ hoặc bởi loại bộ điều khiển được nối vào. "
               "(Lưu ý: Góc bước được xác định theo phân số của 360o). Ví dụ, độ phân "
               "giải bước là 90° sẽ cho bốn bước mỗi vòng (revolution). Nhờ độ chính xác "
               "của chuyển động quay, động cơ Stepper được dùng ở chế độ “vòng hở” "
               "trong các hệ thống điều khiển mà vị trí là yếu tố then chốt. Chúng là "
               "động cơ 2 pha, không chổi than, có thể cung cấp mô-men xoắn cao ở tốc "
               "độ zero, không bị trôi vị trí trục. Chiều quay được đảo bằng cách đảo "
               "chiều các xung từ bộ điều khiển."))
    b.append(p("Động cơ “vector” là một loại riêng được dùng cho bộ truyền động vector "
               "AC hoặc vector thông lượng. Nguyên lý hoạt động giống hệt động cơ cảm "
               "ứng AC tiêu chuẩn. Điều khiển vector có nghĩa là yêu cầu mô-men xoắn "
               "đầy đủ ở tốc độ zero. Động cơ vector được thiết kế đặc biệt để vận hành "
               "với độ trượt thấp và có thể chịu được nhiệt sinh ra khi cung cấp mô-men "
               "xoắn đầy đủ ở tốc độ zero."))
    b.append(p("Nguyên lý hoạt động nằm ở việc phân tích các vector điện áp và từ thông. "
               "Rô-to được chia thành 360o của chuyển động quay, tức là một vòng quay "
               "hoàn chỉnh. Một vector là hướng và độ lớn của một đại lượng nhất định "
               "trong mạch động cơ—trong trường hợp này là từ thông rô-to hoặc từ thông "
               "stator (xem Hình 10-9)."))
    b.append(p("Mô-men xoắn vật lý phát triển là sản phẩm phụ của độ lớn các vector từ "
               "thông stator và rô-to. Từ thông stator là hàm của điện áp đầu vào tới "
               "động cơ. (Các vector điện áp được ký hiệu từ U1 đến U6 trong Hình 10-9.) "
               "Chúng ta có thể xem cặp đường cong đứt nét là vùng mô-men xoắn được phát "
               "triển trong động cơ. Bộ truyền động vector hoặc vector thông lượng sẽ "
               "điều khiển lượng từ thông stator và rô-to được sinh ra. Trong hầu hết "
               "trường hợp, động cơ vector phải có chỗ để lắp thiết bị phản hồi (bộ mã "
               "hóa hoặc resolver) ở đầu trục. Thiết bị phản hồi gửi thông tin trở lại "
               "bộ điều khiển truyền động, cho biết vị trí chính xác của rô-to."))
    b.append(fig(9, F.fig_f1009()))

    b.append(h4("10.6 Chọn đúng động cơ", "10.6 Choosing the Right Motor"))

    b.append(h4("10.6.1 Liên quan đến ứng dụng", "10.6.1 Application Related"))
    b.append(p("Cả mô-men xoắn và tốc độ đều cần được đánh giá cho mọi tốc độ trong chu "
               "kỳ vận hành. Động cơ DC có khả năng “mô-men xoắn khởi động” cao hơn khi "
               "vận hành từ bộ truyền động. Những tiến bộ công nghệ đã đưa mô-men xoắn "
               "khởi động của động cơ AC lại gần với mô-men xoắn của động cơ DC. Các "
               "phân loại động cơ AC NEMA-D điển hình tạo ra hơn 300% mô-men xoắn khởi "
               "động khi nối trực tiếp vào lưới. Các cân nhắc bổ sung liên quan đến môi "
               "trường, nhiệt, độ ẩm, khả năng tiếp cận, chu kỳ làm việc và yêu cầu quá "
               "tải."))

    b.append(h4("10.6.2 AC so với DC", "10.6.2 AC versus DC"))
    b.append(p("Không có giới hạn hiệu năng cơ bản nào ngăn cản việc dùng bộ truyền "
               "động tần số thay đổi (VFD) điều khiển vector thông lượng trong bất kỳ "
               "ứng dụng nào mà bộ truyền động DC được dùng. Trong các lĩnh vực như vận "
               "hành tốc độ cao, khả năng vốn có của động cơ AC vượt trội khả năng của "
               "động cơ DC."))
    b.append(p("Động cơ chịu tần số biến (inverter duty) có khả năng dải tốc độ bằng "
               "hoặc cao hơn khả năng của động cơ DC. Động cơ DC thường cần không khí "
               "làm mát được ép qua bên trong động cơ để vận hành trên dải tốc độ rộng. "
               "Động cơ AC được bao kín hoàn toàn cũng có sẵn với khả năng dải tốc độ "
               "rộng."))
    b.append(p("Dù động cơ DC thường đắt hơn đáng kể so với động cơ AC, giá gói động "
               "cơ-bộ truyền động cho VFD thường tương đương với giá gói bộ truyền động "
               "DC. Nếu cần động cơ dự phòng, giá gói có xu hướng nghiêng về VFD. Vì "
               "động cơ AC đáng tin cậy hơn trong nhiều tình huống và có tuổi thọ trung "
               "bình dài hơn, phương án truyền động DC có thể cần một động cơ dự phòng "
               "trong khi truyền động AC thì không. Động cơ AC có sẵn với nhiều cấu hình "
               "và phụ kiện điện cũng như cơ khí tùy chọn. Động cơ DC nói chung kém linh "
               "hoạt hơn và các tính năng tùy chọn thường đắt hơn."))
    b.append(p("Động cơ DC thường được vận hành từ bộ truyền động DC, vốn có hiệu suất "
               "giảm ở tốc độ thấp. Vì động cơ DC có xu hướng kém hiệu quả hơn động cơ "
               "AC, chúng nói chung cần sắp xếp làm mát phức tạp hơn. Hầu hết động cơ AC "
               "được cung cấp trong vỏ bao kín hoàn toàn, được làm mát bằng cách thổi "
               "không khí qua bề mặt bên ngoài."))
    b.append(p("Động cơ là phần tử điều khiển của hệ thống truyền động DC, trong khi "
               "bộ điều khiển điện tử là phần tử điều khiển của hệ thống truyền động AC. "
               "Chi phí mua một bộ truyền động DC ở công suất ngựa mã lực thấp có thể "
               "thấp hơn bộ truyền động AC tương ứng cùng công suất. Tuy nhiên, chi phí "
               "của động cơ DC có thể gấp đôi động cơ AC tương đương. Những tiến bộ "
               "công nghệ trong thiết kế VFD đã thu hẹp khoảng cách giá mua so với DC. "
               "Chổi than và cổ góp của động cơ DC phải được bảo trì và thay thế sau "
               "những thời gian vận hành. Động cơ AC thường ít đòi hỏi bảo trì hơn và "
               "“có sẵn trên kệ” hơn so với động cơ DC có cùng công suất ngựa mã lực."))

    b.append(h4("10.7 Bộ truyền động tốc độ thay đổi (DC điện tử)",
                "10.7 Variable Speed Drives (Electronic DC)"))

    b.append(h4("10.7.1 Nguyên lý hoạt động", "10.7.1 Principles of Operation"))
    b.append(p("Loại bộ truyền động này chuyển đổi AC có điện áp và tần số cố định "
               "thành DC có điện áp có thể điều chỉnh. Bộ truyền động DC có thể vận "
               "hành động cơ DC quấn song song hoặc động cơ nam châm vĩnh cửu. Hầu hết "
               "bộ truyền động DC dùng thyristor điều khiển bằng silicon (SCRs) để "
               "chuyển AC thành DC (xem Hình 10-10)."))
    b.append(p("SCR cung cấp điện áp đầu ra khi một điện áp nhỏ được áp vào mạch cổng. "
               "Điện áp đầu ra phụ thuộc vào thời điểm SCR được “bật,” tạo ra đầu ra "
               "trong phần còn lại của chu kỳ. Khi SCR đi qua zero, nó tự động tắt cho "
               "đến khi được bật “on” lại. Bộ truyền động DC 3 pha dùng sáu SCR cho "
               "chỉnh lưu cầu toàn sóng. Transistor lưỡng cực cổng cách ly (IGBTs) hiện "
               "đang thay thế SCR trong chuyển đổi công suất. IGBT cũng dùng điện áp "
               "rất thấp để bật “on” thiết bị."))
    b.append(p("Khi mạch điều khiển tốc độ yêu cầu sinh điện áp, contactor M (contactor "
               "chính) được đóng và các SCR dẫn điện. Trong một khoảnh khắc, điện áp từ "
               "lưới đi vào bộ truyền động qua một pha, được dẫn qua SCR và vào rô-to. "
               "Điện áp chảy qua rô-to rồi trở lại cầu SCR và quay về lưới điện qua một "
               "pha khác. Vào lúc chu kỳ này sắp hoàn tất, một pha khác dẫn qua một SCR "
               "khác, qua rô-to và trở lại một pha khác nữa. Chu kỳ tiếp tục lặp lại 60 "
               "lần mỗi giây nhờ nguồn vào 60 Hz."))
    b.append(p("Công suất cho cuộn dây từ trường shunt được cung cấp bởi bộ kích từ "
               "trường DC, bộ này cấp điện áp không đổi cho cuộn dây từ trường, từ đó "
               "tạo từ thông từ trường không đổi. Nhiều bộ kích từ có khả năng giảm "
               "điện áp cung cấp, được dùng trong vận hành trên tốc độ cơ sở."))
    b.append(fig(10, F.fig_f1010()))

    b.append(h4("10.7.2 Điều khiển tốc độ và mô-men xoắn",
                "10.7.2 Control of Speed and Torque"))
    b.append(p("Một “tham chiếu tốc độ” được đưa vào đầu vào của bộ truyền động, sau đó "
               "được chuyển tới “bộ điều khiển tốc độ” (xem Hình 10-11)."))
    b.append(p("“Bộ điều khiển tốc độ” xác định điện áp đầu ra cho tốc độ động cơ mong "
               "muốn. “Bộ điều khiển dòng” báo hiệu cho các SCR trong “Bộ kích” bật "
               "“on.” Các SCR trong phần biến đổi đổi điện áp 3 pha cố định thành đầu "
               "ra điện áp và dòng điện DC tương ứng với tốc độ mong muốn. Phần “đo/"
               "chia tỷ lệ dòng điện” giám sát dòng đầu ra và hiệu chỉnh tham chiếu "
               "dòng dựa trên yêu cầu mô-men xoắn của động cơ. Nếu độ chính xác tốc độ "
               "không phải là vấn đề, bộ truyền động và động cơ DC có thể chạy “vòng "
               "hở.” Khi cần điều chỉnh tốc độ chính xác hơn, mạch “đo/chia tỷ lệ tốc "
               "độ” sẽ được kích hoạt bằng cách chọn đúng “nguồn phản hồi.” Nếu "
               "“phản hồi” dùng mạch “đo EMF,” thì mạch “đo/chia tỷ lệ tốc độ” sẽ giám "
               "sát điện áp đầu ra của rô-to. Mạch cộng sẽ xử lý tham chiếu tốc độ và "
               "tín hiệu phản hồi để tạo tín hiệu “sai số.” Tín hiệu “sai số” này được "
               "“bộ điều khiển tốc độ” dùng làm lệnh tốc độ mới—hoặc lệnh tốc độ đã "
               "được hiệu chỉnh."))
    b.append(p("Nếu cần điều chỉnh tốc độ chặt chẽ hơn (&lt;1%), thì cần phản hồi từ "
               "“máy phát tốc độ” (ví dụ, phản hồi tach hoặc tacho). Máy phát tốc độ "
               "được lắp ở đầu động cơ, đối diện với đầu trục, và phản hồi tốc độ trục "
               "chính xác tới bộ điều khiển tốc độ. Khi vận hành ở chế độ điều chỉnh "
               "dòng (điều khiển mô-men xoắn), bộ truyền động giám sát chặt chẽ các giá "
               "trị của “mạch đo/chia tỷ lệ dòng điện.”"))
    b.append(fig(11, F.fig_f1011()))

    b.append(h4("10.7.3 Bộ truyền động một góc phần tư và bốn góc phần tư",
                "10.7.3 Single and 4-Quadrant Drives"))
    b.append(p("Có (4) chế độ vận hành động cơ có thể có, được xác định bởi mối quan hệ "
               "giữa tốc độ, mô-men xoắn và chiều (Hình 10-12)."))
    b.append(p("Vận hành ở góc phần tư thứ nhất nghĩa là động cơ thực sự đang dẫn tải, "
               "với mô-men xoắn và tốc độ theo chiều dương. Phương pháp vận hành này "
               "thường được thực hiện với một bộ điều khiển duy nhất (một cầu chỉnh lưu "
               "SCR rô-to và một nguồn cung cấp cuộn dây từ trường). Quán tính tự nhiên "
               "của hệ thống sẽ đưa động cơ dừng lại trong thời gian chấp nhận được "
               "(“coast to stop”)."))
    b.append(p("Nếu không chấp nhận việc “để dừng tự do,” thì một điện áp ngược cực được "
               "áp vào rô-to, đảo từ trường và đưa động cơ dừng nhanh. Đây được gọi là "
               "dừng “plug.” Dùng mô-men xoắn ngược để dừng động cơ được gọi là “vận "
               "hành hai góc phần tư.”"))
    b.append(p("Nếu mong muốn kiểm soát đầy đủ trong toàn bộ dải tốc độ và mô-men xoắn "
               "dương và âm, thì cần bộ điều khiển cầu 12 SCR (hai cầu chỉnh lưu SCR "
               "rô-to—một chiều thuận và một chiều nghịch), cùng với nguồn cung cấp "
               "cuộn dây từ trường. Động cơ có thể được đưa đến dừng rất nhanh bằng cách "
               "kích hoạt cầu cung cấp rô-to ngược và “tái sinh” năng lượng của động cơ "
               "trở lại lưới điện. Đây được gọi là “phanh tái sinh.” Nguồn 4 góc phần tư "
               "(vận hành 4 góc phần tư) được dùng nếu cần “dẫn” tải theo chiều tốc độ và "
               "mô-men xoắn ngược. Cầu SCR “ngược” bây giờ được dùng làm nguồn dẫn, còn "
               "cầu SCR “thuận” đóng vai trò thiết bị phanh để đưa động cơ về zero tốc "
               "độ nhanh chóng."))
    b.append(fig(12, F.fig_f1012()))

    b.append(h4("10.7.4 Phương pháp phanh (động và tái sinh)",
                "10.7.4 Braking Methods (Dynamic and Regenerative)"))
    b.append(p("Sau “ramp to stop,” thời gian dừng nhanh tiếp theo được đạt bằng phanh "
               "động (xem Hình 10-13)."))
    b.append(p("Dạng dừng này dùng một điện trở cố định công suất lớn (hoặc một nhóm "
               "điện trở) để biến năng lượng quay thành nhiệt. Hệ thống này dùng một "
               "contactor để nối điện trở qua thanh DC vào thời điểm cần tiêu tán điện "
               "áp do động cơ sinh ra."))
    b.append(p("Phương pháp dừng “điện tử” nhanh nhất là “tái sinh.” Với “phanh tái "
               "sinh,” toàn bộ năng lượng của động cơ được đưa trực tiếp trở lại lưới "
               "AC. Để làm được điều này, cần một bộ SCR “nối ngược” thứ hai. Điều này "
               "cho phép bộ truyền động dẫn dòng theo chiều ngược lại (sinh năng lượng "
               "của động cơ trở lại lưới). Bộ truyền động tái sinh cho phép “dẫn” và "
               "“tái sinh” theo cả chiều thuận và chiều ngược."))
    b.append(fig(13, F.fig_f1013()))

    b.append(h4("10.8 Bộ truyền động tốc độ thay đổi (AC điện tử)",
                "10.8 Variable Speed Drives (Electronic AC)"))

    b.append(h4("10.8.1 Nguyên lý hoạt động – Điều chế độ rộng xung (PWM)",
                "10.8.1 Principles of Operation – Pulse Width Modulation (PWM)"))
    b.append(p("Có nhiều loại bộ truyền động AC (VFD—Variable Frequency Drives). Tất cả "
               "đều có một ý chung: chuyển đầu vào có điện áp và tần số cố định thành "
               "đầu ra có điện áp và tần số thay đổi để thay đổi tốc độ động cơ (xem Hình "
               "10-14)."))
    b.append(p("Nguồn 3 pha được áp vào phần đầu vào của bộ truyền động, gọi là “bộ "
               "chuyển đổi.” Phần này chứa (6) diode được sắp xếp thành một “cầu” điện. "
               "Các diode này chuyển công suất AC thành công suất DC. Phần “thanh DC” "
               "nhận nguồn đã được chuyển đổi từ AC sang DC điện áp cố định. “Thanh DC” "
               "lọc và làm mịn dạng sóng, dùng “L” (cuộn cảm) và “C” (tụ điện). Các "
               "diode tái tạo các nửa âm của dạng sóng lên nửa dương, với điện áp DC "
               "trung bình xấp xỉ 650-680 Volts (460VAC unit)."))
    b.append(p("Sau khi được lọc, điện áp thanh DC được đưa đến phần cuối cùng của bộ "
               "truyền động, gọi là phần “biến tần.” Phần này “đổi ngược” điện áp DC "
               "thành AC—nhưng với đầu ra có điện áp và tần số thay đổi. Các thiết bị "
               "gọi là transistor lưỡng cực cổng cách ly (IGBTs) đóng vai trò công tắc "
               "công suất bật và tắt điện áp thanh DC tại các thời điểm cụ thể. Các mạch "
               "điều khiển gọi là bộ lái cổng làm cho phần điều khiển của IGBT (cổng) "
               "bật “on” và tắt “off” khi cần."))
    b.append(fig(14, F.fig_f1014()))

    b.append(h4("10.8.2 Điều khiển tốc độ và mô-men xoắn",
                "10.8.2 Control of Speed and Torque"))
    b.append(p("Mô-men xoắn của động cơ được xác định bởi một đặc tính cơ bản—tỷ số volt "
               "trên Hertz (V/Hz). Nếu một động cơ cảm ứng được nối vào nguồn 460 volt, "
               "ở 60 Hz, tỷ số là 7.67 V/Hz. Miễn tỷ số này được giữ đúng tỷ lệ, động cơ "
               "sẽ phát triển mô-men xoắn định mức. Đầu ra của bộ truyền động thực tế "
               "không cung cấp bản sao chính xác của dạng sóng sin AC đầu vào (xem Hình "
               "10-15)."))
    b.append(p("Thực tế nó cung cấp các xung điện áp có biên độ không đổi về chiều cao. "
               "Việc chuyển mạch dương và âm của các IGBT tái tạo đầu ra 3 pha. Tốc độ "
               "mà các IGBT được chuyển mạch được gọi là “tần số sóng mang” hoặc “tần số "
               "chuyển mạch.” Tần số chuyển mạch càng cao thì mỗi xung PWM chứa càng "
               "nhiều độ phân giải (tần số sóng mang điển hình dao động từ 3kHz đến "
               "16kHz)."))
    b.append(fig(15, F.fig_f1015()))

    b.append(h4("10.8.3 Các loại VFD khác (Biến tần điện áp thay đổi, Biến tần nguồn "
                "dòng, Vector thông lượng, Vector không cảm biến, Điều khiển mô-men)",
                "10.8.3 Other VFD Types (Variable Voltage Inverter, Current Source "
                "Inverter, Flux Vector, Sensorless Vector, Torque Controlled)"))
    b.append(p("Thiết kế VVI lấy điện áp nguồn, chỉnh lưu bằng các SCR có thể điều khiển "
               "và gửi điện áp thay đổi tới thanh DC rồi tới phần biến tần. Phần biến tần "
               "sau đó “đổi ngược” điện áp DC thay đổi thành AC có điện áp và tần số "
               "thay đổi. Phần biến tần chứa các chất bán dẫn công suất như transistor "
               "hoặc thyristor (SCRs)."))
    b.append(p("Bộ truyền động CSI có các thành phần tương tự bộ truyền động VVI. Khác "
               "biệt chính là nó thiên về bộ truyền động nhạy dòng, trái ngược với VVI "
               "thiên về nhạy áp. Thiết kế này cũng lấy điện áp nguồn, chỉnh lưu và gửi "
               "điện áp thay đổi tới thanh DC rồi tới bộ biến tần. Phần biến tần “đổi "
               "ngược” điện áp DC thay đổi thành AC có điện áp và tần số thay đổi. Phần "
               "biến tần được cấu thành từ các chất bán dẫn công suất như transistor "
               "hoặc thyristor (SCRs)."))
    b.append(p("Một trong những nguyên lý cơ bản của bộ truyền động vector thông lượng "
               "là mô phỏng mô-men xoắn do động cơ DC tạo ra (mô-men xoắn đầy đủ ở tốc độ "
               "zero). Trước khi có bộ truyền động vector thông lượng, độ trượt phải xảy "
               "ra [30 đến 50 vòng quay mỗi phút (RPM)] để mô-men xoắn động cơ được phát "
               "triển (gọi là bộ truyền động V/Hz hoặc scalar). Với điều khiển vector "
               "thông lượng, bộ truyền động buộc động cơ sinh mô-men xoắn ở tốc độ zero."))
    b.append(p("Bộ truyền động vector thông lượng có điều khiển hướng từ trường tương tự "
               "bộ truyền động DC, trong đó các cuộn dây từ trường shunt liên tục có từ "
               "thông, ngay cả ở tốc độ zero. Đặc tính điện của động cơ được mô phỏng "
               "trong mạch điều khiển của bộ truyền động gọi là “mô hình động cơ.” Mô "
               "hình động cơ nắm bắt một cách trừu tượng các yêu cầu về từ thông, điện "
               "áp và dòng điện của động cơ cho mỗi độ quay của trục. Để mô phỏng điều "
               "kiện từ tính vận hành của động cơ DC, bộ truyền động vector thông lượng "
               "cần biết vị trí góc của từ thông rô-to. Trạng thái rô-to được phản hồi "
               "tới logic của bộ truyền động bằng một “bộ mã hóa xung,” và một bộ vi xử "
               "lý được dùng để mô hình hóa và xử lý dữ liệu bằng toán học. Ưu điểm của "
               "loại bộ truyền động này gồm: đáp ứng mô-men xoắn tốt (&lt;10 msec) và "
               "mô-men xoắn đầy đủ ở tốc độ zero (ở đầu ra xấp xỉ 0.5 Hz)."))
    b.append(p("Điều khiển vector thông lượng không cảm biến tương tự điều khiển từ trường "
               "điện từ (EMF) của bộ truyền động DC. Với điều khiển vector thông lượng "
               "không cảm biến, một bộ điều chế được dùng để thay đổi độ mạnh của từ "
               "trường, thực chất chính là stator."))
    b.append(p("Vai trò của vector thông lượng không cảm biến nói chung nằm giữa phương "
               "pháp điều khiển vòng hở PWM tiêu chuẩn và phương pháp điều khiển vòng "
               "kín vector thông lượng đầy đủ. Phương pháp này cung cấp mô-men xoắn khởi "
               "động và vận hành cao hơn, cũng như chuyển động trục mượt hơn ở tốc độ "
               "thấp, so với bộ truyền động PWM V/Hz tiêu chuẩn. Một trong những ưu điểm "
               "chính của vector thông lượng không cảm biến so với PWM tiêu chuẩn là "
               "mô-men xoắn khởi động cao hơn theo yêu cầu."))
    b.append(p("Phương pháp điều khiển mô-men trực tiếp tương tự bộ truyền động vector "
               "không cảm biến AC, vốn dùng sơ đồ điều khiển mô-men trực tiếp. Định hướng "
               "từ trường đạt được mà không cần phản hồi, dùng lý thuyết động cơ tiên "
               "tiến để tính trực tiếp mô-men xoắn của động cơ. Không có bộ điều chế nào "
               "được dùng trong điều khiển mô-men trực tiếp và cũng không cần máy phát "
               "tốc độ hoặc bộ mã hóa vị trí để phản hồi tốc độ hay vị trí của trục động "
               "cơ. Bộ truyền động này có đáp ứng mô-men xoắn nhanh gấp tới 10 lần bất kỳ "
               "bộ truyền động AC hoặc DC nào. Độ chính xác tốc độ động của bộ truyền "
               "động này tốt hơn nhiều lần bất kỳ bộ truyền động AC vòng hở nào. Nó cũng "
               "tương đương với bộ truyền động DC dùng phản hồi."))
    b.append(p("Điều khiển mô-men trực tiếp bao gồm các khối xây dựng cơ bản mà bộ truyền "
               "động dùng để tính toán, dựa trên mô hình động cơ (xem Hình 10-16)."))
    b.append(p("Hai phần cơ bản của điều khiển mô-men trực tiếp là vòng điều khiển mô-men "
               "xoắn và vòng điều khiển tốc độ. Trong lúc bộ truyền động vận hành, hai "
               "giá trị dòng pha đầu ra và giá trị điện áp thanh DC được giám sát, cùng "
               "với vị trí chuyển mạch IGBT. Thông tin này được đưa tới mô hình động cơ "
               "thích ứng. Mô hình động cơ tính toán dữ liệu động cơ dựa trên thông tin "
               "nhận được trong quá trình tự chỉnh (nhận dạng động cơ). Trong quá trình "
               "tự chỉnh tự động này, mô hình động cơ của bộ truyền động thu thập các "
               "thông tin như điện trở stator, độ tự cảm hỗn hợp và hệ số bão hòa, cũng "
               "như quán tính động cơ."))
    b.append(p("Đầu ra của mô hình động cơ là biểu diễn mô-men xoắn thực tế của động cơ "
               "và từ thông stator cho mỗi lần tính toán tốc độ trục. Các giá trị mô-men "
               "xoắn và từ thông thực tế được đưa tới bộ so sánh tương ứng, nơi phép so "
               "sánh được thực hiện mỗi 25 µs. Cứ mỗi 25 µs, các IGBT của biến tần được "
               "gửi thông tin xung tối ưu để đạt được mô-men xoắn động cơ chính xác. Tổ "
               "hợp chuyển mạch IGBT đúng được xác định trong mỗi chu kỳ điều khiển."))
    b.append(fig(16, F.fig_f1016()))

    b.append(h4("10.8.4 Phương pháp phanh (động và tái sinh)",
                "10.8.4 Braking Methods (Dynamic and Regenerative)"))
    b.append(p("Thanh DC của bộ truyền động AC điển hình sẽ nhận nhiều điện áp nhất có "
               "thể mà không bị ngắt. Nếu xảy ra ngắt do quá áp, người vận hành có ba "
               "lựa chọn—tăng thời gian giảm tốc, thêm “phanh bằng phun DC” (một thông "
               "số), hoặc thêm gói phanh động bên ngoài. Nếu thời gian giảm tốc được kéo "
               "dài, thanh DC có nhiều thời gian hơn để tiêu tán năng lượng và giữ dưới "
               "điểm ngắt."))
    b.append(p("Với phanh bằng phun DC, điện áp DC được “phun” vào các cuộn dây stator "
               "trong một khoảng thời gian đặt sẵn. Mô-men xoắn phanh (mô-men ngược) đưa "
               "động cơ đến dừng nhanh hơn so với “ramp.”"))
    b.append(p("Phanh động (DB) dùng một điện trở cố định công suất lớn được lắp bên "
               "ngoài (hoặc một nhóm điện trở) để biến năng lượng quay thành nhiệt (xem "
               "Hình 10-17)."))
    b.append(p("Khi động cơ chạy nhanh hơn tốc độ được lệnh, năng lượng quay được đưa "
               "trở lại thanh DC. Khi mức thanh tăng đến một điểm định trước, mô-đun "
               "“chopper” được kích hoạt và điện áp dư được chuyển sang điện trở DB."))
    b.append(p("Đối với phanh tái sinh, cần một bộ chất bán dẫn công suất “nối ngược” "
               "thứ hai. Các bộ truyền động tái sinh AC mới nhất dùng hai bộ IGBT trong "
               "phần biến đổi (một số nhà sản xuất gọi đây là “active front end”). Bộ "
               "linh kiện công suất ngược cho phép bộ truyền động dẫn dòng theo chiều "
               "ngược (lấy năng lượng của động cơ và sinh trở lại lên lưới). Như mong "
               "đợi ở một hệ thống 4 góc phần tư, thiết bị này cho phép dẫn động cơ và "
               "tái sinh theo cả chiều thuận và chiều ngược."))
    b.append(fig(17, F.fig_f1017()))

    b.append(h4("10.9. Tự động hóa và việc sử dụng VFD",
                "10.9. Automation and the Use of VFDs"))
    b.append(p("Các ứng dụng bộ truyền động AC phức tạp hơn hiện được thực hiện bằng "
               "những sửa đổi trong phần mềm của bộ truyền động, mà một số nhà sản xuất "
               "gọi là “firmware.” Công nghệ IGBT cùng các chip và bộ vi xử lý ứng dụng "
               "tốc độ cao đã biến bộ truyền động AC thành đối thủ thực sự của hệ thống "
               "truyền động DC truyền thống."))

    b.append(h4("10.9.1 Thiết kế gói tích hợp thông minh và nhỏ gọn",
                "10.9.1 Intelligent and Compact Packaged Designs"))
    b.append(p("Nhờ dùng bộ vi xử lý và IGBT, một bộ truyền động 1 HP ngày nay có kích "
               "thước bằng khoảng một phần ba bộ truyền động 1 HP của mười năm trước. "
               "Sự thu nhỏ này cũng được cho là nhờ công nghệ “surface mount” dùng để "
               "lắp ráp linh kiện lên bo mạch. Thiết kế bộ truyền động AC có ít linh "
               "kiện cần thay thế hơn và bao gồm các tính năng khắc phục sự cố sẵn có "
               "thông qua phần mềm chẩn đoán “on-board” hoặc “maintenance assistant.” "
               "Trong hầu hết các trường hợp, bộ truyền động AC đóng gói công suất khoảng "
               "50 HP trở xuống chỉ dùng hai bo mạch—bo mạch điều khiển và bo mạch điều "
               "khiển động cơ."))
    b.append(p("Việc lập trình thường được thực hiện bằng bàn phím cảm ứng có thể tháo "
               "rời hoặc bảng điều khiển từ xa. Với những tiến bộ mới nhất trong "
               "E2PROMs và “flash PROMs,” bảng lập trình có thể được ngắt điện sau khi "
               "lưu vĩnh viễn các giá trị thông số. Bảng điều khiển của bộ truyền động "
               "hướng dẫn người dùng qua “start-up assistant” và có tính năng lập trình "
               "đa ngôn ngữ cùng các “soft keys” giống như trên điện thoại di động. "
               "Chức năng của các phím thay đổi tùy theo chế độ của bàn phím. Bàn phím "
               "cũng có các giá trị ứng dụng mặc định được lập trình sẵn gọi là "
               "“macros,” chẳng hạn PID (proportional-integral-derivative), như thể hiện "
               "trong Hình 10-18."))
    b.append(fig(18, F.fig_f1018()))

    b.append(h4("10.9.2 Truyền thông nối tiếp và cáp quang",
                "10.9.2 Serial and Fiber Optic Communications"))
    b.append(p("Dữ liệu điều khiển và chẩn đoán có thể được truyền tới hệ thống điều "
               "khiển cấp trên với tốc độ 100 mili giây. Chỉ với ba dây cho các kết nối "
               "điều khiển, “tình trạng” và số liệu vận hành của bộ truyền động có sẵn "
               "qua bất kỳ máy tính xách tay nào được nối vào."))
    b.append(p("Truyền thông cáp quang dùng nhựa hoặc silica (sợi thủy tinh) và nguồn "
               "sáng cường độ cao để truyền dữ liệu. Với sợi quang, hàng nghìn bit thông "
               "tin có thể được truyền với tốc độ bốn triệu bit mỗi giây (4M Baud). Một "
               "số nhà sản xuất bộ truyền động cung cấp phần mềm nối tiếp và cáp quang "
               "cài đặt trực tiếp lên máy tính xách tay hoặc máy tính để bàn, cho phép "
               "truy cập tất cả thông số của bộ truyền động."))

    b.append(h4("10.9.3 Truyền thông Fieldbus (PLC)",
                "10.9.3 Fieldbus Communications (PLCs)"))
    b.append(p("Các liên kết dữ liệu tới bộ điều khiển logic lập trình được (PLCs) phổ "
               "biến trong nhiều hệ thống tốc độ cao xử lý thông tin điều khiển và phản "
               "hồi. Một số nhà sản xuất PLC cung cấp kết nối trực tiếp tới nhiều sản "
               "phẩm bộ truyền động. Vì mỗi PLC dùng một ngôn ngữ lập trình riêng, các "
               "nhà sản xuất bộ truyền động phải chế tạo một hộp “adapter” (gọi là mô-đun "
               "fieldbus) để dịch ngôn ngữ này sang ngôn ngữ khác (gọi là giao thức). Một "
               "số nhà sản xuất cho phép kết nối bộ truyền động với các cấu trúc mạng "
               "nội bộ hiện có thông qua mô-đun Ethernet. Các mô-đun liên lạc qua địa chỉ "
               "TCP và IP cho phép điều khiển cấp cao qua các hệ thống nội bộ tự động. "
               "Các giao diện bổ sung qua công nghệ không dây và máy trợ lý cá nhân số "
               "(PDAs) cũng đang dần thâm nhập vào các VFD có thể lập trình."))

    b.append(h4("10.9.4 Cấu hình bộ truyền động", "10.9.4 Drive Configurations"))
    b.append(p("Một số nhà sản xuất cung cấp biến thể của bộ truyền động 6 xung tiêu "
               "chuẩn. Một bộ truyền động AC được gọi là “12-pulse ready” cung cấp tính "
               "năng tùy chọn chuyển bộ truyền động 6 xung tiêu chuẩn thành bộ truyền "
               "động 12 xung (cần điều khiển bổ sung và máy biến áp dịch pha). Bộ truyền "
               "động 12 xung làm rất tốt việc giảm các nguồn gây méo hài lớn nhất trở "
               "lại lưới điện."))
    b.append(p("Một trong các tính năng của công nghệ bộ truyền động AC là khả năng "
               "“bypass” bộ truyền động nếu nó ngừng hoạt động vì bất kỳ lý do gì. Được "
               "gọi là “bypass,” cấu hình này được dùng trong nhiều ứng dụng mà quạt hoặc "
               "bơm phải tiếp tục chạy, dù chỉ ở tốc độ cố định. Một nhà sản xuất, ABB "
               "Inc., cung cấp mạch “E-bypass.” Nếu cần, một bo mạch thực hiện mọi chẩn "
               "đoán và logic để chuyển “tự động” sang bypass và đưa thông tin bypass tới "
               "hệ thống tự động hóa tòa nhà."))

    b.append(h4("10.9.5 Tóm tắt chương", "10.9.5 Chapter Summary"))
    b.append(p("Việc dùng các bộ điều khiển tốc độ động cơ điện tử dự kiến sẽ tăng trong "
               "các ứng dụng phi truyền thống, như hệ thống phụ ô tô, thiết bị gia dụng, "
               "xe điện, phương tiện chở người và hệ thống đẩy tàu thủy. Tại thời điểm "
               "in này, VFD chiếm hơn 50% phương pháp điều khiển dùng trên động cơ cảm "
               "ứng AC tiêu chuẩn. Xu hướng đó sẽ chỉ tăng lên trong những năm tới, do "
               "sự chú trọng ngày càng lớn vào thiết bị tiết kiệm năng lượng và việc dùng "
               "vi mô truyền động (dưới 5 HP). Các xu hướng ở bộ truyền động AC dường như "
               "gồm: bộ truyền động có trí tuệ cao hơn; sử dụng rộng rãi các tùy chọn "
               "truyền thông; và dùng thiết bị điều khiển bên ngoài để lấy thông tin bộ "
               "truyền động, trạng thái I/O và phản hồi. Công nghệ tương lai sẽ cho phép "
               "nhúng chip nhận dạng (ID) vào trong động cơ, cho phép khởi động gần như "
               "“tự động.”"))

    b.append(h4("10.10 Tài liệu tham khảo", "10.10 References"))
    b.append(refs(REFERENCES))

    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("Dave Polka là Technical Instructor for ABB Inc., Automation "
               "Technologies, Low-Voltage Drives, New Berlin, Wis. Ông đã tham gia vào "
               "công nghệ truyền động AC và DC trong more than 21 years, phần lớn thời "
               "gian đó tập trung vào công tác đào tạo và giáo dục về bộ truyền động AC. "
               "Là một người viết kỹ thuật, ông đã viết các tài liệu hướng dẫn người dùng "
               "và bản tin kỹ thuật, cùng với một số bài viết về điều khiển tốc độ động cơ "
               "được đăng trên các tạp chí thương mại lớn. Ông tốt nghiệp University of "
               "Wisconsin – Stout, Menomonie, Wis., với BS degree in Industrial "
               "Education, with an emphasis in Electronics and Controls."))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("10 — " + TITLE_EN)]
    b.append(h3("Topic 10 — Motor and Drive Control"))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "DC Motors and Their Principles of Operation",
        "DC Motor Types",
        "AC Motors and Their Principles of Operation",
        "AC Motor Types",
        "Choosing the Right Motor",
        "Variable Speed Drives (Electronic DC)",
        "Variable Speed Drives (Electronic AC)",
        "Automation and the Use of VFDs",
    ]))

    b.append(h4("10.1 Introduction", "10.1 Introduction"))
    b.append(p("In order to truly understand modern day automation, it is vital that a "
               "study of motor and electronic drive principles be undertaken. The drive "
               "is the device that controls the motor. The two interact to provide the "
               "torque, speed, and horsepower (HP) necessary to operate the application."))

    b.append(h4("10.2 DC Motors and Their Principles of Operation",
                "10.2 DC Motors and Their Principles of Operation"))
    b.append(p("There are two basic circuits in any direct current (DC) motor: the "
               "armature (device that rotates) and the field (stationary part with "
               "windings). The two components magnetically interact with one another "
               "to produce rotation of the armature. Both the armature and the field "
               "are two separate circuits and are physically next to each other, in "
               "order to promote magnetic interaction."))
    b.append(p("The armature (IA) has an integral part, called a “commutator” (see "
               "Figure 10-1). The commutator acts as an electrical switch, always "
               "changing polarity of the magnetic flux to ensure there is a “repelling” "
               "force taking place. The armature rotates as a result of the "
               "“repelling” motion created by the magnetic flux of the armature, in "
               "opposition to the magnetic flux created by the field winding (IF)."))
    b.append(p("The physical connection of voltage to the armature is done through "
               "“brushes.” Brushes are made of a carbon material that is in constant "
               "contact with the armature’s commutator plates. The brushes are "
               "typically spring loaded to provide constant pressure of the brush to "
               "the commutator plates."))
    b.append(fig(1, F.fig_f1001()))

    b.append(h4("10.2.1 Control of Speed", "10.2.1 Control of Speed"))
    b.append(p("The speed of a DC motor is a direct result of armature voltage applied. "
               "The field receives voltage from a separate power supply, sometimes "
               "referred to as a “field exciter.” This exciter provides power to the "
               "field which, in turn, generates current and magnetic flux. In a normal "
               "condition, the field is kept at maximum strength, allowing the field "
               "winding to develop maximum current and flux (known as the “armature "
               "range”). The only way to control the speed is through change in "
               "armature voltage."))

    b.append(h4("10.2.2 Control of Torque", "10.2.2 Control of Torque"))
    b.append(p("Under certain conditions, motor torque remains constant, when operating "
               "below base speed. However, when operating in the field weakening range, "
               "torque drops off inversely as 1/Speed2. If field flux is held constant, "
               "as well as the design constant of the motor, then torque is proportional "
               "to the armature current. The more load the motor sees, the more current "
               "that is consumed by the armature."))

    b.append(h4("10.2.3 Enclosure Types and Cooling Methods",
                "10.2.3 Enclosure Types and Cooling Methods"))
    b.append(p("In most cases, to allow the motor to develop full torque at less than "
               "50% speed, an additional blower is required for motor cooling. The "
               "enclosures most commonly found in standard industrial applications "
               "are:"))
    b.append(ul([
        "DPFG (Drip-proof - Fully Guarded) — This type of enclosure is self-ventilated "
        "and has no external means of cooling. Most DPFG designs can generate 100% "
        "rated torque down to 50% of base speed (see Figure 10-2).",
        "TENV (Totally Enclosed Non-Ventilated) — This type of enclosure has no external "
        "cooling, but uses an internal fan to circulate the air within the motor. This "
        "type of motor is capable of delivering 100% torque down to 10 or 5% of base "
        "speed.",
        "TEFC (Totally Enclosed Fan Cooled) — This type of enclosure has an externally "
        "mounted fan on the commutator end shaft. Air flow is a direct result of the "
        "speed of the motor, which also means that this type of enclosure is not "
        "suitable for low speed applications.",
    ]))
    b.append(fig(2, F.fig_f1002()))

    b.append(h4("10.2.4 Protection and Ratings", "10.2.4 Protection and Ratings"))
    b.append(ul([
        "Ambient Temperature - Typical recommendations are for the motor ambient "
        "conditions not to exceed 40oC (104oF). Motors continuously used in higher "
        "temperatures will need a lower temperature rise class of insulation. Major "
        "insulation temperature classes refer to mechanical and dielectric strength, "
        "and are: A (lowest grade), B, F, and H (highest grade).",
        "Over-Temperature Conditions - Placing the motor into overload conditions is "
        "one cause of over-temperature. High temperature inside the motor causes "
        "expansion stress in the wire insulation, resulting in cracks which, in turn, "
        "can cause contamination and eventual wire failure.",
        "Nameplate Ratings - Typical DC motor nameplate ratings are: Frame, HP, "
        "Amps/Field &amp; Armature, Base/Max Speed. Additional ratings include: "
        "enclosure type, thermostat type, ambient rating, catalog and serial number, "
        "and tachometer, duty ratings.",
    ]))

    b.append(h4("10.3 DC Motor Types", "10.3 DC Motor Types"))

    b.append(h4("10.3.1 Series Wound", "10.3.1 Series Wound"))
    b.append(p("A series wound DC motor has the armature and field windings connected "
               "in a series circuit. Starting torque developed can be as high as 500% of "
               "the full load rating. The high starting torque is a result of the field "
               "winding being operated below the saturation point. An increase in load "
               "will cause a corresponding increase in both armature and field winding "
               "current, which means both armature and field winding flux increase "
               "together. Torque in a DC motor increases as the square of the current "
               "value. Compared to a shunt wound motor, a series wound motor will "
               "generate a larger torque increase for a given increase in current."))

    b.append(h4("10.3.2 Parallel (Shunt) Wound", "10.3.2 Parallel (Shunt) Wound"))
    b.append(p("Shunt wound DC motors have the armature and field windings connected in "
               "parallel (see Figure 10-3)."))
    b.append(p("This type of motor requires two power supplies—one for the armature and "
               "one for the field winding. The starting torque developed can be "
               "250-300% of the full load torque rating, for a short period of time. "
               "Speed regulation (speed fluctuation due to load) is acceptable in many "
               "cases, between 5-10% of maximum speed, when operated from a DC drive."))
    b.append(fig(3, F.fig_f1003()))

    b.append(h4("10.3.3 Compound Wound", "10.3.3 Compound Wound"))
    b.append(p("Compound wound DC motors are basically a combination of shunt and series "
               "wound configurations. This type of motor offers the high starting torque "
               "of a series wound motor and constant speed regulation (speed stability) "
               "under a given load. The torque and speed characteristics are the result "
               "of placing a portion of the field winding circuit, in series, with the "
               "armature circuit. When a load is applied, there is a corresponding "
               "increase in current through the series winding, which also increases "
               "the field flux, increasing torque output."))

    b.append(h4("10.3.4 Permanent Magnet", "10.3.4 Permanent Magnet"))
    b.append(p("Permanent magnet motors are built with a standard armature and brushes, "
               "but have permanent magnets in place of the shunt field winding. The "
               "speed characteristic is close to that of a shunt wound DC motor. This "
               "type of motor is simple to install, with only the two armature "
               "connections needed and also simple to reverse—simply reverse the "
               "connections to the armature. Though this type of motor has very good "
               "starting torque capability, the speed regulation is slightly less than "
               "that of a compound wound motor. Peak torque is limited to about 150%."))

    b.append(h4("10.4 AC Motors and Their Principles of Operation",
                "10.4 AC Motors and Their Principles of Operation"))
    b.append(p("All alternating current (AC) motors can be classified into single-phase "
               "and polyphase motors (poly, meaning many phase or 3-phase). For "
               "industrial applications, 3-phase induction motors are mainly used, due "
               "to efficiency. A more powerful motor can be built into a smaller frame, "
               "compared to a single-phase motor."))
    b.append(p("The main parts in an AC induction motor are the rotor (rotating element) "
               "and the stator (stationary element that generates the magnetic flux). "
               "The rotor consists of copper or aluminum bars, connected together at "
               "the ends with end rings. The rotor is filled with many individual discs "
               "of steel, called “laminations.” The stator consists of cores that are "
               "also constructed with laminations. These laminations are coated with "
               "insulating varnish and then welded together to form the core (see "
               "Figure 10-4)."))
    b.append(p("The revolving field set up by the stator currents cut the squirrel-cage "
               "conducting aluminum bars of the rotor. This causes voltage in these "
               "bars, with a corresponding current flow, which sets up north and south "
               "poles in the rotor. Torque (turning of the rotor) is produced due to "
               "the attraction and repulsion between these poles and the poles of the "
               "revolving stator field."))
    b.append(p("Each magnetic pole pair in Figure 10-5 is wound in such a way that "
               "allows the stator magnetic field to “rotate.” A simple 2-pole stator "
               "shown in the figure has three coils in each pole group. (A 2-pole motor "
               "would have 2 poles x 3 phases = 6 physical poles.) Each coil in a pole "
               "group is connected to one phase of the 3-phase power source. With "
               "3-phase power, each phase current reaches a maximum value at different "
               "time intervals. This is shown by maximum and minimum values in the "
               "lower part of Figure 10-5."))
    b.append(fig(4, F.fig_f1004()))
    b.append(fig(5, F.fig_f1005()))

    b.append(h4("10.4.1 Control of Speed", "10.4.1 Control of Speed"))
    b.append(p("The speed of a squirrel-cage motor depends on the frequency and number "
               "of poles for which the motor is wound (Equation 10-1)."))
    b.append(eq(E1, "10-1"))
    b.append(p("N = Shaft Speed (RPM)"))
    b.append(p("F = frequency of the power supply (Hertz)"))
    b.append(p("P = number of Stator poles (pole pairs)"))
    b.append(p("Squirrel-cage motors are built with the slip ranging from about 3% to "
               "20%. The actual “slip” speed is referred to as Base Speed, which is "
               "the speed of the motor at rated voltage, rated frequency, and rated "
               "load. Motor direction is reversed by interchanging any two motor input "
               "leads."))

    b.append(h4("10.4.2 Control of Torque and Horsepower (HP)",
                "10.4.2 Control of Torque and Horsepower (HP)"))
    b.append(p("HP takes into account the “speed” at which the shaft rotates (Equation "
               "10-2). By rearranging the equation, a corresponding value for torque "
               "can also be determined."))
    b.append(eq(E2, "10-2"))
    b.append(p("T = Torque in lb-ft."))
    b.append(p("N = Speed in RPM"))
    b.append(p("A higher number of poles in a motor means a larger amount of torque is "
               "developed, with a corresponding lower base speed. With a lower number "
               "of poles, the opposite would be true."))

    b.append(h4("10.4.3 Enclosure Types and Cooling",
                "10.4.3 Enclosure Types and Cooling"))
    b.append(p("The more common types of AC motor enclosures are:"))
    b.append(ul([
        "Open Drip-Proof Motor (ODP) - This enclosure type is constructed so that "
        "drops of liquid or solids falling on the machine from a vertical direction "
        "cannot enter the machine.",
        "Totally-Enclosed Non-Ventilated Motor (TENV) - This enclosure type is "
        "totally-enclosed and is not equipped for cooling from external devices.",
        "Totally-Enclosed Fan-Cooled Motor (TEFC) - This enclosure type has a "
        "shaft-mounted fan to blow cooling air across the external frame (see Figure "
        "10-6).",
    ]))
    b.append(fig(6, F.fig_f1006()))

    b.append(h4("10.4.4 Protection", "10.4.4 Protection"))
    b.append(p("To adequately protect the motor from prolonged overload conditions, "
               "motor overloads are installed, typically in the same enclosure as the "
               "3-phase contactor (motor starter). These overloads (OLs) operate as "
               "“heater elements”—heating to the point of opening the circuit and "
               "mechanically disconnecting power. Overloads can be purchased with a "
               "specific time designed into the element. A Class 10 overload indicates "
               "the overload will allow 600% inrush current for 10 seconds, before "
               "opening the circuit. Class 20 would allow 600% for 20 seconds, Class 30 "
               "for 30 seconds."))
    b.append(p("An insulation system is a group of insulating materials in association "
               "with conductors and the supporting structure of a motor. Insulation "
               "systems are divided into classes according to the thermal rating of "
               "the system: Class A – (temperature up to 105o C), B – (temperature up "
               "to 130oC), F – (temperature up to 155oC), and H – (temperature up to "
               "180oC)."))
    b.append(p("AC motors also include a voltage insulation system in the stator "
               "windings. These classes are designated by Class B, F, and H, for "
               "example. National Electrical Manufacturers Association (NEMA) standard "
               "MG1, Part 31 indicates the motor insulation voltage classes relative "
               "to use on AC drives."))

    b.append(h4("10.4.5 Ratings", "10.4.5 Ratings"))
    b.append(p("Because of the variety of torque requirements, NEMA has established "
               "different “designs” to cover almost every application. These designs "
               "take into consideration starting current and slip, as well as torque "
               "(see Figure 10-7)."))
    b.append(ul([
        "NEMA Design A – This type of motor has a high breakdown torque characteristic, "
        "compared to NEMA Design B motors. These motors are normally designed for "
        "specific use, with a slip characteristic usually less than 5%.",
        "NEMA Design B – This type of motor is designed for general purpose use, and "
        "accounts for the largest share of induction motors sold. The typical slip for "
        "a Design B motor is 3-to-5% or less.",
        "NEMA Design C – This type of motor has a high starting torque, with a "
        "relatively normal starting current and low slip. The type of load applied to "
        "a Design C is one where breakaway loads are high upon start.",
        "NEMA Design D – This type of motor has high starting torque, high slip, but "
        "also low full load speed. Because of its high slip (5-to-13%), the speed can "
        "easily fluctuate due to changes in load.",
        "NEMA Design E – This type of motor is known for high efficiency and is used "
        "mainly where the starting torque requirements are low (e.g., centrifugal fans "
        "and pumps).",
    ]))
    b.append(p("It should be noted that in the motor world, there are two rating "
               "designations—NEMA and IEC. NEMA frame motors are in widespread use "
               "throughout U.S. industry. IEC is the acronym for the International "
               "Electrotechnical Commission. Though NEMA and IEC standards use "
               "different terms, they are essentially similar in ratings and, in many "
               "cases, are interchangeable. NEMA standards are probably more "
               "conservative, which allows for interpretations in design. IEC standards "
               "are more specific and categorized. NEMA MG-1, Part 31 standards "
               "indicate that motors operated on drives of 600V or less, should be "
               "capable of withstanding peak voltage of 1600V. Motors with a 1200V or "
               "1000V insulation strength should not be applied to AC drives, unless "
               "additional precautions are taken."))
    b.append(fig(7, F.fig_f1007()))

    b.append(h4("10.5 AC Motor Types", "10.5 AC Motor Types"))

    b.append(h4("10.5.1 Standard AC Induction", "10.5.1 Standard AC Induction"))
    b.append(p("AC Motors can be divided into two major categories: asynchronous and "
               "synchronous. The induction motor is probably the most common type of "
               "asynchronous motor (meaning speed is dependent on slip). All standard "
               "motors include a small rectangular slot, cut lengthwise in the shaft, "
               "called a “keyway” or “keyseat.” This slot includes a tapered cut "
               "rectangular piece of steel, called a “key,” which is pressure fit into "
               "a coupler for a mechanical connection (see Figure 10-8)."))
    b.append(fig(8, F.fig_f1008()))

    b.append(h4("10.5.2 Wound Rotor", "10.5.2 Wound Rotor"))
    b.append(p("The “wound rotor” motor has controllable speed and torque "
               "characteristics. Different values of resistance are inserted into the "
               "rotor circuit to obtain various performance. They are normally started "
               "with a secondary resistance connected to the rotor circuit. The "
               "resistance is reduced to allow the motor to increase in speed. This "
               "type of motor can develop substantial torque and, at the same time, "
               "limit the amount of locked rotor current."))

    b.append(h4("10.5.3 Synchronous", "10.5.3 Synchronous"))
    b.append(p("The two types of synchronous motors are: non-excited and DC-excited. "
               "Without complex electronic control, this motor type is inherently a "
               "fixed-speed motor. The synchronous motor could be considered a 3-phase "
               "alternator, only operated backwards. DC is applied directly to the "
               "rotor to produce a rotating electromagnetic field, which interacts with "
               "the separately powered stator windings to produce rotation. In "
               "reality, synchronous motors have little to no starting torque. An "
               "external device must be used for the initial start of the motor."))

    b.append(h4("10.5.4 Multiple Pole", "10.5.4 Multiple Pole"))
    b.append(p("Multiple pole motors could be considered “multiple speed” motors. Most "
               "of the multiple pole motors are “dual speed.” Essentially, the conduit "
               "box would contain two sets of wiring configurations—one for low-speed "
               "and one for high-speed windings. The windings would be engaged by "
               "electrical contacts or a two-position switch."))

    b.append(h4("10.5.5 Specialty Motors (Stepper and Vector)",
                "10.5.5 Specialty Motors (Stepper and Vector)"))
    b.append(p("A “stepper” motor is one in which electrical pulses are converted into "
               "mechanical movements. A stepper motor rotates in fixed increments "
               "whenever it is “pulsed on.” The size of the step, or step angle, is "
               "determined by the motor construction or by the type of controller "
               "connected. (Note: Step angle is determined in fractions of 360o). For "
               "example, the step resolution of 90° would be four steps per rev "
               "(revolution). Due to their exactness of rotation, Stepper motors are "
               "used, “open-loop,” in control systems where position is critical. They "
               "are 2-phase, brushless motors that can deliver high torque at zero "
               "speed, with no drifting of the shaft position. The direction of "
               "rotation is reversed by reversing the direction of pulses from the "
               "controller."))
    b.append(p("A “vector” motor is a specific type that would be applied to an AC "
               "vector or flux vector drive. Principles of operation are identical to "
               "the standard AC induction motor. Vector control means the requirement "
               "of full torque at zero speed. The vector motor is specially designed "
               "to operate at low slip and be able to handle the heat generated by "
               "providing full torque at zero speed."))
    b.append(p("Principles of operation lie with analyzing voltage and flux vectors. "
               "The rotor is divided into 360o of rotation, which is one complete "
               "rotation. A vector would be the direction and amount of a certain "
               "quantity in the motor circuit—in this case, rotor flux or stator flux "
               "(see Figure 10-9)."))
    b.append(p("Physical torque developed is a by-product of the magnitude of the "
               "stator and rotor flux vectors. Stator flux is a function of the input "
               "voltage to the motor. (The voltage vectors are indicated by U1 to U6 "
               "in Figure 10-9.) We could consider the dashed curve pair the torque "
               "span developed in the motor. A vector or flux vector drive would "
               "control the amount of stator and rotor flux generated. In most cases, "
               "the vector motor must have provisions for the mounting of a feedback "
               "device (encoder or resolver) on the shaft end. The feedback device "
               "sends information back to the drive control, indicating exact rotor "
               "position."))
    b.append(fig(9, F.fig_f1009()))

    b.append(h4("10.6 Choosing the Right Motor", "10.6 Choosing the Right Motor"))

    b.append(h4("10.6.1 Application Related", "10.6.1 Application Related"))
    b.append(p("Both torque and speed need to be assessed for any speeds during the "
               "operation cycle. The DC motor has a higher “starting torque” "
               "capability operated from a drive. Technology advancements have brought "
               "the AC motor starting torque close to that of the DC motor. Typical "
               "NEMA-D, AC motor classifications create over 300% starting torque "
               "across the line. Additional considerations relate to the environment, "
               "heat, humidity, accessibility, duty cycle, and overload requirements."))

    b.append(h4("10.6.2 AC versus DC", "10.6.2 AC versus DC"))
    b.append(p("There are no fundamental performance limitations that would prevent a "
               "flux vector variable frequency drive (VFD) from being used in any "
               "application where DC drives are used. In areas such as high speed "
               "operation, the inherent capability of AC motors exceeds the capability "
               "of DC motors."))
    b.append(p("Inverter duty motors have speed range capabilities that are equal to "
               "or above the capabilities of DC motors. DC motors usually require "
               "cooling air forced through the interior of the motor in order to "
               "operate over wide speed ranges. Totally enclosed AC motors are also "
               "available with wide speed range capabilities."))
    b.append(p("Although DC motors are usually significantly more expensive than AC "
               "motors, the motor-drive package price for a VFD is often comparable to "
               "the price of a DC drive package. If spare motors are required, the "
               "package price tends to favor the VFD. Since AC motors are more reliable "
               "in a variety of situations, and have a longer average life, the DC "
               "drive alternative may require a spare motor while the AC drive may not. "
               "AC motors are available with a wide range of optional electrical and "
               "mechanical configurations and accessories. DC motors are generally "
               "less flexible and the optional features are generally more expensive."))
    b.append(p("DC motors are typically operated from a DC drive, which has reduced "
               "efficiency at lower speeds. Since DC motors tend to be less efficient "
               "than AC motors, they generally require more elaborate cooling "
               "arrangements. Most AC motors are supplied in totally enclosed housings "
               "that are cooled by blowing air over the exterior surface."))
    b.append(p("The motor is the controlling element of a DC drive system, while the "
               "electronic controller is the controlling element of an AC drive system. "
               "The purchase cost of a DC drive, in low horsepower sizes, may be less "
               "than that of its corresponding AC drive of the same horsepower. "
               "However, the cost of the DC motor may be twice that of the comparable "
               "AC motor. Technology advancements in VFD design have brought the "
               "purchase price gap closer to DC. DC motor brushes and commutators must "
               "be maintained and replaced after periods of operation. AC motors are "
               "typically less maintenance intensive, and are more “off-the-shelf” "
               "compared to comparable horsepower DC motors."))

    b.append(h4("10.7 Variable Speed Drives (Electronic DC)",
                "10.7 Variable Speed Drives (Electronic DC)"))

    b.append(h4("10.7.1 Principles of Operation", "10.7.1 Principles of Operation"))
    b.append(p("This type of drive converts fixed voltage and frequency AC to an "
               "adjustable voltage DC. A DC drive can operate a shunt wound DC motor or "
               "a permanent magnet motor. Most DC drives use silicon controlled "
               "rectifiers (SCRs) to convert AC to DC (see Figure 10-10)."))
    b.append(p("SCRs provide output voltage when a small voltage is applied to the gate "
               "circuit. Output voltage depends on when the SCR is “gated on,” causing "
               "output for the remainder of the cycle. When the SCR goes through zero, "
               "it automatically shuts off until it is gated “on” again. 3-phase DC "
               "drives, use six SCRs for full-wave bridge rectification. Insulated gate "
               "bipolar transistors (IGBTs) are now replacing SCRs in power conversion. "
               "IGBTs also use an extremely low voltage to gate “on” the device."))
    b.append(p("When the speed controller circuit calls for voltage to be produced, the "
               "M contactor (main contactor) is closed and the SCRs conduct. In one "
               "instant of time, voltage from the line enters the drive through one "
               "phase, is conducted through the SCR, and into the armature. Voltage "
               "flows through the armature and back into the SCR bridge and returns "
               "through the power line through another phase. At the time this cycle is "
               "about complete, another phase conducts through another SCR, through the "
               "armature and back into yet another phase. The cycle keeps repeating 60 "
               "times per second due to 60 Hz line input."))
    b.append(p("Shunt field winding power is supplied by a DC field exciter, which "
               "supplies a constant voltage to the field winding, thereby creating a "
               "constant field flux. Many field exciters have the ability to reduce "
               "supply voltage, used in above base speed operation."))
    b.append(fig(10, F.fig_f1010()))

    b.append(h4("10.7.2 Control of Speed and Torque",
                "10.7.2 Control of Speed and Torque"))
    b.append(p("A “speed reference” is given to the drive’s input, which is then fed to "
               "the “speed controller” (see Figure 10-11)."))
    b.append(p("The “speed controller” determines the output voltage for desired motor "
               "speed. The “current controller” signals the SCRs in the “Firing Unit” "
               "to “gate on.” The SCRs in the converter section convert fixed 3-phase "
               "voltage to a DC voltage and current output in relation to the desired "
               "speed. The “current measuring/scaling” section monitors the output "
               "current and makes current reference corrections based on the torque "
               "requirements of the motor. If precise speed is not an issue, the DC "
               "drive and motor could operate “open loop.” When more precise speed "
               "regulation is required, then the “speed measuring/scaling” circuit "
               "will be engaged by making the appropriate “feedback selection.” If the "
               "“feedback” is using the “EMF measurement” circuit, then the “speed "
               "measuring/scaling” circuit will monitor the armature voltage output. "
               "The summing circuit will process the speed reference and feedback "
               "signal and create an “error” signal. This “error” signal is used by the "
               "“speed controller” as a new speed command—or a corrected speed command."))
    b.append(p("If tighter speed regulation is required (&lt;1%), then “tachometer "
               "generator” feedback is required (e.g., tach feedback or tacho). A "
               "tachometer mounts on the end of the motor, opposite that of the shaft, "
               "and feeds back exact shaft speed to the speed controller. When operating "
               "in current regulation mode (controlling torque), the drive closely "
               "monitors values of the “current measuring/scaling circuit.”"))
    b.append(fig(11, F.fig_f1011()))

    b.append(h4("10.7.3 Single and 4-Quadrant Drives",
                "10.7.3 Single and 4-Quadrant Drives"))
    b.append(p("There are (4) possible modes of motor operation, determined by the "
               "relationship of speed, torque and direction (Figure 10-12)."))
    b.append(p("Operation in the first quadrant means the motor is actually driving the "
               "load, with torque and speed in the positive direction. This method of "
               "operation is usually accomplished with a single controller (one "
               "armature SCR bridge rectifier, and a field winding supply). The natural "
               "inertia of the system will bring the motor to a stop in acceptable time "
               "(“coast to stop”)."))
    b.append(p("If “coasting” to a stop is not acceptable, then a reverse polarity "
               "voltage is applied to the armature, reversing the magnetic field, and "
               "bringing the motor to a quick stop. This is called “plug” stopping. "
               "Using reverse torque to stop a motor is called “two quadrant operation.”"))
    b.append(p("If true control throughout the positive and negative speed and torque "
               "range is desired, then a 12 SCR bridge controller is required (two "
               "armature SCR bridge rectifiers—one in the forward and one in the reverse "
               "direction), as is a field winding supply. The motor can be brought to a "
               "very fast stop by engaging the reverse armature supply bridge and "
               "“regenerating” the motor’s energy back into the power line. This is "
               "called “regenerative braking.” A 4-quadrant supply (4-quadrant operation) "
               "is used if “motoring” the load in the reverse speed and torque direction "
               "is required. The “reverse” SCR bridge is now used as the driving supply "
               "and the “forward” SCR bridge acts as the braking device to bring the "
               "motor quickly back to zero speed."))
    b.append(fig(12, F.fig_f1012()))

    b.append(h4("10.7.4 Braking Methods (Dynamic and Regenerative)",
                "10.7.4 Braking Methods (Dynamic and Regenerative)"))
    b.append(p("After “ramp to stop,” the next fastest stopping time would be achieved "
               "by dynamic braking (see Figure 10-13)."))
    b.append(p("This form of stopping uses a fixed, high wattage resistor (or bank of "
               "resistors) to transform the rotating energy into heat. This system uses "
               "a contactor to connect the resistor across the DC bus at the time needed "
               "to dissipate the voltage generated by the motor."))
    b.append(p("The fastest “electronic” stopping method is that of “regeneration.” "
               "With “regenerative braking,” all of the motor’s energy is fed directly "
               "back into the AC power line. In order to accomplish this, a second set "
               "of “reverse connected” SCRs is required. This allows the drive to "
               "conduct current in the opposite direction (generating the motor’s energy "
               "back to the line). A regenerative drive allows “motoring” and "
               "“regenerating” in both the forward and reverse directions."))
    b.append(fig(13, F.fig_f1013()))

    b.append(h4("10.8 Variable Speed Drives (Electronic AC)",
                "10.8 Variable Speed Drives (Electronic AC)"))

    b.append(h4("10.8.1 Principles of Operation – Pulse Width Modulation (PWM)",
                "10.8.1 Principles of Operation – Pulse Width Modulation (PWM)"))
    b.append(p("There are several types of AC drives (VFDs—Variable Frequency Drives). "
               "All of them have one concept in common: they convert fixed voltage and "
               "frequency input into a variable voltage and frequency output to change "
               "the speed of a motor (see Figure 10-14)."))
    b.append(p("3-phase power is applied to the input section of the drive, called the "
               "“converter.” This section contains (6) diodes, arranged in an "
               "electrical “bridge.” These diodes convert AC power to DC power. The "
               "“DC bus” section accepts the now converted, AC to fixed voltage DC. The "
               "“DC bus” filters and smoothes the waveform, using “L” (inductors) and "
               "“C” (capacitors). The diodes reconstruct the negative halves of the "
               "waveform onto the positive half, with an average DC voltage of "
               "approximately 650-680 Volts (460VAC unit)."))
    b.append(p("Once filtered, the DC bus voltage is delivered to the final section of "
               "the drive, called the “inverter” section. This section “inverts” DC "
               "voltage back to AC—but in a variable voltage and frequency output. "
               "Devices called insulated gate bipolar transistors (IGBTs) act as power "
               "switches that turn on and off the DC bus voltage, at specific intervals. "
               "Control circuits, called gate drivers, cause the control part of the "
               "IGBT (gate) to turn “on” and “off” as needed."))
    b.append(fig(14, F.fig_f1014()))

    b.append(h4("10.8.2 Control of Speed and Torque",
                "10.8.2 Control of Speed and Torque"))
    b.append(p("The torque of a motor is determined by a basic characteristic—the "
               "volts per Hertz ratio (V/Hz). If an induction motor is connected to a "
               "460 volt power source, at 60 Hz, the ratio is 7.67 V/Hz. As long as "
               "this ratio is kept in proportion, the motor will develop rated torque. "
               "The output of the drive doesn’t actually provide an exact replica of "
               "the AC input sine waveform (see Figure 10-15)."))
    b.append(p("It actually provides voltage pulses that are at a constant magnitude in "
               "height. The positive and negative switching of the IGBTs re-creates the "
               "3-phase output. The speed at which IGBTs are switched is called the "
               "“carrier frequency” or “switch frequency.” The higher the switch "
               "frequency, the more resolution each PWM pulse contains (typical carrier "
               "frequencies range from 3kHz to 16kHz)."))
    b.append(fig(15, F.fig_f1015()))

    b.append(h4("10.8.3 Other VFD Types (Variable Voltage Inverter, Current Source "
                "Inverter, Flux Vector, Sensorless Vector, Torque Controlled)",
                "10.8.3 Other VFD Types (Variable Voltage Inverter, Current Source "
                "Inverter, Flux Vector, Sensorless Vector, Torque Controlled)"))
    b.append(p("A VVI design takes the supply voltage, rectifies it using controllable "
               "SCRs and sends the variable voltage to the DC bus and then to the "
               "inverter section. The inverter section then “inverts” the variable "
               "voltage DC to a variable voltage and frequency AC. The inverter section "
               "contains power semiconductors such as transistors or thyristors (SCRs)."))
    b.append(p("A CSI drive has components similar to the VVI drive. The major difference "
               "is that it is more of a current-sensitive drive, as opposed to a VVI "
               "which is more voltage-sensitive. This design also takes the supply "
               "voltage, rectifies it, and sends the variable voltage to the DC bus and "
               "then to the inverter. The inverter section “inverts” variable voltage "
               "DC to a variable voltage and frequency AC. The inverter section is made "
               "up of power semiconductors such as transistors or thyristors (SCRs)."))
    b.append(p("One of the basic principles of a flux vector drive is to simulate the "
               "torque produced by a DC motor (full torque at zero speed). Until the "
               "advent of flux vector drives, slip had to occur [30 to 50 revolutions "
               "per minute (RPM)], in order for motor torque to be developed (termed a "
               "V/Hz or scalar drive). With flux vector control, the drive forces the "
               "motor to generate torque, at zero speed."))
    b.append(p("A flux vector drive features field-oriented control similar to that of "
               "a DC drive, where the shunt field windings continuously have flux, even "
               "at zero speed. The motor’s electrical characteristics are simulated in "
               "the drive controller circuitry called a “motor model.” The motor model "
               "takes a mental impression of the motor’s flux, voltage, and current "
               "requirements for every degree of shaft rotation. To emulate the "
               "magnetic operating conditions of a DC motor, the flux-vector drive "
               "needs to know the angular position of the rotor flux. The rotor status "
               "is fed back to the drive logic by a “pulse encoder” and a microprocessor "
               "is used to mathematically model and process the data. The advantages "
               "of this type of drive include: good torque response (&lt;10 msec) and "
               "full torque at zero speed (at approximately 0.5 Hz output)."))
    b.append(p("Sensorless flux vector control is similar to a DC drive’s "
               "electromagnetic field (EMF) control. With sensorless flux vector "
               "control, a modulator is used to vary the strength of the field, which "
               "is in reality, the stator."))
    b.append(p("The role of sensorless flux vector fits generally in between the "
               "standard PWM open loop control method and a full flux vector, closed "
               "loop control method. This method provides higher starting and running "
               "torque, as well as smoother shaft rotation at low speed, compared with "
               "standard V/Hz, PWM drives. One of the main advantages of sensorless "
               "flux vector over standard PWM is higher starting torque on demand."))
    b.append(p("The direct torque control method is similar to an AC sensorless vector "
               "drive, which uses a direct torque control scheme. Field orientation is "
               "achieved without feedback using advanced motor theory to calculate the "
               "motor torque directly. There is no modulator used in direct torque "
               "control and no need for a tachometer or position encoder for speed or "
               "position feedback of the motor shaft. This drive has a torque response "
               "that is as much as 10 times faster than any AC or DC drive. The dynamic "
               "speed accuracy of this drive is many times better than any open loop AC "
               "drive. It is also comparable with a DC drive that uses feedback."))
    b.append(p("Direct torque control includes the basic building blocks upon which the "
               "drive does its calculations, based on a motor model (see Figure 10-16)."))
    b.append(p("The two fundamental sections of direct torque control are the torque "
               "control loop and the speed control loop. During drive operation, two "
               "output-phase current values and the DC bus voltage value are monitored, "
               "along with the IGBT switch positions. This information is fed to the "
               "adaptive motor model. The motor model calculates the motor data on the "
               "basis of information it receives during a self-tuning process (motor "
               "identification). During this automatic tuning process, the drive’s motor "
               "model gathers information, such as stator resistance, mutual inductance, "
               "and saturation coefficients, as well as the motor inertia."))
    b.append(p("The output of this motor model is the representation of actual motor "
               "torque and stator flux for every calculation of shaft speed. The values "
               "of actual torque and flux are fed to their respective comparators, where "
               "comparisons are performed every 25 µs. Every 25 µs, the inverter IGBTs "
               "are sent optimum pulse information for obtaining accurate motor torque. "
               "The correct IGBT switch combination is determined during every control "
               "cycle."))
    b.append(fig(16, F.fig_f1016()))

    b.append(h4("10.8.4 Braking Methods (Dynamic and Regenerative)",
                "10.8.4 Braking Methods (Dynamic and Regenerative)"))
    b.append(p("The DC bus of a typical AC drive will take on as much voltage as "
               "possible, without tripping. If an over-voltage trip occurs, the "
               "operator has three choices—increase the deceleration time, add “DC "
               "injection braking” (a parameter), or add an external dynamic braking "
               "package. If the deceleration time is extended, the DC bus has more time "
               "to dissipate the energy and stay below the trip point."))
    b.append(p("With DC injection braking, DC voltage is “injected” into the stator "
               "windings for a pre-set period of time. Braking torque (counter torque) "
               "brings the motor to a quicker stop, compared to “ramp.”"))
    b.append(p("Dynamic braking (DB) uses an externally mounted fixed, high wattage "
               "resistor (or bank of resistors) to transform the rotating energy into "
               "heat (see Figure 10-17)."))
    b.append(p("When the motor is going faster than commanded speed, the rotational "
               "energy is fed back to the DC bus. Once the bus level increases to a "
               "pre-determined point, the “chopper” module activates, and the excess "
               "voltage is transferred to the DB resistor."))
    b.append(p("For regenerative braking, a second set of “reverse connected” power "
               "semiconductors is required. The latest AC regenerative drives use two "
               "sets of IGBTs in the converter section (some manufacturers term this an "
               "“active front end”). The reverse set of power components allows the "
               "drive to conduct current in the opposite direction (taking the motor’s "
               "energy and generating it back to the line). As expected with a "
               "4-quadrant system, this unit allows driving the motor and regenerating "
               "in both the forward and reverse directions."))
    b.append(fig(17, F.fig_f1017()))

    b.append(h4("10.9. Automation and the Use of VFDs",
                "10.9. Automation and the Use of VFDs"))
    b.append(p("The more complex AC drive applications are now accomplished with "
               "modifications in drive software, which some manufacturers call "
               "“firmware.” IGBT technology and high-speed application chips and "
               "processors have made the AC drive a true competitor to that of the "
               "traditional DC drive system."))

    b.append(h4("10.9.1 Intelligent and Compact Packaged Designs",
                "10.9.1 Intelligent and Compact Packaged Designs"))
    b.append(p("Because of the use of microprocessors and IGBTs, a 1 HP drive of today "
               "is about one-third the size of a 1 HP drive 10 years ago. This size "
               "reduction is also attributed to “surface mount” technology used to "
               "assemble components to circuit boards. AC drive designs have fewer "
               "parts to replace, and include troubleshooting features available "
               "through “on-board” diagnostic or “maintenance assistant” software. In "
               "most cases, packaged AC drives of approximately 50 HP or less only use "
               "two circuit boards—control board and motor control board."))
    b.append(p("Programming is typically done with a removable touch keypad or remote "
               "operator panel. With the latest advancements in E2PROMs and “flash "
               "PROMs,” the programming panel can be removed from power after "
               "permanently storing parameter values. Drive panels guide the user "
               "through use of a “start-up assistant” and feature multi-language "
               "programming and “soft keys” similar to that of a cell phone. The "
               "functions of the keys change depending on the mode of the keypad. "
               "Keypads also feature pre-programmed default application values called "
               "“macros” such as PID (proportional-integral-derivative), as shown in "
               "Figure 10-18."))
    b.append(fig(18, F.fig_f1018()))

    b.append(h4("10.9.2 Serial and Fiber Optic Communications",
                "10.9.2 Serial and Fiber Optic Communications"))
    b.append(p("Control and diagnostic data can be transferred to the upper level "
               "control system at a rate of 100 milliseconds. With only three wires for "
               "control connections, the drive “health” and operating statistics are "
               "available through any connected laptop."))
    b.append(p("Fiber optic communications use plastic or silica (glass fiber) and an "
               "intense light source to transmit data. With optical fiber, thousands of "
               "bits of information can be transmitted at a rate of 4 million bits per "
               "second (4M Baud). Several drive manufacturers offer serial and fiber "
               "optic software that installs directly onto a laptop or desktop "
               "computer, giving access to all drive parameters."))

    b.append(h4("10.9.3 Fieldbus Communications (PLCs)",
                "10.9.3 Fieldbus Communications (PLCs)"))
    b.append(p("Data links to programmable logic controllers (PLCs) are common in many "
               "high-speed systems that process control and feedback information. "
               "Several manufacturers of PLCs offer a direct connection to many drive "
               "products. Because each PLC uses a specific programming language, drive "
               "manufacturers are required to build an “adapter” box (called a fieldbus "
               "module) to translate one language to another (called a protocol). "
               "Several manufacturers allow drive connections to existing internal "
               "network structures through the use of Ethernet modules. Modules that "
               "communicate through TCP and IP addresses allow high level controls "
               "through automated internal systems. Additional interfaces through "
               "wireless technologies and personal digital assistants (PDAs) are also "
               "making their way into programmable VFDs."))

    b.append(h4("10.9.4 Drive Configurations", "10.9.4 Drive Configurations"))
    b.append(p("Several manufacturers offer a variation of the standard 6-pulse drive. "
               "An AC drive that is termed “12-pulse ready” offers the optional feature "
               "of converting a standard 6-pulse drive to a 12-pulse drive (addition "
               "controls and a phase-shift transformer are required). The 12-pulse "
               "drive does an impressive job of reducing the highest contributors of "
               "harmonic distortion back to the power line."))
    b.append(p("One of the features of AC drive technology is the ability to “bypass” "
               "the drive if it stops operating for any reason. Known as “bypass,” this "
               "configuration is used in many applications where a fan or pump must "
               "continue operating, even though it is at fixed speed. One manufacturer, "
               "ABB Inc., offers “E-bypass” circuitry. If required, a circuit board "
               "operates all the diagnostics and logic for an “automatic” transfer to "
               "bypass and feeds bypass information to the building automation system."))

    b.append(h4("10.9.5 Chapter Summary", "10.9.5 Chapter Summary"))
    b.append(p("The use of electronic motor speed controls is expected to grow in "
               "non-traditional applications, such as automotive subsystems, household "
               "appliances, electric vehicles, people movers and marine propulsion "
               "units. As of this printing, VFDs comprise over 50% of the control "
               "methods used on standard induction AC motors. That trend will only "
               "increase in the years to come, due to increased focus on energy saving "
               "devices and micro-drive use (below 5 HP). Trends in AC drives appear to "
               "include: drives with increased intelligence; extensive use of "
               "communication options; and the use of external control devices for "
               "drive information, I/O and feedback status. Future technology will "
               "allow for an identification (ID) chip to be embedded into the motor, "
               "allowing for an almost “automated” start-up."))

    b.append(h4("10.10 References", "10.10 References"))
    b.append(refs(REFERENCES))

    b.append(h4("About the Author", "About the Author"))
    b.append(p("Dave Polka is Technical Instructor for ABB Inc., Automation "
               "Technologies, Low-Voltage Drives, New Berlin, Wis. He has been involved "
               "with AC and DC drive technology for more than 21 years, much of that "
               "time focusing on training and education efforts on AC drives. A "
               "technical writer, he has written user manuals and technical bulletins, "
               "along with several motor speed control articles published in major "
               "trade journals. He graduated from the University of Wisconsin – Stout, "
               "Menomonie, Wis., with a BS degree in Industrial Education, with an "
               "emphasis in Electronics and Controls."))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
