# -*- coding: utf-8 -*-
"""ABOK Unit 11 — Topic 11, Motion Control.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 158-167
(printed pp. 153-162). Five figures, two references and two author bios are
reproduced in EN and VI. No tables and no displayed or numbered equations.
"""
from abok_common import h2, h3, h4, p, ul, note, refs, table, fig
import abokfig11 as F

PAGES_SRC = 10
BYLINE = "Thomas B. Bullock and Lee A. Lane · ISA, 2006 (2nd ed.)"
TITLE_EN = "Motion control"
TITLE_VI = "Điều khiển chuyển động"

REFERENCES = [
    "Younkin, G.W. Industrial Servo Control Systems – Fundamentals and "
    "Applications. Marcel Dekker, Inc., 1996.",
    "Bullock, T. B. Servo Basics for the Layman. Bull’s Eye Research, Inc., 1991.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> điều khiển chuyển động · servo · "
                "phản hồi · resolver · encoder · Magnetorestrictive · cơ cấu chấp "
                "hành · động cơ DC nam châm vĩnh cửu · AC servo motors · vòng vị trí · "
                "vòng vận tốc · following error · nội suy · băng thông")
    return ("<b>Key terms in this unit.</b> motion control · servo · feedback · "
            "resolver · encoder · Magnetorestrictive · actuator · permanent magnet "
            "DC motor · AC servo motors · position loop · velocity loop · following "
            "error · interpolation · bandwidth")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch không đổi là −5: PDF trang 158 "
            "mang số in 153, các trang in 153–162 liền nhau, các trang in 163–164 "
            "vắng mặt, và PDF trang 168 / trang in 165 mở đầu Chủ đề 12 “Process "
            "Modeling” của Gregory K. McMillan. Đầu đề chạy là `BASIC DISCRETE, "
            "SEQUENCING, AND MANUFACTURING CONTROL – II` ở trang chẵn và `Chapter "
            "11: Motion Control` ở trang lẻ. Đầu đề và phần nội dung dùng "
            "`Magnetorestrictive` (không phải “magnetostrictive”) ở 11.3.2 và một "
            "lần nữa ở 11.4.2. `What is Motion Control?` giữ dấu hỏi ở cả Điểm nổi "
            "bật lẫn 11.1; `Leader/Follower` giữ dấu gạch chéo ở cả hai chỗ, gồm "
            "11.10. Giữ nguyên: `start up` (hai từ) trong 11.3, `power up`, `homing "
            "sequence` và `homing routine`; `gray code` viết thường; `A/D circuit`; "
            "`12 or 13 bits`, `up to 16 bits`, `1 revolution` và `dual resolver set "
            "or master vernier resolver set`. Phần resolver in `12 bits (4096 counts)` "
            "nhưng `12 bits (4092) revolutions` — phải giữ con số 4092 như đã in, "
            "cùng với `13-bit (8192) resolution disc` và `25-bit multiturn`. Tên mạng "
            "được in là `Asi, CAN, Devicenet, or Profinet` với cách viết hoa đó. Giữ "
            "`4 million counts per rev!` kèm dấu chấm than. Phần khí nén giữ "
            "`flipper or diverger` và `prox switch`; phần điện giữ `control "
            "positioning of axis` (số ít) và `linear motor ... rolled out on a flat "
            "plane`. Giữ nguyên: `rare-earth magnets`, `brush commutator`, `arc over` "
            "(hai từ), và `AC servo motors` ở 11.5.1 nhưng `AC servomotors` ở 11.3.1. "
            "Phần điều khiển in `(keyboard, switches, etc.)` mà không có dấu chấm "
            "ngay sau đó, cùng với `punched paper tape`, `computer friendly media`, "
            "`Web browser`, `amplifier/motor`, `CPUs`, `handshaking routines` và "
            "`two asynchronous processors`. Phần servo giữ `T=Kt*A` dạng nội tuyến "
            "(không phải phương trình trình bày riêng), `Kt constant`, `velocity "
            "feedforward`, `following error`, `hotter the axis is tuned` và "
            "`electronic gearing or camming`. Phần nhiều trục giữ `“set-up” type "
            "applications`, `corrugated box making` và `cuts, creases, and printing`; "
            "phần Leader/Follower giữ `line shaft` và `“electronic cam”`. Phần nội "
            "suy giữ `Linear/circular`, `1 millisecond`, `1950s`, `Electronic "
            "Industry Association` (như đã in), `RS-274`, `early 1960s` và "
            "`clockwise or counterclockwise`. Phần hiệu năng giữ `0.7071`, `3 Hertz`, "
            "`30-Hertz ballpark`, `100 Hertz`, `63.6%`, `natural logarithmic curve`, "
            "`overshoot (if any)`, `50 milliseconds` và `5-millisecond time "
            "constant`. Dấu câu tài liệu tham khảo được giữ nguyên: `G.W.` không có "
            "dấu cách nhưng `T. B.` có dấu cách, `Marcel Dekker, Inc.`, `Industrial "
            "Servo Control Systems –` và `Bull’s Eye` với dấu nháy đơn kiểu cong. "
            "Chú thích hình in với dấu hai chấm; bản dịch thay bằng dấu chấm giữa "
            "theo từng ngữ và không có lời cảm ơn hình nào. Mọi dấu và được thoát "
            "thành `&amp;` trong HTML và SVG; không có ký tự CJK, không có từ cấm "
            "tiếng Tây Ban Nha và không có dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is unchanged at −5: PDF p. 158 carries "
        "printed p. 153, printed pp. 153–162 are continuous, printed pp. 163–164 "
        "are absent, and PDF p. 168 / printed p. 165 begins Topic 12 “Process "
        "Modeling” by Gregory K. McMillan. The running heads are `BASIC DISCRETE, "
        "SEQUENCING, AND MANUFACTURING CONTROL – II` on even pages and `Chapter "
        "11: Motion Control` on odd pages. The printed heading and body use "
        "`Magnetorestrictive` (not “magnetostrictive”) in 11.3.2 and again in "
        "11.4.2. `What is Motion Control?` keeps its question mark in both the "
        "Topic Highlight and 11.1, and `Leader/Follower` keeps its slash in both "
        "the highlight and 11.10. Retained verbatim: `start up` (two words) in "
        "11.3, `power up`, `homing sequence` and `homing routine`; `gray code` in "
        "lower case; `A/D circuit`; `12 or 13 bits`, `up to 16 bits`, "
        "`1 revolution` and `dual resolver set or master vernier resolver set`. "
        "The resolver text prints `12 bits (4096 counts)` but `12 bits (4092) "
        "revolutions`; keep the 4092 as printed, along with `13-bit (8192) "
        "resolution disc` and `25-bit multiturn`. Network names are printed "
        "`Asi, CAN, Devicenet, or Profinet` with that capitalization. Keep "
        "`4 million counts per rev!` with its exclamation mark. Pneumatic text "
        "retains `flipper or diverger` and `prox switch`; electric text retains "
        "`control positioning of axis` (singular) and `linear motor ... rolled "
        "out on a flat plane`. Retained: `rare-earth magnets`, `brush commutator`, "
        "`arc over` (two words), and `AC servo motors` in 11.5.1 but "
        "`AC servomotors` in 11.3.1. Controllers print `(keyboard, switches, "
        "etc.)` with no following period, plus `punched paper tape`, "
        "`computer friendly media`, `Web browser`, `amplifier/motor`, `CPUs`, "
        "`handshaking routines` and `two asynchronous processors`. Servos keep "
        "the inline `T=Kt*A`, the `Kt constant`, `velocity feedforward`, "
        "`following error`, `hotter the axis is tuned` and `electronic gearing or "
        "camming`. Multiple axes keep `“set-up” type applications`, "
        "`corrugated box making` and `cuts, creases, and printing`; Leader/Follower "
        "keeps `line shaft` and `“electronic cam”`. Interpolation keeps "
        "`Linear/circular`, `1 millisecond`, `1950s`, `Electronic Industry "
        "Association` (as printed), `RS-274`, `early 1960s` and `clockwise or "
        "counterclockwise`. Performance keeps `0.7071`, `3 Hertz`, "
        "`30-Hertz ballpark`, `100 Hertz`, `63.6%`, `natural logarithmic curve`, "
        "`overshoot (if any)`, `50 milliseconds` and `5-millisecond time "
        "constant`. Reference punctuation is kept exactly: `G.W.` without spaces "
        "but `T. B.` with spaces, `Marcel Dekker, Inc.`, `Industrial Servo Control "
        "Systems –`, and `Bull’s Eye` with a curly apostrophe. Figure captions "
        "are printed with a colon, replaced by a middle dot in each language, "
        "and there are no courtesy credits. Every literal ampersand is escaped "
        "as `&amp;` in HTML and SVG; there are no CJK characters, no Spanish "
        "guard hits and no Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("11 — " + TITLE_VI, "11 — " + TITLE_EN)]
    b.append(h3("Chủ đề 11 — Điều khiển chuyển động", "Topic 11 — Motion Control"))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Điều khiển chuyển động là gì?",
        "Ưu điểm của điều khiển chuyển động",
        "Phản hồi",
        "Cơ cấu chấp hành",
        "Động cơ điện",
        "Bộ điều khiển",
        "Servo",
        "Vị trí đặt phản hồi",
        "Nhiều trục",
        "Leader/Follower",
        "Nội suy",
        "Hiệu năng",
    ]))

    b.append(h4("11.1 Điều khiển chuyển động là gì?", "11.1 What is Motion Control?"))
    b.append(p("Điều khiển chuyển động của máy móc và quy trình bắt đầu từ việc con "
               "người quay tay quay hoặc di chuyển cần gạt để tạo ra chuyển động "
               "trong khi quan sát một thước đo. Bộ não của họ đóng vai trò điều "
               "khiển khi so sánh vị trí mong muốn với thước đo thực tế và thực "
               "hiện mọi hành động điều chỉnh cần thiết để đưa hai giá trị này "
               "khớp nhau. Khi tự động hóa được giới thiệu, thước đo được thay bằng "
               "một thiết bị phản hồi; cơ bắp con người được thay bằng cơ cấu chấp "
               "hành (động cơ); và bộ não được thay bằng mạch điện tử (bộ điều "
               "khiển). Người vận hành (hoặc thiết bị đầu vào) nhập vị trí mong "
               "muốn; bộ điều khiển so sánh vị trí phản hồi với vị trí mong muốn "
               "này và quyết định hướng cùng tốc độ cần thiết để đạt được vị trí "
               "mong muốn. Bộ điều khiển gửi các lệnh này tới động cơ một cách "
               "liên tục cho đến khi đạt được vị trí mong muốn. Ban đầu, máy công "
               "cụ là đối tượng hưởng lợi chính của tự động hóa này. Ngày nay, "
               "đóng gói, xử lý vật liệu, chế biến thực phẩm và đồ uống, cũng như "
               "bất kỳ ngành nào dùng máy có bộ phận chuyển động, đều đang hưởng "
               "lợi từ điều khiển chuyển động."))

    b.append(h4("11.2 Ưu điểm của điều khiển chuyển động",
                "11.2 Advantages of Motion Control"))
    b.append(p("Tiết kiệm thời gian là lợi ích lớn của điều khiển chuyển động. Một "
               "người có thể mất một hay hai phút để quay tay đưa máy đi một đoạn "
               "ngắn và căn chỉnh theo thước đo. Một servo điển hình làm điều đó "
               "trong chưa tới 0.5 giây. Độ chính xác là một điểm cộng khác. Trong "
               "0.5 giây, servo đưa máy đến trong phạm vi độ chính xác của hệ "
               "thống. Để đạt được độ chính xác đó bằng tay có thể cần thước cặp "
               "vernier hoặc các cách khác tốn nhiều thời gian."))
    b.append(p("Phối hợp hai trục là điều không thể với tay quay thủ công, nhưng "
               "rất dễ với servo. Kẹp giữ bằng servo là một lợi ích khác. Như sẽ "
               "thấy ngay sau đây, servo sẽ đưa một trục về đúng vị trí khi có "
               "lực bên ngoài làm trục dịch chuyển."))

    b.append(h4("11.3 Phản hồi", "11.3 Feedback"))
    b.append(p("Thiết bị phản hồi có thể được xem là mắt của hệ thống. Nó xác định "
               "vận tốc và vị trí của trục trong một hệ thống chuyển động. Các hệ "
               "thống điều khiển chuyển động dùng nhiều loại thiết bị phản hồi "
               "khác nhau, có thể là analog hoặc digital và có cả cấu hình "
               "incremental lẫn absolute. Cả hai loại incremental và absolute đều "
               "có thể theo dõi sự thay đổi vị trí: điểm khác biệt nằm ở cách "
               "chúng phản ứng khi mất điện. Thiết bị absolute có thể xác định vị "
               "trí của mình khi power up, miễn là trục đã được hiệu chuẩn trong "
               "lúc start up. Thiết bị incremental sẽ mất vị trí và cần đi qua "
               "một homing sequence khi power up. Trong chương này chúng ta sẽ "
               "thảo luận ngắn gọn một số loại thiết bị phản hồi phổ biến hơn."))

    b.append(h4("11.3.1 Resolver", "11.3.1 Resolvers"))
    b.append(p("Resolver là thiết bị analog dựa trên ghép nối từ tính để xác định "
               "vị trí. Chúng thực hiện điều này bằng cách xem xét sự ghép nối từ "
               "tính của một cuộn dây quay, rô-to, so với hai cuộn dây cố định, "
               "các stato (xem Hình 11-1). Sự ghép nối này thay đổi theo góc của "
               "trục so với các stato. Như vậy, resolver là biến áp quay và thường "
               "được nối giao tiếp với một mạch A/D circuit để dùng với bộ điều "
               "khiển số. Các mạch này thường cung cấp 12 or 13 bits độ phân giải, "
               "dù có những mẫu có up to 16 bits. Resolver thường được dùng làm "
               "thiết bị phản hồi vận tốc trong AC servomotors không chổi than. "
               "Chúng cực kỳ bền và cung cấp phản hồi tuyệt đối trong one "
               "revolution của trục. Điều này làm chúng rất phù hợp với AC "
               "servomotors, vì tính tuyệt đối trong một vòng quay cho phép bộ "
               "truyền động biết trục động cơ đang ở đâu. Điều đó cho phép nó "
               "commutate động cơ. Dù cách này hoạt động tốt cho việc commutate, "
               "nó không lý tưởng cho phản hồi vị trí tuyệt đối. Thông thường một "
               "trục đi qua hơn 1 revolution của trục động cơ; do đó một resolver "
               "đơn lẻ mất khả năng hoạt động như một thiết bị tuyệt đối. Nếu ứng "
               "dụng cho phép trục thực hiện homing routine khi power up, cấu "
               "hình này có ưu điểm là chỉ dùng một thiết bị phản hồi. Bạn có thể "
               "dùng resolver cho bộ truyền động để commutate và cho bộ điều "
               "khiển để lấy vị trí và vận tốc. Để đạt định vị tuyệt đối qua nhiều "
               "vòng, hãy dùng dual resolver set or master vernier resolver set. "
               "Hai resolver được nối vào tải, nhưng mỗi resolver được ghép với "
               "một tỷ số khác nhau. Bằng cách nhìn vào độ lệch pha giữa hai "
               "resolver, có thể xác định vị trí tuyệt đối của trục qua nhiều "
               "vòng."))
    b.append(fig(1, F.fig_f1101()))

    b.append(h4("11.3.2 Bộ chuyển đổi Magnetorestrictive",
                "11.3.2 Magnetorestrictive Transducers"))
    b.append(p("Bộ chuyển đổi Magnetorestrictive là độc đáo nhờ tính chất không "
               "tiếp xúc của loại thiết bị phản hồi này, khiến chúng rất phù hợp "
               "cho các ứng dụng thủy lực tuyến tính. Magnetorestrictive "
               "transducers hoạt động theo cách tương tự như sonar. Một nam châm "
               "cảm biến được đặt trên, hoặc trong trường hợp xi lanh thủy lực, "
               "bên trong chính tải. Bộ chuyển đổi magnetorestrictive gửi một xung "
               "tới nam châm chuyển động, xung này gây ra một biến dạng cơ học "
               "được truyền ngược lại về thiết bị. Thời gian để biến dạng truyền "
               "ngược lại xác định vị trí của trục. Các thiết bị này là tuyệt đối "
               "và phải được dùng trong các ứng dụng tuyến tính. Nhược điểm của "
               "chúng là độ phân giải hạn chế, thường là vài trăm counts per inch "
               "với độ chính xác vừa phải."))

    b.append(h4("11.3.3 Encoder", "11.3.3 Encoders"))
    b.append(p("Encoder cực kỳ phổ biến trong các ứng dụng điều khiển chuyển động. "
               "Chúng là thiết bị số, tương đối rẻ, và có độ phân giải cùng độ "
               "chính xác rất cao. Encoder có cả cấu hình incremental lẫn "
               "absolute và có sẵn từ nhiều nhà cung cấp."))
    b.append(p("Encoder incremental cực kỳ phổ biến và được dùng trong nhiều ứng "
               "dụng điều khiển chuyển động. Về cơ bản chúng là đĩa có các khe cắt "
               "và một cảm biến quang xuyên tia (xem Hình 11-2). Cấu hình này tạo "
               "ra một chuỗi xung khi trục encoder quay. Bộ điều khiển đếm chuỗi "
               "xung và từ đó xác định trục đã đi xa bao nhiêu từ một vị trí đã "
               "biết. Vị trí đã biết này được xác định khi power up bằng cách đi "
               "qua một homing sequence. Thông thường có hai đầu dò quang, kênh A "
               "và B, đặt cách nhau 90 degrees. Bằng cách xem kênh nào tăng trước, "
               "bộ điều khiển xác định hướng chuyển động. Giá của encoder "
               "incremental chủ yếu do độ phân giải quyết định. Encoder incremental "
               "với 1000 counts trở xuống thì rất rẻ. Encoder incremental với hơn "
               "10,000 counts đắt hơn đáng kể. Encoder chuyên dụng với hơn 50,000 "
               "counts per rev có sẵn nhưng rất đắt."))
    b.append(fig(2, F.fig_f1102()))
    b.append(p("Encoder absolute, như tên gọi, là thiết bị tuyệt đối. Thay vì tạo "
               "chuỗi xung, encoder absolute dùng một đĩa để lộ ra một mã nhị phân "
               "hoặc gray code cụ thể dựa trên vị trí của đĩa. Encoder absolute có "
               "thể là một vòng (single turn) hoặc nhiều vòng (multiturn). Encoder "
               "absolute một vòng, giống như resolver, cho vị trí tuyệt đối trong "
               "one turn của trục. Encoder absolute nhiều vòng tích hợp một bánh "
               "răng được mã hóa để số vòng có thể được ghi lại. Giống như encoder "
               "incremental, độ phân giải càng cao thì encoder càng đắt. Các hệ "
               "thống điển hình dùng encoder absolute với 12 bits (4096 counts) "
               "hoặc 13 bits (8192 counts) mỗi vòng. Ngoài ra, encoder absolute "
               "nhiều vòng sẽ ghi lại 12 or 13 bits của số vòng. Thông thường một "
               "encoder nhiều vòng được mô tả bằng các bit độ phân giải cộng với "
               "các bit số vòng; do đó một đĩa độ phân giải 13-bit (8192) có khả "
               "năng theo dõi 12 bits (4092) revolutions sẽ được gọi là một "
               "25-bit multiturn absolute encoder. Nhiều encoder absolute ngày nay "
               "có thể lập trình và nằm trên nhiều mạng công nghiệp như Asi, CAN, "
               "Devicenet, or Profinet."))
    b.append(p("Encoder tuyến tính là encoder incremental được trải dài theo chiều "
               "dài của một trục. Còn được gọi là thước đo bằng kính (glass scale), "
               "các encoder này đã được dùng trong nhiều thập kỷ trong ứng dụng "
               "máy công cụ. Một đầu đọc được đặt trên trục chuyển động và thu "
               "chuỗi xung tạo ra khi đi dọc theo thước kính. Ngày nay, với việc "
               "sử dụng ngày càng nhiều động cơ tuyến tính, dạng encoder này được "
               "dùng ngày càng rộng rãi."))
    b.append(fig(3, F.fig_f1103()))

    b.append(h4("11.3.4 Các thiết bị phản hồi khác",
                "11.3.4 Other Feedback Devices"))
    b.append(p("Có nhiều loại thiết bị phản hồi khác mà chúng ta chưa thảo luận. "
               "Chúng gồm bộ chuyển đổi dịch chuyển tuyến tính (LVDTs), giao thoa "
               "kế laser, synchro, và thậm chí cả thiết bị Hall effect. Dù các "
               "thiết bị này vẫn được dùng hiện nay, chúng không phổ biến bằng "
               "các loại phản hồi đã mô tả trước đó trong hệ thống công nghiệp. "
               "LVDTs vẫn được dùng nhiều trong ứng dụng hàng không vũ trụ, còn "
               "giao thoa kế laser được dùng trong các ứng dụng có độ chính xác "
               "rất cao. Ngày nay, bằng giao diện đặc biệt và encoder với tín hiệu "
               "sine và cosine, có thể đạt 4 million counts per rev! Nhiều nhà "
               "cung cấp servo drive và động cơ đưa công nghệ này ra thị trường, "
               "và công nghệ đó được cấp bằng sáng chế bởi một công ty ở Đức."))

    b.append(h4("11.4 Cơ cấu chấp hành", "11.4 Actuators"))
    b.append(p("Cơ cấu chấp hành nhận lệnh từ bộ điều khiển và di chuyển trục. Dựa "
               "trên tín hiệu từ thiết bị phản hồi, bộ điều khiển sẽ lệnh cho cơ "
               "cấu chấp hành di chuyển trục ở một vận tốc cụ thể cho đến khi đạt "
               "vị trí mong muốn. Cơ cấu chấp hành cung cấp phương tiện để tăng "
               "tốc và giảm tốc trục, đồng thời duy trì vận tốc và vị trí của nó. "
               "Cơ cấu chấp hành có thể được xem là cơ bắp của hệ thống điều khiển "
               "chuyển động và có thể là khí nén, thủy lực, hoặc điện."))

    b.append(h4("11.4.1 Khí nén", "11.4.1 Pneumatic"))
    b.append(p("Hệ thống khí nén dùng khí nén ở áp suất cao để di chuyển một trục. "
               "Khí nén được giữ trong một bình và xả vào một buồng có thể giãn nở "
               "với một thanh piston gắn vào. Khí được xả vào buồng thông qua một "
               "van điều khiển bằng điện. Khi khí giãn ra trong buồng, nó đẩy thanh "
               "piston về phía trước. Thanh piston có thể được kéo trở lại hoặc "
               "qua một buồng thứ hai ở phía bên kia của thanh, hoặc qua một cơ "
               "chế cơ học như lò xo. Do khí có tính nén, hệ thống khí nén thường "
               "không đủ cứng cho các ứng dụng điều khiển chuyển động công nghiệp "
               "điển hình. Chúng chỉ dùng hạn chế trong robot chuyên biệt hoặc "
               "được dùng để định vị các hệ thống điểm-đến-điểm, chẳng hạn như "
               "flipper or diverger. Thông thường các hệ thống này là vòng hở, "
               "dựa vào một công tắc cơ học hoặc prox switch để báo rằng trục đã "
               "vào vị trí."))

    b.append(h4("11.4.2 Thủy lực", "11.4.2 Hydraulic"))
    b.append(p("Hệ thống thủy lực được dùng khi cần lực lớn để di chuyển trục và "
               "tải của nó. Giống như hệ thống khí nén, hệ thống thủy lực cũng "
               "dùng bơm và van, nhưng ở đây dùng chất lỏng. Chất lỏng này không "
               "nén được; vì vậy hệ thống cực kỳ cứng khi được chỉnh đúng cách. "
               "Chất lỏng này, chất lỏng thủy lực, được cấu tạo từ nhiều hóa chất "
               "khác nhau và thường độc hại cho con người và môi trường. Do đó, "
               "việc bảo trì thiết bị đúng cách cùng việc lưu trữ và xử lý đúng "
               "cách là rất quan trọng, làm tăng chi phí vận hành liên tục của hệ "
               "thống. Tuy nhiên, có những ứng dụng đơn giản là phải dùng cơ cấu "
               "chấp hành này vì khả năng cung cấp lực rất lớn theo yêu cầu. Các "
               "ứng dụng điển hình dùng magnetorestrictive transducer để phản hồi "
               "và cơ cấu chấp hành thủy lực để di chuyển tải lớn. Một ví dụ là "
               "một dây chuyền chuyển giao trong trung tâm gia công động cơ ô tô. "
               "Thanh chuyển giao, nâng một số khối động cơ từ trạm này sang trạm "
               "khác, sẽ được dẫn động bằng cơ cấu chấp hành thủy lực."))

    b.append(h4("11.4.3 Điện", "11.4.3 Electric"))
    b.append(p("Các hệ thống điện gồm servo motor và bộ truyền động được dùng rộng "
               "rãi trong công nghiệp cho các ứng dụng điều khiển chuyển động. Sự "
               "kết hợp này có thể gồm động cơ và bộ truyền động DC nam châm vĩnh "
               "cửu hoặc AC không chổi than. Ngày nay hiệu năng của bộ truyền động "
               "tần số thay đổi và động cơ cảm ứng đã tăng lên rất nhiều. Trong "
               "một số ứng dụng đơn giản, chúng đã được dùng để control positioning "
               "of axis. Các ứng dụng đòi hỏi hiệu năng cao vẫn dùng servo motor "
               "thay vì bộ truyền động thông thường; tuy nhiên, hai loại bộ truyền "
               "động đang hội tụ dần. Ngày nay nhiều servo drive có thể dùng cả "
               "động cơ đồng bộ (servo) lẫn động cơ cảm ứng thông thường. Việc sử "
               "dụng động cơ tuyến tính cũng đang tăng. Một động cơ tuyến tính về "
               "cơ bản là một động cơ đồng bộ được trải phẳng ra trên một mặt "
               "phẳng (rolled out on a flat plane). Động cơ tuyến tính có khả năng "
               "gia tốc đáng kinh ngạc, lực lớn và định vị rất chính xác."))

    b.append(h4("11.5 Động cơ điện", "11.5 Electric Motors"))
    b.append(p("Ngành điều khiển chuyển động dùng một số loại động cơ điện. Động cơ "
               "bước được dùng trong các ứng dụng đơn giản vì nó rẻ hơn servo. Nó "
               "phổ biến nhờ sự đơn giản: bạn chỉ cần nói cho nó biết muốn nó đi "
               "bao nhiêu bước. Thông thường nó không có phản hồi; bạn giả định nó "
               "đi đúng lượng đã lập trình."))
    b.append(p("Nhiều ứng dụng điều khiển chuyển động không yêu cầu định vị. Bộ "
               "truyền động tần số thay đổi cho động cơ chạy ở tốc độ tỷ lệ với "
               "tín hiệu đầu vào. Để quay mũi khoan hoặc dao phay thì như vậy là "
               "đủ. Khi cần điều chỉnh tốc độ tốt hơn, hãy dùng phản hồi vận tốc "
               "để đóng một vòng vận tốc. Việc điều chỉnh vận tốc phụ thuộc vào "
               "chất lượng của thiết bị phản hồi vận tốc."))
    b.append(p("Các ứng dụng đòi hỏi cao hơn dùng servo drive và động cơ, thường "
               "được bán thành một bộ từ một nhà cung cấp nhất định. Điều này cho "
               "phép ghép chính xác động cơ với bộ truyền động để khai thác hiệu "
               "năng tối đa của hệ thống. DC nam châm vĩnh cửu và AC không chổi "
               "than là các loại servo motor phổ biến nhất."))

    b.append(h4("11.5.1 DC nam châm vĩnh cửu",
                "11.5.1 Permanent Magnet DC"))
    b.append(p("Servo DC nam châm vĩnh cửu là động cơ DC dùng nam châm vĩnh cửu để "
               "tạo từ trường thay vì cuộn dây từ trường có dòng điện như ở hầu "
               "hết động cơ DC. Điều này loại bỏ nhu cầu có cuộn dây từ trường, "
               "nhưng làm tăng chi phí vì cần rare-earth magnets chất lượng cao. "
               "Động cơ DC dùng rô-to quấn dây. Rô-to có các cuộn dây để dẫn dòng "
               "điện; dòng điện này tạo ra một từ trường thứ hai chịu tác động của "
               "từ trường do nam châm vĩnh cửu tạo ra. Điều này sinh mô-men xoắn "
               "trên trục động cơ. Để rô-to tiếp tục quay, dòng điện phải đổi "
               "hướng sau mỗi nửa vòng quay. Động cơ DC hiện đại phức tạp hơn "
               "thế này, nhưng ví dụ này minh họa nguyên lý. Động cơ DC dùng chổi "
               "than để chuyển mạch dòng điện trong các cuộn dây trên rô-to. Đây "
               "được gọi là brush commutator."))
    b.append(p("Bạn phải thay chổi than trong servo motor DC sau thời gian chạy dài "
               "do sự mòn vì chổi than tiếp xúc với rô-to chuyển động. Brush "
               "commutator cũng chịu một hiệu ứng gọi là arc over. Hiệu ứng này "
               "xảy ra khi tốc độ động cơ đủ lớn để sinh tia lửa từ một tấm này "
               "sang tấm khác trên cổ góp. Do rô-to quấn dây, động cơ DC có xu "
               "hướng tản nhiệt kém. Dù vậy, chúng vẫn tương đối rẻ và cần ít "
               "mạch điện tử hơn AC servo motors."))
    b.append(fig(4, F.fig_f1104()))

    b.append(h4("11.5.2 AC không chổi than", "11.5.2 Brushless AC"))
    b.append(p("Động cơ AC không chổi than là một động cơ DC nam châm vĩnh cửu bị "
               "lật ngược từ trong ra ngoài. Các cuộn dây chuyển sang stato, còn "
               "nam châm chuyển sang rô-to. Như tên gọi, chổi than không còn được "
               "dùng nữa. Thay vào đó chúng dùng chuyển mạch điện tử và chia dòng "
               "điện vào các cuộn dây thích hợp để giữ động cơ quay. Các cuộn dây "
               "thường được cấu hình thành Y ba pha. Dùng resolver trên rô-to cho "
               "phép bộ truyền động biết rô-to đang ở đâu, và do đó biết nam châm "
               "đang ở đâu. Thông tin đó cho phép điều chỉnh dòng điện trong các "
               "cuộn dây để tạo mô-men xoắn mượt. Việc chia dòng điện trong các "
               "cuộn dây tạo ra chuyển mạch sin; vì vậy các động cơ này được gọi "
               "là động cơ AC đồng bộ. Nhiệt tản tốt hơn với cấu hình này vì các "
               "cuộn dây nằm ở stato và nhờ đó có thể dùng thân động cơ để tản "
               "nhiệt. Điều này cho phép mô-men xoắn đỉnh cao hơn so với động cơ "
               "DC tương đương. Với việc loại bỏ chổi than không còn arc over; do "
               "đó động cơ AC có thể đạt tốc độ cao hơn."))

    b.append(h4("11.6 Bộ điều khiển", "11.6 Controllers"))
    b.append(p("Bộ điều khiển là bộ não của hệ thống. Lệnh của nó có thể được nhập "
               "thủ công hoặc tải xuống. Nhập thủ công diễn ra qua trạm của người "
               "vận hành (keyboard, switches, etc.) Các bộ điều khiển sớm nhất dùng "
               "punched paper tape để nhập các lệnh đã chuẩn bị, nhưng hiện nay "
               "gần như mọi computer friendly media đều có thể dùng, cũng như "
               "tải xuống từ máy chủ và thậm chí từ một Web browser. Bộ điều khiển "
               "thực thi chương trình, tạo tín hiệu lệnh, đọc phản hồi, so sánh nó "
               "với lệnh và quyết định hành động cần được báo đến amplifier/motor "
               "để đưa hiệu số về zero."))
    b.append(p("Bộ điều khiển chuyển động đã phát triển theo thời gian. Nó đi từ "
               "một thiết bị riêng biệt giao tiếp với các CPUs khác trên máy, thường "
               "là PLC, đến việc được tích hợp với PLC. Một số nhà cung cấp đã "
               "thêm chức năng PLC hạn chế vào bộ điều khiển chuyển động của họ, "
               "trong khi số khác tích hợp bộ điều khiển chuyển động vào PLC. Điều "
               "này mang lại nhiều cải tiến cho hệ thống chuyển động, chẳng hạn "
               "không còn cần lập trình hai CPUs với các ngôn ngữ khác nhau và "
               "tạo các handshaking routines để xử lý two asynchronous processors. "
               "Một gói phần mềm duy nhất và một CPU duy nhất giúp dễ lập trình "
               "và khắc phục sự cố hơn cho hệ thống hiện đại. Bộ điều khiển tích "
               "hợp có thể nằm trên PC hoặc trong một gói phần cứng riêng truyền "
               "thống. Dù thế nào, người dùng ngày nay dùng ít không gian hơn, có "
               "ít điểm hỏng hơn và dùng ít dây hơn so với hệ thống truyền thống "
               "gồm PLC và bộ điều khiển chuyển động riêng biệt."))

    b.append(h4("11.7 Servo", "11.7 Servos"))
    b.append(p("Servo là sự kết hợp của ba thành phần đã mô tả ở trên. Sơ đồ khối "
               "cơ bản của nó có hai phần tử như trong Hình 11-5. Mạng cộng/trừ "
               "lấy số phản hồi trừ đi lệnh số, từ đó tạo ra sai số, là một phần "
               "của bộ điều khiển."))
    b.append(p("Bộ khuếch đại gồm bộ truyền động và động cơ. Thiết bị phản hồi "
               "thể hiện chuyển động được gắn vào đầu ra cơ học của động cơ hoặc "
               "vào tải. Tín hiệu sai số từ mạng cộng/trừ tới bộ truyền động có "
               "thể là số hoặc analog, tùy vào bộ truyền động được dùng. Bộ truyền "
               "động được thiết kế để chạy động cơ ở vận tốc tỷ lệ với tín hiệu "
               "sai số này."))
    b.append(p("Vẻ đẹp của servo là sai số phải bằng zero thì động cơ mới đứng yên. "
               "Điều này có nghĩa động cơ sẽ tiếp tục dẫn tải theo hướng đúng cho "
               "đến khi lệnh và phản hồi bằng nhau. Chỉ khi đó nó mới đứng yên. "
               "Với servo định vị, điều này có lợi thêm là nếu một lực bên ngoài "
               "làm nhiễu tải thì sai số vòng vị trí kết quả sẽ đẩy động cơ trở "
               "lại vị trí."))
    b.append(p("Hệ thống điều khiển chuyển động servo thường gồm ba vòng xếp tầng. "
               "Vòng trong cùng là vòng dòng điện hoặc mô-men xoắn. Vòng này thường "
               "do nhà cung cấp bộ truyền động và động cơ thiết lập và điều khiển "
               "lượng mô-men xoắn do động cơ tạo ra. Mô-men xoắn được tạo ra bởi "
               "dòng điện: dòng càng lớn trong động cơ thì mô-men xoắn càng lớn. "
               "Lượng mô-men xoắn tạo ra dựa trên Kt constant của động cơ. Kt "
               "constant là thước đo theo đơn vị mô-men xoắn trên ampere. Lượng "
               "mô-men xoắn do động cơ tạo ra có thể tính bằng T=Kt*A, trong đó T "
               "là mô-men xoắn và A là số ampere chạy tới động cơ. Vòng này luôn "
               "nằm trong bộ truyền động."))
    b.append(p("Vòng vận tốc là vòng thứ hai. Vòng này lấy một lệnh vận tốc và đưa "
               "vào vòng mô-men xoắn để điều khiển tăng tốc hoặc giảm tốc. Vòng "
               "này có thể nằm trong bộ truyền động hoặc bộ điều khiển chuyển động "
               "tùy vào chế độ bạn đang vận hành bộ truyền động. Nếu bộ truyền động "
               "được đặt ở chế độ mô-men xoắn thì vòng vận tốc nằm trong bộ điều "
               "khiển. Nghĩa là bộ điều khiển sẽ đưa cho bộ truyền động một lệnh "
               "mô-men xoắn. Nếu bộ truyền động ở chế độ vận tốc thì chính nó xử "
               "lý vòng vận tốc. Trong cấu hình này bộ điều khiển tạo ra một lệnh "
               "vận tốc cho bộ truyền động. Vòng vận tốc phải được người dùng "
               "chỉnh và nó quyết định khả năng của hệ thống theo sát lệnh vận tốc "
               "một cách chính xác và vượt qua các nhiễu loạn lên vận tốc của trục. "
               "Vòng vận tốc luôn phải được chỉnh đúng trước khi người dùng thử "
               "chỉnh vòng vị trí."))
    b.append(fig(5, F.fig_f1105()))
    b.append(p("Vòng vị trí là vòng ngoài cùng và luôn nằm trong bộ điều khiển "
               "chuyển động. Đây là vòng cuối cùng mà kỹ sư ứng dụng phải chỉnh. "
               "Các phương pháp chỉnh vòng vị trí tương tự như phương pháp chỉnh "
               "bất kỳ vòng nào khác. Cuối cùng người dùng thường kiểm tra hiệu "
               "năng bằng cách nhìn vào following error. Following error là hiệu "
               "giữa vị trí lệnh và vị trí thực tế. Thông thường following error "
               "sẽ nhảy lên khi trục tăng tốc hoặc giảm tốc và có xu hướng nhỏ đi "
               "khi trục chạy ở tốc độ ổn định. Bằng velocity feedforward, bạn có "
               "thể giảm thiểu sự nhảy của sai số vị trí khi đổi tốc độ. Following "
               "error càng nhỏ ở tốc độ thì hotter the axis is tuned. Tùy ứng dụng "
               "mà điều này có thể tốt hoặc xấu. Trong một chuyển động điểm-đến-điểm, "
               "một hệ thống chỉnh quá “nóng” sẽ có xu hướng vượt quá mục tiêu, "
               "điều không mong muốn. Với ứng dụng cần đồng bộ hai trục, tức tình "
               "huống electronic gearing or camming, thì việc giảm thiểu following "
               "error là mong muốn. Người dùng tự quyết định phương pháp chỉnh trục "
               "tốt nhất và mức hiệu năng mong đợi."))

    b.append(h4("11.8 Vị trí đặt phản hồi", "11.8 Feedback Placement"))
    b.append(p("Khi phản hồi đặt trực tiếp trên trục động cơ (trường hợp thông "
               "thường), trục chính xác là nơi servo đang được lệnh tới khi hệ "
               "thống dừng lại. Vì có thể có khớp nối, hộp số, bộ chuyển đổi "
               "xoay-tuyến tính hoặc phần tử khác giữa động cơ và tải thực tế, tải "
               "có thể không nằm đúng vị trí. Phản hồi lỏng (backlash) và wind-up "
               "là hai thủ phạm chính giải thích sự sai lệch, vì vậy thiết kế cơ "
               "khí phải giữ các giá trị này dưới mức sai số tối đa cho phép. Một "
               "phương án khác là đặt phản hồi ngay trên tải, nhưng lúc đó backlash "
               "và wind-up nằm trong vòng servo và có thể gây vấn đề ổn định. Có "
               "bộ lọc notch và các mạng bù khác có thể giảm nhẹ một số vấn đề ổn "
               "định này, nhưng chúng không dành cho người mới. Thiết kế cơ khí "
               "vững chắc là điều tối quan trọng."))

    b.append(h4("11.9 Nhiều trục", "11.9 Multiple Axes"))
    b.append(p("Hầu hết ứng dụng cần nhiều trục, do đó sự phối hợp giữa các trục "
               "trở thành vấn đề lớn. Hầu hết ứng dụng dạng “set-up” type "
               "applications cho phép các trục chạy độc lập và đến vị trí của "
               "chúng vào những thời điểm khác nhau. Ví dụ, corrugated box making "
               "cần hàng chục trục được di chuyển trong lúc thiết lập để phù hợp "
               "với các kích thước hộp khác nhau. Các trục này xác định nơi xảy ra "
               "cuts, creases, and printing. Tất cả chúng có thể được di chuyển "
               "độc lập. Tuy nhiên, một khi máy bắt đầu chạy các hộp, mọi chuyển "
               "động đều phải được phối hợp. Trước đây bánh răng và cam phối hợp "
               "các chuyển động này một cách cơ học, nhưng nay điện tử đang đảm "
               "nhiệm nhiều chức năng."))

    b.append(h4("11.10 Leader/Follower", "11.10 Leader/Follower"))
    b.append(p("Nhiều máy (dây chuyền chuyển giao trong ngành ô tô hoặc đóng gói "
               "ngũ cốc) ban đầu được thiết kế với một line shaft chạy dọc chiều "
               "dài của máy. Mỗi trạm nơi thực hiện các thao tác cụ thể có một hoặc "
               "nhiều cam gắn trên trục để đồng bộ các thao tác trong trạm và với "
               "các trạm khác. Hình dạng của cam quyết định chuyển động mà một trục "
               "cụ thể phải thực hiện. Toàn bộ dây chuyền được điều khiển bằng "
               "cách thay đổi tốc độ của line shaft. Leader/follower điện tử đang "
               "thay thế các cơ chế này. Giờ mỗi trục có một servo và lệnh của nó "
               "được tạo từ một bảng dữ liệu. Bảng dữ liệu của mỗi trục chứa vị trí "
               "cần thiết cho trục đó tại mỗi vị trí đếm của leader. Leader có thể "
               "là một bộ đếm cho phép bạn thay đổi tốc độ đếm để mô phỏng sự thay "
               "đổi tốc độ dây chuyền. Cách bố trí “electronic cam” này cho phép "
               "nhiều trục được đồng bộ với một leader thay đổi."))

    b.append(h4("11.11 Nội suy", "11.11 Interpolation"))
    b.append(p("Nội suy Linear/circular là cách phổ biến để phối hợp hai trục. Nó "
               "dùng một thuật toán chia đều các lệnh gia số chuyển động tới servo "
               "của từng trục theo một cơ sở thời gian cố định (1 millisecond là "
               "một cơ sở thời gian điển hình). Nội suy đã được đưa vào các bộ "
               "điều khiển số sớm nhất cho máy công cụ trong 1950s và vẫn được dùng "
               "phổ biến hiện nay. Các chi tiết cần phay có thể rất phức tạp, nhưng "
               "nguyên lý là bất kỳ hình dạng phức tạp nào cũng có thể được mô tả "
               "bằng một chuỗi đường thẳng và cung tròn. Electronic Industry "
               "Association đã phát triển một chuẩn lập trình (RS-274) để chỉ dẫn "
               "máy trong early 1960s. Thuật toán linear/circular thực hiện các "
               "chỉ dẫn đó."))
    b.append(p("Với nội suy tuyến tính, chỉ cần lập trình điểm cuối và vận tốc. Bộ "
               "điều khiển tự tính mỗi trục phải đi bao xa trong mỗi bước thời gian "
               "để từ vị trí hiện tại đến điểm cuối với tốc độ yêu cầu. Với cung "
               "tròn, bạn phải lập trình tâm của vòng tròn tính từ vị trí hiện tại "
               "của máy, điểm cuối trên vòng tròn, vận tốc, và việc nó nên thực "
               "hiện cung tròn theo hướng clockwise or counterclockwise. Vận tốc "
               "có thể được thay đổi bằng sự can thiệp của người vận hành mà không "
               "ảnh hưởng đến sự phối hợp, nên quy trình có thể được làm chậm lại "
               "hoặc tăng tốc khi cần."))

    b.append(h4("11.12 Hiệu năng", "11.12 Performance"))
    b.append(p("Hiệu năng của một trục điều khiển chuyển động thường được xác định "
               "bằng băng thông hoặc bằng đáp ứng với một đầu vào bước. Băng thông "
               "là tần số mà tại đó đầu ra của vòng servo bắt đầu suy giảm so với "
               "lệnh. Nếu bạn điều khiển một servo vòng vị trí bằng một hàm AC, đầu "
               "ra sẽ đi theo chính xác ở tần số thấp. Khi tăng tần số, sẽ tới một "
               "điểm mà đầu ra bắt đầu suy giảm và sẽ suy giảm nhanh hơn khi tần số "
               "tăng thêm. Băng thông được định nghĩa là điểm mà tại đó biên độ "
               "đầu ra bằng 0.7071 biên độ đầu vào. Với máy móc công nghiệp điển "
               "hình, con số này khoảng 3 Hertz. Người chế tạo amplifier/drive cũng "
               "dùng băng thông để đánh giá hiệu năng sản phẩm của họ. Đây là băng "
               "thông của vòng vận tốc họ cung cấp, không phải vòng vị trí. Khi gắn "
               "vào một máy thực, bạn có thể kỳ vọng băng thông vòng vận tốc này "
               "nằm trong 30-Hertz ballpark. Nhiều nhà cung cấp có thể tuyên bố 100 "
               "Hertz hoặc cao hơn, nhưng điều đó không khả thi trên máy móc công "
               "nghiệp."))
    b.append(p("Đáp ứng với đầu vào bước là thước đo servo đạt đến trạng thái cuối "
               "nhanh thế nào khi một lệnh nhỏ được đưa ra. Bạn có thể nhớ rằng một "
               "hệ lò xo/khối đạt 63.6% giá trị cuối trong một hằng số thời gian "
               "và đi theo natural logarithmic curve. Hằng số thời gian này và "
               "lượng overshoot (if any) là các giá trị cần xét đến cho hiệu năng. "
               "Một servo vòng vị trí điển hình trên máy móc công nghiệp có hằng số "
               "thời gian 50 milliseconds. Amplifier/drive (vòng vận tốc) có hằng "
               "số thời gian khoảng 5-millisecond time constant."))

    b.append(h4("11.13 Kết luận", "11.13 Conclusion"))
    b.append(p("Điều khiển chuyển động đã mang lại nhiều lợi ích trong tự động hóa "
               "nhà máy. Việc sử dụng nó tiếp tục mở rộng nhanh hơn tăng trưởng "
               "kinh tế, khi các công ty chuyển nhiều ứng dụng sang công nghệ tốt "
               "hơn này. Các nhà cung cấp cũng làm cho bộ điều khiển dễ áp dụng và "
               "dễ chỉnh hơn, từ đó bớt đi một phần sự bí ẩn trước đây."))

    b.append(h4("11.14 Tài liệu tham khảo", "11.14 References"))
    b.append(refs(REFERENCES))

    b.append(h4("Về các tác giả", "About the Authors"))
    b.append(p("Thomas B. Bullock đã làm việc 31 years trong ngành trước khi thành "
               "lập Bull’s Eye Research, Inc., in 1990. Ông lấy bằng kỹ sư tại "
               "University of Wisconsin – Madison năm 1959. Ông cũng có một "
               "Master’s degree về kỹ thuật tại University of Pennsylvania và có "
               "27 credits về kinh doanh với tư cách nghiên cứu sinh tại "
               "University of Wisconsin – Oshkosh. Là một kỹ sư chuyên nghiệp đã "
               "đăng ký, ông giữ năm bằng sáng chế. Ngoài ra, ông từng giảng dạy "
               "nghiên cứu thị trường tại Marian College ở Fond du Lac, Wisconsin. "
               "Ông là cựu Chủ tịch của NC Committee of the AMT (formerly the "
               "National Machine Tool Builders Association), và đã từng giữ các "
               "chức National Director, Area Vice President, and National Treasurer "
               "của NMA (National Management Association). Ông cũng từng làm "
               "Steering Committee Chairman and Past President cho Industrial "
               "Computing Society (ICS). Bullock còn là fellow và thành viên hội "
               "đồng danh dự của ICS, đồng thời là người nhận giải thưởng dịch vụ "
               "xuất sắc của tổ chức này. Là một free-lance writer, ông đã có "
               "hàng chục bài viết được đăng trong năm năm qua."))
    b.append(p("Lee Lane có bằng BSEE từ University of Maine và có over 14 years "
               "of experience in Industrial Automation. Ông đã chuyển sang các vị "
               "trí có trách nhiệm ngày càng lớn tại Rockwell Automation, nơi ông "
               "bắt đầu với tư cách kỹ sư ứng dụng. Ngày nay Lee là quản lý tiếp "
               "thị trong mảng Logix / Netlinx / Kinetix của Rockwell Automation. "
               "Lee là thành viên ISA, một Certified Automation Professional (CAP), "
               "và là part of the CAP steering team. Lee đã tham gia rất tích cực "
               "vào việc hình thành các bài kiểm tra CAP đầu tiên, tài liệu học "
               "tập và việc quảng bá CAP."))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("11 — " + TITLE_EN)]
    b.append(h3("Topic 11 — Motion Control"))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "What is Motion Control?",
        "Advantages of Motion Control",
        "Feedback",
        "Actuators",
        "Electric Motors",
        "Controllers",
        "Servos",
        "Feedback Placement",
        "Multiple Axes",
        "Leader/Follower",
        "Interpolation",
        "Performance",
    ]))

    b.append(h4("11.1 What is Motion Control?", "11.1 What is Motion Control?"))
    b.append(p("Motion control of machines and processes began with humans turning "
               "cranks or moving levers to actuate motion as they watched a measuring "
               "scale. Their brains were the control as they compared the desired "
               "position to the actual scale and took whatever corrective action was "
               "necessary to bring them into agreement. As automation was introduced, "
               "the scale was replaced with a feedback device; the human muscle was "
               "replaced with an actuator (motor); and the brain was replaced with "
               "electronics (controller). An operator (or input device) would enter "
               "the desired position; the controller would compare the feedback "
               "position to this desired position and decide the direction and speed "
               "needed to achieve the desired position. The controller would send "
               "these instructions to the motor on a continual basis until the "
               "desired position was achieved. Initially, machine tools were the "
               "major beneficiary of this automation. Today, packaging, material "
               "handling, food and beverage processing, and any industry that uses "
               "machines with movable members are enjoying the benefits of motion "
               "control."))

    b.append(h4("11.2 Advantages of Motion Control",
                "11.2 Advantages of Motion Control"))
    b.append(p("Saving time is a major benefit of motion control. It might take a "
               "person a minute or two to hand crank a machine a short distance and "
               "align it with the scale. A typical servo will do it in less than 0.5 "
               "seconds. Accuracy is another plus. In 0.5 seconds, the servo will get "
               "the machine to within the accuracy of the system. To achieve this "
               "accuracy manually may take verniers or other time-consuming means."))
    b.append(p("Coordinating two axes is impossible with manual hand cranks, but easy "
               "with servos. Servo clamping is another benefit. As will be seen "
               "shortly, a servo will return an axis to position when an outside "
               "force has moved the axis."))

    b.append(h4("11.3 Feedback", "11.3 Feedback"))
    b.append(p("The feedback device can be considered the eyes of the system. It "
               "determines the velocity and the position of the axis in a motion "
               "system. Motion control systems use many different types of feedback "
               "devices, which can be analog or digital and come in both incremental "
               "and absolute configurations. Both incremental and absolute types of "
               "devices can track position changes: the difference is in how they "
               "respond to a loss of power. Absolute devices can determine their "
               "position on power up, providing the axis was calibrated during start "
               "up. Incremental devices will lose their position and need to go "
               "through a homing sequence on power up. In this chapter we will "
               "briefly discuss several of the more popular types of feedback "
               "devices."))

    b.append(h4("11.3.1 Resolvers", "11.3.1 Resolvers"))
    b.append(p("Resolvers are analog devices relying on magnetic coupling to "
               "determine position. They do this by looking at the magnetic coupling "
               "of a rotating winding, the rotor, compared to two stationary "
               "windings, stators (see Figure 11-1). This coupling varies with the "
               "angle of the shaft relative to the stators. As such, resolvers are "
               "rotary transformers and typically are interfaced with an A/D circuit "
               "to be used with a digital controller. These circuits typically "
               "provide 12 or 13 bits of resolution, although there are models with "
               "up to 16 bits of resolution. Resolvers are commonly used as velocity "
               "feedback devices in brushless AC servomotors. They are extremely "
               "rugged and provide absolute feedback for one revolution of their "
               "shafts. This makes them ideal for AC servomotors, as the absolute "
               "nature in one rev allows the drive to know where the motor shaft is. "
               "This allows it to commutate the motor. Although this works well for "
               "commutation, it is less than ideal for position absolute feedback. "
               "Typically an axis travels over more than 1 revolution of a motor "
               "shaft; therefore a single resolver loses its ability to act as an "
               "absolute device. If the application allows the axis to perform a "
               "homing routine on power up, this configuration offers the advantage "
               "of using a single feedback device. You can use the resolver for the "
               "drive for commutation and the controller for position and velocity. "
               "To achieve absolute positioning over multiple turns, use a dual "
               "resolver set or master vernier resolver set. Two resolvers are "
               "connected to the load, but each resolver is geared at a different "
               "ratio. By looking at the phase shift between the two resolvers it is "
               "possible to determine the absolute position of the axis over multiple "
               "turns."))
    b.append(fig(1, F.fig_f1101()))

    b.append(h4("11.3.2 Magnetorestrictive Transducers",
                "11.3.2 Magnetorestrictive Transducers"))
    b.append(p("Magnetorestrictive transducers are unique due to the noncontact "
               "nature of this type of feedback device, which makes them ideal for "
               "linear hydraulic applications. Magnetorestrictive transducers "
               "operate in a manner similar to sonar. A sensing magnet is placed on "
               "or, in the case of a hydraulic cylinder, inside the actual load. The "
               "magnetorestrictive transducer sends out a pulse to the moving magnet, "
               "which causes a mechanical strain that is conducted back to the unit. "
               "The time it takes for the strain to conduct back determines the "
               "position of the axis. These devices are absolute and must be used in "
               "linear applications. The downside to these devices is their limited "
               "resolution, typically several hundred counts per inch with moderate "
               "accuracy."))

    b.append(h4("11.3.3 Encoders", "11.3.3 Encoders"))
    b.append(p("Encoders are extremely popular in motion control applications. They "
               "are digital, relatively inexpensive, and have very high resolution "
               "and accuracy. Encoders come in both incremental and absolute "
               "configurations and are available from many vendors."))
    b.append(p("Incremental encoders are extremely popular and are used in many "
               "motion control applications. They are basically discs with slots "
               "cut in them and a through-beam photo sensor (see Figure 11-2). This "
               "configuration creates a pulse train as the encoder shaft is turned. "
               "The controller counts the pulse train and thereby determines how far "
               "the axis has traveled from a known position. This known position is "
               "determined at power up by going through a homing sequence. Typically "
               "there are two photo detectors, channel A and B, set 90 degrees apart. "
               "By looking at which channel rises first, the controller determines "
               "the direction of travel. The price of incremental encoders is "
               "primarily determined by their resolution. Incremental encoders of "
               "1000 counts or less are very inexpensive. Incremental encoders with "
               "more than 10,000 counts are considerably more expensive. Specialty "
               "encoders with greater than 50,000 counts per rev are available but "
               "are very expensive."))
    b.append(fig(2, F.fig_f1102()))
    b.append(p("Absolute encoders, as their name suggests, are absolute devices. "
               "Instead of creating a pulse train, an absolute encoder uses a disc "
               "that reveals a specific binary or gray code based on the position of "
               "the disc. Absolute encoders can be either single turn or multiturn. "
               "A single turn absolute encoder, like a resolver, gives an absolute "
               "position over one turn of its shaft. A multiturn absolute encoder "
               "incorporates an integrated gear that is encoded so that the number "
               "of turns can be recorded. Like incremental encoders, the higher the "
               "resolution, the more expensive the encoder is. Typical systems use "
               "absolute encoders with 12 bits (4096 counts) or 13 bits (8192 counts) "
               "per revolution. In addition, a multiturn absolute encoder will "
               "record 12 or 13 bits of revolutions. Typically a multiturn encoder "
               "will be described by the resolution bits plus the revolution bits; "
               "therefore a 13-bit (8192) resolution disc with the ability to track "
               "12 bits (4092) revolutions will be referred to as a 25-bit multiturn "
               "absolute encoder. Many of today’s absolute encoders are programmable "
               "and sit on a variety of industrial networks such as Asi, CAN, "
               "Devicenet, or Profinet."))
    b.append(p("Linear encoders are incremental encoders that have been rolled out "
               "along the length of an axis. Also known as a glass scale, these "
               "encoders have been used for decades in machine tool applications. A "
               "reader is placed on the moving axis and picks up the pulse train "
               "generated by moving along the glass scale. Today, with the increasing "
               "use of linear motors, this form of encoder is seeing more and more "
               "use."))
    b.append(fig(3, F.fig_f1103()))

    b.append(h4("11.3.4 Other Feedback Devices",
                "11.3.4 Other Feedback Devices"))
    b.append(p("There are many other types of feedback devices that we have not "
               "discussed. These include linear variable displacement transducers "
               "(LVDTs), laser interferometers, synchros, and even Hall effect "
               "devices. These devices, while in use today, are not as prevalent as "
               "the previously described types of feedback in industrial systems. "
               "LVDTs still see a lot of use in aerospace applications, and laser "
               "interferometers are used in very high-precision applications. Today, "
               "using special interfaces and encoders with sine and cosine signals, "
               "it is possible to achieve 4 million counts per rev! Many servo drive "
               "and motor vendors offer this technology, which is patented by a "
               "company in Germany."))

    b.append(h4("11.4 Actuators", "11.4 Actuators"))
    b.append(p("The actuator takes the command from the controller and moves the "
               "axis. Based on the signal coming from the feedback device, the "
               "controller will command the actuator to move the axis at a particular "
               "velocity until it comes to the desired position. The actuator "
               "provides the means of accelerating and decelerating the axis and "
               "maintaining its velocity and position. The actuator can be "
               "considered the muscles of the motion control system and can be "
               "pneumatic, hydraulic, or electric."))

    b.append(h4("11.4.1 Pneumatic", "11.4.1 Pneumatic"))
    b.append(p("Pneumatic systems employ compressed gas under high pressure to move "
               "an axis. Compressed gas is held in a tank and released into an "
               "expandable chamber with a rod attached to it. The gas is released "
               "into the chamber through the use of an electrically operated valve. "
               "As the gas expands in the chamber it pushes the rod forward. The rod "
               "can be pulled back in either through a second chamber on the other "
               "side of the rod, or through a mechanical mechanism such as a spring. "
               "Due to the compressibility of a gas, pneumatic systems are usually "
               "not stiff enough for typical industrial motion control applications. "
               "They have limited use in specialty robotics or are used to position "
               "point-to-point systems, such as a flipper or diverger. Typically "
               "these systems are open loop, relying on a mechanical or prox switch "
               "to tell them that the axis is in position."))

    b.append(h4("11.4.2 Hydraulic", "11.4.2 Hydraulic"))
    b.append(p("Hydraulic systems are used when great force is required to move the "
               "axis and its load. Like pneumatic systems, hydraulic systems employ "
               "a pump and a valve, but in this case a liquid is used. The liquid is "
               "incompressible; thus the system is extremely stiff when tuned "
               "correctly. This liquid, hydraulic fluid, is made up of many different "
               "chemicals and is typically toxic to people and the environment. "
               "Proper equipment maintenance and proper storage and handling are "
               "therefore very important, which increases the ongoing costs of the "
               "system. However, there are applications that simply must use this "
               "actuator due to its capability to provide tremendous force on demand. "
               "Typical applications use a magnetorestrictive transducer for feedback "
               "and a hydraulic actuator to move large loads. An example is a "
               "transfer line in an automotive engine-machining center. The transfer "
               "bar, lifting several engine blocks from one station to the next, "
               "would be powered by a hydraulic actuator."))

    b.append(h4("11.4.3 Electric", "11.4.3 Electric"))
    b.append(p("Electric systems consisting of a servomotor and drive are widely "
               "used in industry for motion control applications. This combination "
               "can consist of permanent magnet DC or brushless AC motors and drives. "
               "Today the performance of variable frequency drives and induction "
               "motors has increased tremendously. In some simple applications they "
               "have been used to control positioning of axis. The demanding "
               "high-performance applications still use servomotors over standard "
               "drives; however, the two types of drives are evolving together. Today "
               "many servo drives can use either synchronous (servo) or standard "
               "induction motors. There is also an increase in the use of linear "
               "motors. A linear motor is basically a synchronous motor rolled out on "
               "a flat plane. Linear motors are capable of incredible acceleration, "
               "high force, and very accurate positioning."))

    b.append(h4("11.5 Electric Motors", "11.5 Electric Motors"))
    b.append(p("The motion control industry uses several types of electrical motors. "
               "The stepper motor is used in simple applications, because it is less "
               "expensive than a servo. It is popular in its simplicity. You simply "
               "tell it how many steps you want it to move. Typically, it doesn’t have "
               "feedback; you assume it moves the programmed amount."))
    b.append(p("Many motion control applications do not require positioning. A "
               "variable frequency drive runs a motor at a speed proportional to the "
               "input signal. For turning a drill or milling cutter, this is "
               "sufficient. When you need better speed regulation, use velocity "
               "feedback to close a velocity loop. The velocity regulation is "
               "determined by how good the velocity feedback device is."))
    b.append(p("More demanding applications use servo drives and motors, which are "
               "typically sold as a set from a particular vendor. This allows the "
               "motor to be precisely matched to the drive to extract the maximum "
               "performance from the system. Permanent magnet DC and brushless AC "
               "are the most common types of servomotors."))

    b.append(h4("11.5.1 Permanent Magnet DC", "11.5.1 Permanent Magnet DC"))
    b.append(p("Permanent magnet DC servos are DC motors that use a permanent magnet "
               "to create a field rather than a field winding with current as is used "
               "in most DC motors. This eliminates the need for a field winding, but "
               "increases cost because it requires high-quality rare-earth magnets. "
               "DC motors use a wound rotor. The rotor has windings in it to carry "
               "current; this current creates a second magnetic field that is acted "
               "upon by the field created by the permanent magnet. This produces "
               "torque on the motor shaft. To keep the rotor turning, the current "
               "must switch directions every half revolution. A modern DC motor is "
               "more complex than this, but this example demonstrates the theory. A "
               "DC motor uses brushes to switch current in the windings on the rotor. "
               "This is known as a brush commutator."))
    b.append(p("You must replace the brushes in DC servomotors after extended running "
               "time due to abrasion caused by the brushes contacting the moving "
               "rotor. The brush commutator also suffers from an effect called arc "
               "over. This occurs when the speed of the motor becomes great enough to "
               "induce a spark from one plate to another on the commutator. Due to "
               "the wound rotor, DC motors tend to have poor heat dissipation. Still, "
               "they are relatively inexpensive and require fewer electronics than "
               "AC servo motors do."))
    b.append(fig(4, F.fig_f1104()))

    b.append(h4("11.5.2 Brushless AC", "11.5.2 Brushless AC"))
    b.append(p("Brushless AC motors are a permanent magnet DC motor turned inside "
               "out. The windings move to the stator, and the magnets move to the "
               "rotor. As the name suggests, the brushes are no longer used. Instead "
               "they employ electronic commutation and divide current into the "
               "appropriate windings to keep the motor turning. The windings are "
               "typically configured in a three-phase Y. Using a resolver on the "
               "rotor allows the drive to know where the rotor is, and therefore where "
               "the magnets are. Using this information allows the current in the "
               "windings to be adjusted to produce smooth torque. The division of the "
               "current in the windings produces sinusoidal commutation; thus these "
               "motors are referred to as synchronous AC motors. Heat dissipates "
               "better with this configuration, because the windings are in the "
               "stator and thus are able to use the body of the motor to dissipate "
               "heat. This allows for higher peak torques compared to the equivalent "
               "DC motor. With the elimination of the brushes there is no arc over; "
               "therefore AC motors are able to achieve higher speeds."))

    b.append(h4("11.6 Controllers", "11.6 Controllers"))
    b.append(p("The controller is the brain of the system. Its commands can be "
               "entered manually or downloaded. Manual entry occurs through the "
               "operator’s station (keyboard, switches, etc.) The earliest controllers "
               "used punched paper tape to enter prepared commands, but almost any "
               "computer friendly media is possible now, as is downloading from a "
               "host computer and even a Web browser. The controller executes the "
               "program, produces the command signal, reads the feedback, compares it "
               "to the command, and decides the action that needs to be signaled to "
               "the amplifier/motor to bring the difference to zero."))
    b.append(p("The motion controller has evolved over time. It has gone from a "
               "dedicated unit that interfaced with other CPUs on the machine, "
               "typically a PLC, to becoming integrated with the PLC. Some vendors "
               "have added limited PLC functionality to their motion controllers, "
               "while others have integrated the motion controller into the PLC. This "
               "has led to many improvements to motion systems, such as eliminating "
               "the need to program two CPUs with different languages and to create "
               "handshaking routines to deal with two asynchronous processors. A "
               "single software package and single CPU make it easier to program and "
               "troubleshoot a modern system. The integrated controllers can be "
               "either resident on a PC or in a traditional dedicated hardware "
               "package. Either way, today’s user will be able to use less space, have "
               "fewer points of failure, and use less wiring than the traditional "
               "systems of a PLC and dedicated motion controller."))

    b.append(h4("11.7 Servos", "11.7 Servos"))
    b.append(p("A servo is the combination of the three components described above. "
               "Its basic block diagram has two elements as shown in Figure 11-5. The "
               "summing network that subtracts the feedback number from the digital "
               "command, thereby generating an error, is part of the controller."))
    b.append(p("The amplifier consists of the drive and motor. The feedback device "
               "that shows the movements is attached to the physical motor output or "
               "to the load. The error signal from the summing network to the drive "
               "can be either digital or analog, depending on the drive used. The "
               "drive is designed to run the motor at a velocity proportional to this "
               "error signal."))
    b.append(p("The beauty of a servo is the error must be zero for the motor to be "
               "at rest. This means the motor will continue to drive the load in the "
               "proper direction until the command and feedback are equal. Only then "
               "will it remain at rest. For positioning servos, this has the added "
               "benefit that if some external force disturbs the load, the resulting "
               "position loop error will force the motor back into position."))
    b.append(p("Servo motion control systems typically consist of three cascaded "
               "loops. The innermost loop is the current or torque loop. This loop is "
               "typically set by the vendor of the drive motor package and controls "
               "the amount of torque produced by the motor. Torque is produced by "
               "current: the more current in the motor, the more torque is produced. "
               "The amount of torque produced is based on the Kt constant of the "
               "motor. The Kt constant is a measure in units of torque per ampere. "
               "The amount of torque produced by the motor can be calculated by "
               "T=Kt*A, where T is torque and A is the amps going to the motor. This "
               "loop always resides in the drive."))
    b.append(p("The velocity loop is the second loop. This loop takes a velocity "
               "command and feeds it into the torque loop to control acceleration or "
               "deceleration. This loop can reside in either the drive or the motion "
               "controller depending on what mode you are operating the drive in. If "
               "the drive is set to torque mode, then the velocity loop resides in "
               "the controller. This means the controller will give the drive a torque "
               "command. If the drive is in velocity mode, then the drive handles the "
               "velocity loop. In this configuration the controller produces a "
               "velocity command for the drive. The velocity loop must be tuned by "
               "the user, and it determines the ability of the system to accurately "
               "follow the velocity command and to overcome disturbances to the "
               "velocity of the axis. The velocity loop must always be properly tuned "
               "before the user attempts to tune the position loop."))
    b.append(fig(5, F.fig_f1105()))
    b.append(p("The position loop is the outermost loop, and it always resides in "
               "the motion controller. This loop is the final loop the application "
               "engineer must tune. The methods employed to tune a position loop are "
               "similar to the methods used to tune any other loop. In the end the "
               "user typically verifies performance by looking at following error. "
               "Following error is the difference between the command and actual "
               "position. Typically following error will jump when an axis "
               "accelerates or decelerates, and it tends to become smaller when the "
               "axis is at steady speed. By using velocity feedforward, you can "
               "minimize the jump in position error when changing speeds. The smaller "
               "the following error is at speed, the hotter the axis is tuned. "
               "Depending on the application this can be good or bad. In a "
               "point-to-point move an extremely hot system will tend to overshoot, "
               "which would not be desirable. For an application requiring two axes "
               "to be synchronized, an electronic gearing or camming situation, it is "
               "desirable to minimize following error. It is up to the user to "
               "determine the best method of tuning the axis and what level of "
               "performance is expected."))

    b.append(h4("11.8 Feedback Placement", "11.8 Feedback Placement"))
    b.append(p("When the feedback is directly on the motor shaft (the usual case), "
               "the shaft is exactly where the servo is being commanded to go when "
               "the system comes to rest. Because there may be a coupling, gearbox, "
               "rotary-to-linear converter, or other element between the motor and "
               "the actual load, the load may not be perfectly in position. Backlash "
               "and wind-up are the two main culprits explaining the discrepancy, so "
               "the mechanical design has to keep these below the maximum error "
               "allowed. An alternative is to place the feedback on the load itself, "
               "but now the backlash and wind-up are within the servo loop and may "
               "present stability problems. There are notch filters and other "
               "compensation networks that can alleviate some of these stability "
               "problems, but they are not for the novice. A solid mechanical design "
               "is paramount."))

    b.append(h4("11.9 Multiple Axes", "11.9 Multiple Axes"))
    b.append(p("Most applications require multiple axes, so the coordination of "
               "those axes becomes a major issue. Most “set-up” type applications "
               "allow the axes to run independently and reach their positions at "
               "different times. For instance, corrugated box making requires that "
               "dozens of axes be moved during setup to accommodate the different "
               "box sizes. These axes will determine where the cuts, creases, and "
               "printing occur. They can all be moved independently. However, once "
               "the machine starts running the boxes, any movements must be "
               "coordinated. Historically, gears and cams coordinated these motions "
               "mechanically, but electronics is taking over many functions."))

    b.append(h4("11.10 Leader/Follower", "11.10 Leader/Follower"))
    b.append(p("Many machines (automotive transfer lines or cereal packaging) were "
               "originally designed with a line shaft that ran the length of the "
               "machine. Each station where particular operations occurred had one "
               "or more cams attached to the shaft to synchronize the operations "
               "within the station and with other stations. The shape of the cam "
               "dictated the movement that any particular axis had to make. The "
               "entire line was controlled by changing the speed of the line shaft. "
               "The electronic leader/follower is replacing these mechanisms. Each "
               "axis now has a servo, and its command is generated from a data table. "
               "The data table for each axis contains the position needed for that "
               "axis at each count position of the leader. The leader could be a "
               "counter that allows you to vary the count rate to simulate the line "
               "speed changing. This “electronic cam” arrangement allows many axes "
               "to be synchronized to a variable leader."))

    b.append(h4("11.11 Interpolation", "11.11 Interpolation"))
    b.append(p("Linear/circular interpolation is a common way to coordinate two "
               "axes. It uses an algorithm that meters out movement increment "
               "commands to each axis servo on a fixed-time basis (1 millisecond is a "
               "typical time basis). Interpolation was incorporated in the earliest "
               "numerical controls for machine tools in the 1950s and is still in "
               "common use today. Parts that needed to be milled could get quite "
               "complex, but the theory was that any complex shape could be described "
               "with a series of straight lines and circles. The Electronic Industry "
               "Association developed a programming standard (RS-274) for instructing "
               "the machines in the early 1960s. The linear/circular algorithm "
               "executed those instructions."))
    b.append(p("For linear interpolation, it is only necessary to program the end "
               "point and velocity. The controller figures out how far each axis must "
               "move in every time increment to get it from its present location to "
               "the end point at the required speed. For circles, you must program "
               "the center of the circle from the present machine position, the end "
               "point on the circle, the velocity, and whether it should execute the "
               "circle in a clockwise or counterclockwise direction. The velocity "
               "can be changed by operator intervention without affecting the "
               "coordination, so the process can be slowed down or sped up as needed."))

    b.append(h4("11.12 Performance", "11.12 Performance"))
    b.append(p("The performance of a motion control axis is typically specified in "
               "bandwidth or in response to a step input. Bandwidth refers to the "
               "frequency at which the servo loop output begins to fall off from its "
               "command. If you command a position loop servo with an AC function, "
               "the output will follow exactly at low frequencies. As you increase "
               "the frequency, a point is reached where the output begins to fall "
               "off, and it will do so rapidly with further frequency increases. The "
               "bandwidth is defined as the point where the output is 0.7071 of the "
               "input in amplitude. With typical industrial machinery, this is about "
               "3 Hertz. Amplifier/drive builders also use bandwidth to rate the "
               "performance of their products. This is the bandwidth of the velocity "
               "loop that they provide, not the position loop. When tied to a real "
               "machine, you can expect this velocity loop bandwidth to be in the "
               "30-Hertz ballpark. Many vendors might claim 100 Hertz or more, but "
               "that is not possible on industrial machinery."))
    b.append(p("Response to a step input is a measure of how fast the servo will get "
               "to its final state when a small command is initiated. You might "
               "recall that a spring/mass system gets to 63.6% of its final value in "
               "one time constant and follows the natural logarithmic curve. This "
               "time constant and the amount of overshoot (if any) are the values to "
               "consider for performance. A typical position loop servo on industrial "
               "machinery will have a time constant of 50 milliseconds. The "
               "amplifier/drive (velocity loop) will have about a 5-millisecond time "
               "constant."))

    b.append(h4("11.13 Conclusion", "11.13 Conclusion"))
    b.append(p("Motion control has offered many benefits in automating factories. "
               "Its use continues to expand faster than the economy grows, as "
               "companies convert many applications to this better technology. The "
               "vendors are also making controllers easier to apply and tune, thereby "
               "taking some of the previous mystique away."))

    b.append(h4("11.14 References", "11.14 References"))
    b.append(refs(REFERENCES))

    b.append(h4("About the Authors", "About the Authors"))
    b.append(p("Thomas B. Bullock spent 31 years in industry before forming Bull’s "
               "Eye Research, Inc., in 1990. He obtained a degree in engineering from "
               "the University of Wisconsin – Madison in 1959. He also has a "
               "Master’s degree in engineering from the University of Pennsylvania "
               "and has 27 credits in business as a graduate student at the "
               "University of Wisconsin – Oshkosh. A registered professional "
               "engineer, he holds five patents. In addition, he has taught market "
               "research at Marian College in Fond du Lac, Wisconsin. He is a past "
               "Chairman of the NC Committee of the AMT (formerly the National "
               "Machine Tool Builders Association), and he has served as National "
               "Director, Area Vice President, and National Treasurer of NMA "
               "(National Management Association). He also served as the Steering "
               "Committee Chairman and Past President for the Industrial Computing "
               "Society (ICS). Bullock is also a fellow and honorary board member of "
               "ICS and a recipient of its distinguished service award. A "
               "free-lance writer, he has had dozens of articles published in the "
               "last five years."))
    b.append(p("Lee Lane has a BSEE from the University of Maine and has over 14 "
               "years of experience in Industrial Automation. He has moved into "
               "positions of increasing responsibility at Rockwell Automation where "
               "he started as an application engineer. Today Lee is a marketing "
               "manager in the Logix / Netlinx / Kinetix business of Rockwell "
               "Automation. Lee is an ISA member, a Certified Automation Professional "
               "(CAP), and is part of the CAP steering team. Lee has been very "
               "involved with the formation of the first CAP tests, the study guide, "
               "and in promoting CAP."))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
