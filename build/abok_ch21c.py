# -*- coding: utf-8 -*-
"""ABOK Unit 21 — Topic 21, Electrical Installations (sections 21.9-21.12).

The last third of the prose module: power and power quality, uninterruptible
power systems, installation details and the four grouped reference lists.
Figures 21-8, 21-9 and 21-10 come from abokfig21_b; Table 21-3 comes from
abok_tbl211. The printed numbers 2.11.3.3 and 2.11.3.4 are kept as printed.
"""
from abok_common import h4, p, ul, refs, fig
import abokfig21_b as FB
import abok_tbl211 as T

REFS_ISA_VI = [
    "ISA-5.1-1984 - (R1992) – Ký hiệu và nhận dạng trong đo lường.",
    "ISA-12 Series of Standards, Recommended Practices (RP), and Technical "
    "Reports (TR) liên quan đến thiết bị điện dùng trong các vị trí nguy hiểm.",
    "ISA-50 Series of Standards and Technical Reports liên quan đến khả năng "
    "tương thích tín hiệu của các thiết bị đo điện.",
    "ISA-60 Series of Recommended Practices (RP) cho các trung tâm điều khiển.",
    "ANSI/ISA-84.00.01-2004, Parts 1-3 (IEC 61511-1-3 Mod) – An toàn chức "
    "năng: Hệ thống an toàn thiết bị cho ngành công nghiệp quy trình.",
]

REFS_IEEE_VI = [
    "BSR/IEEE 62 Series of Guides and Standards về bảo vệ chống quá điện áp "
    "xung (surge protection).",
    "IEEE 142-1991 – Thực hành đề xuất về tiếp địa cho các hệ thống điện công "
    "nghiệp và thương mại. (IEEE Green Book.)",
    "IEEE 519-1992 – Thực hành đề xuất và yêu cầu về kiểm soát sóng hài trong "
    "hệ thống điện.",
    "IEEE 1100-1999 – Cấp điện và tiếp địa cho thiết bị điện tử nhạy cảm.",
    "IEEE 1159-1995 – Thực hành đề xuất về giám sát chất lượng điện năng.",
    "IEEE Standards Reference – Phiên bản InfoBase nâng cao của Từ điển Thuật "
    "ngữ Điện và Điện tử IEEE trên CD-ROM (formerly IEEE 100).",
]

REFS_NFPA_VI = [
    "NFPA 70 – National Electric Code® - 2005 edition.",
    "NFPA 79 – Electrical Standard for Industrial Machinery - 2002 edition.",
]

REFS_OTHER_VI = [
    "MIL-HDBK 419A – Tiếp địa, liên kết và che chắn cho thiết bị và cơ sở "
    "vật chất điện tử.",
]

REFS_ISA_EN = [
    "ISA-5.1-1984 - (R1992) – Instrumentation Symbols and Identification.",
    "ISA-12 Series of Standards, Recommended Practices (RP), and Technical "
    "Reports (TR) related to Electrical Equipment for Hazardous Locations.",
    "ISA-50 Series of Standards and Technical Reports related to Signal "
    "Compatibility of Electrical Instruments.",
    "ISA-60 Series of Recommended Practices (RP) for Control Centers.",
    "ANSI/ISA-84.00.01-2004, Parts 1-3 (IEC 61511-1-3 Mod) – Functional "
    "Safety: Safety Instrumented Systems for the Process Industry Sector.",
]

REFS_IEEE_EN = [
    "BSR/IEEE 62 Series of Guides and Standards for Surge Protection.",
    "IEEE 142-1991 – Recommended Practice for Grounding of Industrial and "
    "Commercial Power Systems. (IEEE Green Book.)",
    "IEEE 519-1992 – Recommended Practices and Requirements for Harmonic "
    "Control in Electrical Power Systems.",
    "IEEE 1100-1999 – Powering and Grounding Sensitive Electronic Equipment.",
    "IEEE 1159-1995 – Recommended Practice for Monitoring Electric Power "
    "Quality.",
    "IEEE Standards Reference – An enhanced InfoBase version of the IEEE "
    "Standard Dictionary of Electrical and Electronics Terms on CD-ROM "
    "(formerly IEEE 100).",
]

REFS_NFPA_EN = [
    "NFPA 70 – National Electric Code® - 2005 edition.",
    "NFPA 79 – Electrical Standard for Industrial Machinery - 2002 edition.",
]

REFS_OTHER_EN = [
    "MIL-HDBK 419A – Grounding, Bonding, and Shielding for Electronic "
    "Equipments and Facilities.",
]


def body_vi():
    b = []

    b.append(h4("21.9 Nguồn điện", "21.9 Power"))
    b.append(fig(8, FB.fig_f218()))
    b.append(h4("21.9.1 Nguồn", "21.9.1 Source"))
    b.append(p("Lập kế hoạch địa điểm nên bao gồm việc phân tích các lựa chọn "
               "nguồn điện như mua từ công ty điện lực, mua từ bên thứ ba, tự "
               "phát điện, và nguồn lai (kết hợp của nhiều nguồn). Nên phân "
               "tích từng lựa chọn theo chi phí, tính sẵn sàng, công suất và "
               "lịch sử vận hành."))
    b.append(p("Cũng nên phân tích địa điểm để xác định mức độ phơi nhiễm của "
               "nó đối với các nhiễu loạn môi trường (ví dụ: giông bão, lốc "
               "xoáy, động đất, bão lớn và độ ẩm). Thiết kế lắp đặt điện (EI) "
               "nên bao gồm các đặc tính thiết kế cần thiết để xử lý những "
               "điều kiện này khi cần, nhằm đạt được mức sẵn sàng phù hợp. Các "
               "lựa chọn ví dụ gồm cột thép hay cột gỗ, hệ thống đối trọng "
               "(counterpoise) cho mọi đường dây trên không, đường dây ngầm "
               "thay vì đường dây trên không, và các đường dây song song đi "
               "theo một tuyến vật lý khác."))
    b.append(p("Cấu hình phân phối điện (ví dụ: dạng vòng, song song kép hoặc "
               "hình sao) phải phù hợp với mức sẵn sàng mong muốn và tương "
               "thích với thiết kế của các trạm biến áp phục vụ quy trình. "
               "Cấu hình của các trạm phân phối — về số lượng, vị trí và công "
               "suất — nên tương thích với sự phân phối của quy trình để giảm "
               "thiểu các hỏng hóc quy trình do nguyên nhân chung, chẳng hạn "
               "một trạm biến áp bị mất làm dừng nhiều cơ sở quy trình. Mức "
               "điện áp phải tương thích với điện áp yêu cầu của các tải điện "
               "trong quy trình (ví dụ: động cơ ba pha/480 volts AC, động cơ "
               "một pha/120 volt AC, điện áp đầu vào của nguồn cấp cho các "
               "thiết bị PE/120 volt AC)."))
    b.append(p("Đo lường phân phối điện là một đặc điểm then chốt của mọi "
               "nguồn điện mua. Ví dụ: thời gian đáp ứng tám chu kỳ (eight-"
               "cycle) để chuyển từ một nguồn điện sang nguồn khác. Công nghệ "
               "đo lường là gì (ví dụ: sóng mang trên đường dây điện, cáp "
               "quang, không dây)? Cần giao tiếp gì với hệ thống đo lường của "
               "nhà máy?"))
    b.append(p("Việc đo lường được cung cấp có tương thích với các đặc tính "
               "tự động hóa mong muốn của quy trình không? Ví dụ, quy trình "
               "có chịu được giảm áp kéo dài (brownouts) và sụt áp (voltage "
               "dips) không? Có nên trang bị cho các tải như động cơ bơm bảo "
               "vệ dưới áp có thời gian trễ để cho phép khởi động tự động sau "
               "một lần sụt áp không? Nhà cung cấp điện mua dùng những giá trị "
               "định lượng nào cho các hiện tượng như sụt áp, xung điện áp và "
               "giảm áp kéo dài? Điều đó ảnh hưởng thế nào đến công suất trạm "
               "biến áp? Điều đó ảnh hưởng thế nào đến quy trình?"))
    b.append(p("Một quy trình có thể tạo ra các tải đỉnh lớn trên hệ thống "
               "điện mua. Điều này có tác dụng gì? Ví dụ, quy trình có thể có "
               "một động cơ lớn (ví dụ: lớn hơn 0.1500 HP) khởi động hằng "
               "tuần. Năng lượng cần để khởi động động cơ sẽ làm giảm điện áp "
               "lưới. Mức điện áp đó có gây nhiễu cho các khách hàng khác "
               "không? Cần thực hiện phân tích này trong giai đoạn tiền lập "
               "kế hoạch để chọn đúng nguồn điện công ty điện lực."))
    b.append(p("Lưu ý rằng hợp đồng thỏa thuận với nhà cung cấp điện có thể "
               "quy định công suất tối đa mà chủ sở hữu hoặc người dùng có "
               "thể đặt lên hệ thống điện của công ty điện lực. Dù sao đi "
               "nữa, giá trị này nên được xác định trước khi thiết kế EI."))
    b.append(p("Hệ thống điện cho hầu hết các quy trình tự động hóa dùng PE "
               "cần có khả năng duy trì điện cho một số phần của hệ thống "
               "điều khiển trong một khoảng thời gian xác định khi mất điện "
               "lưới. Các tải điển hình cần tính năng này gồm:"))
    b.append(ul([
        "Bộ giải logic PE như bộ điều khiển logic lập trình được (PLC) và bộ "
        "điều khiển hệ thống điều khiển phân tán (DCS).",
        "Đầu vào cảm biến như công tắc lưu lượng, áp suất, nhiệt độ và vị trí.",
        "Đầu ra chẩn đoán như đèn báo, báo động và màn hình/bàn phím của người "
        "vận hành.",
    ]))
    b.append(p("Điện này cần một nguồn thay thế — ví dụ, máy phát điện chạy "
               "nhiên liệu hoặc UPS — có tốc độ đáp ứng và công suất cần thiết "
               "để thực hiện chức năng của nó."))

    b.append(h4("21.9.2 Chất lượng điện năng", "21.9.2 Power Quality"))
    b.append(p("Chất lượng điện năng là khái niệm cấp điện cho thiết bị và "
               "linh kiện theo cách phù hợp với vận hành an toàn, tin cậy và "
               "đúng chức năng của chúng. Khái niệm này đòi hỏi giám sát và, "
               "nếu mua điện, các đặc tả quy định rõ mức độ bất thường được "
               "phép."))

    b.append(h4("21.9.2.1 Định nghĩa về điện năng bất thường",
                "21.9.2.1 Definitions of Abnormal Power"))
    b.append(p("<b>Sụt áp (Sag)</b> – Còn gọi là dip, là sự giảm điện áp RMS "
               "ở tần số công suất trong thời gian từ nửa chu kỳ đến vài giây."))
    b.append(p("<b>Tăng áp (Swell)</b> – Sự tăng điện áp RMS ở tần số công "
               "suất trong thời gian từ nửa chu kỳ đến 1 phút."))
    b.append(p("<b>Mất điện (Outage)</b> – Mất hoàn toàn điện trong một khoảng "
               "thời gian, còn gọi là blackout."))
    b.append(p("<b>Xung điện áp, quá trình tức thời hoặc điện áp đột biến "
               "(Impulse, Transient, or Surge)</b> – Nhiễu loạn dưới một chu "
               "kỳ; sự gián đoạn sắc nét, ngắn ngủi của dạng sóng ở một trong "
               "hai cực tính, có thể cộng vào hoặc trừ đi dạng sóng danh định."))
    b.append(p("<b>Quá trình tức thời dao động hoặc sóng vòng (Oscillatory "
               "Transient Or Ring Wave)</b> – Nhiễu loạn dưới một chu kỳ có "
               "dao động hoặc có dạng như một sóng sin suy giảm."))
    b.append(p("<b>Vết khuyết (Notch)</b> – Nhiễu loạn do đóng cắt hoặc nhiễu "
               "loạn khác của điện áp công suất bình thường, kéo dài chưa tới "
               "nửa chu kỳ. Ban đầu nó ngược cực tính với dạng sóng bình "
               "thường, tạo thành một vết khuyết."))
    b.append(p("<b>Nhiễu (Noise)</b> – Thành phần tín hiệu điện không mong "
               "muốn được chồng lên hoặc điều chế lên tín hiệu mong muốn."))
    b.append(p("<b>Sóng hài (Harmonics)</b> – Các tần số có thể tồn tại trên "
               "đường dây điện và là bội số (ví dụ: 120, 180, 240, 300) của "
               "tần số cơ bản (60 Hz tại Hoa Kỳ)."))

    b.append(h4("21.9.2.2 Đặc tính sóng hài",
                "21.9.2.2 Harmonic characteristics"))
    b.append(p("Các thiết bị điện công suất phi tuyến gây ra sóng hài. Phép "
               "đo là độ méo hài tổng (total harmonic distortion — THD), và "
               "có cả THD của điện áp lẫn của dòng điện. Tỷ lệ này là phần "
               "trăm của giá trị RMS cơ bản (đầu vào đường dây) so với giá "
               "trị RMS của dòng điện hoặc điện áp hài."))
    b.append(p("Sóng hài bội ba (triplen harmonics) là các bội lẻ của sóng hài "
               "bậc ba. Những sóng hài này cộng dồn khi kết hợp với nhau."))

    b.append(h4("21.9.2.3 Các vấn đề do sóng hài gây ra",
                "21.9.2.3 Problems Caused by Harmonics"))
    b.append(ul([
        "Quá nhiệt tại dây trung tính.",
        "Quá nhiệt tại máy biến áp.",
        "Quá nhiệt tại bảng điện.",
        "Cầu chì hoặc cầu dao bị ngắt sớm.",
        "Chất lượng điện kém dẫn đến sai sót dữ liệu và thiết bị hoạt động "
        "sai.",
        "Điều kiện cộng hưởng trong hệ thống điện dẫn đến các quá điện áp "
        "tức thời lớn.",
    ]))

    b.append(h4("21.10 Hệ thống cấp điện liên tục (UPS)",
                "21.10 Uninterruptible Power Systems (UPS)"))
    b.append(p("UPS có nhiều dạng, hình thức và kích cỡ tùy theo:"))
    b.append(ul([
        "Công suất yêu cầu.",
        "Thời gian duy trì công suất yêu cầu.",
        "Thời gian chuyển đổi.",
        "Chất lượng điện năng.",
        "Chi phí.",
    ]))
    b.append(p("UPS có thể là ngoại tuyến, trực tuyến, hoặc ở một sắp xếp "
               "khác."))

    b.append(h4("21.10.1 UPS ngoại tuyến", "21.10.1 Offline UPS"))
    b.append(fig(9, FB.fig_f219()))
    b.append(p("Hình 21-9 là sơ đồ khối của một UPS ngoại tuyến."))
    b.append(p("UPS ngoại tuyến còn được gọi là UPS dự phòng hoặc UPS chuyển "
               "giao thuận (forward transferring). Thời gian chuyển mạch của "
               "nó là khoảng 4 ms. Nhìn chung điều này không gây vấn đề với "
               "các nguồn chuyển mạch (switch mode power supplies), vì chúng "
               "có đủ khả năng vượt qua thời gian chuyển mạch. Tuy nhiên, bạn "
               "phải kiểm tra khả năng duy trì điện áp trong thời gian chuyển "
               "mạch của các nguồn tuyến tính; hầu hết các nguồn tuyến tính "
               "công nghiệp sẽ không gặp nhiều vấn đề trừ khi bị tải nặng. "
               "Bộ lọc/TVSS phải có trong đường dẫn dẫn điện, vì trong điều "
               "kiện vận hành bình thường có một đường dẫn trực tiếp từ lưới "
               "đến tải."))
    b.append(p("Một cần nhắc khác là dạng sóng đầu ra. Nhiều UPS ngoại tuyến "
               "hoặc dự phòng rẻ hơn phát ra sóng vuông ở khoảng 90V (có giá "
               "trị RMS là 120V); sóng này sinh ra nhiễu đáng kể và bạn phải "
               "xem xét yếu tố chất lượng điện năng. Nhìn chung, tốt nhất là "
               "tránh đầu ra sóng vuông. Trên đường đi tới sóng sin đầy đủ là "
               "đầu ra dạng bậc (stepped), cho phép tải tích hợp (làm mịn) "
               "thành một sóng sin giả (quasi sine wave). Các thiết bị đắt "
               "hơn sẽ cho đầu ra sóng sin thật (true sine wave)."))

    b.append(h4("21.10.2 UPS trực tuyến", "21.10.2 Online UPS"))
    b.append(p("UPS trực tuyến nói chung là nguồn cấp cho quy trình mọi lúc. "
               "Có các loại quay (dùng bánh đà và máy phát/động cơ) và cũng "
               "có các loại chất rắn (solid-state). Sơ đồ khối của loại chất "
               "rắn được minh họa trong Hình 21-10. Lưu ý rằng đây là giải "
               "pháp đắt tiền, nhưng bảo đảm chất lượng điện năng, chuyển đổi "
               "dưới một chu kỳ và (nếu là dạng chất rắn) không có bộ phận "
               "chuyển động."))
    b.append(p("Sơ đồ cho thấy đường điện đi từ đầu vào qua cầu dao, bộ chỉnh "
               "lưu/bộ sạc ắc quy, bộ nghịch lưu, công tắc tĩnh và một cầu "
               "dao khác tới tải, với ắc quy đặt trên liên kết một chiều. "
               "Đường vòng qua (bypass) dùng nguồn dự phòng (reserve power) "
               "đi qua công tắc bảo trì (maintenance switch) rồi nối vào phía "
               "sau công tắc tĩnh, cho phép bảo trì mà không làm gián đoạn "
               "tải."))
    b.append(fig(10, FB.fig_f2110()))

    b.append(h4("21.11 Chi tiết lắp đặt điện",
                "21.11 Electrical Installation Details"))
    b.append(p("Có vô số chi tiết lắp đặt cần thiết cho mọi EI. Lập kế hoạch "
               "trước khi lắp đặt, sơ đồ dòng quy trình và các điểm điều "
               "khiển, cũng chính là tài liệu, là những điều kiện bắt buộc. "
               "Có nhiều yêu cầu khác nhau và phần còn lại của chương này chỉ "
               "đề cập đến một số yêu cầu điện chính. NEC và CEC quy định "
               "nhiều yêu cầu về dây dẫn phải đáp ứng cho từng ứng dụng cụ "
               "thể, gồm khả năng và kích thước của dẫn, kích thước ống dẫn, "
               "phân loại vỏ bọc, cũng như đặc tính và kích thước của thiết "
               "bị bảo vệ."))

    b.append(h4("21.11.1 Dòng tải tối đa (Ampacity)",
                "21.11.1 Ampacity"))
    b.append(p("NEC (2005) Section 310 Conductors for General Wiring định "
               "nghĩa và quy định khả năng mang dòng của dẫn, cách nhận dạng "
               "dẫn, và sự giảm định mức cần thiết cho các điều kiện cụ thể; "
               "trong khi Annex C quy định có bao nhiêu dẫn với kích thước "
               "nào có thể lắp vừa vào ống dẫn hoặc máng dẫn có kích thước "
               "xác định."))

    b.append(h4("21.11.2 Vỏ bọc", "21.11.2 Enclosures"))
    b.append(p("Cần có vỏ bọc vì nhiều lý do, trong đó có việc bảo vệ người "
               "ở gần thiết bị điện có thể gây nguy hiểm."))
    b.append(p("Cần có vỏ bọc trong khu vực nguy hiểm để bảo vệ khu vực khỏi "
               "thiết bị. Ở những khu vực đó, vỏ bọc của thiết bị có thể là "
               "loại chống nổ (explosion proof). Điều này có nghĩa là ngay cả "
               "khi xảy ra nổ bên trong tủ, tủ đủ bền và các cổng thông ra "
               "bên ngoài có đủ chiều dài làm mát để đám cháy trong tủ không "
               "thể làm cháy khí quyển bên ngoài tủ. Một cách dùng khác là tủ "
               "thổi sạch (purge cabinet), trong đó tủ được cấp áp (thường "
               "bằng khí không gây cháy như nitơ), ngăn không cho đám cháy "
               "xảy ra ngay từ đầu."))
    b.append(p("Vỏ bọc bảo vệ thiết bị và con người. Xem trang web của Hiệp "
               "hội Nhà sản xuất Điện Quốc gia (NEMA) tại http://www.nema.com "
               "để có danh sách các đặc tả vỏ bọc tiêu chuẩn."))
    b.append(p("Vỏ bọc được xếp hạng theo khả năng bảo vệ. Tất cả đều bảo vệ "
               "chống tiếp xúc ngẫu nhiên với thiết bị bên trong (đến "
               "1000V). Sau đó chúng được xếp hạng theo khả năng chịu các "
               "điều kiện môi trường như trong nhà, ngoài trời, ăn mòn hoặc "
               "chống nổ. IEC 60529 đưa ra một bộ đặc tả được dùng ở châu Âu "
               "và các nước khác, trong khi ở Bắc Mỹ NEMA có một bộ tiêu "
               "chuẩn riêng. Xin lưu ý rằng hai bộ đặc tả này không có sự "
               "tương quan trực tiếp. Tuy nhiên, nói chung càng có nhiều lớp "
               "bảo vệ thì chi phí vỏ bọc càng cao."))
    b.append(p("Một trong những loại phổ biến nhất trong lĩnh vực tự động hóa "
               "là NEMA Type 4. Loại này được xếp hạng dùng trong nhà và "
               "ngoài trời; bảo vệ chống bụi, bẩn và nước; thậm chí chịu được "
               "băng đóng bên ngoài. Type 4X cung cấp tất cả các bảo vệ nêu "
               "trên, ngoài ra còn bảo vệ chống lại tác nhân ăn mòn. Type 6P "
               "có mọi bảo vệ của 4X và còn có thể được ngâm trong nước. Types 7, 8 "
               "và 9 dùng cho các vị trí nguy hiểm trong nhà, và mã loại xác "
               "định lớp vật liệu. Type 10 dùng cho khí mê-tan (trong hầm "
               "mỏ)."))

    b.append(h4("21.11.3 Bảo vệ", "21.11.3 Protection"))
    b.append(p("Trong trường hợp này, thuật ngữ thiết bị bảo vệ chỉ các thiết "
               "bị như cầu dao, cầu chì và bộ ngắt dòng rò (ground fault "
               "current interrupters — GFCI)."))

    b.append(h4("21.11.3.1 Cầu chì", "21.11.3.1 Fuses"))
    b.append(p("Cầu chì là thiết bị bảo vệ quá dòng dùng một lần. Phần tử "
               "hoạt động sẽ chảy ra khi có dòng quá lớn đi qua. Có loại một "
               "phần tử (quick blow) và loại hai phần tử (slo-blo)."))
    b.append(p("Cầu chì có nhiều dạng và có bốn thông số định mức: (1) điện "
               "áp, (2) dòng điện, (3) khả năng cắt dòng — AC Short Circuit "
               "[AIR] — rating, và (4) định mức tức thời. Lưu ý rằng cầu chì "
               "dạng hộp (cartridge) có dòng định mức trên một giá trị nhất "
               "định không thể dùng đầu tròn mà phải dùng cánh tiếp xúc "
               "(blades) cho các tiếp điểm."))

    b.append(h4("21.11.3.2 Tính năng từ chối cầu chì",
                "21.11.3.2 Fuse Rejection Feature"))
    b.append(p("Tính năng từ chối cầu chì được dùng trên cầu chì để cầu chì có "
               "định mức AIR thấp hơn không thể lắp thay thế vật lý cho cầu "
               "chì có định mức cao hơn. Bảng 21-3 cho biết chiều dài từ chối "
               "tương ứng."))
    b.append(T.fuse_rejection_lengths("vi"))

    b.append(h4("2.11.3.3 Cầu dao (Circuit Breakers)",
                "2.11.3.3 Circuit Breakers"))
    b.append(p("Cầu dao thường thuộc một trong hai loại: kiểu lưỡng kim "
               "(bimetallic) hoặc kiểu từ tính (magnetic)."))
    b.append(p("Loại lưỡng kim dùng một thanh lưỡng kim (hai kim loại có hệ số "
               "giãn nở nhiệt khác nhau được liên kết với nhau) để nhả hoặc "
               "gây ra việc ngắt cầu dao. Loại lưỡng kim có độ lặp lại khá "
               "(so với các loại khác), nhưng phải tính đến nhiệt độ môi "
               "trường vì nhiệt độ cao làm giảm điểm ngắt. "))
    b.append(p("Loại từ tính được dùng trong công nghiệp và dùng chính dòng "
               "của đường dây để kéo vào và mở ngắt đường dây bị quá dòng. "
               "Trong một số trường hợp, điểm ngắt của chúng có thể được "
               "điều chỉnh."))

    b.append(h4("2.11.3.4 GFCI", "2.11.3.4 GFCI"))
    b.append(p("Thiết bị GFCI so sánh dòng điện trong dây pha và dây trung "
               "tính. Bất kỳ sự mất cân bằng nào cũng có nghĩa là dòng điện đã "
               "tìm thấy một đường về khác, và ở định mức ngắt của GFCI, "
               "thiết bị sẽ mở mạch, ngăn ngừa khả năng bị điện giật."))
    b.append(p("Những thiết bị này nên được bố trí trong hệ thống điều khiển "
               "công nghiệp ở bất cứ nơi nào có nước cạnh điện. Chúng thường "
               "được dùng ở nơi tồn tại các đường dẫn dòng rất nhỏ (so với "
               "một sự cố) xuống đất nhằm ngăn ngừa điện giật."))
    b.append(p("Loại dùng trong nhà ở thông thường ngắt ở mức mất cân bằng "
               "4 mA; loại công nghiệp ngắt ở khoảng 10 mA hoặc, nếu có thể "
               "điều chỉnh, nằm trong phạm vi của chúng."))

    b.append(h4("21.12 Tài liệu tham khảo", "21.12 References"))
    b.append(p("Tài liệu tham khảo được nhóm thành bốn danh sách: ISA, IEEE, "
               "National Fire Protection Association và các nguồn khác."))
    b.append(p("<b>ISA</b>"))
    b.append(refs(REFS_ISA_VI))
    b.append(p("<b>IEEE</b>"))
    b.append(refs(REFS_IEEE_VI))
    b.append(p("<b>National Fire Protection Association</b>"))
    b.append(refs(REFS_NFPA_VI))
    b.append(p("<b>Khác</b>"))
    b.append(refs(REFS_OTHER_VI))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("21.9 Power"))
    b.append(fig(8, FB.fig_f218()))
    b.append(h4("21.9.1 Source"))
    b.append(p("Site planning should include an analysis of power source "
               "options such as utility purchased, third-party purchased, "
               "self-generated, and hybrid (a combination of sources). Each "
               "option should be analyzed in a way that considers cost, "
               "availability, capacity, and operating history."))
    b.append(p("The site should also be analyzed to define its exposure to "
               "environmental disturbances (e.g., thunderstorms, tornadoes, "
               "earthquakes, hurricanes, and humidity). The EI should include "
               "the necessary design features to address these conditions, "
               "as needed, to achieve the appropriate availability. Options "
               "include, for example, steel versus wood poles, a counterpoise "
               "system for all overhead lines, underground lines instead of "
               "overhead lines, and parallel lines using a different physical "
               "routing."))
    b.append(p("The electrical distribution configuration (e.g., ring, dual "
               "parallel, or star) shall be suitable for the desired "
               "availability and be compatible with the design of the "
               "substations that service the process. The distribution "
               "substation configuration—their number, location, and "
               "capacity—should be compatible with the process distribution "
               "to minimize common-cause process failures, such as one "
               "substation loss shutting down multiple process facilities. "
               "Electrical power voltage levels shall be compatible with the "
               "voltage required for the process electrical loads (e.g., "
               "three-phase motors/480 volts AC, single-phase motors/120 volt "
               "AC, PE device(s) power supply(s) input voltage/120 volt AC)."))
    b.append(p("Electrical distribution metering is a key characteristic of "
               "any purchased power. For example, eight-cycle response time "
               "to transfer from one power source to another. What is the "
               "metering technology (e.g., carrier frequency on power lines, "
               "fiber optics, wireless)? What interface is required to the "
               "plant metering?"))
    b.append(p("Is the metering provided compatible with the desired "
               "automation characteristics of the process? For example, will "
               "the process be able to withstand brownouts and voltage dips? "
               "Should process loads, such as pump motors, be provided with "
               "time-delay under-voltage protection to allow automatic start "
               "up after a voltage dip? What are the quantitative values used "
               "by the purchased power supplier for such things as voltage "
               "dips, voltage spikes, and brownouts? What impact will this "
               "have on the substation capacity? What impact will it have on "
               "the process?"))
    b.append(p("A process may place heavy peak loads on the purchased power "
               "system. What effect does this have? For instance, the process "
               "may have a large motor (e.g., greater than 0.1500 HP) that "
               "starts up weekly. Energy needed to start the motor will lower "
               "the utility voltage. Will this level interfere with other "
               "customers? This analysis is required during preplanning to "
               "select the proper electrical power utility source."))
    b.append(p("Note that the contract agreed upon with the power supplier "
               "may stipulate maximum power demands the owner or user can "
               "place on the utility’s power system. In any event, this value "
               "should be defined before EI design."))
    b.append(p("Electrical power systems for most PE automated processes "
               "require the ability to maintain power on portions of the "
               "control system for a fixed time during loss of utility power. "
               "Typical loads requiring this feature include:"))
    b.append(ul([
        "PE logic solvers such as programmable logic controllers (PLCs) and "
        "distributed control system controllers.",
        "Sensor inputs such as flow, pressure, temperature, and position "
        "switches.",
        "Diagnostic outputs such as indicating lights, alarms, and operator "
        "displays/keyboards.",
    ]))
    b.append(p("This power requires an alternative power source—for example, "
               "a fuel-powered electrical power generator or UPS—with the "
               "necessary speed of response and capacity to perform its "
               "function."))

    b.append(h4("21.9.2 Power Quality"))
    b.append(p("Power quality is a concept of powering equipment and devices "
               "in a manner suitable for the safe, reliable, and functional "
               "operation of that equipment. It requires monitoring and, if "
               "purchased, specifications that detail the amount of "
               "abnormality allowed."))

    b.append(h4("21.9.2.1 Definitions of Abnormal Power"))
    b.append(p("<b>Sag</b> – Also known as a dip, a sag is a reduction in RMS "
               "voltage at power frequency for a duration of a half-cycle to "
               "a few seconds."))
    b.append(p("<b>Swell</b> – An increase in RMS voltage at the power "
               "frequency from a half-cycle to 1 minute."))
    b.append(p("<b>Outage</b> – A complete loss of power for a period of time, "
               "also known as a blackout."))
    b.append(p("<b>Impulse, Transient, or Surge</b> – A subcycle disturbance; "
               "a sharp, brief discontinuity of the waveform of either "
               "polarity that may be additive or subtractive to the nominal "
               "waveform."))
    b.append(p("<b>Oscillatory Transient Or Ring Wave</b> – A subcycle "
               "disturbance that rings or has the appearance of a decaying "
               "sine wave."))
    b.append(p("<b>Notch</b> – A switching or other disturbance of the normal "
               "power voltage lasting less than a half-cycle. Initially "
               "opposite in polarity to the normal waveform creating a "
               "notch."))
    b.append(p("<b>Noise</b> – Unwanted electrical signal component either "
               "superimposed upon or modulated onto the desired signal."))
    b.append(p("<b>Harmonics</b> – Frequencies that may exist on a power line "
               "that are multiples (e.g., 120, 180, 240, 300) of the "
               "fundamental frequency (60 Hz in the U.S.)"))

    b.append(h4("21.9.2.2 Harmonic characteristics"))
    b.append(p("Nonlinear power devices cause harmonics. The measurement is "
               "total harmonic distortion (THD), and there are both voltage "
               "and current THDs. The ratio is the percent of the fundamental "
               "(line input) RMS value to the RMS value of the harmonic "
               "current or voltage."))
    b.append(p("Triplen harmonics are odd multiples of the third harmonic. "
               "These harmonics add when combined."))

    b.append(h4("21.9.2.3 Problems Caused by Harmonics"))
    b.append(ul([
        "Overheating of neutral.",
        "Overheating of transformers.",
        "Overheating of panel boards.",
        "Premature fuse or circuit breaker blowing.",
        "Poor power quality leading to data error and equipment malfunction.",
        "Resonant conditions in power system leading to large voltage "
        "transients.",
    ]))

    b.append(h4("21.10 Uninterruptible Power Systems (UPS)"))
    b.append(p("UPS come in many shapes forms and sizes depending upon:"))
    b.append(ul([
        "Power required.",
        "Duration of power required.",
        "Switchover time.",
        "Power quality.",
        "Costs.",
    ]))
    b.append(p("UPS can be offline, online, or in another arrangement."))

    b.append(h4("21.10.1 Offline UPS"))
    b.append(fig(9, FB.fig_f219()))
    b.append(p("Figure 21-9 is a block diagram of an offline UPS."))
    b.append(p("The offline UPS is also called a standby or forward "
               "transferring UPS. It has a switching time of about 4 ms. This "
               "is generally not a problem with switch mode power supplies, "
               "because they have sufficient capacity to ride through the "
               "switching time. However, you will have to investigate the "
               "ability of linear power supplies to maintain voltage during "
               "the switching time; most industrial linear supplies should "
               "have little problem unless heavily loaded. A filter/TVSS must "
               "be present in the conduction path, because there is a direct "
               "path from line to load under normal operating conditions."))
    b.append(p("One consideration is the output wave shape. Many less "
               "expensive offline or standby UPSs output a square wave at "
               "about 90V (whose RMS value is 120V); it generates considerable "
               "noise, and you must consider the power quality factor. "
               "Generally, it is best to avoid a square wave output. On the "
               "way to a full sine wave, output is the stepped output allowing "
               "the load to integrate (smooth) into a quasi sine wave. More "
               "expensive units will produce a true sine wave output."))

    b.append(h4("21.10.2 Online UPS"))
    b.append(p("An online UPS is generally the supply for the process all the "
               "time. There are rotary models (using flywheels and "
               "motor/generators), and there are solid-state varieties. A "
               "block diagram of the solid-state type is illustrated in Figure "
               "21-10. Note that this is an expensive solution, but one that "
               "ensures power quality, subcycle switchover, and (if solid "
               "state) no moving parts."))
    b.append(p("The diagram shows line input through a circuit breaker, a "
               "rectifier/battery charger, an inverter, a static switch and a "
               "second circuit breaker to the load, with the battery on the "
               "DC link. A bypass path takes reserve power through a "
               "maintenance switch and a circuit breaker that joins downstream "
               "of the static switch, permitting maintenance without "
               "interrupting the load."))
    b.append(fig(10, FB.fig_f2110()))

    b.append(h4("21.11 Electrical Installation Details"))
    b.append(p("There are a myriad of installation details required for any "
               "EI. Pre-installation planning, process flow and control "
               "points, and documentation itself are absolute necessities. "
               "There are many differing requirements, and only some major "
               "electrical requirements are covered in the remainder of this "
               "chapter. The NEC and CEC dictate many of the wiring "
               "requirements that must be met for specific applications, "
               "including conductor capacity and sizing, conduit sizing, "
               "enclosure classifications, and protection characteristics and "
               "sizing."))

    b.append(h4("21.11.1 Ampacity"))
    b.append(p("NEC (2005) Section 310 Conductors for General Wiring defines "
               "and specifies the current carrying ability of conductors, "
               "their identification, and the derating necessary for specific "
               "conditions, while Annex C specifies how many conductors of "
               "which size can fit into conduits or raceways of a specified "
               "size."))

    b.append(h4("21.11.2 Enclosures"))
    b.append(p("Enclosures are required for various reasons, including "
               "protecting a person in the vicinity of electrical equipment "
               "that might prove hazardous."))
    b.append(p("Enclosures are required in hazardous areas to protect the "
               "area from the equipment. In hazardous areas equipment "
               "enclosures may be explosion proof. This means that even if "
               "there is an explosion in the cabinet, the cabinet is of "
               "sufficient strength and the portals to the areas outside the "
               "cabinet are of sufficient cooling length that ignition in the "
               "cabinet will not ignite the atmosphere outside the cabinet. "
               "Another cabinet use is that of a purge cabinet in which the "
               "cabinet is pressurized (usually with a non-incendive gas such "
               "as nitrogen), preventing ignition from taking place in the "
               "first place."))
    b.append(p("Enclosures protect equipment and personnel. See the National "
               "Electrical Manufacturers Association’s (NEMA’s) Web site "
               "(http://www.nema.com) for a list of standard enclosure "
               "specifications."))
    b.append(p("Enclosures are rated by their ability to protect. All provide "
               "protection against accidental exposure to the equipment "
               "inside (up to 1000V). However, they are then rated to "
               "withstand environmental conditions, such as indoors, outdoors, "
               "corrosion, or explosion proof. The IEC 60529 provides a set of "
               "specifications used in Europe and other countries, while in "
               "North America, NEMA has a set of standards. Please note that "
               "there is no direct correlation between the two specifications. "
               "However, in general, the more protections provided, the higher "
               "the cost of the enclosure."))
    b.append(p("One of the most popular types in the automation area is the "
               "NEMA Type 4. It is rated for indoors and outdoors; provides "
               "protection against dust, dirt, and water; and can even "
               "withstand external ice. Type 4X will provide all the above "
               "protections, as well as protect against corrosive agents. Type "
               "6P provides all the protections of 4X and can also be "
               "submerged. Types 7, 8, and 9 are for use in indoor hazardous "
               "locations, and type identifiers specify the class of "
               "materials. Type 10 is for methane gas (mines)."))

    b.append(h4("21.11.3 Protection"))
    b.append(p("In this case, the term protective devices refers to devices "
               "such as circuit breakers, fuses, and ground fault current "
               "interrupters (GFCIs)."))

    b.append(h4("21.11.3.1 Fuses"))
    b.append(p("Fuses are one-time overcurrent protection devices. The active "
               "element melts when excessive current flows through the "
               "element. There are single element types (quick blow) and dual "
               "element types (slo-blo)."))
    b.append(p("Fuses come in many forms and have four ratings: (1) voltage, "
               "(2) amperage, (3) current interrupting—AC Short Circuit [AIR]—"
               "rating, and (4) instantaneous rating. Please note that "
               "cartridge fuses above a certain amperage can no longer have "
               "the round end but must use blades for contacts."))

    b.append(h4("21.11.3.2 Fuse Rejection Feature"))
    b.append(p("The fuse rejection feature is used on fuses so lower AIR "
               "rated fuses cannot be physically substituted for higher rated "
               "ones. Table 21-3 gives the corresponding rejection lengths."))
    b.append(T.fuse_rejection_lengths("en"))

    b.append(h4("2.11.3.3 Circuit Breakers"))
    b.append(p("Circuit breakers are typically one of two types: bimetallic or "
               "magnetic."))
    b.append(p("Bimetallic types use a bimetallic strip (two metals of "
               "different temperature coefficients of expansion bonded "
               "together) to release or otherwise cause the breaker to trip. "
               "The bimetallic types have fair repeatability (relative to the "
               "other types), but ambient temperature must be considered "
               "because it causes lower trip points at higher temperatures."))
    b.append(p("Magnetic types are found in industry and use the line current "
               "to pull in and unseal a line experiencing overcurrent. They "
               "have trips that (in some cases) may be adjusted."))

    b.append(h4("2.11.3.4 GFCI"))
    b.append(p("GFCI devices compare the current in the phase line and the "
               "neutral. Any imbalance means the current has found a different "
               "path to return, and at the trip rating of the GFCI will open "
               "the circuit, preventing possible electric shock."))
    b.append(p("These should be located in an industrial control system "
               "anywhere water is collocated with the power. Typically used "
               "where detection of minute (compared to a fault) current paths "
               "exist to ground to prevent electrical shock."))
    b.append(p("The typical residence type triggers on an imbalance of 4 mA, "
               "the industrial types at about 10 mA or, if adjustable, within "
               "their range."))

    b.append(h4("21.12 References"))
    b.append(p("The references are grouped into four lists: ISA, IEEE, "
               "National Fire Protection Association, and other sources."))
    b.append(p("<b>ISA</b>"))
    b.append(refs(REFS_ISA_EN))
    b.append(p("<b>IEEE</b>"))
    b.append(refs(REFS_IEEE_EN))
    b.append(p("<b>National Fire Protection Association</b>"))
    b.append(refs(REFS_NFPA_EN))
    b.append(p("<b>Other</b>"))
    b.append(refs(REFS_OTHER_EN))
    return "".join(b)
