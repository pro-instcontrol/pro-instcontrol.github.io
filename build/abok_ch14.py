# -*- coding: utf-8 -*-
"""ABOK Unit 14 — Topic 14, Control of Batch Processes.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 194-204
(printed pp. 191-201). Four figures, seven references and the singular author
bio are reproduced in EN and VI. No tables and no displayed equations.
"""
from abok_common import h2, h3, h4, p, ul, note, refs, fig
import abokfig14 as F

PAGES_SRC = 11
BYLINE = "Lynn W. Craig · ISA, 2006 (2nd ed.)"
TITLE_EN = "Control of batch processes"
TITLE_VI = "Điều khiển quá trình theo mẻ"

REFERENCES = [
    "ANSI/ISA-88 series of batch control standards.",
    "Parshall, J.H. and L.B. Lamb. Applying S88: Batch Control from a User’s "
    "Perspective. ISA, 2000.",
    "Fleming, D.W. and V. Pillia. S88 Implementation Guide: Strategic Automation "
    "for the Process Industries. McGraw-Hill, 1999.",
    "Fisher, T.F. and W. Hawkins. Batch Control Systems. 2nd Edition. ISA, "
    "Forthcoming.",
    "WBF.org - “The Forum for Manufacturing and Automation Professionals” "
    "(formally World Batch Forum). A wealth of papers and tutorials on batch "
    "related topics.",
    "www.batchcontrol.com - Technical information with a sense of humor.",
    "http://www.batchcentre.tudelft.nl/ - A batch knowledge center maintained "
    "by Delft University in the Netherlands.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> quá trình theo mẻ · "
                "cấu hình xử lý theo mẻ · mẻ so với liên tục · ANSI/ISA-88 · "
                "ISA-S88.01 · S88 · IEC 61512-1 · ISA S95 · nguyên tắc · "
                "process cell · unit · equipment module · control module · "
                "equipment entity · recipe · Unit Recipe · procedure · "
                "unit procedure · operation · phase · formula · schedule · "
                "General Recipe · Site Recipe · Master Recipe · Control Recipe")
    return ("<b>Key terms in this unit.</b> batch process · batch configuration · "
            "batch versus continuous control · ANSI/ISA-88 · ISA-S88.01 · S88 · "
            "IEC 61512-1 · ISA S95 · principles · process cell · unit · "
            "equipment module · control module · equipment entity · recipe · "
            "Unit Recipe · procedure · unit procedure · operation · phase · "
            "formula · schedule · General Recipe · Site Recipe · Master Recipe · "
            "Control Recipe")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch không đổi là −3: PDF trang 194 "
            "mang số in 191, các trang in 191–201 liền nhau, và PDF trang 205 / "
            "trang in 203 mở đầu Chủ đề 15 “Environmental”. Đầu đề chạy là "
            "`ADVANCED CONTROL TOPICS – III` ở trang chẵn và `Chapter 14: Control "
            "of Batch Processes` ở trang lẻ. Điểm nổi bật của chủ đề có mười một "
            "mục, không có mục Summary, dù 14.4 Summary vẫn hiện diện. Giữ nguyên "
            "các tên chuẩn hỗn hợp `ISA-S88.01`, `ANSI/ISA-88.01-1995`, `S88`, "
            "`ANSI/ISA-95.00.01-2000`, `ISA S95`, `IEC 61512-1` và `ANSI/ISA-88 "
            "series`. 14.2.2 viết `The hierarchy of equipment entities is shown "
            "in Figure 14-2.` với dấu chấm cuối, còn 14.3.2 giữ nguyên cụm `(see "
            "Figure 14-3), the most usual level` kèm dấu phẩy sau ngoặc. Giữ "
            "`mid-2005`, `more than 95%`, `essentially 100%`, `1985 or later`, "
            "`1995`, `as much as 50%` và `more than 40 years`. Năm nguyên tắc in "
            "`Principle #1`…`Principle #5` với dấu `#`; `Equipment Modularity.` và "
            "`Equipment Entities.` là mở đầu nghiêng. Chú thích hình in với dấu "
            "hai chấm, bản dịch dùng dấu chấm giữa. Tài liệu tham khảo giữ "
            "`Parshall, J.H. and L.B. Lamb`, `V. Pillia`, `2nd Edition. ISA, "
            "Forthcoming.`, `WBF.org - “The Forum for Manufacturing and Automation "
            "Professionals” (formally World Batch Forum)` (dùng formally, không "
            "phải formerly), các URL trần `www.batchcontrol.com` và "
            "`http://www.batchcentre.tudelft.nl/`. Tiểu sử dùng dấu nháy đơn "
            "thẳng trong `world's`, nhưng dấu nháy cong trong `Control "
            "magazine’s Hall of Fame` và `ISA’s InTech magazine`. Nhãn hình giữ "
            "`Loop &amp; Device Control (may be manual)`; mọi dấu &amp; trong HTML "
            "đều là `&amp;`. Không có ký tự CJK, không có từ cấm tiếng Tây Ban "
            "Nha và không có dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is unchanged at −3: PDF p.194 carries "
        "printed p.191, printed pp.191–201 are continuous, and PDF p.205 / "
        "printed p.203 begins Topic 15 “Environmental”. The running heads are "
        "`ADVANCED CONTROL TOPICS – III` on even pages and `Chapter 14: Control "
        "of Batch Processes` on odd pages. The Topic Highlights contain eleven "
        "items and no Summary item, although 14.4 Summary is present. Mixed "
        "standard designations are retained: `ISA-S88.01`, "
        "`ANSI/ISA-88.01-1995`, `S88`, `ANSI/ISA-95.00.01-2000`, `ISA S95`, "
        "`IEC 61512-1` and `ANSI/ISA-88 series`. In 14.2.2 the cross-reference "
        "reads `The hierarchy of equipment entities is shown in Figure 14-2.` "
        "with a terminal period, and 14.3.2 keeps the malformed `(see Figure "
        "14-3), the most usual level` with the comma after the parenthesis. "
        "Retained numbers and dates: `mid-2005`, `more than 95%`, `essentially "
        "100%`, `1985 or later`, `1995`, `as much as 50%` and `more than 40 "
        "years`. The five principles print `Principle #1`…`Principle #5` with "
        "the `#`; `Equipment Modularity.` and `Equipment Entities.` are italic "
        "lead-ins. Figure captions are printed with a colon and use a middle "
        "dot here. Figure 14-3 prints the hierarchy `Procedure`, `Unit "
        "Procedure`, `Operation` and `Phase` with their right-hand definitions; "
        "Figure 14-4 labels the `Recipe Domain` and `Equipment Control Domain`. "
        "Reference punctuation is kept exactly: `Parshall, J.H. and "
        "L.B. Lamb`, `V. Pillia`, `2nd Edition. ISA, Forthcoming.`, "
        "`WBF.org - “The Forum for Manufacturing and Automation Professionals” "
        "(formally World Batch Forum)` (formally, not formerly), the bare URLs "
        "`www.batchcontrol.com` and `http://www.batchcentre.tudelft.nl/`. The "
        "bio uses a straight apostrophe in `world's`, but curly apostrophes in "
        "`Control magazine’s Hall of Fame` and `ISA’s InTech magazine`. A figure "
        "label prints `Loop &amp; Device Control (may be manual)`; every literal "
        "ampersand is escaped as `&amp;`. There are no CJK characters, no Spanish "
        "guard hits and no Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("14 — " + TITLE_VI, "14 — " + TITLE_EN)]
    b.append(h3("Chủ đề 14 — Điều khiển quá trình theo mẻ",
                "Topic 14 — Control of Batch Processes"))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Quá trình theo mẻ là gì?",
        "Tại sao lại dùng quá trình theo mẻ?",
        "Cấu hình xử lý theo mẻ điển hình",
        "Điều khiển quá trình theo mẻ so với liên tục",
        "Chuẩn ANSI/ISA-88 là gì?",
        "Các nguyên tắc",
        "Các module",
        "Công thức (Recipe)",
        "Lịch trình (Schedule)",
        "Liên kết công thức",
        "Kết nối tất cả lại với nhau",
    ]))

    b.append(h4("14.1 Quá trình theo mẻ là gì?", "14.1 What Is a Batch Process?"))
    b.append(p("Một quá trình theo mẻ nói chung được hiểu là quá trình trong đó "
               "một lượng vật liệu rời rạc được xử lý (hay chế biến) theo từng "
               "bước. Dù thiết bị có thể rất khác nhau, một cơ sở chế biến hóa "
               "chất theo mẻ thường gồm các bình chứa và thiết bị chế biến khác "
               "được nối với nhau bằng một mạng đường ống thích hợp. Mạng đường "
               "ống này nói chung được chia đoạn bằng van, ống mềm hoặc thiết bị "
               "chuyển hướng khác. Các tác nhân như bơm, áp suất công nghệ hoặc "
               "trọng lực tạo ra sự di chuyển của vật liệu. Năng lượng được đưa "
               "vào hoặc lấy ra thông qua các thiết bị như máy khuấy, bộ trao "
               "đổi nhiệt, áo bình chứa, v.v."))
    b.append(p("Một số quá trình theo mẻ được dành riêng cho một sản phẩm duy "
               "nhất hoặc một họ sản phẩm. Một số khác được thiết kế có chủ đích "
               "đủ linh hoạt để cho phép chế biến nhiều sản phẩm khác nhau. Một "
               "số có bộ thiết bị chế biến cố định, trong khi một số khác tùy "
               "chọn đưa vào hoặc loại bỏ một hay nhiều thiết bị chế biến. Một số "
               "được cấu hình lại theo thói quen bằng cách thay đổi mạng đường "
               "ống hoặc bằng cách đặt lại các van trong một mạng đường ống cố "
               "định. Có sự đa dạng đáng kể trong chế biến theo mẻ, và đó vừa là "
               "điểm mạnh vừa là chìa khóa tạo nên độ phức tạp của nó."))

    b.append(h4("14.1.1 Tại sao lại dùng quá trình theo mẻ?",
                "14.1.1 Why Have Batch Processes?"))
    b.append(p("Quan điểm chung về ngành công nghiệp chế biến đã chịu ảnh hưởng "
               "lớn từ hiệu quả và tính kinh tế của các nhà máy hóa chất liên tục "
               "quy mô lớn. Khả năng chế biến một lượng lớn vật liệu, điều khiển "
               "và tối ưu hóa quá trình, giảm thiểu năng lượng và các chi phí vận "
               "hành khác, tối đa hóa năng suất và dự báo chính xác yêu cầu nguyên "
               "vật liệu đều làm cho các phương án chế biến liên tục trở nên hấp "
               "dẫn. Tuy nhiên, nhu cầu chế biến theo mẻ hoặc theo từng bước vẫn "
               "còn—bất chấp những ưu điểm rõ rệt của công nghệ chế biến liên tục."))
    b.append(p("Có thể chọn công nghệ mẻ vì nhiều lý do. Lượng vật liệu cần sản "
               "xuất có thể nhỏ, làm cho tính kinh tế nghiêng về thiết bị đa năng "
               "có thể tạo ra nhiều sản phẩm khác nhau. Trong những tình huống "
               "khác, dùng công nghệ mẻ đơn giản là tốt hơn. Rượu vang được lên "
               "men theo từng lô (trong một số trường hợp là lô rất lớn). Đậu "
               "được rửa, cắt, nấu và đóng hộp theo các bước tuần tự, nhưng vẫn "
               "theo một hoặc nhiều lô. Màu sơn đặc biệt được sản xuất từng lô "
               "một. Thời gian đưa sản phẩm ra thị trường thường ngắn hơn nếu "
               "có thể giới thiệu sản phẩm trên thiết bị linh hoạt sẵn có. Có "
               "rất nhiều yếu tố thúc đẩy khác làm cho phương pháp mẻ trở nên "
               "hấp dẫn. Tuy nhiên, bất chấp sự đa dạng của các lý do, hầu hết "
               "các tác động đang hoạt động đều bắt nguồn từ nhu cầu kinh doanh "
               "chứ không phải từ công nghệ."))

    b.append(h4("14.1.2 Cấu hình xử lý theo mẻ điển hình",
                "14.1.2 Typical Batch Processing Configurations"))
    b.append(p("Các nhà máy mẻ thường được phân loại theo bố cục nhà máy và theo "
               "số lượng sản phẩm được sản xuất. Có thể tiện lợi chia các nhà máy "
               "này thành ba nhóm chung, theo loại hoạt động chế biến."))
    b.append(p("Loại đơn giản nhất là nhà máy lặp đi lặp lại cùng một trình tự "
               "theo cùng một cách mỗi khi được yêu cầu tạo ra một mẻ khác của "
               "sản phẩm duy nhất mà nó được thiết kế để sản xuất."))
    b.append(p("Loại nhà máy thứ hai phổ biến hơn. Trong trường hợp này, các quy "
               "trình chung vẫn được tuân theo, nhưng các thông số được thay đổi "
               "để tạo ra một họ sản phẩm khác nhau nhưng có đặc điểm chung. "
               "Điển hình cho loại nhà máy này là một công việc sản xuất sơn, "
               "trong đó nhiều màu hoặc cấp sơn khác nhau có thể được tạo ra bằng "
               "cách dùng về cơ bản cùng một trình tự các thao tác."))
    b.append(p("Loại nhà máy thứ ba thì linh hoạt và thường có thể cấu hình lại. "
               "Nó có thể tạo ra nhiều sản phẩm rất khác nhau; nó là loại phổ "
               "biến nhất, đồng thời cũng phức tạp nhất trong ba loại. Nó có xu "
               "hướng dùng cả thông tin công thức lẫn một quy trình cụ thể để "
               "mô tả việc chế biến riêng cho từng sản phẩm. Các quy tắc sản xuất "
               "sản phẩm thường được xác định bằng một recipe, trong đó nêu rõ "
               "cả trình tự các thao tác cần thực hiện lẫn các thông số xác định "
               "vật liệu, số lượng, tốc độ, nhiệt độ, v.v. Không có lý do gì quy "
               "trình của sản phẩm này bắt buộc phải giống quy trình của sản "
               "phẩm khác. Loại quá trình này khó điều khiển hơn một bậc độ lớn "
               "so với hai loại kia—và, vì nhiều lý do, là loại thông thường "
               "nhất."))

    b.append(h4("14.1.3 Điều khiển quá trình theo mẻ so với liên tục",
                "14.1.3 Batch versus Continuous Process Control"))
    b.append(p("Sự khác biệt cơ bản giữa điều khiển mẻ và điều khiển truyền "
               "thống hơn của các quá trình liên tục là nhu cầu điều khiển quy "
               "trình trong quá trình mẻ. Dĩ nhiên, bất kỳ quá trình liên tục "
               "nào cũng có quy trình khởi động và dừng máy cố hữu, nhưng những "
               "quy trình đó thường được thực hiện thủ công và phần nào biến "
               "mất khỏi chương trình điều khiển. Ở đó, quá trình có thể dành "
               "hơn 95% thời gian ở trạng thái ổn định, và các quy trình khởi "
               "động, dừng máy được xem là phần không đáng kể của toàn bộ hoạt "
               "động. Trong mẻ, quy trình gần như hoạt động trong suốt 100% thời "
               "gian quá trình vận hành. Rất khó bỏ qua nó."))
    b.append(p("Trước đây, điều khiển thủ công quy trình là một phần tiêu chuẩn "
               "trong hầu hết sản xuất theo mẻ. Các hệ thống mẻ đơn giản đôi khi "
               "được “tự động hóa” bằng các trình tự cố định, được triển khai "
               "với bộ điều khiển logic lập trình được (PLC), bộ lập trình trống "
               "(drum programmer) hoặc các thiết bị trình tự cố định khác. Các "
               "hệ thống có thể xử lý trình tự thay đổi cho quá trình linh hoạt "
               "không được phổ biến cho đến năm 1985 hoặc muộn hơn. Trong giai "
               "đoạn đó, một số sản phẩm điều khiển mẻ độc quyền đã xuất hiện, "
               "nhưng thuật ngữ, tính linh hoạt và tính năng khác nhau rất "
               "nhiều. Dù có sự quan tâm, vẫn không hình thành được một cách "
               "tiếp cận được chấp nhận rộng rãi đối với điều khiển mẻ."))
    b.append(p("Phần đầu tiên của chuẩn Điều khiển mẻ ISA-88, có tên "
               "ISA-S88.01, được công bố năm 1995 và đã thay đổi tất cả. Sau đó, "
               "nó được Viện Tiêu chuẩn Quốc gia Hoa Kỳ chấp nhận và đổi tên "
               "thành ANSI/ISA-88.01-1995. Tuy nhiên, nó vẫn được biết đến rộng "
               "rãi với tên S88. Chuẩn này cung cấp thuật ngữ chuẩn, một bộ "
               "nguyên tắc nhất quán nội bộ và một bộ mô hình phân cấp có thể "
               "áp dụng cho hầu như mọi quá trình theo mẻ. Trên thực tế, nó có "
               "thể (và đã) được áp dụng cho nhiều quá trình sản xuất khác đòi "
               "hỏi điều khiển theo quy trình."))

    b.append(h4("14.2 Chuẩn ANSI/ISA-88 là gì?",
                "14.2 What Is the ANSI/ISA-88 Standard?"))
    b.append(p("Thường được gọi là S88, đây là một chuẩn ANSI gồm năm phần. Phần "
               "đầu, Models and Terminology, xác định hầu hết các nguyên tắc "
               "quan trọng và là chủ đề của thảo luận này. Tuy nhiên, hai phần "
               "khác hướng theo ứng dụng đã được hoàn thành. Đó là Part 2: Data "
               "Structures and Guidelines for Language và Part 3: General and "
               "Site Recipe Models and Representation. Tính vào thời điểm viết "
               "này (mid-2005), Part 4: Batch Production Record vẫn chưa được "
               "công bố. Part 5: Recipe to Equipment Interface cũng chưa, và sẽ "
               "theo sau Part 4. Ngoài phiên bản ANSI/ISA, Ủy ban Kỹ thuật Điện "
               "Quốc tế (IEC) đã công bố một bản tương đương quốc tế—"
               "IEC 61512-1."))
    b.append(p("Chuẩn này cung cấp một ngôn ngữ điều khiển mẻ chung thông qua "
               "các mô hình và thuật ngữ, đồng thời xác định khung cho quản lý "
               "recipe phân cấp và phân đoạn quá trình. Nó không thay thế điều "
               "khiển truyền thống, mà xác định hai hoặc nhiều tầng điều khiển "
               "và chức năng ở phía trên các công nghệ truyền thống vốn tập "
               "trung vào điều khiển từng thiết bị riêng lẻ. Điều khiển truyền "
               "thống hầu như tập toàn bộ sự chú ý vào các vòng điều khiển và "
               "thiết bị. Điều khiển mẻ tập trung vào các chức năng theo quy "
               "trình và phối hợp thiết lập trạng thái hoặc điều kiện mục tiêu "
               "cho các vòng và thiết bị đó."))
    b.append(p("Điều khiển mẻ còn có một chức năng khác biệt. Trong khi việc thu "
               "thập và truyền dữ liệu sản xuất đã là đặc điểm phổ biến của "
               "điều khiển truyền thống trong nhiều năm, điều khiển mẻ tiến một "
               "bước đáng kể tới việc kết nối toàn bộ quá trình với hoạt động "
               "kinh doanh. Đã có một thay đổi đáng kể trong vai trò của điều "
               "khiển khi người ta nhận ra rằng cần phải điều khiển cả quy "
               "trình. Việc thêm quy trình như một loại điều khiển chính đã "
               "thay đổi mọi thứ. Đột ngột, không còn có thể bỏ qua cách tạo ra "
               "sản phẩm. Điều đó có nghĩa là chức năng điều khiển cũng phải "
               "“biết” khi nào tạo ra sản phẩm nào. Khía cạnh gây xáo trộn của "
               "nhận thức này là các kỹ sư điều khiển không thể tiếp tục ngồi "
               "trong một hang động thoải mái, chỉ quan tâm đến điều khiển một "
               "thiết bị hoặc nhóm thiết bị nhỏ, hoặc điều chỉnh vài biến quá "
               "trình tại một thời điểm. Ngoài tự động hóa và điều khiển, S88 "
               "còn mô tả một quy trình kinh doanh, vì tự động hóa hoạt động "
               "tốt nhất khi quá trình được kết nối tốt với hoạt động kinh "
               "doanh."))
    b.append(p("Dù thích hay không, với sự xuất hiện của "
               "ANSI/ISA-95.00.01-2000 - Enterprise-Control System Integration "
               "(thường được gọi là ISA S95) để hoàn tất kết nối, điều khiển "
               "(tự động hóa) không còn là một công nghệ cô lập mà nằm trong "
               "dòng chảy chính của hoạt động kinh doanh. Có thể điều khiển tốt "
               "hoặc kém, nhưng nếu các yêu cầu kinh doanh không được nhận diện "
               "đúng cách trong một quá trình theo mẻ thì chắc chắn sẽ kém."))

    b.append(h4("14.2.1 Các nguyên tắc", "14.2.1 Principles"))
    b.append(p("Chuẩn S88 đặt mục tiêu xác định một cách nhất quán chức năng "
               "điều khiển và thuật ngữ liên quan cần thiết để điều khiển một "
               "quá trình theo mẻ. Trong quá trình đó, một số nguyên tắc đã "
               "xuất hiện. Rất đáng xem lại một số nguyên tắc này trước khi đi "
               "sâu vào cấu trúc của điều khiển mẻ."))
    b.append(p("<b>Principle #1</b> <i>Nguyên tắc đầu tiên và quan trọng nhất là "
               "điều khiển là một chức năng.</i> Các chức năng thì xảy ra—bất kể "
               "cơ chế làm cho nó xảy ra là gì. Để hiểu điều khiển, điều xảy ra "
               "ban đầu quan trọng hơn cách nó được thực hiện. Điều khiển là "
               "một chức năng làm cho thiết bị thực hiện công việc. Điều khiển "
               "xảy ra—không quan trọng bằng cách nào. Nó có thể là thủ công. "
               "Nó có thể là tự động. Nó có thể là sự kết hợp của hai dạng. Bất "
               "kể được triển khai thế nào, nó phải tồn tại dưới một hình thức "
               "nào đó để tạo ra sản phẩm. Với hiểu biết đó, rõ ràng điều khiển "
               "mẻ không phải là mới. Nó đã tồn tại nhiều năm. Chỉ là nó không "
               "nhất thiết trông giống như điều khiển, vì phần lớn được thực "
               "hiện thủ công. Vì thế, sẽ rất hữu ích nếu hiểu các chức năng "
               "điều khiển đã được triển khai bằng điều khiển thủ công, nếu "
               "điều khiển tự động muốn thực hiện được một số việc mà một người "
               "được đào tạo bài bản có thể làm."))
    b.append(p("<b>Principle #2</b> <i>Tách recipe khỏi điều khiển thiết bị.</i> "
               "Mọi quá trình theo mẻ đều có một dạng recipe nào đó xác định "
               "cách tạo ra sản phẩm. Nhiều nỗ lực ban đầu trong tự động hóa mẻ "
               "đã đưa một phần hoặc toàn bộ thông tin recipe vào trong điều "
               "khiển trình tự thao tác thiết bị. ISA S88 thừa nhận rằng điều "
               "khiển thiết bị có thể được thiết kế để thực hiện các tác vụ "
               "hướng theo quá trình, và khi đó recipe có thể chỉ định tác vụ "
               "nào cần thực hiện, thứ tự của chúng, cùng các giá trị hoặc thông "
               "số cần thiết cho tác vụ. Bằng cách tách thông tin recipe khỏi "
               "điều khiển thiết bị, có thể để recipe dẫn dắt quá trình. Điều "
               "này cũng có nghĩa là, chỉ bằng cách thay đổi recipe, nhiều sản "
               "phẩm hoặc phiên bản khác nhau của một sản phẩm có thể được tạo "
               "ra mà không cần thay đổi điều khiển thiết bị. Điều này mang lại "
               "lợi ích lớn về tính linh hoạt, chi phí và độ tin cậy."))
    b.append(p("<b>Principle #3</b> <i>Cả recipe lẫn quá trình đều được tạo từ "
               "các phần nhỏ hơn.</i> Quá trình được tạo từ các unit. Recipe "
               "được tạo từ các Unit Recipe. Một Unit Recipe điều khiển việc "
               "khởi tạo các tác vụ hướng theo quá trình trong một unit. Kết "
               "quả là một cách nhìn về điều khiển trong đó quá trình được tạo "
               "thành từ các module, mỗi module có điều khiển theo quy trình "
               "riêng, sao cho mỗi module có thể độc lập thực hiện một số tác "
               "vụ quá trình—những tác vụ thường không riêng cho sản phẩm. Điều "
               "này cho phép một recipe riêng, mang tính riêng cho sản phẩm, "
               "thiết lập thứ tự các module nên thực hiện—và cung cấp các giá "
               "trị cần dùng khi chúng thực hiện."))
    b.append(p("<b>Principle #4</b> <i>Equipment Modularity.</i> Một process cell "
               "chứa toàn bộ thiết bị trong một quá trình, nhưng recipe lại "
               "điều khiển các unit. Unit là một module chính, nhưng được tạo "
               "từ các module phụ khác gọi là equipment module và control "
               "module. Kết quả là một hệ phân cấp các module như trong Hình "
               "14-1, mỗi module được tạo từ các module phụ. Mỗi tầng trong hệ "
               "phân cấp thiết bị có một hệ phân cấp chức năng điều khiển tương "
               "ứng, cũng được thể hiện trong Hình 14-1. Mỗi tầng trong các hệ "
               "phân cấp liên kết đó có một mục đích chức năng riêng."))
    b.append(p("<b>Principle #5</b> <i>Equipment Entities.</i> Theo truyền "
               "thống, người ta nhìn nhận điều khiển và thiết bị tách biệt, "
               "gần như cách thể hiện trong Hình 14-1. Khi phần lớn điều khiển "
               "gắn với từng thiết bị riêng lẻ hoặc nhóm thiết bị nhỏ, về cơ "
               "bản chỉ có một tầng điều khiển thiết bị tự động trong toàn bộ "
               "quá trình."))
    b.append(p("Có thể coi một quá trình là thiết bị thực hiện công việc, cộng "
               "với một phần điều khiển riêng thiết lập hoặc điều chỉnh các "
               "phần tử điều khiển cuối cùng, như van và động cơ, để giúp công "
               "việc hoàn thành và giữ mọi thứ ổn định. Tuy nhiên, với các hệ "
               "phân cấp thiết bị và điều khiển đòi hỏi mỗi tầng trong hệ phân "
               "cấp có chức năng riêng và điều khiển theo quy trình ảnh hưởng "
               "đến các nhóm thiết bị lớn, không còn có thể nhìn nhận điều "
               "khiển như một dạng duy nhất tách khỏi thiết bị. Điều này dẫn "
               "đến khái niệm thực thể thiết bị (equipment entity). Nếu nghĩ "
               "về việc kết hợp thiết bị và điều khiển thành một thực thể hợp "
               "nhất, thì có thể nghĩ thực thể đó như thiết bị có thể nhận "
               "lệnh, có thể thực hiện chức năng được lệnh, và có thể báo cáo "
               "những gì nó đã làm."))
    b.append(p("Như vậy, tại mỗi tầng trong hệ phân cấp thiết bị, có thể xem "
               "thiết bị đã được xác định kết hợp với toàn bộ điều khiển cần "
               "thiết cho tầng đó như một đối tượng duy nhất có khả năng thực "
               "hiện các tác vụ hoặc chức năng được chỉ định. Khi đó ta có, "
               "theo định nghĩa của chuẩn, một thực thể thiết bị. Điều này áp "
               "dụng ở mỗi tầng trong hệ phân cấp, nên có một hệ phân cấp các "
               "thực thể thiết bị—một thực thể process cell, một thực thể unit, "
               "một thực thể equipment module và một thực thể control module. "
               "(Xin lưu ý đây là một khái niệm, không phải một cách triển "
               "khai. Điều khiển rất có thể được thực hiện thủ công hoặc trong "
               "một hộp từ xa, nhưng chức năng vốn dĩ dùng để điều khiển một "
               "nhóm thiết bị cụ thể được triển khai theo cách cho phép ánh xạ "
               "trực tiếp điều khiển tới nhóm thiết bị đang nói đến.)"))
    b.append(p("Một thực thể thiết bị ở mọi tầng đều có chức năng độc lập và "
               "đứng riêng. Nó có thiết bị. Nó có chức năng được xác định bởi "
               "điều khiển đó bất kể điều khiển được triển khai thế nào. Nó có "
               "thể là thủ công. Nó có thể là tự động. Nó có thể là sự kết hợp "
               "của hai dạng, nhưng cả điều khiển lẫn thiết bị đều cần thiết "
               "để có một thực thể thiết bị."))
    b.append(fig(1, F.fig_f1401()))

    b.append(h4("14.2.2 Các module", "14.2.2 The Modules"))
    b.append(p("Toàn bộ chuẩn ISA S88 được xây dựng trên giả định rằng bất kỳ "
               "quá trình nào cũng có thể được chia nhỏ thành các module như đã "
               "mô tả. Việc thực sự xác định ranh giới của các module trong một "
               "quá trình được phân đoạn tối ưu đòi hỏi hiểu biết tốt về cả vấn "
               "đề quá trình lẫn điều khiển, dễ thực hiện hơn khi có kinh "
               "nghiệm, và rất tiếc nằm ngoài phạm vi của bài tổng quan này. "
               "Tuy nhiên, hiểu rõ các module trong hệ phân cấp là bước khởi "
               "đầu cần thiết. Hệ phân cấp các thực thể thiết bị được thể hiện "
               "trong Figure 14-2."))
    b.append(fig(2, F.fig_f1402()))
    b.append(p("<b>The Process Cell</b> Process cell là toàn bộ sự việc. Nó chứa "
               "mọi thực thể thiết bị (module) cần thiết để tạo ra một hoặc "
               "nhiều sản phẩm. Nó là giao diện với hoạt động kinh doanh. "
               "ANSI/ISA-95.00.01-2000 - Enterprise-Control System Integration "
               "gọi nó là work center như thuật ngữ chung cho mọi loại sản "
               "xuất. Khi dùng riêng cho mẻ, thuật ngữ process cell vẫn là thuật "
               "ngữ nên dùng. Process cell chủ yếu được tạo từ các unit, cùng "
               "với các bộ phận cấu thành của chúng. Một process cell có thể có "
               "nhiều hơn một mẻ đang hoạt động cùng lúc, và mỗi mẻ đó có thể "
               "đi theo cùng hay khác đường dẫn qua thiết bị. Một mẻ không cần "
               "dùng toàn bộ thiết bị trong process cell, và không phải mọi mẻ "
               "của cùng một sản phẩm đều phải đi theo cùng đường dẫn qua "
               "process cell. Process cell có nhiều chức năng, nhưng chủ yếu "
               "quan tâm đến việc đưa đúng thông tin unit recipe tới đúng unit "
               "vào đúng thời điểm, và giữ các mẻ cùng các unit được sắp xếp "
               "thành một quá trình có trật tự."))
    b.append(p("<b>The Subordinate Modules</b> Unit là nhóm thiết bị duy nhất có "
               "thể tự mình tạo ra một thứ gì đó. Nó là module S88 chính cho "
               "điều khiển tự động. Tạo ra một mẻ thường đòi hỏi nhiều unit, dù "
               "một mẻ có thể hoàn thành trong một unit duy nhất. Unit được tạo "
               "từ các equipment module và control module. Điều quan trọng là "
               "nhận ra rằng, dù control module là bắt buộc, equipment module là "
               "tùy chọn và trong nhiều trường hợp có thể không cần đến. Nếu "
               "được dùng, equipment module có thể là bộ phận vĩnh cửu của một "
               "unit, hoặc là tài nguyên chung được tạm thời gắn vào một unit "
               "rồi được giải phóng để unit khác dùng sau khi hoàn thành công "
               "việc. Tuy nhiên, một khi tài nguyên chung đã được gắn vào một "
               "unit, nó hoạt động như bất kỳ đối tượng vĩnh cửu nào khác "
               "trong unit."))
    b.append(p("<b>The Unit</b> Unit là module S88 chính cho điều khiển tự "
               "động. Không thể tạo ra bất cứ thứ gì nếu thiếu ít nhất một unit. "
               "Chức năng chính của unit là tổ chức và thực hiện các phần tử "
               "theo quy trình như unit procedure, các operation và phase. Một "
               "unit procedure được tạo từ một hệ phân cấp gồm các operation và "
               "phase (xem Figure 14-3). Một operation được tạo từ một tập hợp "
               "các phase theo thứ tự. Nó thực hiện hoặc gây ra việc thực hiện "
               "các phase để tiến hành các tác vụ quá trình. Chỉ một mẻ tại một "
               "thời điểm có thể hoạt động trong một unit. Tuy nhiên, unit có "
               "thể thực hiện nhiều tác vụ cùng lúc trên chính mẻ đó, vì nó có "
               "thể thực hiện nhiều hơn một phase tại một thời điểm. Unit là "
               "module chính."))
    b.append(p("Làm thế nào để nhận biết một nhóm thiết bị có phải là unit? Nếu "
               "nhóm thiết bị cần một trình tự thay đổi của các quy trình hoặc "
               "tác vụ để vận hành, đó là một unit. Nếu không, phần lớn đó là "
               "một phần của unit. Một unit thường được bố trí quanh một thiết "
               "bị chế biến lớn, chẳng hạn bình trộn hoặc lò phản ứng. Nó thực "
               "hiện các quy trình chế biến liên quan đến sản phẩm như kết hợp "
               "vật liệu, khởi tạo phản ứng hóa học, làm mát một mẻ, v.v. Một "
               "unit chỉ có thể xử lý một mẻ vật liệu, hoặc một phần của một mẻ "
               "duy nhất, tại một thời điểm, vì nó chỉ thực hiện được một "
               "Unit Procedure tại một thời điểm. Nó nhận một phần của recipe "
               "(một unit recipe), biến nó thành một quá trình nhỏ để tạo ra "
               "một sản phẩm duy nhất."))
    b.append(p("<b>The Parts and Pieces of a Unit</b> Unit là thứ mà recipe quan "
               "tâm, nhưng unit lại được tạo từ các module nhỏ hơn. Việc xây "
               "dựng một unit từ nhiều mảnh nhỏ hơn làm cho toàn bộ thiết bị "
               "trở nên module hóa, để chúng có thể được kết hợp như các khối "
               "lắp ghép để “xây dựng” một unit. Việc có các thực thể thiết bị "
               "module hóa không chỉ giúp dễ xác định một unit hơn, mà còn cho "
               "phép tái sử dụng. Điều này tạo ra giá trị rất lớn và có thể dẫn "
               "đến nhiều công việc tái sử dụng được cùng với tính đồng nhất "
               "chức năng cao hơn. Các bộ phận phụ của unit là cần thiết vì "
               "unit nói đến việc điều khiển quy trình. Unit ra lệnh cho các "
               "equipment module của nó, nếu có, khi nào thực hiện phase của "
               "chúng, và ra lệnh cho các control module thiết lập trạng thái "
               "hoặc điều kiện nào theo thứ tự nào. Control module thực sự "
               "điều khiển thiết bị như van và các vòng điều khiển. Unit (hoặc "
               "equipment module) ra lệnh cho một control module thiết lập một "
               "điều kiện. Nhiệm vụ của control module là thiết lập điều kiện đó "
               "và cố gắng duy trì nó. Control module chứa các cơ cấu chấp hành "
               "và cảm biến vật lý thao tác thiết bị và đo điều kiện quá trình."))
    b.append(fig(3, F.fig_f1403()))
    b.append(p("<b>Control Modules</b> Không có gì mới về control module. Miền "
               "điều khiển quá trình là nơi phần lớn điều khiển truyền thống "
               "luôn được thực hiện. Điểm khác biệt duy nhất là S88 xem thực thể "
               "control module như một module, để toàn bộ điều khiển cơ bản "
               "diễn ra ở tầng đó có thể được đóng gói trong các module có thể "
               "tái sử dụng. Control module kết nối trực tiếp với và chứa các "
               "cơ cấu chấp hành và cảm biến quá trình, cũng như các control "
               "module đơn giản hơn. Các control module đơn giản hơn, về bản "
               "chất, chính là các vòng điều khiển hoặc thiết bị đã tồn từ lâu "
               "trong điều khiển truyền thống. Chúng là nơi hầu như toàn bộ "
               "điều khiển cơ bản diễn ra—nơi lý thuyết gặp thực tế. Mọi phần "
               "tử được đóng gói trong một control module đều được xem như một "
               "thực thể duy nhất. Mục đích trọn vẹn của một control module là "
               "thiết lập một trạng thái hoặc điều kiện quá trình và giữ nó, "
               "nếu có thể, cho đến khi có lệnh thay đổi. Trong cấu hình vòng "
               "điều khiển, nhiệm vụ là thiết lập và duy trì một giá trị quá "
               "trình. Trong cấu hình thiết bị, nhiệm vụ là thiết lập và duy "
               "trì một trạng thái thiết bị. Control module có thể chứa các "
               "control module khác. Dù đơn giản hay phức hợp, chức năng của "
               "chúng vẫn như nhau—chúng thiết lập một trạng thái và giữ nó. Một "
               "ví dụ điển hình về control module phức hợp có thể là một tổng "
               "van (valve header) chứa bốn van chọn điểm đến. Mỗi van có thể "
               "là một control module đơn giản tiêu chuẩn được gộp lại trong "
               "một control module chỉ việc mở van thích hợp và đóng các van "
               "còn lại. Lệnh cho toàn bộ control module có thể là điểm đến, và "
               "các điều kiện báo cáo lại có thể là “in transition” hoặc “at "
               "state x” hoặc “alarm.”"))
    b.append(p("Chỉ một control module mới có thể thao tác trực tiếp phần tử "
               "điều khiển cuối cùng. Mọi module khác chỉ có thể ảnh hưởng đến "
               "thiết bị bằng cách ra lệnh cho một hoặc nhiều control module. "
               "Mọi thiết bị vật lý được điều khiển bởi một (và chỉ một) control "
               "module. Cảm biến được xem xét khác đi. Bất kể control module nào "
               "chứa thiết bị đo, mọi module đều có thể chia sẻ thông tin đó. "
               "Control module không thực hiện phase, nên chúng không tiến "
               "hành các tác vụ hướng theo quá trình. Chúng hoàn toàn nói về "
               "việc thiết lập và duy trì một trạng thái hoặc điều kiện. Tuy "
               "nhiên, một control module có thể đưa thiết bị của nó đi qua một "
               "trình tự các bước trung gian cần thiết trong chuyển tiếp từ "
               "trạng thái được lệnh này sang trạng thái được lệnh tiếp theo. "
               "Dù đó là một trình tự, nó không phải là một quy trình. Đó là "
               "logic chuyển trạng thái cần thiết để thiết lập một trạng thái "
               "hoặc điều kiện. Trong một tình huống điển hình, control module "
               "được lệnh chuyển đến một trạng thái. Nó sẽ đưa thiết bị đi qua "
               "các bước cần thiết để đạt tới đó. Sau đó nó duy trì trạng thái "
               "được lệnh, nếu có thể, báo cáo điều kiện của mình và kích hoạt "
               "báo động nếu không duy trì được trạng thái được lệnh."))
    b.append(p("<b>Equipment Modules</b> Equipment module được để lại cuối cùng "
               "vì nó dễ hiểu hơn khi đã có trong đầu các unit và control "
               "module. Về bản chất, equipment module là một phân vùng của unit, "
               "hoàn chỉnh với phase của riêng nó và các control module của "
               "riêng nó. Loại module này cần thiết để cho phép một unit thu "
               "giữ một tài nguyên chung có thể thực hiện một tác vụ hướng theo "
               "quá trình. Điển hình cho trường hợp này có thể là hệ thống cung "
               "cấp nguyên liệu thô có thể cung cấp nguyên liệu cho nhiều unit "
               "khác nhau, nhưng chỉ một unit tại một thời điểm. Vì nó không "
               "thể thuộc riêng về bất kỳ unit nào, nó phải là loại có thể được "
               "thu giữ, kèm theo quy trình (phase) của nó, và trở thành một "
               "phần của unit trong một thời gian. Sau đó nó có thể được “báo” "
               "thực hiện phase của mình và số lượng của một vật liệu cụ thể "
               "cần chuyển tới một điểm đích cụ thể; nó có thể làm vậy rồi chờ "
               "cho đến khi được báo chuyển một mẻ khác, hoặc được giải phóng. "
               "Một khi được giải phóng, nó không thuộc unit nào và không thể "
               "góp phần tạo ra một mẻ cho đến khi lại được thu giữ. Nó được "
               "tạo từ các thực thể control module và điều khiển riêng của nó, "
               "bao gồm một hoặc nhiều phase. Equipment module phải có ít nhất "
               "một phase thì mới hoạt động được. Nếu không có phase, nó là một "
               "control module. Equipment module cũng có thể được cấu hình như "
               "bộ phận vĩnh cửu của một unit."))
    b.append(p("Dù được thu giữ tạm thời hay là bộ phận vĩnh cửu của unit, chúng "
               "tồn tại để cung cấp dịch vụ cho một unit. Chúng thực hiện các "
               "tác vụ theo quy trình tương đối đơn giản, thường chuyên dụng, "
               "bằng control module của riêng mình. Vì một unit có thể thực "
               "hiện một phase và chứa các control module, sự hiện diện của một "
               "equipment module được cấu hình vĩnh cửu về bản chất là tùy "
               "chọn. Vì lý do đó, nhiều unit có thể không có equipment module "
               "nào cả mà vẫn thực hiện được các tác vụ quá trình giống hệt. "
               "Việc dùng chúng như bộ phận được cấu hình vĩnh cửu của một unit "
               "đôi khi hữu ích để tạo các phân vùng ngăn phase không thuộc "
               "equipment module ra lệnh cho các control module nằm bên trong "
               "equipment module."))

    b.append(h4("14.3 Công thức (Recipe)", "14.3 Recipe"))
    b.append(p("Các unit thực hiện các tác vụ hướng theo quá trình. Recipe biến "
               "quá trình thành một máy để tạo ra một sản phẩm cụ thể bằng cách "
               "xác định tác vụ nào cần thực hiện, thứ tự thực hiện chúng và "
               "các thông số hoặc giá trị cần dùng trong quá trình thực hiện "
               "đó. Recipe hơi giống hộp băng của trò chơi điện tử: lắp một hộp "
               "mới sẽ thay đổi hoàn toàn trò chơi dù không có thay đổi gì đối "
               "với mạch điều khiển trong tay cầm. Recipe dễ viết hơn mã điều "
               "khiển và vững chắc hơn nhiều, vì có thể xây dựng các biện pháp "
               "bảo vệ trong mã điều khiển để ngăn những điều thật tệ xảy ra nếu "
               "người viết recipe mới làm điều ngu ngốc. Thông thường, điều "
               "khiển thiết bị là lĩnh vực của kỹ sư điều khiển, trong khi kỹ "
               "sư quá trình và những người khác quen thuộc với quá trình "
               "nhưng không nhất thiết với chiến lược điều khiển có thể viết "
               "recipe."))
    b.append(p("ISA S88 định nghĩa một recipe với năm phần:"))
    b.append(ul([
        "<b>Header</b> — thông tin hành chính: ID recipe, mô tả, tên tác giả, "
        "ngày tháng, tài liệu nguồn tham chiếu, lịch sử sửa đổi, v.v.",
        "<b>Procedure</b> — trình tự các operation và phase cần thiết để tạo ra "
        "sản phẩm.",
        "<b>Formula</b> — xác định đầu vào vật liệu, đầu ra dự kiến và các thông "
        "số khác cần thiết cho các phase khi chúng thực hiện.",
        "<b>Equipment Requirements</b> — xác định thiết bị (hoặc lớp thiết bị) "
        "cần thiết để tạo ra sản phẩm.",
        "<b>Other Information</b> — các thông tin riêng cho sản phẩm như thông "
        "tin an toàn và quy định (không chứa thông tin chung như bảng dữ liệu "
        "an toàn vật liệu, yêu cầu vận chuyển tiêu chuẩn, v.v.).",
    ]))
    b.append(p("Chuẩn này cũng quy định bốn loại recipe:"))
    b.append(ul([
        "<b>General Recipe</b> — dạng của kế hoạch chế biến tồn tại ở cấp cao "
        "nhất của tổ chức hoặc công ty. Nó riêng cho sản phẩm và hóa học, nhưng "
        "xác định các thông số và bước chế biến theo cách chung và không ràng "
        "buộc. Những thông tin như quy mô mẻ hay lựa chọn cụ thể thiết bị chế "
        "biến được để lại cho các phiên bản recipe tập trung hơn.",
        "<b>Site Recipe</b> — phiên bản recipe tương tự General Recipe nhưng "
        "được thay đổi để riêng cho một địa điểm nhà máy xác định. Trong một số "
        "trường hợp không có thay đổi nào đối với recipe. Ở những trường hợp "
        "khác, các thông tin được thêm vào, chẳng hạn quy định địa phương, ngôn "
        "ngữ lựa chọn cho báo cáo và màn hình người vận hành.",
        "<b>Master Recipe</b> — dạng recipe đã được làm riêng cho một process "
        "cell hoặc một tập các process cell về cơ bản giống hệt. Nguyên liệu "
        "thô được ký hiệu bằng mã địa phương và số lượng bằng đơn vị kỹ thuật. "
        "Đây là khuôn mẫu cho một recipe có thể thực hiện trong process cell "
        "thích hợp.",
        "<b>Control Recipe</b> — recipe có thể thực thi. Nó bắt đầu như một bản "
        "sao của Master Recipe và được sửa đổi thêm để riêng cho một mẻ. Những "
        "thông tin như ID mẻ và lô nguyên liệu thô có thể được xác định ở cấp "
        "này. Nếu điều khiển là thủ công, nó có thể được gọi là “batch card” hoặc "
        "một thứ tương tự. Sự khác biệt giữa Control Recipe và Master Recipe là "
        "các tùy chọn trong Master Recipe trở thành những thực tế tuyệt đối "
        "trong Control Recipe.",
    ]))

    b.append(h4("14.3.1 Lịch trình (Schedule)", "14.3.1 Schedule"))
    b.append(p("Trong điều khiển truyền thống, lịch trình là thứ diễn ra ở đâu "
               "đó trong bộ phận vận hành. Trong điều khiển mẻ, lịch trình có "
               "thể đến từ cùng nơi nhưng là một phần thiết yếu của điều khiển. "
               "Cũng như recipe điều khiển các tác vụ phải thực hiện để tạo ra "
               "sản phẩm, lịch trình điều khiển các recipe phải thực hiện để "
               "đáp ứng yêu cầu kinh doanh. Nó cũng có thể chứa thông tin sửa "
               "đổi Control Recipe để làm cho nó riêng cho một mẻ duy nhất. "
               "Lịch trình là kết nối kinh doanh chính với quá trình và chứa "
               "hầu hết thông tin gắn quá trình với hoạt động kinh doanh. Nó "
               "rất quan trọng. Trong môi trường mẻ, nó có tác động lớn đến mức "
               "độ vận hành tốt của quá trình. Một lịch trình được xây dựng tốt "
               "có thể cải thiện trực tiếp và đáng kể chất lượng, chi phí, "
               "thông lượng, tồn kho và các chỉ số sản xuất khác. Một lịch "
               "trình xây dựng kém có thể đẩy các chỉ số đó đi sai hướng tới "
               "50%."))

    b.append(h4("14.3.2 Liên kết công thức", "14.3.2 Recipe Linkage"))
    b.append(p("Các recipe liên kết với unit thông qua các hoạt động điều khiển "
               "cấp cao trong process cell. Mô hình điều khiển theo quy trình "
               "được chia làm hai. Một phần của quy trình (phần dành cho sản "
               "phẩm) nằm trong recipe. Phần còn lại nằm trong các unit (phần "
               "độc lập với sản phẩm). Dù liên kết có thể xảy ra ở bất kỳ tầng "
               "nào trong mô hình quy trình (see Figure 14-3), the most usual "
               "level is at the phase level as illustrated in Figure 14-4. "
               "Trong ví dụ đó, các recipe phase liên kết với equipment phase. "
               "Equipment phase là điều khiển được nhúng trong điều khiển thiết "
               "bị và thực hiện một quy trình. Điều khiển này có thể được triển "
               "khai bằng mã điều khiển hoặc bằng thủ công, nhưng vẫn là một "
               "equipment phase thực hiện tác vụ hướng theo quá trình."))
    b.append(fig(4, F.fig_f1404()))

    b.append(h4("14.3.3 Kết nối tất cả lại với nhau",
                "14.3.3 Tying It All Together"))
    b.append(p("Có một trình tự hợp lý của các sự kiện diễn ra ở cấp process "
               "cell để bắt đầu tạo ra một mẻ. Trước hết, mẻ phải được lên lịch, "
               "và thông tin đó phải được chuyển tới chức năng process "
               "management, vốn là một phần của process cell. Sau đó process "
               "cell yêu cầu một bản sao của Master Recipe thích hợp. Nó gán "
               "một ID mẻ duy nhất cho bản sao recipe, biến bản đó thành Control "
               "Recipe. Rồi nó thực hiện mọi thay đổi tiếp theo cần thiết đối "
               "với Control Recipe để làm cho nó riêng cho mẻ sẽ được tạo. Sau "
               "đó nó tách Control Recipe thành các unit recipe và, khi unit "
               "thích hợp sẵn sàng, bàn giao unit recipe cho unit đó. Tại thời "
               "điểm đó, việc chế biến thực sự diễn ra trong unit. Khi unit đã "
               "hoàn toàn kết thúc chế biến yêu cầu, nó trở nên rảnh và sẵn "
               "sàng để process cell gán cho một mẻ khác."))

    b.append(h4("14.4 Tóm tắt", "14.4 Summary"))
    b.append(p("Điều khiển tự động một quá trình theo mẻ bao gồm việc làm cho "
               "quá trình vận hành đúng cách—một cách tự động. Điều đó đòi hỏi "
               "kiến thức về cách quá trình nên được vận hành. Kết quả là, bước "
               "đầu tiên trong tự động hóa mẻ đòi hỏi hiểu biết nền tảng về "
               "chính xác cách nó nên được chạy—với mức độ chi tiết tỉ mỉ, đồng "
               "thời nhận ra rằng yêu cầu kinh doanh có thể thay đổi và cách "
               "quá trình được vận hành cũng có thể phải thay đổi. Điều này "
               "vượt ra ngoài bài toán điều khiển kỹ thuật điển hình. Chỉ tập "
               "trung vào các vòng điều khiển và van, v.v., thì không giải "
               "quyết được. Lời giải phải tập trung vào chức năng cần có, với "
               "nhận thức rằng điều khiển mẻ được kết nối với “hoạt động kinh "
               "doanh” và phải đủ linh hoạt để đáp ứng yêu cầu kinh doanh."))
    b.append(p("Điều khiển điều chỉnh (regulatory control) là công nghệ đã tồn "
               "tại từ những năm 1980. Nó giúp người vận hành nhà máy làm tốt "
               "hơn. Nó là thành phần cần thiết của các nhà máy chế biến ngày "
               "nay và đã trở nên phổ biến đến mức thiên về vấn đề an toàn và "
               "vệ sinh hơn là công nghệ tùy chọn. Điều khiển mẻ là công nghệ "
               "dựa trên và dẫn dắt điều khiển điều chỉnh, và nó xác định cách "
               "nhà máy sẽ vận hành. Điều khiển mẻ chính là tự động hóa."))

    b.append(h4("14.5 Tài liệu tham khảo", "14.5 References"))
    b.append(refs(REFERENCES))

    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("Lynn W. Craig là một trong những chuyên gia hàng đầu thế giới "
               "về công nghệ chế biến theo mẻ. Ông là chủ tịch của Manufacturing "
               "Automation Associates, Inc., một công ty tư vấn chuyên về "
               "phương pháp chế biến theo mẻ được các công ty thực phẩm, dược "
               "phẩm và hóa chất đặc sản sử dụng rộng rãi. Ông từng là chủ tịch "
               "của World Batch Forum, chủ tịch của ISA SP88 Batch Control "
               "Committee, và đóng vai trò người triệu tập một nhóm tiêu chuẩn "
               "quốc tế giải quyết cùng chủ đề. Các vinh danh của ông bao gồm "
               "được đưa vào Hall of Fame của tạp chí Control, được tạp chí "
               "ISA’s InTech magazine liệt kê là một trong 50 người có ảnh hưởng "
               "nhất trong điều khiển, và giải thưởng WBF (World Batch Forum) "
               "Thomas G. Fisher. Sự nghiệp của ông kéo dài hơn 40 năm, chủ yếu "
               "với Rohm and Haas Co."))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("14 — " + TITLE_EN)]
    b.append(h3("Topic 14 — Control of Batch Processes"))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "What Is a Batch Process?",
        "Why Have Batch Processes?",
        "Typical Batch Processing Configurations",
        "Batch versus Continuous Process Control",
        "What Is the ANSI/ISA-88 Standard?",
        "Principles",
        "The Modules",
        "Recipe",
        "Schedule",
        "Recipe Linkage",
        "Tying It All Together",
    ]))

    b.append(h4("14.1 What Is a Batch Process?", "14.1 What Is a Batch Process?"))
    b.append(p("A batch process is generally regarded as one in which a discrete "
               "amount of material is operated on (or processed) in a stepwise "
               "fashion. While the equipment can vary greatly, a batch chemical "
               "processing facility is usually comprised of vessels and other "
               "processing equipment tied together with an appropriate piping "
               "network. The piping network is generally segmented with valves, "
               "hoses, or other diversion equipment. Such forces as pumps, "
               "process pressure, or gravity power material movement. Energy is "
               "introduced or removed through equipment like agitators, heat "
               "exchangers, vessel jackets, etc."))
    b.append(p("Some batch processes are dedicated to a single product or family "
               "of products. Others are purposely flexible enough to allow a "
               "variety of different products to be processed. Some have fixed "
               "sets of processing equipment, while others optionally include "
               "or exclude one or more pieces of processing equipment. Some are "
               "routinely reconfigured by changing the piping network or by "
               "resetting the valves in a fixed piping network. There is "
               "considerable variety in batch processing, which is at once its "
               "strength and the key to its complexity."))

    b.append(h4("14.1.1 Why Have Batch Processes?",
                "14.1.1 Why Have Batch Processes?"))
    b.append(p("The general view of the process industry has been heavily "
               "influenced by the efficiency and economics of large continuous "
               "chemical processing plants. The ability to process large amounts "
               "of material, to control and optimize the process, to minimize "
               "energy and other operating costs, to maximize productivity, and "
               "to precisely predict material requirements all make continuous "
               "processing options attractive. However, the need for batch or "
               "stepwise processing remains—in spite of the manifest advantages "
               "of continuous processing technologies."))
    b.append(p("Batch can be the technology of choice for several reasons. The "
               "amount of material to be manufactured may be small, tilting "
               "economics toward multi-purpose equipment that can make many "
               "different products. In other situations it is just better to "
               "use batch technology. Wine is fermented as a lot (in some cases "
               "a very large lot). Beans are washed, cut, cooked, and canned in "
               "sequential steps, but as one or more lots. Special colors of "
               "paint are produced one lot at a time. Time to market is "
               "generally less if products can be introduced in existing "
               "flexible equipment. There are a multitude of other forcing "
               "functions that can make batch methods attractive. In spite of "
               "the diversity of reasons, however, most of the forces at work "
               "can be traced to business need as opposed to technology."))

    b.append(h4("14.1.2 Typical Batch Processing Configurations",
                "14.1.2 Typical Batch Processing Configurations"))
    b.append(p("Batch plants are typically classified by plant topology and by "
               "number of products manufactured. It is convenient to divide "
               "those plants into three general categories, according to type "
               "of processing activity."))
    b.append(p("The simplest is one which repetitively goes through the same "
               "sequence the same way every time it is called on to make another "
               "batch of the single product it is designed to produce."))
    b.append(p("The second type of plant is more common. In this case, the same "
               "general procedures are followed, but parameters are varied to "
               "produce a family of products that differ but have common "
               "characteristics. Typical of this kind of plant would be a paint "
               "manufacturing operation in which many different colors or grades "
               "of paint can be produced using essentially the same sequence of "
               "operations."))
    b.append(p("The third type of plant is flexible and often reconfigurable. It "
               "can make many differing products; it is the most common, as well "
               "as the most complex, of the three types. It tends to use both "
               "formula information and a specific procedure to describe the "
               "processing that is unique to a product. The product "
               "manufacturing rules are usually defined as a recipe that "
               "specifies both the sequence of operations to be followed and "
               "the parameters that define materials, quantities, rates, "
               "temperatures, etc. There is no reason the procedure for one "
               "product has to resemble the procedure for another. This type of "
               "process is an order of magnitude more difficult to control than "
               "either of the other two—and, for many reasons, is the most "
               "usual type."))

    b.append(h4("14.1.3 Batch versus Continuous Process Control",
                "14.1.3 Batch versus Continuous Process Control"))
    b.append(p("The fundamental difference between batch control and more "
               "traditional control of continuous processes is the need to "
               "control procedure in a batch process. Of course there is a "
               "startup and a shutdown procedure inherent in any continuous "
               "process, but that is usually done manually and more or less "
               "disappears from a control agenda. There, the process may spend "
               "more than 95% of its time in a steady state, and the startup and "
               "shutdown procedures are viewed as a trivial part of the overall "
               "operation. In batch, the procedure is active essentially 100% of "
               "the time the process is operating. It is hard to ignore."))
    b.append(p("In the past, manual control of procedure was a standard part of "
               "most batch manufacturing. Simple batch systems were occasionally "
               "“automated” with fixed sequences, implemented with programmable "
               "logic controllers (PLCs), drum programmers, or other fixed "
               "sequence devices. Systems that could deal with variable "
               "sequences for flexible processes were not broadly available "
               "until 1985 or later. In that time frame, several proprietary "
               "batch control products became available, but terminology, "
               "flexibility, and features varied widely. In spite of the "
               "interest, no broadly accepted approach to batch control "
               "emerged."))
    b.append(p("The first part of the ISA-88 Batch Control standard, named "
               "ISA-S88.01, was published in 1995 and changed all that. Later, "
               "it was adopted by the American National Standards Institute and "
               "renamed ANSI/ISA-88.01-1995. However, it is still known broadly "
               "as S88. It provides standard terminology, an internally "
               "consistent set of principles and a set of hierarchical models "
               "that can be applied to virtually any batch process. Actually, "
               "it can be (and has been) applied to many other manufacturing "
               "processes that require procedural control."))

    b.append(h4("14.2 What Is the ANSI/ISA-88 Standard?",
                "14.2 What Is the ANSI/ISA-88 Standard?"))
    b.append(p("Commonly called S88, it is an ANSI standard in five parts. The "
               "first part, Models and Terminology, defines most of the "
               "important principles and is the subject of this discussion. "
               "However, two other application-oriented parts have been "
               "completed. They are Part 2: Data Structures and Guidelines for "
               "Language, and Part 3: General and Site Recipe Models and "
               "Representation. As of this writing (mid-2005), Part 4: Batch "
               "Production Record has not yet been published. Neither has Part "
               "5: Recipe to Equipment Interface, which will follow Part 4. In "
               "addition to the ANSI/ISA version, the International "
               "Electrotechnical Commission (IEC) has published an international "
               "equivalent—IEC 61512-1."))
    b.append(p("The standard provides a common batch control language via models "
               "and terminology and defines the framework for hierarchical "
               "recipe management and process segmentation. It does not "
               "supplant traditional control but defines two or more layers of "
               "control and functionality above the traditional technologies "
               "focused on control of individual equipment. Traditional control "
               "has an almost total focus on loops and devices. Batch control is "
               "focused on the procedural and coordinating functions that set "
               "the states or target conditions of those loops and devices."))
    b.append(p("Batch control has another function that differs. While "
               "collection and transmission of manufacturing data has been a "
               "common feature of traditional control for many years, batch "
               "control makes a significant step toward connecting the entire "
               "process to the business. There was a significant change in the "
               "role of control when it became obvious that it is necessary to "
               "control procedure. The addition of procedure as a major type of "
               "control changed everything. All of a sudden it was no longer "
               "possible to ignore how to make the product. That meant the "
               "control functionality also had to “know” when to make what "
               "product. The disturbing aspect of this realization was that "
               "control engineers could no longer stay in a comfortable cave, "
               "concerned only with the control of single pieces or small groups "
               "of equipment, or regulating a few process variables at a time. "
               "In addition to automation and control, S88 describes a business "
               "process because automation works best with good connection of "
               "the process to the business."))
    b.append(p("Like it or not, with the advent of "
               "ANSI/ISA-95.00.01-2000 - Enterprise-Control System Integration "
               "(commonly known as ISA S95) to complete the connection, control "
               "(automation) is no longer an isolated technology, but is in the "
               "business mainstream. It is possible to do control well or poorly "
               "but, if business requirements are not recognized properly in a "
               "batch process, poorly is certain."))

    b.append(h4("14.2.1 Principles", "14.2.1 Principles"))
    b.append(p("The S88 standard set out to define, in a consistent way, the "
               "control functionality and associated terminology necessary to "
               "control a batch process. In the process, several principles "
               "emerged. It is worthwhile to review some of those principles "
               "before digging into the structure of batch control."))
    b.append(p("<b>Principle #1</b> The first and most important principle is "
               "that <i>control is a function</i>. Functions happen—regardless "
               "of the mechanism that makes it happen. To understand control, "
               "what happens is initially more important than how it is made to "
               "happen. Control is a function that makes equipment do things. "
               "Control happens—it doesn’t matter how. It can be manual. It can "
               "be automatic. It can be a little of both. Regardless of how it "
               "is implemented, it must exist in some form to make a product. "
               "Given that understanding, it is obvious that batch control is "
               "not new. It has been around for many years. It just didn’t "
               "necessarily look like control because most of it was done "
               "manually. It is helpful, then, to understand the control "
               "functions that have been implemented with manual control, if "
               "automatic control is to accomplish some of the things a "
               "well-trained person can do."))
    b.append(p("<b>Principle #2</b> <i>Separate the recipe from equipment "
               "control.</i> All batch processes have some sort of recipe that "
               "defines how a product is to be made. Many early attempts at "
               "batch automation included some or all of the recipe information "
               "as part of the sequential control that manipulated equipment. "
               "ISA S88 recognizes that equipment control can be designed to "
               "carry out process-oriented tasks and that the recipe can then "
               "designate which tasks need to be done, their order, and the "
               "values or parameters required for the task. By separating the "
               "recipe information from equipment control, it is possible to "
               "let the recipe drive the process. This also means that, by "
               "changing only the recipe, many different products or versions "
               "of a product can be produced with no change in the equipment "
               "control. This enables major benefits in flexibility, cost, and "
               "reliability."))
    b.append(p("<b>Principle #3</b> <i>Both the recipe and the process are made "
               "up of smaller pieces.</i> The process is made up of units. The "
               "recipe is made up of Unit Recipes. A Unit Recipe directs "
               "initiation of process-oriented tasks in a unit. The result is a "
               "view of control in which a process is made up of modules with "
               "dedicated procedural control for each module such that each "
               "module can independently do a number of process tasks—tasks "
               "that are usually not product-specific. This allows a separate "
               "recipe that is product-specific to set the order modules should "
               "execute— and provide the values to use when they execute."))
    b.append(p("<b>Principle #4</b> <i>Equipment Modularity.</i> A process cell "
               "contains all of the equipment in a process, but recipes direct "
               "the units. Units are a major module but are made up of other "
               "subordinate modules called equipment modules and control "
               "modules. The result is a hierarchy of modules as shown in "
               "Figure 14-1, each made up of subordinate modules. Each level in "
               "the equipment hierarchy has an associated hierarchy of control "
               "functionality, also shown in Figure 14-1. Each level in the "
               "associated hierarchies has a different functional purpose."))
    b.append(p("<b>Principle #5</b> <i>Equipment Entities.</i> It has been "
               "traditional to look at control and equipment separately, much "
               "as it is depicted in Figure 14-1. When most control was "
               "associated with single pieces or small groupings of equipment, "
               "there was, in essence, a single level of automatic equipment "
               "control throughout a process."))
    b.append(p("It was possible to think of a process as equipment that does the "
               "work and some separate control that sets or regulates final "
               "control elements, like valves and motors, to help get the work "
               "done and keep things stable. However, with hierarchies of "
               "equipment and control that require that each level in the "
               "hierarchy has unique function and procedural control that "
               "affects large groupings of equipment, it is no longer possible "
               "to look at control as a single kind of thing separate from the "
               "equipment. This led to the concept of the equipment entity. If "
               "one thinks of combining equipment and control into a single "
               "combined entity, then one can think of that combined entity as "
               "equipment that can be commanded, can carry out the commanded "
               "functionality, and can report on what it has done."))
    b.append(p("At each level in the equipment hierarchy, then, one can think of "
               "the defined equipment combined with all of the necessary "
               "control for that level as a single object that is capable of "
               "carrying out designated tasks or functions. We then have, as "
               "the standard defines, an equipment entity. This applies at each "
               "level in the hierarchy, so there is a hierarchy of equipment "
               "entities—a process cell entity, a unit entity, an equipment "
               "module entity, and a control module entity. (Please note this "
               "is a concept, not an implementation. The control may well be "
               "implemented manually or in a remote box, but the functionality "
               "that is destined to control a specific grouping of equipment is "
               "implemented in a way that allows the control to be mapped "
               "directly to the equipment grouping in question.)"))
    b.append(p("An equipment entity at all levels has independent function and "
               "is stand-alone. It has equipment. It has function defined by "
               "that control regardless of how the control is implemented. It "
               "may be manual. It may be automatic. It may be some of both, but "
               "both control and equipment are needed to have an equipment "
               "entity."))
    b.append(fig(1, F.fig_f1401()))

    b.append(h4("14.2.2 The Modules", "14.2.2 The Modules"))
    b.append(p("The entire ISA S88 standard is built on the presumption that "
               "any process can be broken down into the modules described. "
               "Actually defining the boundaries of modules in an optimally "
               "segmented process requires good understanding of both process "
               "and control issues, is most easily done with some experience, "
               "and is unfortunately beyond the scope of this overview. "
               "However, a good understanding of the modules in the hierarchy "
               "is the necessary first step. The hierarchy of equipment "
               "entities is shown in Figure 14-2."))
    b.append(fig(2, F.fig_f1402()))
    b.append(p("<b>The Process Cell</b> The process cell is the whole thing. It "
               "contains all equipment entities (modules) necessary to make one "
               "or more products. It is the interface to the business. "
               "ANSI/ISA-95.00.01-2000 - Enterprise-Control System Integration "
               "calls it a work center as a general term for any kind of "
               "manufacturing. When used specifically for batch, the term "
               "process cell is still the one to use. The process cell is made "
               "up mostly of units, along with their components parts. A process "
               "cell may have more than one batch active at a time and each of "
               "those batches may be following the same or different paths "
               "through the equipment. A batch does not need to use all the "
               "equipment in a process cell, and all batches of the same product "
               "do not need to follow the same path through the process cell. A "
               "process cell has many functions, but is mostly concerned with "
               "getting the proper unit recipe information to the proper unit "
               "at the proper time and keeping the batches and units sorted out "
               "into an orderly process."))
    b.append(p("<b>The Subordinate Modules</b> The unit is the only grouping of "
               "equipment that can make something all by itself. It is the main "
               "S88 module for automatic control. Making a batch usually "
               "requires multiple units, although a batch can be completed in a "
               "single unit. It is made up of equipment modules and control "
               "modules. It is important to recognize that, while control "
               "modules are required, equipment modules are optional and, in "
               "many cases, may not be required at all. If used, equipment "
               "modules may be a permanent part of a unit, or a common resource "
               "that is temporarily attached to a unit and released for use by "
               "another unit when it has done its job. However, once a common "
               "resource is attached to a unit, it functions like any other "
               "permanent object in the unit."))
    b.append(p("<b>The Unit</b> The unit is the primary S88 module for automatic "
               "control. Nothing can be made without at least one unit. The "
               "primary function of a unit is to organize and execute "
               "procedural elements such as a unit procedure, operations, and "
               "phases. A unit procedure is made up of a hierarchy of operations "
               "and phases (see Figure 14-3). An operation is made up of an "
               "ordered set of phases. It executes or causes the execution of "
               "the phases to carry out process tasks. Only one batch at a time "
               "can be active in a unit. However, it can carry out several tasks "
               "at one time on that single batch because it can execute more "
               "than one phase at a time. The unit is the main module."))
    b.append(p("How can you tell if a grouping of equipment is a unit? If a "
               "grouping of equipment requires a variable sequence of procedures "
               "or tasks in order to operate, it is a unit. If not, most likely "
               "it is part of a unit. A unit is generally centered on a major "
               "piece of processing equipment, such as a mixing tank or reactor. "
               "It carries out product-related processing procedures such as "
               "combining material, initiating a chemical reaction, cooling a "
               "batch, etc. A unit can only operate on one batch of material, or "
               "portion of a single batch, at a time because it can execute only "
               "one unit procedure at a time. It gets a portion of a recipe (a "
               "unit recipe) that turns it into a mini process for making a "
               "single product."))
    b.append(p("<b>The Parts and Pieces of a Unit</b> The unit is all the recipe "
               "cares about, but a unit is made up of smaller modules. Building "
               "a unit up from many smaller pieces makes all of the equipment "
               "modular so they can be combined like snap-together blocks to "
               "“build” a unit. Having modular equipment entities not only "
               "makes it easier to define a unit, it also enables reusability. "
               "This adds enormous value and can result in lots of reusable "
               "work and much more uniformity of function. Subordinate parts of "
               "a unit are necessary because units are all about controlling "
               "procedure. Units tell their equipment modules, if they exist, "
               "when to execute their phase(s) and tell control modules what "
               "states or condition to set in what order. Control modules "
               "actually control equipment such as valves and control loops. "
               "The unit (or equipment module) commands a control module to set "
               "a condition. It is the job of the control module to set the "
               "condition and strive to maintain it. Control modules contain "
               "the physical actuators and sensors that manipulate equipment "
               "and measure process conditions."))
    b.append(fig(3, F.fig_f1403()))
    b.append(p("<b>Control Modules</b> There is nothing new about control "
               "modules. The process control domain is where most traditional "
               "control has always been done. The only difference is that S88 "
               "treats the control module entity as a module so all of the basic "
               "control that goes on at that level can be encapsulated in "
               "reusable modules. Control modules directly connect to and "
               "contain process actuators and sensors as well as other simpler "
               "control modules. The simpler control modules are, in essence, "
               "the loops or devices that have long existed in traditional "
               "control. They are where essentially all basic control takes "
               "place—where the rubber meets the road. All elements "
               "encapsulated in a control module are treated as a single entity. "
               "The total purpose of a control module is to set a process state "
               "or condition and hold it, if at all possible, until commanded "
               "to change. In a loop configuration, the job is to set and "
               "maintain a process value. In a device configuration, the job is "
               "to set and maintain an equipment state. Control modules can "
               "contain other control modules. Whether they are simple or "
               "compound, their function is the same—they set a state and hold "
               "it. A typical example of a compound control module might be a "
               "valve header containing four valves that select a destination. "
               "Each of the valves could be a standard simple control module "
               "wrapped together in a control module that simply sets the "
               "proper valve to open and the others to close. The command to "
               "the overall control module might be the destination, and the "
               "conditions reported back could be “in transition” or “at state "
               "x” or “alarm.”"))
    b.append(p("Only a control module can directly manipulate a final control "
               "element. All other modules can affect equipment only by "
               "commanding one or more control modules. Every physical piece of "
               "equipment is controlled by one (and only one) control module. "
               "Sensors are treated differently. Regardless of which control "
               "module contains measurement instrumentation, all modules can "
               "share that information. Control modules do not execute phases, "
               "so they do not carry out process-oriented tasks. They are all "
               "about setting and holding a state or condition. However, a "
               "control module can take its equipment through a sequence of "
               "intermediate steps required in the transition from one commanded "
               "state to the next commanded state. Although it is a sequence, "
               "it is not a procedure. It is state transition logic necessary "
               "to the setting of a state or condition. In a typical situation, "
               "a control module is commanded to go to a state. It will take "
               "the equipment through steps required to get there. It will then "
               "maintain the commanded state, if at all possible, report its "
               "condition, and trigger an alarm if it cannot maintain the "
               "commanded state."))
    b.append(p("<b>Equipment Modules</b> The equipment module is left until last "
               "because it is easier to understand once units and control "
               "modules are in mind. An equipment module is essentially a "
               "partition of a unit complete with its own phase(s) and its own "
               "control modules. This sort of module is required to allow a unit "
               "to acquire a common resource that can carry out a "
               "process-oriented task. Typical of this might be a raw material "
               "supply system that can deliver raw materials to several "
               "different units, but only one at a time. Since it can’t belong "
               "exclusively to any one of the units, it must be the kind of "
               "animal that can be acquired, complete with its procedure "
               "(phase), and become part of the unit for a time. It can then be "
               "“told” to execute its phase and the amounts of a specific "
               "material to deliver to a specific destination; it can do that "
               "and then wait until it is told to deliver another charge, or is "
               "released. Once released, it belongs to no unit and can’t "
               "contribute to the making of a batch until it is once again "
               "acquired. It is made up of control module entities and its own "
               "control, which is one or more phase(s). An equipment module must "
               "have at least one phase to function. If it has no phase, it is a "
               "control module. Equipment modules can also be configured as a "
               "permanent part of a unit."))
    b.append(p("Whether they are temporarily acquired, or are a permanent part "
               "of a unit, they exist to provide services to a unit. They do "
               "relatively simple, usually dedicated, procedural tasks using "
               "their own control modules. Since a unit can execute a phase, and "
               "contains control modules, the existence of a permanently "
               "configured equipment module is, in essence, optional. For that "
               "reason, many units may have no equipment modules at all and are "
               "still able to carry out the same process tasks. Their use as a "
               "permanently configured part of a unit is sometimes useful to "
               "provide partitions that prevent the phase that is not part of "
               "the equipment module from commanding control modules within the "
               "equipment module."))

    b.append(h4("14.3 Recipe", "14.3 Recipe"))
    b.append(p("Units carry out process-oriented tasks. The recipe turns the "
               "process into a machine to make a specific product by specifying "
               "which tasks are to be executed, the order in which they are to "
               "be executed, and the parameters or values to be used during that "
               "execution. The recipe is a little like the cartridge for a video "
               "game in that inserting a new cartridge totally changes the game "
               "even though no change at all was made to the control circuitry "
               "in the game controller. Recipes are easier to write than control "
               "code and are much more bulletproof in that safeguards can be "
               "built into the control code to keep really bad things from "
               "happening if a novice recipe author chooses to do something "
               "dumb. Usually, equipment control is the domain of control "
               "engineers, while process engineers and others familiar with the "
               "process, but not the control strategy, can write recipes."))
    b.append(p("ISA S88 defines a recipe with five parts:"))
    b.append(ul([
        "<b>Header</b> — administrative information: recipe ID, description, "
        "author name, dates, source document references, revision history, etc.",
        "<b>Procedure</b> — the sequence of operations and phases needed to make "
        "a product.",
        "<b>Formula</b> — defines material inputs, expected outputs, and other "
        "parameters needed by the phases as they execute.",
        "<b>Equipment Requirements</b> — defines equipment (or equipment class) "
        "needed to make the product.",
        "<b>Other Information</b> — such product specific information as safety "
        "and regulatory information (does not contain global information like "
        "material safety data sheets, standard shipping requirements, etc.).",
    ]))
    b.append(p("The standard also specifies four types of recipes:"))
    b.append(ul([
        "<b>General Recipe</b> — the form of the processing plan that exists at "
        "the highest level of the organization or corporation. It is product "
        "and chemistry specific but defines the parameters and processing steps "
        "in a general and nonrestrictive way. Such items of information as batch "
        "size or specific selection of processing equipment are left for more "
        "focused versions of the recipe.",
        "<b>Site Recipe</b> — a recipe version similar to the general recipe but "
        "changed to make it specific to an identified plant site. In some cases "
        "there will be no change in the recipe. In others, items of information "
        "will be added, such as local regulations, the language of choice for "
        "reports, and operator displays.",
        "<b>Master Recipe</b> — a form of the recipe that has been made specific "
        "to either a process cell or a set of essentially identical process "
        "cells. Raw materials are designated by local code and quantities in "
        "engineering units. It is the template for a recipe that can be executed "
        "in the appropriate process cell.",
        "<b>Control Recipe</b> — the executable recipe. It begins as a copy of "
        "the master recipe and is further modified to make it specific to a "
        "batch. Such information as batch ID and raw material lots may be "
        "identified at this level. If the control is manual, it might be called "
        "a “batch card” or something analogous. The difference between the "
        "control recipe and the master recipe is that options in the master "
        "recipe become absolute realities in the control recipe.",
    ]))

    b.append(h4("14.3.1 Schedule", "14.3.1 Schedule"))
    b.append(p("In traditional control, schedules are something that happen "
               "somewhere in the operations department. In batch control, the "
               "schedule may come from the same place but is a vital part of "
               "control. Much as the recipe directs the tasks that must execute "
               "in order to make a product, the schedule directs the recipes "
               "that must execute in order to meet business requirements. It "
               "may also contain information that modifies the control recipe "
               "to make it specific to a single batch. The schedule is the "
               "primary business connection to the process and contains most of "
               "the information that ties the process to the business. It is "
               "very important. In a batch environment it has major impact on "
               "how well the process runs. A well-crafted schedule can directly "
               "and significantly improve quality, cost, throughput, inventory "
               "and other production metrics. A poorly crafted schedule can "
               "swing those metrics as much as 50% in the wrong direction."))

    b.append(h4("14.3.2 Recipe Linkage", "14.3.2 Recipe Linkage"))
    b.append(p("Recipes link to units through high-level control activities in "
               "the process cell. The procedural control model is split. Part of "
               "the procedure (the part for a product) is in the recipe. The "
               "rest is in the units (the product independent part). Although "
               "linkage can occur at any level in the procedure model (see "
               "Figure 14-3), the most usual level is at the phase level as "
               "illustrated in Figure 14-4. In that example, recipe phases link "
               "to equipment phases. The equipment phase is control that is "
               "embedded in equipment control and carries out a procedure. The "
               "control can be implemented as control code or can be implemented "
               "manually, but it is still an equipment phase carrying out a "
               "process-oriented task."))
    b.append(fig(4, F.fig_f1404()))

    b.append(h4("14.3.3 Tying It All Together", "14.3.3 Tying It All Together"))
    b.append(p("There is a logical sequence of events that takes place at the "
               "process cell level to start making a batch. First, the batch "
               "must be scheduled, and that information must be conveyed to the "
               "process management function that is part of the process cell. "
               "The process cell then requests a copy of the appropriate master "
               "recipe. It assigns a unique batch ID to the recipe copy, turning "
               "it into a control recipe. It then makes any further changes to "
               "the control recipe needed to make it specific for the batch to "
               "be made. It then separates the control recipe into unit recipes "
               "and, when the correct unit is available, hands the unit recipe "
               "off to that unit. At that point, the actual processing takes "
               "place in the unit. When the unit has totally finished the "
               "required processing, it becomes idle and available for the "
               "process cell to assign to another batch."))

    b.append(h4("14.4 Summary", "14.4 Summary"))
    b.append(p("Automatic control of a batch process involves making the process "
               "operate the way it should—automatically. That requires knowledge "
               "of how the process should be operated. As a result, the first "
               "step in batch automation requires fundamental understanding of "
               "exactly how it should be run—in excruciating detail, recognizing "
               "that business requirements may change and the way the process "
               "is operated may also have to change. This goes beyond the "
               "typical engineering control problem. Focusing on control loops "
               "and valves, etc., can’t solve it. The solution must focus on "
               "required functionality, recognizing that batch control is "
               "connected to the “business” and must be flexible enough to meet "
               "business requirements."))
    b.append(p("Regulatory control is a technology that has been around since "
               "the 1980s. It helps people who operate a plant do a better job. "
               "It is a necessary component of today’s processing plants and has "
               "become so ubiquitous that it is more a safety and hygiene issue "
               "than an optional technology. Batch control is a technology that "
               "relies on, and directs, regulatory control, and it defines the "
               "way a plant will operate. Batch control is automation."))

    b.append(h4("14.5 References", "14.5 References"))
    b.append(refs(REFERENCES))

    b.append(h4("About the Author", "About the Author"))
    b.append(p("Lynn W. Craig is one of the world's foremost authorities on batch "
               "processing technologies. He is president of Manufacturing "
               "Automation Associates, Inc., a consulting firm specializing in "
               "batch processing methods widely used by food, pharmaceutical, "
               "and specialty chemical companies. He is past chairman of the "
               "World Batch Forum, chairman of the ISA SP88 Batch Control "
               "Committee, and serves as convener of an international standards "
               "group addressing the same subject. His honors include induction "
               "to Control magazine’s Hall of Fame, listing by ISA’s InTech "
               "magazine as one of the 50 most influential people in control, "
               "and the WBF (World Batch Forum) Thomas G. Fisher award. His "
               "career spans more than 40 years, primarily with Rohm and Haas "
               "Co."))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
