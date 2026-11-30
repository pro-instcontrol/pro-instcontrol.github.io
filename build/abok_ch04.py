# -*- coding: utf-8 -*-
"""ABOK Unit 4 — Topic 4, Control Valves.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 59-69
(printed pp. 49-59). The nine printed figures are redrawn in abokfig04; the
unnumbered sizing equation and all six references are reproduced in EN and VI.
"""
from abok_common import h2, h3, h4, p, ul, note, refs, eq, fig
import abokfig04 as F

PAGES_SRC = 11
BYLINE = "James Reed · ISA, 2006 (2nd ed.)"
TITLE_EN = "Control valves"
TITLE_VI = "Van điều khiển"

CV_EQ = "C<sub>V</sub> = Q √(G<sub>f</sub> / ΔP)"

REFERENCES = [
    "Borden, Guy, Jr., ed., and P. G. Friedmann, style ed. Control Valves. Practical Guides "
    "for Measurement and Control Series. ISA, 1998.",
    "Hutchinson, J. W. ISA Handbook of Control Valves. Second Edition. ISA, 1976.",
    "ANSI/FCI-70-2-2003. Control Valve Seat Leakage.",
    "ANSI/ISA-75.01.01-2002 (60534-2-1 Mod.). Flow Equations for Sizing Control Valves.",
    "ASME/ANSI-B16.34-1996. Valves Flanged, Threaded and Welding End.",
    "ISA-75.17-1989. Control Valve Aerodynamic Noise Prediction.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> van điều khiển · cơ cấu đóng · chuyển động "
                "tuyến tính · chuyển động quay · van bi đoạn · van bướm · van đĩa lệch · "
                "dẫn hướng bằng chốt · dẫn hướng bằng lồng · CV · vena contracta · đông rỗng · "
                "bay hơi · chảy nghẽn · độ phạm vi · cấp độ rò · đặc tính vốn có · phần trăm "
                "bằng nhau · cơ cấu chấp hành · bộ định vị · vùng chết")
    return ("<b>Key terms in this unit.</b> control valve · closure member · linear motion · "
            "rotary motion · segmental ball · butterfly · eccentric disc · post-guided · "
            "cage-guided · CV · vena contracta · cavitation · flashing · choked flow · "
            "rangeability · leakage class · inherent characteristic · equal percentage · "
            "actuator · positioner · deadband")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> PDF trang 59 mang số in 49, nên trang in = "
                "trang PDF − 10 trong toàn đơn vị. Trang in 60 không có trong tệp: sau trang in "
                "59 là trang in 61, nơi bắt đầu Chủ đề 5. Hình 4-1 và 4-2 mang nguồn "
                "Masoneilan/Dresser, kèm ghi chú in hoa “LINE FLANGES ANCHOR PUSH-IN LINER”; "
                "Hình 4-8 và 4-9 mang nguồn Norriseal với dòng “SERIES 127 DIRECT ACTING” và "
                "“SERIES 137 REVERSE ACTING”. Hình 4-3 in góc “50o” bằng chữ o. Chỗ thiếu dấu "
                "phẩy trong “Classes I, II, III IV, V, and VI” và cách viết “ANSI/FCI 70-2” "
                "trong thân so với “ANSI/FCI-70-2-2003” trong danh mục tiêu chuẩn được giữ "
                "nguyên. Phương trình tính CV trên trang in 53 không có số hiệu; các con số "
                "in — 1/3, 40 vật liệu, các Class 150 đến 4500, 600°F đến 800°F, 35%, 75%, "
                "0.5%, 0.45 ml, 50 psi và van 2 inch — đều được giữ.")
        return ("<b>Source quirks.</b> PDF p. 59 carries printed p. 49, so printed page = "
                "PDF page − 10 throughout this unit. Printed p. 60 is absent: printed p. 59 "
                "is followed by printed p. 61, where Topic 5 begins. Figures 4-1 and 4-2 carry "
                "the Masoneilan/Dresser credit and the all-caps note “LINE FLANGES ANCHOR "
                "PUSH-IN LINER”; Figures 4-8 and 4-9 carry Norriseal credits with the model "
                "lines “SERIES 127 DIRECT ACTING” and “SERIES 137 REVERSE ACTING.” Figure 4-3 "
                "prints its angle as “50o.” The missing comma in “Classes I, II, III IV, V, and "
                "VI” and the difference between “ANSI/FCI 70-2” in the body and "
                "“ANSI/FCI-70-2-2003” in the reference list are retained. The CV equation on "
                "printed p. 53 is unnumbered. All printed numbers are kept: one-third, 40 "
                "materials, Classes 150 through 4500, 600°F to 800°F, 35%, 75%, 0.5%, "
                "0.45 ml, 50 psi and a 2-inch valve.")


def body_vi():
    b = [h2("4 — " + TITLE_VI, "4 — " + TITLE_EN)]
    b.append(h3("Chủ đề 4 — Van điều khiển", "Topic 4 — Control Valves"))
    b.append(p("<i>Tác giả: James Reed.</i>"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul(["Loại van", "Tiêu chuẩn và quy phạm", "Lựa chọn van",
                 "Vận hành", "Cơ cấu chấp hành và phụ kiện"]))

    b.append(h4("4.1 Giới thiệu", "4.1 Introduction"))
    b.append(p("Van điều khiển là thiết bị được cơ cấu chấp hành hóa, làm thay đổi lưu lượng "
               "chất lưu trong hệ thống điều khiển quy trình. Van được nối với cơ cấu chấp hành "
               "có khả năng thay đổi vị trí của cơ cấu đóng theo tín hiệu từ hệ điều khiển."))
    b.append(p("Van điều khiển dùng để điều khiển các tính chất như áp suất thượng lưu, áp suất "
               "hạ lưu, lưu lượng hoặc mức chất lỏng. Van đáp ứng bộ điều khiển đo và so sánh "
               "một trong các tính chất đó với giá trị đặt; tín hiệu từ bộ điều khiển tới van "
               "thay đổi để giữ tính chất ở giá trị đặt. Về chức năng, van điều khiển có thể xem "
               "như một lỗ tiết lưu có thể điều khiển."))
    b.append(p("Cơ cấu chấp hành định vị cơ cấu đóng bên trong thân van phù hợp với tín hiệu "
               "điều khiển. Cơ cấu đóng, thường gọi là nút hoặc đĩa, tạo ra diện tích dòng chảy "
               "cùng với bệ đỡ hoặc lồng dẫn hướng, từ đó làm đổi lưu lượng."))

    b.append(h4("4.2 Loại van", "4.2 Valve Types"))
    b.append(p("Van điều khiển có hai kiểu cơ bản: chuyển động tuyến tính và chuyển động quay. "
               "Thân van tuyến tính dịch lên xuống; trục van quay mà không dịch tuyến tính. Van "
               "cầu là ví dụ điển hình của van tuyến tính; van bi và van bướm đều là van quay. "
               "Van tuyến tính thường dùng cho nhiệm vụ khắc nghiệt hơn, còn van quay thường "
               "dùng cho dịch vụ trung bình đến nhẹ ở kích thước trên 2 inch. Ở cùng cỡ đường "
               "ống, van quay nhỏ và nhẹ hơn, đồng thời rẻ hơn, nhất là khi cỡ đường ống tăng."))
    b.append(p("Van bi dùng làm van điều khiển thường được sửa đổi để cải thiện hiệu năng. Thay "
               "vì hình cầu đầy đủ, nó thường có đoạn cầu một phần ba, giúp giảm diện tích tiếp "
               "xúc với gioăng nên giảm ma sát và định vị chính xác hơn. Mép trước của đoạn cầu "
               "có thể có rãnh chữ V để cải thiện đặc tính điều khiển. Vật liệu trang bị bên "
               "trong của van bi nói chung là thép không gỉ 300 series."))
    b.append(fig(1, F.fig_f401()))
    b.append(p("Van bướm dùng làm van điều khiển có thể có đĩa hơi cong hình chữ S để giảm mô "
               "men do dòng chảy tác động lên đĩa, cho phép định vị chính xác hơn. Vật liệu "
               "bên trong của van bướm có thể là đồng, gang dẻo hoặc thép không gỉ 300 series."))
    b.append(fig(2, F.fig_f402()))
    b.append(p("Một van quay khác là van đĩa lệch, có cơ cấu đóng hình nấm và gắn hơi lệch so "
               "với trục. Cách bố trí này cho điều khiển tốt và đóng kín chặt, vì độ lệch tạo "
               "đòn bẩy ép mặt đĩa vào bệ đỡ. Ưu điểm của van đĩa lệch là đóng kín mà không cần "
               "gioăng đàn hồi như van bi hay van bướm. Vật liệu bên trong thường là thép không "
               "gỉ 300 series, có thể phủ stellite chống mài mòn."))
    b.append(fig(3, F.fig_f403()))
    b.append(p("Van điều khiển chuyển động tuyến tính có hai kiểu thường gặp: dẫn hướng bằng "
               "chốt và dẫn hướng bằng lồng. Ở van dẫn hướng bằng chốt, cơ cấu đóng được dẫn "
               "bởi bạc trong nắp van; cơ cấu này thường không cân bằng bằng áp suất, nên sụt "
               "áp chất lỏng tác động lên nó có thể tạo lực lớn. Kiểu này rất phù hợp với bùn "
               "và chất lỏng có hạt rắn, vì vùng dẫn hướng nằm ngoài dòng chảy chính, giảm khả "
               "năng rắn lọt vào khớp dẫn. Vật liệu thường là thép không gỉ 400 hoặc 300 series "
               "hoặc 17-4PH."))
    b.append(p("Van dẫn hướng bằng lồng có lồng hình trụ giữa thân và nắp, với vòng bệ đỡ bên "
               "dưới lồng. Chồng lồng và vòng bệ được làm kín bằng gioăng mềm ở hai đầu. Lồng "
               "dẫn hướng cơ cấu đóng, còn gọi là nút van. Nút thường được cân bằng áp suất nhờ "
               "gioăng động giữa nút và lồng; các lỗ dẫn qua nút triệt tiêu chênh lệch áp suất "
               "và lực do áp suất gây ra. Vật liệu thường là thép không gỉ 400 hoặc 300 series "
               "hoặc 17-4PH, đôi khi tôi nitơ hoặc phủ stellite."))
    b.append(fig(4, F.fig_f404()))
    b.append(fig(5, F.fig_f405()))
    b.append(p("Cơ cấu đóng nối với cơ cấu chấp hành bằng thân (stem) ở van tuyến tính hoặc trục "
               "(shaft) ở van quay, dẫn từ bên trong thân van ra ngoài. Áp suất chất lỏng được "
               "làm kín bằng hộp đệm gồm buồng hình trụ có bạc dẫn hướng, lò xo đệm hoặc cơ cấu "
               "tạo lực nén đàn hồi khác, nhiều vòng đệm và nắp ép đệm. Các vòng đệm cần được "
               "nén để kín; áp suất chất lỏng thường tạo đủ lực nén, nhưng vòng đệm mất một phần "
               "thể tích làm giảm chiều cao chồng. Lò xo đệm bù sự thay đổi thể tích đó và tạo "
               "lực ban đầu đủ kín khi mới tăng áp."))

    b.append(h4("4.3 Tiêu chuẩn và quy phạm", "4.3 Standards and Codes"))
    b.append(p("Van điều khiển là bình áp lực và phải đáp ứng một quy phạm ngành như "
               "ASME/ANSI B16.34 - 1996 - Valves Flanged, Threaded, and Welding End. Quy phạm "
               "này đưa ra tính toán chiều dày thành tối thiểu, xếp hạng nhiệt độ/áp suất cho 40 "
               "vật liệu thân van, cùng quy định đánh dấu và thử nghiệm thủy tĩnh. Xếp hạng áp "
               "suất gồm các Class 150, 300, 400, 600, 900, 1500, 2500 và 4500. Số class không "
               "tương ứng trực tiếp với một quan hệ áp suất/nhiệt độ cụ thể mà là kí hiệu chung "
               "cho nhóm xếp hạng; số class khớp với áp suất cho phép ở nhiệt độ trung gian khoảng "
               "600°F đến 800°F."))
    b.append(p("Vật liệu thân và nắp phổ biến nhất là thép cacbon, thép chrome moly và thép "
               "không gỉ. Thép chrome moly dùng cho ứng dụng nhiệt độ cao như phát điện; thép "
               "không gỉ dùng cho dịch vụ ăn mòn như hóa dầu. Có nhiều kiểu đầu nối để lắp van "
               "vào đường ống: mặt bích, hàn đối đầu, hàn lồng, đầu ren và không mặt bích. Kiểu "
               "không mặt bích được kẹp giữa hai mặt bích đường ống bằng bulông dài."))

    b.append(h4("4.4 Lựa chọn van", "4.4 Valve Selection"))
    b.append(p("Chọn đúng van cho một ứng dụng là quá trình nhiều bước. Xét đầu tiên và quan "
               "trọng nhất là xác định năng lực dòng chảy cần thiết bằng cách tính hệ số định "
               "cỡ van C<sub>V</sub>. Công thức cơ bản cho chất lỏng không nén được cho trong "
               "phương trình dưới đây, với Q là lưu lượng, G<sub>f</sub> là tỉ trọng chất lỏng "
               "và ΔP là sụt áp qua van."))
    b.append(eq(CV_EQ))
    b.append(p("ANSI/ISA-75.01.01-2002 (60534-2-1 Mod) - Flow Equations for Sizing Control "
               "Valves mô tả đầy đủ các biến thể của công thức cho dòng chất lỏng, hơi và hai "
               "pha, có xét đến đông rỗng, bay hơi và vận tốc âm thanh — tất cả đều ảnh hưởng "
               "đến C<sub>V</sub> cần thiết. Hầu hết nhà sản xuất có chương trình tính cỡ trên "
               "trang web và đánh giá van theo C<sub>V</sub> lớn nhất và nhỏ nhất có thể điều "
               "khiển để chọn đúng van cho ứng dụng."))
    b.append(p("Van điều khiển tạo sụt áp trong dòng để đổi lưu lượng. Diện tích dòng bị thu "
               "hẹp do vị trí của cơ cấu đóng so với bệ đỡ hoặc cửa lồng. Chất lỏng mất áp và "
               "tăng tốc khi đi qua diện tích thu hẹp; điểm có vận tốc cao nhất và áp suất "
               "thấp nhất gọi là vena contracta. Phía dưới điểm đó áp suất phục hồi một phần; "
               "mức phục hồi là yếu tố lớn khi chọn van."))
    b.append(p("Hình 4-6 cho thấy các sụt áp và sự phục hồi áp suất. Trong ví dụ này áp suất "
               "thấp nhất là tại vena contracta (Pvc), sau đó phục hồi khoảng 35% tới áp suất "
               "đầu ra. Áp suất vena contracta đặc biệt quan trọng với dòng lỏng khi áp suất "
               "hơi của chất lỏng lớn hơn áp suất này. Nếu áp suất hơi 1 cao hơn Pvc nhưng thấp "
               "hơn áp suất đầu ra, chất lỏng bay hơi tại vena contracta rồi ngưng tụ lại, gây "
               "đông rỗng trong vùng giữa áp suất hơi 1 và vena contracta. Nếu áp suất hơi 2 "
               "cao hơn áp suất đầu ra, chất lỏng bay hơi hoặc “flash”, rời van dưới dạng hỗn "
               "hợp lỏng/hơi. Cả hai hiện tượng đều gây vấn đề vận hành."))
    b.append(fig(6, F.fig_f406()))
    b.append(p("Van quay như van bi hay van bướm, với cùng áp suất vào và ra, cần sụt áp giữa "
               "đầu vào và vena contracta lớn hơn khoảng 75% so với van cầu tuyến tính để có "
               "cùng tổng sụt áp, vì đường dòng thẳng và phục hồi áp suất cao hơn. Điều này "
               "làm các van đó dễ đông rỗng hơn. Với dòng khí hoặc hơi, lưu lượng không vượt "
               "vận tốc âm thanh; vận tốc lớn nhất tại vena contracta, và khi đạt tới ngưỡng "
               "âm thanh dòng bị nghẽn — giảm thêm áp suất phía dưới không tăng lưu lượng."))
    b.append(p("Đông rỗng xảy ra khi áp suất chất lỏng giảm dưới áp suất hơi và áp suất hơi "
               "thấp hơn áp suất đầu ra: chất lỏng bay hơi rồi đột ngột ngưng lại, tạo sóng xung "
               "kích cực lớn làm hỏng bề mặt van nếu xảy ra tại hoặc gần chi tiết van. Bay hơi "
               "xảy ra khi áp suất giảm dưới áp suất hơi nhưng áp suất hơi cao hơn áp suất đầu "
               "ra; hỗn hợp lỏng/hơi tiếp tục chảy phía sau van, gây xói mòn bề mặt van và ống "
               "và tăng ồn. Cả hai dạng có hơi cuốn theo đều có thể hạn chế lưu lượng do thể "
               "tích hỗn hợp tăng."))

    b.append(h4("4.5 Vận hành", "4.5 Operation"))
    b.append(p("Vận hành van điều khiển hiệu quả đòi hỏi quy trình áp dụng chặt chẽ. Điều kiện "
               "làm việc phải được biết rõ, vì hầu hết trường hợp chọn sai bắt nguồn từ thông tin "
               "sai hoặc thiếu. Thông tin có thể gồm nhận dạng chất lỏng, độ nhớt, tỉ trọng, áp "
               "suất vào và ra, nhiệt độ và dải lưu lượng. Không phải ứng dụng nào cũng cần mọi "
               "mục, nhưng dịch vụ nặng cần đặc tính kỹ đầy đủ; yếu tố chính vẫn là tính C<sub>V</sub>."))
    b.append(p("Bước tiếp theo thường là chọn giữa van tuyến tính và van quay. Nếu dải lưu "
               " lượng rộng, phải tính C<sub>V</sub> nhỏ nhất. Độ phạm vi là tỉ số giữa giá trị "
               "C<sub>V</sub> lớn nhất và nhỏ nhất có thể điều khiển; mỗi kiểu van có giới hạn "
               "riêng. Ồn dòng cũng cần xét: ồn vượt mức cho phép của quy định OSHA có thể làm "
               "giảm thính lực vĩnh viễn và rút ngắn tuổi thọ van. Ồn khí động của dòng hơi có "
               "thể dự báo bằng ISA-75.17-1989 - Control Valve Aerodynamic Noise Prediction. "
               "Quá trình tính C<sub>V</sub> cũng cho biết khả năng đông rỗng, bay hơi hoặc "
               "nghẽn dòng do đông rỗng, bay hơi hay vận tốc âm thanh."))
    b.append(p("Van điều khiển ít khi đóng hoặc mở hoàn toàn mà thường dịch theo tín hiệu. Tuy "
               "vậy khi van đóng, rò qua bệ đỡ là quan trọng, ảnh hưởng đến kiểu trang bị, vật "
               "liệu bệ và kích thước cơ cấu chấp hành. Độ kín của bệ được quy định bằng các "
               "Cấp độ rò theo ANSI/FCI 70-2 Control Valve Leakage. Có sáu cấp I, II, III, IV, V "
               "và VI, yêu cầu kín ngày càng nghiêm ngặt. Cấp II cho phép 0.5% năng lực dòng "
               "định mức (0.5% C<sub>V</sub> lớn nhất định mức); Cấp VI, thường dùng cho van "
               "bệ mềm, cho phép 0.45 ml chất lỏng rò mỗi phút ở 50 psi với van 2 inch."))
    b.append(p("Quan hệ giữa hành trình của trang bị bên trong và hệ số lưu lượng C<sub>V</sub> "
               "là “đặc tính vốn có”, xác định bằng thử dòng với áp suất vi sai không đổi trong "
               "suốt hành trình. Hai đặc tính thường gặp là Phần trăm bằng nhau và Tuyến tính. "
               "Ở đặc tính tuyến tính, C<sub>V</sub> tỉ lệ thuận với hành trình. Ở đặc tính phần "
               "trăm bằng nhau, mỗi phần hành trình bằng nhau làm C<sub>V</sub> tăng cùng một "
               "tỉ lệ phần trăm; C<sub>V</sub> tăng chậm ở đầu hành trình rồi nhanh dần khi nút "
               "mở ra. Chọn đặc tính vốn có theo điều kiện làm việc sao cho đặc tính lắp đặt thu "
               "được gần tuyến tính. Phần trăm bằng nhau có hai ưu điểm: điều khiển chính xác hơn "
               "ở đầu hành trình và, khi sụt áp qua van giảm đáng kể theo độ mở, đặc tính lắp đặt "
               "tiệm cận tuyến tính, cho điều khiển hiệu quả."))
    b.append(fig(7, F.fig_f407()))

    b.append(h4("4.6 Cơ cấu chấp hành và phụ kiện", "4.6 Actuators and Accessories"))
    b.append(p("Cơ cấu chấp hành của van điều khiển định vị chính xác cơ cấu đóng theo tín hiệu "
               "điều khiển. Có ba nhóm chính: khí nén, điện và thủy lực."))
    b.append(p("Phổ biến nhất là cơ cấu khí nén, chủ yếu kiểu lò xo–màng nhưng cũng có kiểu piston "
               "có hoặc không có lò xo. Lò xo chống lại lực của áp suất khí — thường là không khí "
               "— tác động lên màng hoặc piston. Tăng áp suất để tạo chuyển động bằng cách nén lò "
               "xo, hoặc giảm áp suất để chuyển động ngược lại. Có thể dùng cơ cấu lò xo–màng cho "
               "van quay bằng cách đổi chuyển động tuyến tính thành quay qua liên kết đòn bẩy. "
               "Cấu hình lò xo mở van là tác động thuận (direct acting), lò xo đóng van là tác "
               "động nghịch (reverse acting); tác động nghịch mất áp thì đóng van, tác động thuận "
               "mất áp thì mở van. Ưu điểm chính của khí nén là rẻ hơn kiểu khác, ma sát thấp và "
               "vùng chết nhỏ."))
    b.append(p("Cơ cấu thủy lực rất giống khí nén nhưng lực do chất lỏng có áp suất tạo ra và "
               "thường dùng piston. Chất lỏng không nén được nên thiết bị ổn định hơn, ít bị ảnh "
               "hưởng bởi lực thay đổi nhanh trên cơ cấu đóng, đồng thời cấu tạo cho phép áp suất "
               "tác động cao hơn. Cơ cấu điện dùng mô tơ điện với bộ bánh răng để quay đai ốc "
               "có ren của thân van tuyến tính hoặc trục của van quay."))
    b.append(p("Ba phụ kiện chính là bộ định vị, công tắc hành trình và bộ chuyển đổi áp suất. "
               "Bộ định vị đo vị trí thân/trục van, so với tín hiệu rồi điều chỉnh lực do cơ cấu "
               "chấp hành tạo ra — khí nén, thủy lực hoặc điện — để giữ vị trí cơ cấu đóng tương "
               "ứng tín hiệu. Tín hiệu vào có thể là khí nén, dòng điện hoặc tín hiệu số. Có thể "
               "xem bộ định vị là một bộ điều khiển van; bộ định vị “thông minh” số còn gửi ngược "
               "vị trí thực, áp suất cấp, áp suất cơ cấu và chẩn đoán hiệu năng của chính nó cùng "
               "hệ thống van–cơ cấu chấp hành."))
    b.append(fig(8, F.fig_f408()))
    b.append(p("Công tắc hành trình theo dõi vị trí thân/trục và đóng hoặc mở tiếp điểm khi đến "
               "một vị trí nhất định, thường là mở hoàn toàn hoặc đóng hoàn toàn. Bộ chuyển đổi "
               "áp suất thường đổi tín hiệu điện thành áp suất khí nén hoặc thủy lực."))
    b.append(p("Định vị chính xác là mục tiêu lớn của cơ cấu chấp hành, trong đó ma sát là nguyên "
               "nhân chính gây sai số và có thể tạo vùng chết đáng kể — miền tín hiệu có thể đổi "
               "khi đảo chiều mà thân/trục không dịch. Nếu ma sát tĩnh cao hơn nhiều ma sát động, "
               "cơ cấu khí nén tăng áp để vượt ma sát tĩnh rồi có thể vượt quá vị trí mong muốn "
               "vì ma sát động thấp không giữ được áp dư. Bộ định vị sau đó đảo chiều và lại vượt, "
               "rơi vào chu kì dao động. Ma sát lớn cũng gây trễ giữa vị trí khi tín hiệu tăng và "
               "vị trí với cùng tín hiệu khi giảm. Một số ứng dụng cần điều khiển rất chính xác; "
               "muốn vậy cần bộ định vị chính xác và ma sát thấp ở mọi chi tiết chuyển động."))
    b.append(fig(9, F.fig_f409()))

    b.append(h4("4.7 Tài liệu tham khảo", "4.7 References"))
    b.append(refs(REFERENCES))

    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("James Reed hiện đã nghỉ hưu, từng là Phó Chủ tịch Kĩ thuật của Norriseal tại "
               "Houston. Ông tốt nghiệp Đại học Tiểu bang Pennsylvania. Ông đã phụ trách thiết "
               "kế/phát triển sản phẩm và quản lí nhân sự kĩ thuật tại ba công ty van điều khiển: "
               "Norriseal, Masoneilan và Copes Vulcan. Ông là thành viên tích cực của bảy tiểu "
               "ban tiêu chuẩn ISA SP75 hơn 20 năm và hiện chủ trì hai tiểu ban."))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("4 — " + TITLE_EN, "4 — " + TITLE_EN)]
    b.append(h3("Topic 4 — Control Valves", "Topic 4 — Control Valves"))
    b.append(p("<i>By James Reed.</i>"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul(["Valve Types", "Standards and Codes", "Valve Selection",
                 "Operation", "Actuators and Accessories"]))

    b.append(h4("4.1 Introduction", "4.1 Introduction"))
    b.append(p("A control valve is a power-actuated device that modifies the fluid flow rate in "
               "a process control system. The valve is connected to an actuator mechanism "
               "capable of changing the position of the valve's closure member in response to a "
               "signal from the controlling system."))
    b.append(p("A control valve controls properties such as upstream pressure, downstream "
               "pressure, flow rate or liquid level. It responds to a controller that measures "
               "and compares one of these properties to a setpoint; the controller signal to "
               "the valve varies to maintain the property at setpoint. Functionally, a control "
               "valve can be described as a controlled variable orifice."))
    b.append(p("The actuator positions the closure member in the valve body consistently with "
               "the controller signal. The closure member, often called a plug or disc, creates "
               "a flow area together with a seat or guiding cage that modifies the flow rate."))

    b.append(h4("4.2 Valve Types", "4.2 Valve Types"))
    b.append(p("Control valves have two basic styles: linear and rotary motion. The stem of a "
               "linear motion valve moves up and down; the shaft of a rotary valve rotates "
               "without linear motion. A globe valve is typical of linear motion; ball and "
               "butterfly valves are rotary. Linear valves are common in more severe duty, "
               "while rotary valves generally serve moderate to light duty above 2-inch. For "
               "the same line size, rotary valves are smaller, lighter and more economical, "
               "especially as line size increases."))
    b.append(p("A ball valve used as a control valve is usually modified. Instead of a full "
               "sphere it typically has a one-third ball segment, reducing seal contact and "
               "friction for more precise positioning. The leading edge may have a V-shaped "
               "groove to improve the control characteristic. Ball-valve trim is generally "
               "300 series stainless steel."))
    b.append(fig(1, F.fig_f401()))
    b.append(p("A butterfly valve used as a control valve may have a somewhat S-shaped disc to "
               "reduce flow-induced torque and allow more precise positioning. Its trim may be "
               "bronze, ductile iron or 300 series stainless steel."))
    b.append(fig(2, F.fig_f402()))
    b.append(p("Another rotary valve is the eccentric disc, whose closure member is shaped like "
               "a mushroom and attached slightly off-center to the shaft. The offset provides "
               "leverage to flex the disc face into the seat, giving good control and tight "
               "shutoff without the elastomeric seat seals used in ball and butterfly valves. "
               "Its trim is generally 300 series stainless steel, sometimes clad with stellite "
               "hardfacing."))
    b.append(fig(3, F.fig_f403()))
    b.append(p("Linear motion control valves have two common styles: post-guided and cage-guided. "
               "Post-guided valves have the closure member guided by a bushing in the bonnet. "
               "The member is usually unbalanced, so fluid pressure drop can create significant "
               "forces. Post-guided trims suit slurries and fluids with entrained solids because "
               "the guiding area lies outside the active flow stream. Trim materials are usually "
               "400 or 300 series or 17-4PH stainless steel."))
    b.append(p("Cage-guided valves have a cylindrical cage between body and bonnet, with a seat "
               "ring below. The cage/seat stack is sealed by resilient gaskets at both ends. "
               "The cage guides the plug, often pressure balanced by a dynamic seal between plug "
               "and cage; passageways through the plug eliminate differential pressure and the "
               "resulting force. Trim materials are often 400 or 300 series or 17-4PH stainless "
               "steel, sometimes nitrided or stellite hard faced."))
    b.append(fig(4, F.fig_f404()))
    b.append(fig(5, F.fig_f405()))
    b.append(p("The closure member connects to the actuator through a stem for linear valves or "
               "a shaft for rotary valves, running from inside the body to the outside. Fluid "
               "pressure is sealed by a packing box: a cylindrical chamber with a guiding "
               "bushing, generally a packing spring or other resilient compressive means, "
               "several rings of packing, and a packing follower. The rings must be compressed "
               "to seal; fluid pressure usually supplies enough force, but the rings lose some "
               "volume and stacked height. The spring accommodates that change and provides "
               "initial force as the valve is pressurized to ensure a tight seal."))

    b.append(h4("4.3 Standards and Codes", "4.3 Standards and Codes"))
    b.append(p("A control valve is a pressure vessel and must meet an industry code such as "
               "ASME/ANSI B16.34 - 1996 - Valves Flanged, Threaded, and Welding End. The code "
               "provides minimum wall-thickness calculations and temperature/pressure ratings "
               "for 40 body materials, plus marking and hydrostatic-testing rules. Pressure "
               "ratings are Classes 150, 300, 400, 600, 900, 1500, 2500 and 4500. The class "
               "number does not directly specify a pressure/temperature relationship but is a "
               "generic designation; it matches allowable pressure at an intermediate "
               "temperature around 600°F to 800°F."))
    b.append(p("Body and bonnet materials are most commonly carbon steel, chrome moly steel and "
               "stainless steel. Chrome moly serves elevated-temperature applications such as "
               "power generation; stainless steel serves corrosive applications such as "
               "petrochemical. End connections include flanged, butt weld, socket weld, threaded "
               "and flangeless. The flangeless connection is clamped between two pipeline "
               "flanges with long studs."))

    b.append(h4("4.4 Valve Selection", "4.4 Valve Selection"))
    b.append(p("Choosing the appropriate valve is a multistep process. The initial and most "
               "important consideration is the required flow capacity, found by calculating "
               "the valve sizing coefficient C<sub>V</sub>. The basic formula for incompressible "
               "fluids is shown below, where Q is flow rate, G<sub>f</sub> is fluid specific "
               "gravity and ΔP is pressure drop across the valve."))
    b.append(eq(CV_EQ))
    b.append(p("ANSI/ISA-75.01.01-2002 (60534-2-1 Mod) - Flow Equations for Sizing Control "
               "Valves fully describes variations of the basic formula for liquid, vapor and "
               "two-phase flow, including cavitation, flashing and sonic velocity — all of "
               "which affect required C<sub>V</sub>. Most manufacturers offer sizing programs "
               "on their web sites and rate valves by minimum and maximum controllable "
               "C<sub>V</sub> for proper selection."))
    b.append(p("Control valves create a pressure drop in the flow stream to modify flow rate. "
               "A reduced flow area is developed by the closure member relative to the seat or "
               "cage port. The fluid loses pressure and accelerates through that area. The point "
               "of highest velocity and lowest pressure is the vena contracta. Downstream, "
               "pressure partially recovers; the degree of recovery is a major element in "
               "choosing the right valve."))
    b.append(p("Figure 4-6 shows pressure drops and recovery. Here the lowest pressure is at the "
               "vena contracta (Pvc), recovering about 35% to outlet pressure. Vena contracta "
               "pressure matters for liquids when vapor pressure exceeds it. If vapor pressure 1 "
               "is above Pvc but below outlet pressure, liquid vaporizes at the vena contracta "
               "and recondenses, causing cavitation between vapor pressure 1 and the vena "
               "contracta. If vapor pressure 2 is above outlet pressure, the liquid vaporizes "
               "or flashes, leaving the valve as a liquid/vapor mixture. Both cause operational "
               "problems."))
    b.append(fig(6, F.fig_f406()))
    b.append(p("A rotary valve such as a ball or butterfly valve, with the same inlet and outlet "
               "pressures, needs the pressure drop between inlet and vena contracta about 75% "
               "larger than a linear globe valve for the same overall drop, because of its "
               "straight-through streamlined path and higher pressure recovery. This makes "
               "rotary valves more susceptible to cavitation. For gas and vapor, flow cannot "
               "exceed sonic velocity; maximum velocity occurs at the vena contracta, and once "
               "it becomes sonic the flow is choked — further downstream pressure reduction "
               "does not increase flow."))
    b.append(p("Cavitation occurs in liquid flow when pressure falls below vapor pressure and "
               "vapor pressure is below outlet pressure: liquid flashes to vapor and suddenly "
               "collapses back, creating intense local shock waves that damage surfaces at or "
               "near valve components. Flashing occurs when pressure falls below vapor pressure "
               "but vapor pressure exceeds outlet pressure; the liquid/vapor mixture continues "
               "downstream, eroding valve and pipe surfaces and raising noise. Both phenomena "
               "with entrained vapor can limit flow because of the increased mixture volume."))

    b.append(h4("4.5 Operation", "4.5 Operation"))
    b.append(p("Effective valve operation requires a rigorous application process. Operating "
               "conditions must be known because most misapplications come from incorrect or "
               "incomplete information. Data may include fluid identity, viscosity, density, "
               "inlet and outlet pressures, temperature and flow-rate range. Not every "
               "application needs all of them, but severe service requires a comprehensive "
               "specification. The primary element is the C<sub>V</sub> calculation."))
    b.append(p("The next step is usually choosing between linear and rotary valves. For a wide "
               "flow range, calculate minimum C<sub>V</sub>. Rangeability is the ratio of maximum "
               "to minimum controllable C<sub>V</sub>; every valve style has limits. Flow noise "
               "also matters: noise above OSHA-permitted levels can permanently harm hearing and "
               "shorten valve life. Aerodynamic noise from vapor flow can be predicted with "
               "ISA-75.17-1989 - Control Valve Aerodynamic Noise Prediction. The C<sub>V</sub> "
               "calculation also indicates whether cavitation or flashing is likely and whether "
               "flow will be choked by cavitation, flashing or sonic velocity."))
    b.append(p("Control valves are seldom fully open or closed; they move in response to the "
               "signal. When closed, allowable seat leakage matters, affecting trim style, seat "
               "material and actuator size. Seat tightness is specified by Leakage Classes in "
               "ANSI/FCI 70-2 Control Valve Leakage. Six classes are specified: I, II, III, IV, V "
               "and VI, with progressively stricter sealing. Class II allows 0.5% of rated flow "
               "capacity (0.5% of rated maximum C<sub>V</sub>). Class VI, normally applied to "
               "resilient-seated valves, allows 0.45 ml of liquid leakage per minute at 50 psi "
               "for a 2-inch valve."))
    b.append(p("The relationship between trim travel and C<sub>V</sub> is the inherent "
               "characteristic, determined by flow testing with constant differential pressure "
               "throughout travel. The two common characteristics are Equal Percentage and "
               "Linear. Linear means C<sub>V</sub> is linear with travel. Equal Percentage means "
               "each equal increment of travel produces an equal percentage increase in "
               "C<sub>V</sub>; it rises slowly near closure and faster as the trim opens. "
               "Inherent characteristics are chosen for operating conditions so the installed "
               "characteristic is approximately linear. Equal percentage gives more precise "
               "control at low travel and, when pressure drop falls significantly as the valve "
               "opens, the installed characteristic approaches linear for effective control."))
    b.append(fig(7, F.fig_f407()))

    b.append(h4("4.6 Actuators and Accessories", "4.6 Actuators and Accessories"))
    b.append(p("A control valve actuator precisely positions the closure member in response to "
               "the control signal. There are three major groups: pneumatic, electric and "
               "hydraulic."))
    b.append(p("The most common is pneumatic, mainly spring/diaphragm but also piston with or "
               "without a spring. The spring opposes pneumatic pressure — usually air — on the "
               "diaphragm or piston. Increasing pressure compresses the spring to create motion; "
               "reducing it allows reverse motion. A spring/diaphragm actuator can serve rotary "
               "valves through a lever linkage converting linear to rotary motion. A spring that "
               "opens the valve is direct acting; one that closes it is reverse acting. Reverse "
               "acting fails closed on loss of pressure; direct acting fails open. Pneumatic "
               "actuators cost less and offer low friction and low dead band."))
    b.append(p("A hydraulic actuator is similar but uses pressurized liquid and usually a "
               "piston. Because the fluid is incompressible, it is more stable and less affected "
               "by rapidly changing closure-member forces, and its construction permits higher "
               "actuating pressures. An electric actuator uses a motor and gear train to rotate "
               "a threaded stem nut for linear valves or a shaft for rotary valves."))
    b.append(p("The three major accessories are positioners, limit switches and pressure "
               "transducers. A positioner measures stem/shaft position, compares it to the "
               "signal and adjusts the actuator force — pneumatic, hydraulic or electric — to "
               "hold the closure member relative to the signal. Its input may be pneumatic, "
               "electric current or digital. A positioner can be considered a valve controller; "
               "a digital smart positioner reports actual position, supply pressure, actuator "
               "pressure and a performance diagnosis of itself and the valve/actuator system."))
    b.append(fig(8, F.fig_f408()))
    b.append(p("Limit switches monitor stem/shaft position and open or close contacts at a "
               "particular position, usually fully open or fully closed. Pressure transducers "
               "normally convert an electric input into pneumatic or hydraulic pressure."))
    b.append(p("Precision positioning is a major goal; friction is a major source of loss and "
               "deadband — the range a signal may change after reversal without stem/shaft "
               "motion. If static friction greatly exceeds dynamic friction, a pneumatic "
               "actuator builds pressure to overcome it and may surge past the intended "
               "position because lower dynamic friction cannot contain the excess pressure. The "
               "positioner reverses to correct, overshoots again and enters a hunting cycle. "
               "High friction also causes hysteresis between positions for increasing and "
               "decreasing signals. Accurate applications require an accurate positioner and "
               "low friction in all moving parts."))
    b.append(fig(9, F.fig_f409()))

    b.append(h4("4.7 References", "4.7 References"))
    b.append(refs(REFERENCES))

    b.append(h4("About the Author", "About the Author"))
    b.append(p("James Reed, now retired, was Vice President of Engineering for Norriseal in "
               "Houston. He is a graduate of Pennsylvania State University. He has been "
               "responsible for product design and development and technical personnel "
               "management for three control valve companies: Norriseal, Masoneilan and Copes "
               "Vulcan. He has been an active member of seven ISA SP75 standards subcommittees "
               "for more than 20 years and is currently chairman of two."))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
