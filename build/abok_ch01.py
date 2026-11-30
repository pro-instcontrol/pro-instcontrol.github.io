# -*- coding: utf-8 -*-
"""ABOK Unit 1 — preface and Topic 1, Process Instrumentation.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 1-5
(front matter) and pp. 14-28 (printed pp. 3-17). All twelve printed figures
are redrawn as vectors by abokfig01.
"""
from abok_common import h2, h3, h4, p, eq, ul, note, refs, fig
import abokfig01 as F

PAGES_SRC = 20
BYLINE = "Vernon L. Trevathan, Editor · ISA, 2006 (2nd ed.)"
TITLE_EN = "Preface and process instrumentation"
TITLE_VI = "Lời nói đầu và thiết bị đo quá trình"


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> AutoBoK · CAP · đo lường liên tục · "
                "độ chính xác · độ lặp lại · tuyến tính · tỉ lệ giảm dải · áp suất vi sai · "
                "mức chất lỏng · lưu lượng Reynolds · đồng hồ Coriolis · cặp nhiệt điện · "
                "thiết bị thông minh · HART")
    return ("<b>Key terms in this unit.</b> AutoBoK · CAP · continuous measurement · accuracy · "
            "repeatability · linearity · turndown · differential pressure · level · Reynolds "
            "number · Coriolis meter · thermocouple · smart instrument · HART")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> Ấn bản PDF có 511 trang; các trang in từ 3 đến 17 "
                "tương ứng với PDF trang 14 đến 28, còn lời nói đầu in xv–xvii tương ứng PDF "
                "trang 3 đến 5. Lời nói đầu bản 2 nói về “35 chủ đề” trong khi mục lục ấn bản "
                "thứ hai liệt kê 37 chủ đề được đánh số; cách viết của cả hai được giữ nguyên. "
                "Các lỗi in như “tubing pluggauge” và “Nobel metal thermocouples” cũng được "
                "giữ nguyên. Phương trình (1-1) được trình bày lại với ρ là mật độ và μ là độ "
                "nhớt theo ký hiệu in trên trang. Mười hai hình trong chương gồm cả ảnh sản phẩm "
                "của Endress+Hauser; tất cả được dựng lại dạng vector đơn giản hóa để rõ nét trên "
                "điện thoại, với nhãn kỹ thuật gốc và lời ghi nguồn được bảo lưu. Mọi con số, "
                "đơn vị, tên thương hiệu và tên tổ chức giữ nguyên ở cả hai bản.")
    return ("<b>Source quirks.</b> The PDF has 511 pages; printed pp. 3-17 map to PDF pp. 14-28, "
            "and the printed preface xv-xvii maps to PDF pp. 3-5. The second-edition preface "
            "speaks of “35 topics” while the second-edition table of contents lists 37 numbered "
            "topics; both printed statements are retained. Printed quirks such as “tubing "
            "pluggauge” and “Nobel metal thermocouples” are also retained. Equation (1-1) is "
            "reset with ρ for density and μ for viscosity, following the printed symbols. The "
            "chapter's twelve figures include Endress+Hauser product photographs; all are "
            "redrawn as simplified vectors for legibility on a phone, retaining the printed "
            "technical labels and the source credit. All numbers, units, brand names and "
            "organisation names are kept in both languages.")


def body_vi():
    b = [h2("1 — " + TITLE_VI, "1 — " + TITLE_EN)]

    # ---------------------------------------------------------------- preface
    b.append(h3("Lời nói đầu bản 2", "Preface to the Second Edition"))
    b.append(p("<b>“AutoBoK”</b> đã bắt đầu định rõ nghề tự động hóa cho cả người hành nghề lẫn "
               "giới học thuật đang cải thiện chương trình đào tạo, đồng thời giúp chuyên gia "
               "chuẩn bị cho kỳ thi Chứng chỉ Chuyên gia Tự động hóa (CAP)."))
    b.append(p("Tình huống cho phép phát hành bản sửa đổi sớm hơn dự kiến. Nhóm cung cấp chuyên "
               "môn cho chương trình tự học CAP của ISA — “ISA CAP Learning System” — gồm Lee "
               "Lane, Nick Sands và Joe Bingham đã chỉ ra nhiều điểm cần cải thiện và cùng thực "
               "hiện chúng, tạo nên một cuốn sách tốt hơn."))
    b.append(p("Các chủ đề Truyền thông tương tự, Điều khiển chuyển động và Lắp đặt điện được "
               "củng cố. Truyền thông số, Mạng công nghiệp và Bảo trì chỉ thay đổi nhỏ. Hai chủ "
               "đề mới được thêm vào là Hệ thống giám sát phát thải liên tục và Phần mềm tùy "
               "biến. Phụ lục về Cấu trúc thiết bị điều khiển được bổ sung để giải thích bối "
               "cảnh lịch sử cần thiết cho cách hiểu hệ thống tự động hóa hiện nay."))
    b.append(p("Trước thập niên 1970, khi phần cứng điều khiển khả trình cho ứng dụng rời rạc "
               "chưa phổ biến, điều khiển rời rạc khó khăn hơn và bị hạn chế về chức năng. Ngược "
               "lại, bộ điều khiển tương tự sẵn có rất mạnh cho điều khiển liên tục, vì vậy hầu "
               "hết công việc điều khiển phức tạp và hầu hết chuyên gia tự động hóa tập trung "
               "vào ứng dụng quy trình."))
    b.append(p("Ngày nay gần như mọi điều khiển mới đều thực hiện trong thiết bị khả trình, phục "
               "vụ tốt cả ứng dụng rời rạc và liên tục. Tuy nhiên, cơ hội rất lớn trong sản xuất "
               "rời rạc và chuyển động đã khiến mảng này vượt lên ứng dụng quy trình; một tỉ lệ "
               "lớn chuyên gia tự động hóa hiện làm việc ngoài ngành công nghiệp quy trình. Dù "
               "nhiều thiết bị hiện đại đảm nhiệm được cả ba nhóm ứng dụng, mỗi loại vẫn phù hợp "
               "nhất với một lĩnh vực riêng, do kỳ vọng lịch sử và yêu cầu thực tế của nhiệm vụ "
               "tự động hóa định hình."))
    b.append(p("<i>Tháng 4 năm 2006.</i>"))

    b.append(h3("Lời nói đầu bản 1", "Preface to the First Edition"))
    b.append(p("Cuốn sách dành cho cả chuyên gia tự động hóa và người muốn tìm hiểu về tự động "
               "hóa — không chỉ để tra cứu con số và dữ kiện. Lượng thông tin kỹ thuật lớn đến "
               "mức nó cũng có thể dùng làm tài liệu tham khảo."))
    b.append(p("Mỗi chủ đề do một hoặc nhiều chuyên gia được kính trọng trong lĩnh vực đó viết, "
               "nên mức độ chi tiết cao hơn nhiều so với một bản tổng quan thông thường, nhưng "
               "vẫn đủ ngắn để đọc như một bản tóm tắt. Cuốn sách phát sinh từ công việc xây "
               "dựng chương trình CAP của ISA, dù giá trị của nó rộng hơn nhiều so với việc ôn thi."))
    b.append(p("Các chủ đề ở đây đại diện cho <b>toàn bộ phạm vi ứng dụng tự động hóa</b>. Thuật "
               "ngữ “tự động hóa” bao gồm mọi đề từng được gọi bằng tên như đo lường, thiết bị "
               "đo và điều khiển, điều khiển quá trình, tự động hóa quá trình, hệ thống điều "
               "khiển, tự động hóa và điều khiển, điều khiển sản xuất, tự động hóa sản xuất và "
               "tích hợp hệ thống. Chuyên gia tự động hóa là người chịu trách nhiệm định hướng, "
               "thiết kế và triển khai hệ thống cùng thiết bị cho sản xuất và điều khiển."))
    b.append(p("Nhiều tổ chức đã xây dựng tài liệu xác định nền tảng tri thức của mình, thường gọi là "
               "Body of Knowledge. Có tài liệu là danh mục tham khảo, có tài liệu là phê phán "
               "văn học, và có tài liệu là tổng quan chủ đề. Cuốn này rõ ràng thuộc dạng cuối. "
               "Vì chứa một phần nhỏ trong toàn bộ tri thức tự động hóa, nó có thể mang tên "
               "“Tổng quan”, “Tóm tắt” hoặc “Nhập môn”; nhưng theo cách dùng phổ biến sau A Guide "
               "to Project Management Body of Knowledge của Project Management Institute, bộ "
               "môn này cũng dùng nomenclature “Guide to…”."))
    b.append(p("Cuốn sách phục vụ như một bản tóm tắt kỹ thuật cho người cần cái nhìn toàn diện "
               "trong công việc, gồm:"))
    b.append(ul([
        "Chuyên gia tự động hóa cần nắm cơ bản của một chủ đề chưa quen, để quyết định chủ đề đó "
        "có hữu ích cho công việc hiện tại hay bắt đầu học khi được giao sử dụng công nghệ đó.",
        "Người đã biết đôi chút về một chủ đề nhưng cần hiểu rõ hơn phạm vi thông tin trong chủ đề đó.",
        "Giáo viên cần định hướng xây dựng và cải thiện chương trình hoặc khóa học, đồng thời mở "
        "rộng tri thức của mình và của sinh viên.",
        "Nhà quản lý cần cái nhìn đầy đủ về mọi khía cạnh tự động hóa để định hướng và quyết định "
        "biên chế hợp lý.",
        "Người làm trong lĩnh vực liên quan, như công nghệ thông tin, cần hiểu toàn cảnh về tự "
        "động hóa để làm việc với hệ thống sản xuất và thông tin nhà máy.",
        "Sinh viên, người mới bắt đầu và những người đang cân nhắc lựa chọn nghề nghiệp.",
        "Người đang ôn thi CAP của ISA.",
    ]))
    b.append(p("Để hữu ích cho tất cả đối tượng đó, mỗi trong 35 chủ đề phải dễ hiểu với người "
               "biết rất ít, đồng thời vẫn có ích với người đã có kinh nghiệm, và phải chứa "
               "thông tin kỹ thuật thực chứ không phải tổng quan thời sự. Với người đã đọc kỹ, "
               "tài liệu có thể đáp ứng đủ nhu cầu học tập hoặc tra cứu; với người cần sâu hơn, "
               "danh mục tài liệu tham khảo ở cuối mỗi chủ đề là lối đi tiếp."))
    b.append(p("Sách cố gắng bao phủ các chủ đề trong phạm vi đề thi CAP, nhưng nhiều câu hỏi CAP "
               "vẫn nằm ngoài sách vì đề có thể lấy từ bất kỳ sách hoặc bài báo nào về tự động "
               "hóa. Nắm vững tài liệu này là một bước lớn trong chuẩn bị ôn thi."))
    b.append(p("Cách tổ chức 35 chủ đề có phần tùy tiện, được hình thành sau hơn một năm tìm cách "
               "gom nhiều chủ đề nhất vào các nhóm hợp lý. Đánh số liên tục từ 1 đến 35 nhấn mạnh "
               "chính các chủ đề mới là tiêu đề quan trọng nhất; bảy nhóm chủ đề chỉ tiện cho "
               "việc phân loại. Việc quyết định không đưa gì vào cũng khó như quyết định đưa gì "
               "vào: công nghệ cũ ít dùng, công nghệ quá chuyên biệt, kỹ thuật hiếm khi áp dụng "
               "và ứng dụng chỉ riêng một ngành đều bị bỏ qua vì giới hạn dung lượng. Ví dụ, "
               "người làm trong hóa chất và lọc dầu thấy điều khiển tháp chưng cất là cơ bản, "
               "nhưng đa số chuyên gia tự động hóa hiện nay không làm trong những ngành đó."))
    b.append(p("Nếu bạn thấy lĩnh vực của mình bị xem nhẹ hoặc thiếu một chủ đề quan trọng,ISA "
               "hoan nghênh góp ý cho các bản sau; lỗi hoặc điểm cần làm rõ có thể gửi tới "
               "info@isa.org. Ý tưởng cuốn sách đến từ Ken Baker trong CAP Steering Team, được "
               "Chip Lee của ISA ủng hộ ngay từ đầu. Lois Ferson tìm và thuyết phục tác giả, Jim "
               "Strothman biên tập về thể thức và văn phong, còn chính các tác giả của 35 chủ đề "
               "— khoảng một phần ba là ISA Fellow — là người đóng góp lớn nhất."))
    b.append(p("<i>Tháng 9 năm 2005 — Vernon Trevathan.</i>"))

    # ---------------------------------------------------------------- topic 1
    b.append(h3("Chủ đề 1 — Thiết bị đo quá trình",
                "Topic 1 — Process Instrumentation"))
    b.append(p("<i>Tác giả: Vernon L. Trevathan.</i>"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul(["Áp suất", "Mức", "Lưu lượng", "Nhiệt độ", "Thiết bị thông minh"]))

    b.append(h4("1.1 Giới thiệu", "1.1 Introduction"))
    b.append(p("Điều khiển tốt cần phép đo chính xác, tin cậy, đáp ứng nhanh và dễ bảo trì. Các "
               "yếu tố này phụ thuộc vào nguyên lý đo được chọn, thông số kỹ thuật và tính năng "
               "chi tiết của thiết bị, cách bảo trì thiết bị và lắp đặt, đặc biệt là chi tiết "
               "lắp đặt."))
    b.append(p("Đa số phép đo vật lý trong quy trình là bốn đại lượng lớn: lưu lượng, áp suất, "
               "mức và nhiệt độ. Chủ đề này tập trung vào phương pháp phổ biến đo các biến đó; "
               "phép đo phân tích được đề cập ở chủ đề sau. Dù mang tên “quy trình” vì số lượng "
               "ứng dụng lớn nhất nằm trong quy trình và tiện ích, nhiều thiết bị trong số này "
               "cũng dùng ở các lĩnh vực tự động hóa khác khi cần đo liên tục."))
    b.append(p("Trọng tâm là các “bộ phát” nhỏ gọn gộp cảm biến và điện tử truyền thông trong một "
               "vỏ. Một số phép đo nhiệt độ là ngoại lệ vì cảm biến và điện tử thường tách rời. "
               "Tên gọi cũng thay đổi theo ứng dụng: bộ phát mức thành đồng hồ đo mức, bộ phát "
               "lưu lượng thành lưu lượng kế."))

    b.append(h4("1.1.1 Khái niệm đo lường", "1.1.1 Measurement Concepts"))
    b.append(p("Mọi phép đo liên tục đều có các thông số chung: độ chính xác, độ lặp lại, tuyến "
               "tính, tỉ lệ giảm dải và tốc độ đáp ứng."))
    b.append(p("<b>Độ chính xác</b> là tỉ số giữa sai số và đầu ra toàn thang, thường expressed "
               "dưới dạng phần trăm của dải đo. <b>Độ lặp lại</b> là mức độ thiết bị cho cùng đầu "
               "ra với cùng đầu vào khi đầu vào được đặt cùng cách trong thời gian ngắn, cũng "
               "thường thể hiện bằng phần trăm sai số trên dải đo. <b>Tuyến tính</b> chỉ áp dụng "
               "cho phép đo vốn phải tuyến tính; khi đó nó là phần trăm độ lệch giữa giá trị đo "
               "và giá trị thực so với đường thẳng."))
    b.append(p("<b>Tốc độ đáp ứng</b> là thời gian giá trị đo cần để tiến tới trong một tỉ lệ phần "
               "trăm nhất định của giá trị cuối sau một bước thay đổi của giá trị thực. Thời gian "
               "đáp ứng 98% cho thấy cần bao lâu để có phép đo tốt, nhưng dài hơn nhiều so với "
               "hằng số thời gian bậc nhất; chính hằng số bậc nhất mới là yếu tố quan trọng cho "
               "hiệu năng vòng điều khiển. Các đặc tính như trễ, vùng chết và kẹt cơ khí chủ "
               "yếu liên quan đến thiết bị cơ, ví dụ van điều khiển, và thường không áp dụng cho "
               "bộ phát điện tử."))
    b.append(p("Thi bị đo thường chỉnh được dải đo và điểm zero. <b>Sai số dải</b> là mức độ đầu "
               "ra toàn thang khớp với sự thay đổi toàn dải của biến thực, thường tính theo phần "
               "trăm dải đo. <b>Sai số zero</b> là đầu ra khi biến ở đầu dưới của dải, cũng tính "
               "theo phần trăm dải đo; sai số này gây một độ lệch không đổi cho mọi phép đo."))
    b.append(p("<b>Tỉ lệ giảm dải</b> là tỉ số giữa giá trị đo được lớn nhất và nhỏ nhất. Ví dụ, "
               "nếu lưu lượng lớn nhất là 100 gallong/phút (gpm) và tỉ lệ giảm dải bằng 3 (thường "
               "gặp ở tấm lỗ), lưu lượng nhỏ nhất đo chính xác được là 33 gpm. Nếu tỉ lệ là 100 "
               "(có thể với đồng hồ Coriolis), giá trị nhỏ nhất là 1 gpm."))

    b.append(h4("1.2 Áp suất", "1.2 Pressure"))
    b.append(p("Bộ phát đo áp suất chất lỏng hoặc khí rất phổ biến trong quy trình và tiện ích, "
               "vừa đo áp suất thực vừa thường được dùng để suy ra mức và lưu lượng."))
    b.append(p("Áp suất thường tính bằng pound trên inch vuông hoặc inch cột nước. Phép đo có thể "
               "là áp suất trên khí quyển (chỉ giá trị dương, gọi là gauge), áp suất trên hoặc "
               "dưới khí quyển (dương và âm, gọi là compound range), hoặc áp suất tính từ zero "
               "tuyệt đối (absolute). Ở mực nước biển áp suất khí quyển là 14,7 pound, và thay "
               "đổi khoảng 0,5 psi cho mỗi 1.000 feet độ cao."))
    b.append(p("Phép đo có thể là áp suất đơn (một cổng vào) hoặc áp suất vi sai (hai cổng). Bộ "
               "phát vi sai rất quan trọng: khi cần đo một áp suất nhỏ như 20 inch nước trong môi "
               "trường áp suất chung lớn như 1.000 pound, không thể đo từng áp suất rồi trừ điện "
               "tử, vì sai số của bộ phát và thiết bị trừ sẽ làm kết quả thiếu chính xác hoàn toàn."))
    b.append(p("Định luật khí lý tưởng nói rằng pV/T là hằng số, với p là áp suất, V là thể tích "
               "và T là nhiệt độ tuyệt đối; vì thế áp suất phụ thuộc mạnh vào nhiệt độ và thể "
               "tích. Dù có nhiều cách đo như ống thủy ngân, ống Bourdon và ống sóng (bellows), "
               "hầu hết bộ phát hiện nay đo độ võng của màng. Cảm biến độ võng thường là strain "
               "gauge hoặc kỹ thuật khác, đôi khi đặt trên màng phụ để chống nhiệt và sốc. Hình "
               "1-1 cho thấy cấu trúc trong của bộ phát vi sai và màng phụ nối qua kênh chứa dầu. "
               "Đầu ra được khuếch đại để truyền đi; cảm biến luôn tương tự dù mạch xử lý và "
               "truyền tín hiệu là số hay tương tự."))
    b.append(p("Màng tiếp xúc chất quy trình phải chịu được nhiệt độ và ăn mòn; vì màng mỏng nên "
               "khó chịu ăn mòn. Vật liệu gồm thép không gỉ, nhiều hợp kim và gốm."))
    b.append(fig(1, F.fig_f101()))
    b.append(p("Bộ phát có thể nối với quy trình bằng một đoạn ống dẫn, hoặc lắp màng flush trực tiếp "
               "vào bình chịu áp bằng loại được thiết kế riêng. Một số người chọn vị trí dễ bảo "
               "trì dẫn đến ống dẫn dài; số khác chọn lắp sát quy trình để giảm rò rỉ, tắc ống "
               "và khó khăn khi nạp đầy. Nói cách khác, đây là lựa chọn giữa dễ tiếp cận khi cần "
               "sửa và độ tin cậy để ít phải sửa."))
    b.append(p("Hiệu chỉnh dải và zero là vấn đề lớn với bộ phát tương tự. Bộ phát số chính xác "
               "và ổn định hơn nhiều, lại có thêm nhiều ưu điểm chức năng. Kỹ thuật viên từ lâu "
               "dùng thiết bị tạo áp suất tại hiện trường để hiệu chỉnh dải: đóng van cô lập bộ "
               "phát, nối nguồn áp suất di động rồi so sánh với đồng hồ chuẩn. Với thiết bị tương "
               "tự đây là cách duy nhất để đổi dải, ví dụ 0-100 in. H2O sang 0-200 in. H2O. Với "
               "bộ phát số, hiệu chỉnh có thể thực hiện hoàn toàn trong điện tử và từ xa qua dây "
               "truyền thông; bộ phát số hiện nay cũng thường chính xác hơn cả đồng hồ áp suất "
               "cầm tay, nên hiệu chỉnh tại hiện trường đang giảm dần."))

    b.append(h4("1.3 Mức", "1.3 Level"))
    b.append(p("Đo mức chất lỏng hoặc chất rắn dùng rộng rãi trong sản xuất hàng loạt, kho chứa "
               "và nhiều tiện ích. Mục đích có thể là tồn kho chính xác, biết nội dung bình đang "
               "phản ứng, hoặc chỉ đơn giản tránh tràn và cạn. Với chất rắn hoặc lỏng có thể đo "
               "trực tiếp vị trí mặt; với chất lỏng có thể suy từ áp suất đáy bình, thậm chí cân "
               "toàn bộ bình trong trường hợp khó. Đo mức chất rắn thường sai vì mặt vật liệu tạo "
               "hình nón lên phía trên tại điểm nạp hoặc hình nón xuống tại điểm xả."))
    b.append(p("Ngay chất lỏng cũng có mặt dao động do sôi hoặc khuấy, gây sai số cho một số phương "
               "pháp đo mức."))

    b.append(h4("1.3.1 Đo mức trực tiếp", "1.3.1 Direct Level Measurement"))
    b.append(p("<b>Phao.</b> Cách rõ ràng nhất là dùng phao nổi xác định mức chất lỏng. Phương pháp "
               "này dùng trong quy trình, nhưng có lẽ quan trọng nhất ở bình rất lớn chứa vật liệu "
               "đắt tiền, khi đó gọi là đo tồn kho bình (tank gauging). Để đạt độ chính xác cao "
               "nhất, hệ thống còn tính đến thay đổi hình dạng bình theo nhiệt độ môi trường, đầy "
               "phình và nhiều yếu tố nhỏ khác. Phao nối với thiết bị đo ngoài bình bằng cáp hoặc "
               "băng để đo chính xác khoảng cách tới phao."))
    b.append(p("<b>Siêu âm và radar (vi ba).</b> Các phương pháp này phát xung từ đỉnh bình, xung "
               "chạm mặt vật liệu rồi phản xạ về thiết bị; khoảng cách được suy từ thời gian truyền. "
               "Siêu âm không tiếp xúc quy trình, phù hợp nhiều chất lỏng và sản phẩm rời, nhưng "
               "không được tạo quá nhiều bọt và không dùng được cho nhiệt độ, áp suất hoặc chân "
               "không cao. Radar dùng được cho hầu hết chất lỏng, không phụ thuộc áp suất, nhiệt "
               "độ hay hơi, nhưng có thể mất tín hiệu khi khuấy mạnh hoặc tạo bọt. Giá radar đang "
               "tiệm cận siêu âm và là loại đo mức tăng trưởng nhanh nhất."))
    b.append(p("<b>Điện dung.</b> Một đầu dò kim loại đặt thẳng đứng trong bình, cách điện với "
               "thành bình. Đầu dò và thành bình tạo tụ điện có giá trị phụ thuộc lượng vật liệu "
               "và môi trường giữa hai bên. Khi chỉ có hơi, điện dung thấp; khi vật liệu phủ dần "
               "qua đầu dò, điện dung tăng dần. Phương pháp hợp chất lỏng và rắn, không có bộ "
               "phận chuyển động, dùng được cho môi trường ăn mòn mạnh, nhưng hạn chế với sản "
               "phẩm có tính điện thay đổi và nhạy với lớp bám trên đầu dò. Việc chọn cảm biến "
               "rất quan trọng, đặc biệt khi vật liệu dẫn điện."))
    b.append(p("<b>Phóng xạ.</b> Nguồn phóng xạ dạng điểm hoặc dải đặt ngoài một phía bình, đầu "
               "dò (Geiger counter) hoặc dãy đầu dò đặt phía kia. Lượng bức xạ tới đầu dò phụ "
               "thuộc lượng vật liệu trong bình. Loại này đắt, đòi hỏi an toàn và cấp phép nghiêm "
               "ngặt nên chỉ dùng khi không còn cách khác. Phép đo rất phi tuyến trừ khi dùng "
               "nguồn dải cùng dãy đầu dò."))

    b.append(h4("1.3.2 Suy mức từ đo cột chất", "1.3.2 Inferring Level from Head Measurement"))
    b.append(p("<b>Vật nổi chìm (displacer).</b> Đây là thân đứng nặng hơn chất lỏng cần đo. Khi "
               "nhúng một phần, lực đẩy lên bằng hiệu giữa trọng lượng thân và lượng chất lỏng "
               "bị chiếm chỗ. Vì displacer thường lắp trong ống đứng nối hai đầu với bình, nó "
               "nhìn thấy mặt chất lỏng rất tĩnh và cho độ chính xác cao, nhưng lắp đặt và bảo "
               "trì đắt."))
    b.append(p("<b>Ống thổi (bubbler).</b> Một ống đặt từ đỉnh bình xuống và nối nguồn không khí. "
               "Van kim điều chỉnh để có dòng khí chậm ở mức cao nhất, nhận biết qua bọt thoát "
               "ở đáy ống và thường có chỉ thị lưu lượng. Áp suất dòng khí sau van kim được đo "
               "và bằng cột chất sinh ra ở đáy ống. Cách này rất đơn giản, dùng rộng rãi trong "
               "bình hở và hố thu."))
    b.append(p("<b>Bộ phát áp suất vi sai.</b> Cách phổ biến nhất xác định mức chất lỏng là đo áp "
               "suất hoặc cột chất tại điểm dưới mức zero. Vì thường dùng trong bình kín, cần đo "
               "áp suất không gian hơi ở đỉnh rồi trừ đi; bộ phát dP rất phù hợp."))
    b.append(p("Chất lỏng nằm trong ống nối từ cell dP tới đáy bình phải được tính khi hiệu chỉnh. "
               "Ống phía trên dự kiến chỉ chứa khí ít ảnh hưởng, nhưng thường bị đầy chất lỏng do "
               "ngưng tụ hoặc mức cao thoảng qua; ngược lại, nếu dự kiến ống chứa chất lỏng thì "
               "chất lỏng có thể bay hơi nếu không được bổ sung bằng dòng purge. Cả hai tình "
               "huống ngoài ý muốn đều gây sai số đáng kể."))
    b.append(p("Có bộ phát lắp flush đáy bình để bỏ ống nối, và loại có ống chứa chất lỏng nối "
               "giữa màng cell dP với màng từ xa. Các màng từ này lắp flush ở đỉnh và đáy bình, "
               "loại bỏ hoàn toàn ống chứa chất quy trình. Hình 1-2 cho thấy bộ phát dP có màng "
               "bịt kín từ xa. Khi nạp các hệ thống này phải hết sức cẩn thận để loại bọ mọi bọt "
               "khí trước khi đổ chất lỏng thủy lực. Dù đắt hơn, ưu điểm của hệ thống chứa đầy "
               "khiến nó phổ biến và một số công ty dùng cho mọi ứng dụng phù hợp. Vì cột chất "
               "và áp suất phụ thuộc cả mức lẫn mật độ, thay đổi mật độ gây sai số trong tính mức."))
    b.append(fig(2, F.fig_f102()))

    b.append(h4("1.3.3 Công tắc mức", "1.3.3 Level Switches"))
    b.append(p("Vì mức cao và thấp rất quan trọng trong bình, công tắc mức thường thay cho phép đo "
               "liên tục. Có nhiều loại như cánh quạt quay cho chất rắn và chĩa dao động cho cả "
               "chất lỏng lẫn chất rắn."))
    b.append(p("Ở loại cánh quạt, động cơ quay cánh qua ly hợp. Khi cánh bị vật liệu phủ kín, nó "
               "bị kẹt và kích hoạt vi công tắc. Ở loại chĩa dao động, chĩa được tinh thể áp điện "
               "đẩy tới tần số cộng hưởng trong không khí. Khi ngập chất lỏng, tần số cộng hưởng "
               "dịch khoảng 10-20%; sự dịch này được tinh thể thu nhận phát hiện. Hình 1-3 cho "
               "thấy công tắc chĩa dao động. Chĩa dùng cho chất rắn/hạt cũng dao động ở tần số "
               "cộng hưởng, nhưng phát hiện bằng cách theo dõi biên độ dao động giảm khi bị phủ. "
               "Các công tắc này rẻ và có thể chính xác, tin cậy hơn cả phép đo mức liên tục, dù "
               "có lớp bám trên cảm biến."))
    b.append(fig(3, F.fig_f103()))

    b.append(h4("1.4 Lưu lượng", "1.4 Flow"))
    b.append(p("Phần thảo luận này tập trung đo lưu lượng trong ống kín; đo lưu lượng kênh hở không "
               "được đề cập dù đó là phép đo quan trọng cho các dòng tiện ích lớn."))
    b.append(p("Dòng chảy là tầng hoặc rối tùy tốc độ và độ nhớt, dự báo qua số Reynolds — tỉ số "
               "giữa lực quán tính và lực nhớt:"))
    b.append(eq("Re = 123,9 ρ V D / μ", "1-1"))
    b.append(p("Trong đó Re là số Reynolds, ρ là mật độ tính bằng lbs./ft.³, V là vận tốc trung "
               "bình tính bằng ft/sec., D là đường kính ống tính bằng inch và μ là độ nhớt tính "
               "bằng centipoise. Re dưới 2000 cho thấy dòng tầng, trên 4000 cho thấy dòng rối. "
               "Một số đồng hồ vận tốc cần giá trị trên 20.000 để chắc chắn dòng thực sự rối và "
               "đã hình thành phân bố vận tốc tốt đo được từ một điểm. Hầu hết dòng chất lỏng là "
               "rối, trong khi dòng rất nhớt như polymer hoặc lưu lượng rất nhỏ là tầng."))
    b.append(p("Phép đo lưu lượng có thể là vận tốc trung bình, vận tốc tại một điểm, thể tích "
               "chất chảy hoặc khối lượng chất. Đo vận tốc đòi hỏi vận tốc tương đối đồng đều "
               "trên đường kính ống; dòng chưa hoàn toàn rối tạo vận tốc thấp hơn gần thành ống."))
    b.append(p("Phụ tùng, van — nói chung mọi thứ không phải ống thẳng thông suốt phía trước cảm "
               "biến — gây biến thiên vận tốc trên mặt cắt. Hình 1-4 minh họa biến thiên do phụ "
               "tùng gây ra. Để có dòng đều, các loại đồng hồ cần đoạn ống thẳng phía trước và "
               "phía sau, tính bằng số đường kính ống thẳng thông suốt. Với ống 6 inch, 20 đường "
               "kính tức 10 feet. Ngay với một loại đồng hồ cũng không có khuyến cáo thống nhất; "
               "tốt nhất là theo nhà sản xuất. Khuyến cáo dao động từ 1 đến 20 hoặc hơn cho đoạn "
               "trước, và ít hơn cho đoạn sau."))
    b.append(p("Có bốn nhóm phép đo: phương pháp suy luận, phương pháp vận tốc, phương pháp khối "
               "lượng và phương pháp thể tích."))
    b.append(fig(4, F.fig_f104()))

    b.append(h4("1.4.1 Phương pháp suy luận", "1.4.1 Inferential Methods"))
    b.append(p("Đặt vật cản trong dòng làm vận tăng và áp suất giảm. Chênh áp giữa điểm đó và "
               "áp suất trong ống dùng để đo lưu lượng của hầu hết chất lỏng, khí và hơi, kể cả "
               "hơi nước. Ở dòng rối, áp suất vi sai tỉ lệ với bình phương lưu lượng."))
    b.append(p("Tấm lỗ là vật cản phổ biến nhất và chênh áp qua tấm lỗ được dùng nhiều hơn mọi "
               "phép đo lưu lượng khác; số lượng đồng hồ tấm lỗ đang lắp đặt có thể bằng tổng "
               "tất cả các loại khác cộng lại. Tấm lỗ là đĩa kim loại thường có lỗ tròn, kẹp "
               "giữa hai mặt bích. Chênh áp đo ngay tại mặt bích trước và sau tấm, hoặc xa hơn. "
               "Công thức tính chênh áp cho một kích thước lỗ và vị trí lấy áp nhất định đã được "
               "phát triển hoàn thiện, nên không cần hiệu chỉnh tại hiện trường theo lưu lượng "
               "thực, dù cell dP có thể cần hiệu chỉnh."))
    b.append(p("Đồng hồ tấm lỗ tương đối rẻ khi mua nhưng lắp đặt tốn kém và chi phí vận hành cao "
               "vì gây tổn thất áp suất không hồi phục khá lớn. Tỉ lệ giảm dải thấp, một phần do "
               "quan hệ bình phương. Tấm lỗ chịu nhiệt độ và áp suất cao, hợp chất lỏng sạch, "
               "khí và hơi nước vận tốc thấp. Chúng cần đoạn ống thẳng dài trước và sau, chịu "
               "nhiều sai số như biến thiên vận tốc và mòn hoặc bám bẩn trên tấm. Vì vậy độ chính "
               "xác thường không cao dù dùng bộ phát vi sai rất chính xác. Các vật cản khác gồm "
               "venturi và ống dòng chảy có tổn thất nhỏ hơn; ống Pitot cắm vào ống hoặc ống dẫn "
               "lớn để đo áp suất vi sai."))
    b.append(fig(5, F.fig_f105()))

    b.append(h4("1.4.2 Phương pháp vận tốc", "1.4.2 Velocity Methods"))
    b.append(p("<b>Đồng hồ từ tính.</b> Đồng hồ từ tính dựa trên nguyên lý chuyển động giữa vật dẫn "
               "(chất lỏng đang chảy) và từ trường sinh điện áp trong vật dẫn tỉ lệ với vận tốc. "
               "Cuộn dây ngoài ống tạo từ trường DC xung. Chất đo chảy qua ống lót bằng vật liệu "
               "không dẫn như Teflon, polyurethane hoặc cao su. Điện cực xuyên lớp lót tiếp xúc "
               "chất lỏng và cảm nhận điện áp sinh ra; hình 1-6 cho vị trí cuộn và điện cực."))
    b.append(p("Chất lỏng phải dẫn điện nhưng ít hạn chế khác — hầu hết dung dịch nước đều dùng "
               "được. Hạn chế về số Reynolds ít hơn, thiết bị bằng đúng đường kính ống nên không "
               "gây tổn thất áp suất; dải kích thước rất rộng từ 1/8 inch đến 10 feet; chất chảy "
               "có thể là chất lỏng, bùn và chất rắn lơ lửng; và chỉ cần đoạn ống thẳng tối thiểu. "
               "Hình 1-7 cho thấy hai đồng hồ rất lớn, dùng rộng rãi trong tiện ích và quy trình, "
               "đặc biệt phổ biến ở châu Âu. Hiệu chỉnh được xác định tại nhà máy và hiếm khi "
               "kiểm tra lại tại hiện trường."))
    b.append(fig(6, F.fig_f106()))
    b.append(fig(7, F.fig_f107()))
    b.append(p("<b>Đồng hồ thoát xoáy.</b> Đồng hồ thoát xoáy đo tần số các xoáy thoát ra từ vật "
               "cản tù gọi là bluff body đặt trong ống. Khi dòng tách để đi qua vật cản, xoáy "
               "hình thành ở hai phía dòng bị chia. Tốc độ tạo xoáy tỉ lệ với vận tốc dòng. Vì mỗi "
               "xoáy là vùng áp suất thấp, sự hiện diện rồi biến mất của áp suất thấp được đếm "
               "và số đếm tỉ lệ với vận tốc. Đồng hồ đo tốt với chất lỏng, khí hoặc hơi và chịu "
               "bám bẩn, có độ chính xác cao ở lưu lượng thấp và không phụ thuộc đặc tính vật liệu. "
               "Chúng cần đoạn ống thẳng dài. Dù độ chính xác thường ghi theo phần trăm lưu lượng "
               "thay vì toàn thang, dưới một ngưỡng nhất định chúng không đo được vì số Reynolds "
               "quá thấp để xoáy hình thành."))
    b.append(fig(8, F.fig_f108()))
    b.append(p("<b>Đồng hồ tua-bin.</b> Đồng hồ tua-bin dùng rô-to nhiều cánh tựa trên ổ bi trong "
               "ống. Chất lỏng quay rô-to với tốc độ tỉ lệ với vận tốc chất; chuyển động của cánh "
               "được đầu cảm ứng từ tính ngoài ống cảm nhận, và số đầu cánh đi qua được đếm để "
               "lấy tốc độ quay. Đồng hồ rất chính xác với một độ nhớt xác định, chịu nhiệt độ "
               "rất cao và rất thấp cùng áp suất cao, nhưng nhạy với thay đổi độ nhớt và rô-to "
               "dễ hỏng do quá tốc. Vì bộ phận chuyển động có tỉ lệ hỏng khá cao, hiện chúng "
               "được dùng ít hơn trước."))
    b.append(fig(9, F.fig_f109()))
    b.append(p("<b>Đồng hồ siêu âm.</b> Đồng hồ siêu âm phát sóng âm qua dòng chảy. Chúng đo "
               "độ dịch Doppler khi sóng phản xạ từ hạt trong dòng, hoặc chênh thời gian giữa sóng "
               "đi cùng và ngược dòng; cả hai cho tín hiệu tỉ lệ với vận tốc. Phương pháp Doppler "
               "dùng cho chất lỏng có hạt rắn lơ lửng, phương pháp thời gian truyền dùng cho chất "
               "lỏng và khí. Đồng hồ siêu âm không xâm lấn nhưng độ chính xác tương đối thấp. "
               "Loại kẹp ngoài như hình 1-10 không cần nối vào ống, lắp rất dễ nên có thể dùng "
               "tạm thời để kiểm tra đồng hồ lắp cố định. Cùng một đồng hồ dùng cho nhiều kích "
               "cỡ nên đặc biệt kinh tế với ống lớn."))
    b.append(fig(10, F.fig_f110()))

    b.append(h4("1.4.3 Phương pháp khối lượng", "1.4.3 Mass Methods"))
    b.append(p("Đồng hồ khối lượng đo trực tiếp lưu lượng khối lượng. Dù có thể tính lưu lượng "
               "khối lượng từ phép đo vận tốc hoặc suy luận cùng các biến như nhiệt độ với chất "
               "đã biết, chỉ một loại đồng hồ thường đo trực tiếp khối lượng chất lỏng: đồng hồ "
               "Coriolis. Trước đây chỉ dùng khi cần độ chính xác rất cao, nay với giá thấp hơn, "
               "nhiều cấu hình hơn và lắp đặt dễ dàng hơn, nó được dùng thường xuyên hơn."))
    b.append(p("Trái tim của đồng hồ Coriolis là một hoặc nhiều ống dao động ở tần số cộng hưởng "
               "do cuộn dẫn động từ tính. Khi chất lỏng chảy vào ống trong lúc ống đi lên, chất "
               "lỏng bị ép mang động lượng thẳng đứng của ống; chất đi vào cản trở chuyển động và "
               "tác dụng lực xuống. Chất ở đầu ra có động lượng ngược chiều, và hiệu lực làm ống "
               "xoắn. Độ xoắn được cảm nhận như lệch pha bởi cảm biến ở hai đầu, tỉ lệ trực tiếp "
               "với lưu lượng khối lượng."))
    b.append(p("Ngoài độ chính xác cao và phép đo khối lượng thực, đồng hồ Coriolis không cần "
               "đoạn ống thẳng trước hay sau, không phụ thuộc tính chất chất lỏng, ít bảo trì và "
               "có tỉ lệ giảm dải tới một trăm. Ban đầu chỉ có dạng chữ U đôi, nay có nhiều cấu "
               "hình; hình 1-11 là thiết kế một ống thẳng, full bore. Đồng hồ Coriolis có cỡ tới "
               "10 inch."))
    b.append(fig(11, F.fig_f111()))
    b.append(p("<b>Đồng hồ thể tích dương.</b> Loại này chia dòng thành các thể tích đã biết bằng "
               "cánh, bánh răng, piston hoặc màng rồi đếm số phần đã chia. Độ chính xác từ tốt đến "
               "rất tốt, đo được chất lỏng nhớt và không cần đoạn ống thẳng, nhưng gây tổn thất "
               "áp suất không hồi phục và các bộ phận chuyển động bị mòn."))

    b.append(h4("1.5 Nhiệt độ", "1.5 Temperature"))
    b.append(p("Nhiệt độ đo bằng Kelvin, Celsius, Fahrenheit hoặc Rankin. Khác với ba đại lượng "
               "lớn còn lại, ở nhiều ứng dụng cảm biến tách rời bộ phát. Bộ phát hoặc bộ khuếch "
               "đại có thể nằm trong vỏ cảm biến, hoặc đặt xa trong hộp hiện trường chứa nhiều bộ "
               "phát nhiệt độ, trong phòng điều khiển, hoặc đầu ra cảm biến nối thẳng tới máy ghi "
               "nhiệt độ, DCS hoặc PLC."))
    b.append(p("<b>Cặp nhiệt điện.</b> Đây là loại cảm biến phổ biến nhất. Cặp nhiệt điện dựa trên "
               "nguyên lý hai dây làm bằng vật liệu khác nhau nối ở hai đầu sẽ sinh điện thế giữa "
               "hai đầu; điện thế này là hàm của vật liệu và hiệu nhiệt độ giữa hai đầu. Nhiều "
               "vật liệu được dùng thông thường: cặp kim loại cơ bản dùng dưới 1000 độ C gồm "
               "iron/constantan (Type J), Chromel/Alumel (Type K) và một số loại khác; cặp kim "
               "loại quý dùng tới khoảng 2000 độ C gồm hợp kim tungsten-rhenium và các loại khác."))
    b.append(p("Điện thế sinh ra tính bằng millivolt và là hàm phi tuyến của nhiệt độ. Trên thực "
               "tế một đầu đặt gần vật cần đo, đầu kia nối thiết bị. Vì vật liệu cặp nhiệt điện "
               "thường không tốt cho việc truyền tín hiệu, dây có đặc tính tương tự được dùng khi "
               "thiết bị đo đặt xa."))
    b.append(p("Hình 1-12 · Hai sơ đồ cặp nhiệt điện."))
    b.append(fig(12, F.fig_f112()))
    b.append(p("<b>Đầu dò nhiệt độ điện trở (RTD).</b> RTD làm bằng dây hoặc sợi kim loại, hoặc vật "
               "liệu bán dẫn, đổi điện trở khi nhiệt độ thay đổi. Dùng platinum, nickel, tungsten "
               "và kim loại khác có điện trở suất cao, hệ số nhiệt của điện trở tốt, độ dẻo hoặc "
               "độ bền kéo tốt và trơ hóa học với vật liệu đóng gói, cách điện. Khi vật liệu là "
               "bán dẫn, cảm biến gọi là thermistor."))
    b.append(p("Thay đổi điện trở đo bằng mạch cầu. Vì điện trở dây nối cũng thay đổi theo nhiệt "
               "độ môi trường và ảnh hưởng đến kết quả, dây thứ ba từ nhánh cầu khác được dùng để "
               "cân bằng thay đổi đó. RTD chính xác hơn cặp nhiệt điện nhưng kém bền hơn và không "
               "dùng được ở nhiệt độ cao bằng."))
    b.append(p("Mọi loại thiết bị đo nhiệt độ đều đáp ứng chậm vì nhiệt phải dẫn qua vỏ bảo vệ và "
               "qua thermowell nếu có. Đặt well (hoặc cảm biến trần) sao cho thấy vận tốc dòng "
               "quy trình cao nhất giúp giảm trễ, cũng như để cảm biến tiếp xúc với well. Tuy "
               "nhiên cặp nhiệt điện trần chạm vỏ hoặc well tạo tiếp địa và cần bộ khuếch đại cô "
               "lập."))

    b.append(h4("1.6 Thiết bị thông minh", "1.6 Smart Instruments"))
    b.append(p("Từ điển Automation, Systems, and Instrumentation Dictionary của ISA định nghĩa "
               "thiết bị “thông minh” là thiết bị dựa trên vi xử lý, có thể lập trình, có bộ nhớ, "
               "có thể liên lạc từ xa, có khả năng báo lỗi, tính toán và tự chẩn đoán. Định nghĩa "
               "không nói rõ phải truyền số, nhưng thực tế các thiết bị này đều truyền số."))
    b.append(p("Với một số chuyên gia, cách dùng phổ thông gọi bộ phát dùng HART là “smart”, còn "
               "bộ phát truyền fieldbus chỉ là “fieldbus transmitter”. Dù tên gọi thế nào, các "
               "bộ phát này mang lại lợi ích lớn:"))
    b.append(ul([
        "Hiệu chỉnh có thể đổi từ xa bằng vài nút trên máy chỉnh cầm tay nối bất kỳ đâu vào dây "
        "tín hiệu, hoặc nhập từ máy tính nối hệ thống quản lý điều khiển/tài sản. Không cần mang "
        "đồ đến hiện trường, tạo áp suất và vặn vít cho đến khi dải cell dP đổi giá trị mới. Việc "
        "đọc thông tin “smart” này vượt quá khả năng của hệ thống điều khiển thế hệ cũ, và nhu "
        "cầu năng lực đó là một phần lý do nâng cấp hệ thống điều khiển.",
        "Nhiều thiết bị đo và báo cáo nhiều biến: ví dụ bộ phát áp suất cũng có thể báo nhiệt độ.",
        "Bộ phát có thể báo thông số của chính nó như số model, vật liệu chế tạo, hiệu chỉnh, số "
        "tag và các mục khác.",
        "Nhiều loại hỏng hóc tự thiết bị phát hiện và báo cáo — lý tưởng tới hệ thống quản lý tài "
        "sản, rồi tới hệ thống quản lý bảo trì máy tính hóa (CMMS) để phát lệnh sửa chữa.",
        "Bộ phát theo dõi thông số nội bộ: ví dụ đồng hồ Coriolis có thể báo dòng kích thích, "
        "tần số ống và các biến khác hỗ trợ khắc phục sự cố và phát hiện sai số.",
        "Một số bộ phát còn nhận thấy thay đổi mức nhiễu của tín hiệu và liên hệ với ống nối quy "
        "trình bị tắc, từ đó yêu cầu sửa chữa.",
    ]))

    b.append(h4("1.7 Tài liệu tham khảo", "1.7 References"))
    b.append(refs([
        "Anderson, Norman A. Instrumentation for Process Measurement and Control. Third Edition. "
        "CRC Press, 1998.",
        "Boyes, Walt, Editor. Instrumentation Reference Book. Third Edition. "
        "Butterworth-Heinemann, 2003.",
        "Coggan, D.A., Editor. Fundamentals of Industrial Control. Second Edition. Practical "
        "Guides for Measurement and Control Series. ISA, 2005.",
        "Goettsche, L. D., Editor. Maintenance of Instruments and Systems. Second Edition. "
        "Practical Guides for Measurement and Control Series. ISA, 2005.",
        "Hashemian, H. M. Sensor Performance and Reliability. ISA, 2005.",
        "Hughes, T. A. Measurement and Control Basics. Third Edition. ISA, 2002.",
        "ISA. The Automation, Systems, and Instrumentation Dictionary. Fourth Edition. ISA, 2003.",
        "Lipták, Béla G., Editor-in-Chief. Instrument Engineer’s Handbook: Process Measurement "
        "and Analysis, Volume I, Fourth Edition. ISA &amp; CRC Press, 2003.",
    ]))

    b.append(h4("1.7.1 Lời cảm ơn", "1.7.1 Acknowledgment"))
    b.append(p("Tác giả cảm ơn Endress+Hauser cho phép trích nhiều tài liệu từ tài liệu đào tạo "
               "nhân viên có tên Instrumentation Prerequisites."))

    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("Vernon L. Trevathan, PE, PMP, có 40 năm làm việc trong điều khiển quá trình và "
               "quản lý dự án, chủ yếu tại Monsanto Chemical Co. ở các vị trí quản lý kỹ thuật "
               "và sản xuất cấp cao. Ông cũng từng là Phó Chủ tịch Benham Co. phụ trách văn phòng "
               "tích hợp hệ thống St. Louis và St. Paul. Là ISA Fellow, hiện ông tư vấn và giảng "
               "dạy về quản lý dự án tự động hóa và điều khiển nói chung, đồng thời chủ trì CAP "
               "Steering Team của ISA."))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("1 — " + TITLE_EN, "1 — " + TITLE_EN)]

    # ---------------------------------------------------------------- preface
    b.append(h3("Preface to the Second Edition", "Preface to the Second Edition"))
    b.append(p("<b>“AutoBoK”</b> is already making an impact by defining the automation profession "
               "more clearly, both to practitioners and to academicians improving automation "
               "curricula, and by helping automation professionals prepare for the Certified "
               "Automation Professional (CAP) exam."))
    b.append(p("Circumstances allowed revisions sooner than expected. The team providing technical "
               "expertise for ISA's new CAP self-study programme, the “ISA CAP Learning System” — "
               "Lee Lane, Nick Sands and Joe Bingham — identified areas for improvement and made "
               "the changes happen, producing a much better book."))
    b.append(p("Analog Communications, Motion Control and Electrical Installations were "
               "strengthened. Digital Communications, Industrial Networks and Maintenance received "
               "minor changes, and two topics were added: Continuous Emissions Monitoring Systems "
               "and Custom Software. An appendix on Control Equipment Structure was also added, "
               "giving historical detail useful for understanding how automation systems are "
               "structured today."))
    b.append(p("Before the 1970s, when programmable control hardware for discrete applications began "
               "to see widespread use, discrete control was much harder and limited in "
               "functionality. Available analog controllers, however, were very capable for "
               "continuous control, so most complex control work and most automation professionals "
               "worked on process applications."))
    b.append(p("Today virtually all new control is performed in programmable devices that serve "
               "both discrete and continuous applications well. The tremendous opportunities in "
               "manufacturing, discrete and motion applications have nevertheless overtaken "
               "continuous applications, and a large fraction of automation professionals now work "
               "outside the process industries. Many devices can handle all three kinds of "
               "application, but each is best suited to a particular area, shaped by the "
               "historical expectations of that manufacturing area and the real requirements of "
               "the automation task."))
    b.append(p("<i>April 2006.</i>"))

    b.append(h3("Preface to the First Edition", "Preface to the First Edition"))
    b.append(p("This book is intended to be read and studied by automation professionals and by "
               "those learning about automation, not merely used to look up facts and figures. It "
               "contains so much technical information that it also works as a reference."))
    b.append(p("Each topic was written by a highly respected expert or experts, so there is far "
               "more detail than a typical overview would contain, while each topic remains short "
               "enough to read like a summary. The book emerged from the work to develop ISA's CAP "
               "programme, though its value is much broader than help with that exam."))
    b.append(p("The topics represent <b>the scope of automation application</b>. “Automation” covers "
               "everything traditionally called instrumentation, instruments and control, process "
               "control, process automation, control systems, automation and control, manufacturing "
               "control, manufacturing automation and system integration. Automation professionals "
               "direct, design and deploy systems and equipment for manufacturing and control."))
    b.append(p("Many organisations have developed documents defining their knowledge base, often "
               "called a Body of Knowledge. Some are bibliographies of relevant literature, some "
               "critique the literature, and some survey the topics. This book is clearly the "
               "last kind. Because it holds only a small fraction of all automation knowledge, it "
               "might be called an “Overview”, “Summary” or “Introduction”. Following the lead of "
               "the Project Management Institute's A Guide to Project Management Body of "
               "Knowledge, now an ANSI standard, many organisations use the “Guide to…” name; this "
               "book follows that usage."))
    b.append(p("The book serves as a technical summary for people who need a comprehensive "
               "perspective in their jobs, including:"))
    b.append(ul([
        "Automation professionals who need the basics of an unfamiliar topic, to judge whether it "
        "is useful in their current application or to begin learning a technology they have been "
        "assigned to use.",
        "Anyone who knows something about a topic but needs a better understanding of the range "
        "of information in it.",
        "Academicians who need guidance in developing and improving curricula or courses and wish "
        "to expand their own knowledge and that of their students.",
        "Managers who need a better perspective on all aspects of automation in order to set "
        "direction and make staffing decisions.",
        "People in related fields, such as information technology, who need a comprehensive "
        "understanding of automation to work on manufacturing-related systems and plant-floor "
        "information systems.",
        "Students, novices and others evaluating career decisions.",
        "Those studying for ISA's CAP exam.",
    ]))
    b.append(p("To serve all these readers, each of the 35 topics had to be understandable to "
               "someone who knew very little about it while remaining useful to the experienced, "
               "and had to contain real technical information rather than a newsy overview. Some "
               "readers will find the material fully meets their needs; others will need more "
               "depth and can follow the references at the end of each topic."))
    b.append(p("The book tries to cover the topics in the CAP exam scope, but many exam questions "
               "will not be covered here because questions can come from any automation book or "
               "referred paper. A good knowledge of this material is nevertheless a big step "
               "towards CAP preparation."))
    b.append(p("The organisation of the 35 topics is somewhat arbitrary, developed over more than "
               "a year of trying to capture as many topics as possible in logical categories. The "
               "continuous numbering from 1 to 35 indicates that the topics themselves are the "
               "most important headings; the seven categories are for convenience only. Deciding "
               "what to leave out was as hard as deciding what to include: older technologies "
               "less used today, very specialised technologies, rarely used techniques and "
               "industry-specific applications were omitted for lack of space. Chemical and "
               "refining engineers may regard distillation column control as basic, but most "
               "automation professionals today hardly know or care what a distillation column is."))
    b.append(p("If your area seems slighted or an important topic is missing, ISA welcomes "
               "suggestions for future editions; errors and unclear passages can be sent to "
               "info@isa.org. The idea came from Ken Baker of the CAP Steering Team and was "
               "championed from the start by Chip Lee of the ISA staff. Lois Ferson identified "
               "authors and persuaded them to deliver comprehensive technical documents in fewer "
               "words than they imagined possible; Jim Strothman edited format and style. Above "
               "all, the authors of the 35 topics — about a third of them ISA Fellows — made the "
               "book possible."))
    b.append(p("<i>September 2005 — Vernon Trevathan.</i>"))

    # ---------------------------------------------------------------- topic 1
    b.append(h3("Topic 1 — Process Instrumentation", "Topic 1 — Process Instrumentation"))
    b.append(p("<i>By Vernon L. Trevathan.</i>"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul(["Pressure", "Level", "Flow", "Temperature", "Smart Instruments"]))

    b.append(h4("1.1 Introduction", "1.1 Introduction"))
    b.append(p("Good control requires measurements that are accurate, reliable, responsive and "
               "maintainable. These factors depend on the measurement principle chosen, the "
               "detailed specifications and features of the instrument selected, how well the "
               "instrument and its installation are maintained, and especially the installation "
               "details."))
    b.append(p("The vast majority of physical measurements in processes are the big four: flow, "
               "pressure, level and temperature. This topic focuses on the more popular methods "
               "of measuring these variables; analytical measurements are covered in the next "
               "topic. Although it is called “process” instrumentation because most applications "
               "are in process and utility service, much of it is used in other automation areas "
               "wherever continuous measurements are needed."))
    b.append(p("Much of the focus is on compact “transmitters” that combine the sensor and "
               "communicating electronics in one package. Some temperature measurements are an "
               "exception because the sensor and electronics are often separate. Names change "
               "with the application: level transmitters become level gauges and flow "
               "transmitters become flowmeters."))

    b.append(h4("1.1.1 Measurement Concepts", "1.1.1 Measurement Concepts"))
    b.append(p("All continuous measurements share accuracy, repeatability, linearity, turndown "
               "and speed of response."))
    b.append(p("<b>Accuracy</b> is the ratio of error to full-scale output, generally expressed as "
               "a percentage of span. <b>Repeatability</b> describes how well an instrument gives "
               "the same output for the same input applied in the same way over a short period, "
               "also usually expressed as a percentage of span. <b>Linearity</b> applies only to "
               "measurements that should be linear; it is then the percentage deviation of the "
               "measurement from a straight line against the actual value."))
    b.append(p("<b>Response speed</b> is the time required for the measured value to rise to within "
               "a stated percentage of its final value after a step change in the actual value. A "
               "98% response time indicates how soon a good measurement becomes available, but it "
               "is much longer than a first-order time constant; the first-order time constant "
               "matters most for loop performance. Hysteresis, dead band and stiction are mainly "
               "associated with mechanical equipment such as control valves and do not normally "
               "apply to electronic transmitters."))
    b.append(p("Instruments can generally be adjusted for span and zero. <b>Span error</b> is how "
               "closely the full-scale output matches a full-span change in the actual variable, "
               "usually expressed as a percentage of span. <b>Zero error</b> is the output at the "
               "low end of the span, also as a percentage of span; it creates a constant offset."))
    b.append(p("<b>Turndown ratio</b> is the ratio of maximum to minimum measurable value. If the "
               "maximum flow is 100 gallons per minute (gpm) and the turndown ratio is 3 (typical "
               "for an orifice), the minimum accurate flow is 33 gpm. With a turndown of 100 "
               "(possible for a Coriolis meter), the minimum is 1 gpm."))

    b.append(h4("1.2 Pressure", "1.2 Pressure"))
    b.append(p("Transmitters for measuring liquid or gas pressure are common in process and "
               "utility applications, used both for actual pressure and frequently for level and "
               "flow measurement."))
    b.append(p("Pressure is generally measured in pounds per square inch or inches of water "
               "column. It may measure pressure above atmospheric (positive only, “gauge”), "
               "above or below atmospheric (positive and negative, “compound range”), or above "
               "absolute zero (“absolute”). At sea level atmospheric pressure is 14.7 pounds and "
               "varies about 0.5 psi per 1,000 feet of elevation."))
    b.append(p("Measurements can be simple pressure (one input port) or differential pressure (two "
               "ports). Differential pressure transmitters are critical: measuring a small "
               "difference such as 20 inches of water in the presence of a high common pressure "
               "of 1,000 pounds cannot be done by measuring each pressure and subtracting "
               "electronically, because transmitter and subtraction errors would make the result "
               "hopelessly inaccurate."))
    b.append(p("The ideal gas law says pV/T is constant, where p is pressure, V volume and T "
               "absolute temperature; pressure therefore depends strongly on temperature and "
               "volume. Although manometers, Bourdon tubes and bellows are available, most "
               "transmitters today sense the deflection of a diaphragm. The sensing device is a "
               "strain gauge or similar technique, often on a secondary diaphragm for temperature "
               "and shock protection. Figure 1-1 shows the internals of a differential-pressure "
               "transmitter and the secondary diaphragm coupled by oil-filled channels. The "
               "sensor output is amplified for transmission; the sensor is analog whether the "
               "signal conditioning and transmission are digital or analog."))
    b.append(p("The diaphragm touching the process fluid must withstand process temperature and "
               "corrosion; thin diaphragms have little tolerance for corrosion. They are "
               "available in stainless steel, various alloys and ceramic."))
    b.append(fig(1, F.fig_f101()))
    b.append(p("Transmitters may connect to the process by tubing, or the diaphragm can be mounted "
               "flush to the vessel using a transmitter configured for that purpose. Some prefer "
               "a location with convenient maintenance access, which may require long tubing "
               "runs; others prefer close coupling to reduce leakage, plugging and filling "
               "problems. In short, choose easy access when something goes wrong, or reliability "
               "so that it is less likely to go wrong."))
    b.append(p("Span and zero calibration is a major issue with analog pressure transmitters. "
               "Digital transmitters tend to be far more accurate and stable and offer other "
               "functional advantages. Instrument technicians have long used portable pressure "
               "sources to calibrate span: valve the transmitter off from the process, connect "
               "the source, and compare the transmitter output with a known pressure gauge. With "
               "analog instruments this is the only way to change span, for example from 0-100 in. "
               "H2O to 0-200 in. H2O. Digital calibration can be done entirely in the electronics "
               "and remotely over the communications wiring, and digital transmitters today are "
               "likely to be more accurate than the gauge carried into the field, so field "
               "calibration is diminishing."))

    b.append(h4("1.3 Level", "1.3 Level"))
    b.append(p("Level measurements of liquids or solids are used extensively in bulk "
               "manufacturing, storage facilities and utilities. They may provide accurate "
               "inventory, reveal the contents of a vessel where reactions occur, or simply keep a "
               "tank from overflowing or emptying. For solids or liquids the surface location may "
               "be measured directly; for liquids level can be inferred from pressure at the tank "
               "bottom, and in difficult applications the tank can be weighed. Solid level is "
               "often inaccurate because the surface forms an upward cone under the filling point "
               "or a downward cone over the discharge."))
    b.append(p("Even liquids may have turbulent surfaces from boiling or agitation, causing errors "
               "in some level measurements."))

    b.append(h4("1.3.1 Direct Level Measurement", "1.3.1 Direct Level Measurement"))
    b.append(p("<b>Float.</b> The most obvious method uses a float to determine liquid level. It is "
               "used in process service but is perhaps most important in very large tanks holding "
               "expensive contents, where it is called tank gauging. For maximum accuracy the "
               "system also accounts for vessel shape changes from atmospheric temperature and "
               "fill bloating, and many other apparently minor effects. The float connects by "
               "cable or tape to a measuring device outside the tank that precisely measures the "
               "distance to the float."))
    b.append(p("<b>Ultrasonic and radar (microwave).</b> These send a pulsed wave from the top of "
               "the tank; it strikes the material surface and reflects back, and distance is "
               "derived from transmission time. Ultrasonic measurement has no process contact and "
               "suits many liquids and bulk products, but the process must not produce too much "
               "surface foam and it is unsuitable for high temperature, pressure or vacuum. Radar "
               "works on most liquids and is independent of pressure, temperature and vapour, but "
               "the measurement may be lost through heavy agitation or foam. Radar prices are "
               "approaching ultrasonic prices and radar is the fastest-growing level type."))
    b.append(p("<b>Capacitance.</b> A metal probe stands vertically in the tank, insulated from "
               "the tank wall. Probe and wall form a capacitor whose value depends on the amount "
               "of material and the medium between them. With only vapour present the capacitance "
               "is low; it rises incrementally as the material covers the probe. The method suits "
               "liquids or solids, has no moving parts and handles highly corrosive media, but is "
               "limited with products whose electrical properties change and may be sensitive to "
               "coatings on the probe. Sensor selection is critical, especially if the sensed "
               "material is conductive."))
    b.append(p("<b>Radioactive.</b> A point or strip source is placed outside one side of the tank "
               "and a radiation detector (Geiger counter), or a series of detectors, on the "
               "other. The radiation reaching the detectors depends on the amount of material in "
               "the tank. This type is expensive and needs stringent personnel safety and "
               "licensing, so it is a last resort. The measurement is very nonlinear unless a "
               "strip source and a series of detectors are used."))

    b.append(h4("1.3.2 Inferring Level from Head Measurement",
                "1.3.2 Inferring Level from Head Measurement"))
    b.append(p("<b>Displacer.</b> A displacer is a vertical body heavier than the fluid being "
               "measured. Partly submerged, it generates an upward force based on the difference "
               "between its weight and the liquid displaced. Because it is often installed in a "
               "vertical pipe attached at both ends to the tank, it sees a very still surface and "
               "is very accurate, though expensive to install and maintain."))
    b.append(p("<b>Bubbler.</b> A tube enters the tank from the top and connects to an air source. "
               "A needle valve is adjusted for a slow airflow at maximum level, shown by bubbles "
               "escaping at the tube bottom and usually by a flow indicator. Pressure downstream "
               "of the needle valve is measured and equals the head at the bottom of the tube. "
               "The method is very simple and widely used in open vessels and sumps."))
    b.append(p("<b>Differential pressure transmitter.</b> The most common way to determine liquid "
               "level is to measure pressure or head at a point in the tank below zero level. "
               "Because this is often a closed tank, the pressure in the vapour space at the top "
               "must also be measured and subtracted; a differential-pressure transmitter is "
               "ideal."))
    b.append(p("Process fluid in the tubing connecting the dP cell to the tank bottom must be "
               "allowed for in calibration. The top connection may be intended to contain only "
               "gas, which has little effect, but it often fills with liquid through condensation "
               "or an occasional high level. Conversely, if the tubing is intended to be liquid "
               "filled, the liquid may evaporate unless continually replenished by a purge flow. "
               "Either unintended condition causes significant reading error."))
    b.append(p("Transmitters are available that bolt flush to the tank bottom, eliminating the "
               "tubing connection, and others with a hydraulic filled tube between the dP cell "
               "diaphragm and a remote diaphragm. The remote diaphragms mount flush at the top "
               "and bottom of the tank, eliminating all tubing containing process fluid. Figure "
               "1-2 shows a dP transmitter with diaphragm seals. Filling these systems requires "
               "utmost care to remove all air bubbles before adding hydraulic fluid. Despite "
               "their cost, filled systems are popular and some companies use them for all "
               "appropriate applications. Because head depends on both level and density, density "
               "changes introduce errors into the level calculation."))
    b.append(fig(2, F.fig_f102()))

    b.append(h4("1.3.3 Level Switches", "1.3.3 Level Switches"))
    b.append(p("Because high and low levels are so important, level switches often replace a "
               "continuous measurement. Types include a rotating paddle wheel for solids and a "
               "tuning fork for liquids or solids."))
    b.append(p("In the paddle type, a motor rotates the paddle through a clutch. When material "
               "covers the paddle it stalls and triggers a microswitch. In the tuning-fork type, "
               "a piezoelectric crystal drives the fork at its resonant frequency in air. When "
               "immersed in liquid, the resonant frequency shifts by approximately 10-20%, and a "
               "receiver crystal detects the shift. Figure 1-3 shows a tuning-fork switch. Forks "
               "used for solids and particulates also vibrate at resonance, but detection comes "
               "from the reduced amplitude of fork motion when covered. These switches are low "
               "cost and likely more accurate and reliable than continuous level measurement, "
               "even if buildup occurs on the sensor."))
    b.append(fig(3, F.fig_f103()))

    b.append(h4("1.4 Flow", "1.4 Flow"))
    b.append(p("This discussion focuses on flow in closed pipes. Open-channel flow is not covered, "
               "though it is an important measurement in large utility streams."))
    b.append(p("Flow is laminar or turbulent depending on flow rate and viscosity, predicted by "
               "the Reynolds number, the ratio of inertial to viscous forces:"))
    b.append(eq("Re = 123.9 ρ V D / μ", "1-1"))
    b.append(p("Here Re is Reynolds number, ρ density in lbs./ft.³, V average velocity in ft/sec., "
               "D pipe diameter in inches and μ viscosity in centipoises. Re below 2000 indicates "
               "laminar flow and above 4000 turbulent flow. Some velocity meters need values "
               "above 20,000 to be certain the flow is truly turbulent and that a good average "
               "velocity profile exists for measurement from a single point. Most liquid flows are "
               "turbulent, while highly viscous flows such as polymers or very low flow rates are "
               "laminar."))
    b.append(p("Flow measurements may be of average velocity, velocity at one point, volume of "
               "material flowing or mass of material. Velocity measurements in particular require "
               "the stream velocity to be fairly consistent across the pipe diameter; less than "
               "fully turbulent flow creates lower velocities near the wall."))
    b.append(p("Fittings, valves and anything other than straight open pipe upstream of the sensor "
               "cause velocity variations across the diameter. Figure 1-4 illustrates variations "
               "from pipe fittings. To achieve uniform flow, flowmeters require straight pipe runs "
               "upstream and downstream, expressed as a number of straight open pipe diameters. "
               "For a 6-inch pipe, 20 diameters is 10 feet. There are no consistent "
               "recommendations even for one meter type; the manufacturer's recommendations are "
               "best. They vary from 1 to 20 or more upstream diameters, with fewer downstream."))
    b.append(p("Flow measurements fall into four categories: inferential, velocity, mass and "
               "volumetric methods."))
    b.append(fig(4, F.fig_f104()))

    b.append(h4("1.4.1 Inferential Methods", "1.4.1 Inferential Methods"))
    b.append(p("Placing an obstruction in the flow path increases velocity and drops pressure. The "
               "difference between that pressure and the pipe pressure measures flow rate for "
               "most liquids, gases and vapours, including steam. In turbulent flow the "
               "differential pressure is proportional to the square of flow rate."))
    b.append(p("An orifice plate is the most common obstruction, and differential pressure across "
               "an orifice is used more than any other flow measurement. The installed base of "
               "orifice meters is probably as great as all other flowmeters combined. The plate "
               "is a metal disc, typically with a round hole, held between pipe flanges. "
               "Differential pressure is measured at the flanges immediately upstream and "
               "downstream or further away. Calculation formulas for a given orifice size and tap "
               "location are well developed, so no field calibration against actual flow is "
               "needed, although the dP cell may need calibration."))
    b.append(p("Orifice measurements are relatively cheap to buy but costly to install and "
               "operate, because they create a fairly large unrecoverable pressure loss. Turndown "
               "is low, partly from the squared relationship. Orifices suit high temperature and "
               "pressure and are best for clean liquids, gases and low-velocity steam. They need "
               "long straight runs upstream and downstream and suffer errors from velocity "
               "variations and wear or buildup on the plate, so they are not generally very "
               "accurate even with highly accurate transmitters. Other obstructions include "
               "venturis and flow tubes with less unrecoverable loss; a Pitot tube inserts into "
               "large pipes or ducts to measure differential pressure."))
    b.append(fig(5, F.fig_f105()))

    b.append(h4("1.4.2 Velocity Methods", "1.4.2 Velocity Methods"))
    b.append(p("<b>Magnetic flowmeters.</b> These rely on motion between a conductor, the flowing "
               "fluid, and a magnetic field developing a voltage in the conductor proportional to "
               "fluid velocity. Coils outside the pipe generate a pulsed DC magnetic field. The "
               "measured material flows through a meter tube lined with a non-conductive material "
               "such as Teflon, polyurethane or rubber. Measuring electrodes protrude through the "
               "liner, contact the fluid and sense the generated voltage; Figure 1-6 shows the "
               "coils and electrodes."))
    b.append(p("The fluid must be conductive, but there are few other restrictions — most aqueous "
               "fluids are suitable. Reynolds-number limitations are fewer; the instrument is the "
               "full pipe diameter so there is no pressure loss; sizes range from 1/8 inch to 10 "
               "feet; the fluid may be liquids, slurries and suspended solids; and straight-run "
               "requirements are minimal. Figure 1-7 shows two very large meters, widely used in "
               "utility and process applications and especially common in Europe. Calibration is "
               "set at the factory and rarely checked in the operating facility."))
    b.append(fig(6, F.fig_f106()))
    b.append(fig(7, F.fig_f107()))
    b.append(p("<b>Vortex shedding flowmeters.</b> These measure the frequency of vortices shed "
               "from a blunt obstruction called a bluff body in the pipe. As flow divides around "
               "it, vortices form on each side of the divided stream. The rate of vortex creation "
               "is proportional to stream velocity. Since each vortex is a low-pressure area, the "
               "presence-then-absence of low pressure is counted and the count is proportional to "
               "velocity. Vortex meters measure liquids, gases or steam accurately and tolerate "
               "fouling. They are accurate at low flow rates and independent of material "
               "characteristics, but require long straight runs. Accuracy is often stated as a "
               "percentage of flow rate rather than full scale, which shows higher figures, but "
               "below a certain flow they cannot measure at all because the Reynolds number is "
               "too low for vortices to shed."))
    b.append(fig(8, F.fig_f108()))
    b.append(p("<b>Turbine meters.</b> A multi-bladed rotor is supported by bearings in the pipe. "
               "The flowing fluid drives the rotor at a speed proportional to fluid velocity. A "
               "magnetic pickup outside the pipe senses blade movement, and the number of blade "
               "tips passing the pickup gives rotor speed. These meters are highly accurate for a "
               "defined viscosity and suit very high and low temperatures and high pressures, "
               "but they are sensitive to viscosity changes and the rotor is easily damaged by "
               "overspeed. Because of the relatively high failure rate of moving parts, they are "
               "less used than in the past."))
    b.append(fig(9, F.fig_f109()))
    b.append(p("<b>Ultrasonic flowmeters.</b> These send sound waves through the flowing stream. "
               "They measure either the Doppler shift as waves bounce off particles in the stream "
               "or the time difference between waves travelling with and against the flow; either "
               "method gives a signal proportional to flow velocity. Doppler works with liquids "
               "carrying suspended solids, and transit time works with liquids and gases. "
               "Ultrasonic meters are non-invasive but relatively low in accuracy. A clamp-on "
               "meter, shown in Figure 1-10, needs no pipe connection; because it is easy to "
               "install it can be used temporarily to verify a permanently installed meter. One "
               "meter covers several sizes, making it especially cost-effective in large sizes."))
    b.append(fig(10, F.fig_f110()))

    b.append(h4("1.4.3 Mass Methods", "1.4.3 Mass Methods"))
    b.append(p("Mass flowmeters measure actual mass flow. Although mass flow can be calculated from "
               "a velocity or inferential measurement plus variables such as temperature for "
               "known fluids, only one meter type commonly measures liquid mass directly: the "
               "Coriolis meter. It was once applied only where highly accurate mass flow was "
               "required; with lower prices, more configurations and easier installation it is "
               "now used more routinely."))
    b.append(p("The heart of a Coriolis meter is a tube or tubes vibrated at resonant frequency by "
               "magnetic drive coils. When fluid enters the tube during upward movement, it is "
               "forced to take on the vertical momentum of the tube. As the tube moves up in the "
               "first half-cycle, entering fluid resists and exerts a downward force; fluid at "
               "the discharge end has momentum in the opposite direction, and the difference "
               "twists the tube. Sensors at each end detect the twist as a phase difference "
               "directly proportional to mass flow rate."))
    b.append(p("Along with high accuracy and true mass flow, Coriolis meters need no upstream or "
               "downstream straight runs, are independent of fluid properties, require little "
               "maintenance and offer turndown ratios as high as one hundred. Originally available "
               "only as a double U-shape, they now come in many configurations; Figure 1-11 shows "
               "a single, straight, full-bore tube design. Coriolis meters are available in sizes "
               "up to 10 inches."))
    b.append(fig(11, F.fig_f111()))
    b.append(p("<b>Positive displacement meters.</b> These divide the stream into known volumes "
               "using vanes, gears, pistons or diaphragms and then count the segments. Accuracy "
               "ranges from good to excellent, they measure viscous liquids and need no straight "
               "runs, but they cause non-recoverable pressure loss and their moving parts wear."))

    b.append(h4("1.5 Temperature", "1.5 Temperature"))
    b.append(p("Temperature is measured in Kelvin, Celsius, Fahrenheit or Rankin. Unlike the other "
               "big four measurements, in many temperature applications the sensor is separate "
               "from the transmitter. The transmitter or amplifier may sit in the sensor housing, "
               "or remotely in a field box with several temperature transmitters, in the control "
               "room, or the sensor output may connect directly to a temperature logger, DCS or "
               "PLC."))
    b.append(p("<b>Thermocouples.</b> The most popular sensor type, thermocouples rely on two wires "
               "of dissimilar materials joined at either end generating a potential between the "
               "ends that depends on the materials and the temperature difference. Common base "
               "metal types work below 1000 degrees C, including iron/constantan (Type J), "
               "Chromel/Alumel (Type K) and others. Noble metal types work to about 2000 degrees "
               "C, including tungsten-rhenium alloys and others."))
    b.append(p("The potential is in millivolts and is a nonlinear function of temperature. In "
               "practice one end sits near the material being measured and the other connects to "
               "the instrument. Because thermocouple materials are not usually good transmission "
               "materials, wires with similar characteristics are used when the instrument is "
               "remote."))
    b.append(p("Figure 1-12 · Two thermocouple circuit drawings."))
    b.append(fig(12, F.fig_f112()))
    b.append(p("<b>Resistive temperature detectors (RTDs).</b> RTDs use metal wire or fibre, or "
               "semiconductor material, that changes resistance with temperature. Platinum, "
               "nickel, tungsten and other metals are chosen for high resistivity, a good "
               "temperature coefficient of resistance, ductile or tensile strength and chemical "
               "inertness with packaging and insulation. A semiconductor sensor is called a "
               "thermistor."))
    b.append(p("Resistance change is measured with a bridge circuit. Because connection-wire "
               "resistance also changes with ambient temperature and affects the reading, a third "
               "wire from another bridge leg balances that change. RTDs are generally more "
               "accurate than thermocouples but less rugged and limited to lower temperatures."))
    b.append(p("All temperature devices respond slowly because heat must conduct through a "
               "protective sheath and any installed thermowell. Placing the well or bare sensor "
               "where it sees the highest process velocity reduces lag, as does good sensor "
               "contact with the well. A bare thermocouple touching the sheath or well, however, "
               "creates a ground and requires an isolated amplifier."))

    b.append(h4("1.6 Smart Instruments", "1.6 Smart Instruments"))
    b.append(p("ISA's Automation, Systems, and Instrumentation Dictionary defines a “smart” "
               "instrument as microprocessor-based, programmable, with memory, able to communicate "
               "from a remote location, and capable of reporting faults, performing calculations "
               "and self-diagnostics. The definition does not explicitly require digital "
               "communication, but smart instruments do communicate digitally."))
    b.append(p("In common usage some professionals call HART transmitters “smart” and fieldbus "
               "transmitters simply “fieldbus transmitters”. Whatever the name, these transmitters "
               "offer major benefits:"))
    b.append(ul([
        "Calibration can be changed remotely by pressing a few buttons on a hand-held calibrator "
        "connected anywhere on the signal wiring, or by entering information from a computer "
        "connected to the control or asset management system. There is no need to go into the "
        "field with equipment, pump up pressure and turn screws until the dP cell span changes. "
        "Reading this smart information was beyond earlier control systems, and the need for it "
        "was part of the justification for some control system upgrades.",
        "Many instruments measure and report several variables: a pressure transmitter may also "
        "report temperature.",
        "A transmitter may report its own specifications, such as model number, materials of "
        "construction, calibration, tag number and other items.",
        "Many transmitter failures are detected and reported by the transmitter itself, ideally "
        "to an asset management system that reports to a computerized maintenance management "
        "system (CMMS) so a repair work order can be issued.",
        "The transmitter can monitor internal parameters: a Coriolis meter might report excitation "
        "current, tube frequency and other variables that assist troubleshooting and error "
        "detection.",
        "Some transmitters can even detect a change in signal noise level and relate it to plugged "
        "process connection tubing, then call for repair.",
    ]))

    b.append(h4("1.7 References", "1.7 References"))
    b.append(refs([
        "Anderson, Norman A. Instrumentation for Process Measurement and Control. Third Edition. "
        "CRC Press, 1998.",
        "Boyes, Walt, Editor. Instrumentation Reference Book. Third Edition. "
        "Butterworth-Heinemann, 2003.",
        "Coggan, D.A., Editor. Fundamentals of Industrial Control. Second Edition. Practical "
        "Guides for Measurement and Control Series. ISA, 2005.",
        "Goettsche, L. D., Editor. Maintenance of Instruments and Systems. Second Edition. "
        "Practical Guides for Measurement and Control Series. ISA, 2005.",
        "Hashemian, H. M. Sensor Performance and Reliability. ISA, 2005.",
        "Hughes, T. A. Measurement and Control Basics. Third Edition. ISA, 2002.",
        "ISA. The Automation, Systems, and Instrumentation Dictionary. Fourth Edition. ISA, 2003.",
        "Lipták, Béla G., Editor-in-Chief. Instrument Engineer’s Handbook: Process Measurement "
        "and Analysis, Volume I, Fourth Edition. ISA &amp; CRC Press, 2003.",
    ]))

    b.append(h4("1.7.1 Acknowledgment", "1.7.1 Acknowledgment"))
    b.append(p("The author thanks Endress+Hauser for permission to excerpt material from its "
               "employee training document titled Instrumentation Prerequisites."))

    b.append(h4("About the Author", "About the Author"))
    b.append(p("Vernon L. Trevathan, PE, PMP, has worked in process control and project management "
               "for 40 years, mostly with Monsanto Chemical Co. in senior engineering and "
               "manufacturing management positions. He was also Vice President of Benham Co. in "
               "charge of the St. Louis and St. Paul systems integration offices. An ISA Fellow, he "
               "now consults and teaches automation project management and general control, and "
               "chairs ISA's CAP Steering Team."))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
