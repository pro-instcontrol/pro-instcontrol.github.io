# -*- coding: utf-8 -*-
"""McMillan Ch.18 prose module C — printed pp. 516-523 (PDF pp. 537-544).

Opens with the continuation of module B's last sentence (the rotating-machines
paragraph cut off at the foot of printed p.515), then the 'Transformers'
subheading and §18.3.8 on conduit and cable installation. The stopper box,
compound seal, sandbox, gland plate and sand barrier figures are emitted at
their printed places. §18.4 and §18.4.1 follow, with entry devices and the
mineral-insulated / extruded-bedded / tape-bedded / compound-filled gland
discussion. Nine figures (18.8-18.16) and Table 18.1 with its four Notes are
emitted once per language at identical ids. No equations; the chapter shell
owns the h2 and the reference list.
"""
from mcmillan_common import h3, h4, p, note, fig, table
import mcmillanfig18 as F
import mcmillan_tbl18_1 as T1


def body_vi():
    b = []

    # ---- printed p.516: continuation of Survey B, rotating machines,
    # 'Transformers', heading 18.3.8, first conduit paragraph, Fig. 18.8.
    b.append(p("sẽ tác động trong vòng hai giờ ở các dòng điện vượt quá dòng "
               "tác động định mức tối đa khi chịu tải đầy đủ từ 20 phần trăm "
               "trở lên."))
    b.append(note("<b>Tiếp nối từ trang in 515.</b> Câu về máy quay bị cắt ở "
                  "chân trang trước ('…có một thiết bị bảo vệ mà') được hoàn "
                  "tất tại đây."))
    b.append(p("Các máy quay được cấp bằng nguồn ba pha cũng được BS/EN "
               "60079–14 và BS 5345³ yêu cầu phải có bảo vệ điện chống mất "
               "một pha (mất pha), điều có thể gây quá nhiệt trong máy do các "
               "vấn đề về quay."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'BS/EN 60079–14' và 'BS "
                  "5345³'.</b> Dấu gạch trong '60079–14' là dấu gạch ngang "
                  "dài (en dash), dài hơn dấu gạch nối trong 'three-phase'; "
                  "chữ '3' trong 'BS 5345³' là số tham chiếu dạng chỉ số "
                  "trên. Cả hai được giữ nguyên."))
    b.append(h4("Máy biến áp", "Transformers"))
    b.append(p("BS/EN 60079² cũng xác định các máy biến áp cần được trang bị "
               "bảo vệ quá tải tương tự như bảo vệ được bố trí cho máy quay, "
               "trừ khi bản thân máy biến áp có thể chịu được ngắn mạch cuộn "
               "thứ cấp của nó mà không vượt quá định mức nhiệt độ của lớp "
               "cách điện, trong trường hợp đó mức bảo vệ thông thường hơn "
               "là được chấp nhận. Quá tải của máy biến áp cũng có thể được "
               "bỏ qua nếu việc lắp đặt sao cho quá tải do tải bên ngoài "
               "không được coi là có thể xảy ra."))

    b.append(h3("18.3.8 Lắp đặt ống dẫn và cáp",
                "18.3.8 Conduit and cable installation"))
    b.append(p("Cần phải xem xét khả năng cáp hoặc ống dẫn tạo ra phương "
               "tiện truyền dẫn vật liệu dễ cháy giữa các khu vực nguy hiểm "
               "có mức độ nghiêm trọng khác nhau, và giữa các khu vực nguy "
               "hiểm với các khu vực không nguy hiểm."))
    b.append(p("Trong trường hợp ống dẫn, do bên trong ống dẫn hở, điều này "
               "luôn phải được coi là một khả năng và cần lắp một ‘nút chặn’ "
               "bịt kín phù hợp"))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘stopper’ và sự ngắt "
                  "trang.</b> Từ đơn được in trong dấu ngoặc kép kiểu cong; "
                  "câu tiếp tục ở trang in 517 sau hình 18.8."))

    b.append(fig(8, F.fig_f1808()))

    # ---- printed p.517: continuation of the conduit paragraph, Fig. 18.9.
    b.append(p("hộp chặn cần được lắp cho các lắp đặt ống dẫn trong những "
               "trường hợp đó tại các điểm ranh giới (xem Hình 18.8) ở bất "
               "cứ nơi nào sử dụng ống dẫn. Cáp có khả năng chống lại sự "
               "truyền dẫn chất lỏng này tốt hơn và thông thường không cần "
               "phần tử chặn như vậy nếu không có áp suất đáng kể giữa hai "
               "đầu cáp. Ở những nơi có thể tồn tại áp suất đáng kể, ví dụ "
               "khi cáp được kết thúc trong thiết bị mà vật liệu dễ cháy dưới "
               "áp suất cũng được dẫn vào và có khả năng rò rỉ vật liệu này "
               "gây tăng áp cho vỏ, thì phải xem xét đến sự truyền qua các "
               "khe hở (interstice transmission). Trong những trường hợp đó, "
               "cáp bọc đùn với vật liệu độn rắn không hút ẩm đi vào qua một "
               "đầu nối ép (compression gland) thường sẽ bảo đảm bịt kín đủ, "
               "nhưng cáp bọc băng dính (tape bedded) hoặc cáp không có vật "
               "liệu độn hoặc có vật liệu độn rỗng thì có thể không. Trong "
               "trường hợp sau, có thể đạt được sự bịt kín đủ bằng cách dùng "
               "hợp chất bịt kín tại điểm phân nhánh của cáp, thường là lối "
               "ra bên trong của đầu nối (xem Hình 18.9). Đầu nối dạng bịt "
               "kín như dùng trong vỏ chống cháy (xem phần sau trong chương "
               "này) cũng có thể được dùng cho mục đích này."))
    b.append(note("<b>Thuật ngữ trong bản in.</b> Các cụm 'non-hygroscopic', "
                  "'interstice transmission', 'extruded bedded' và 'tape "
                  "bedded' được giữ nguyên như in."))
    b.append(fig(9, F.fig_f1809()))

    # ---- printed p.518: walls, trenches, accidental connection, Fig. 18.10.
    b.append(p("Ngoài ra, việc cáp hoặc ống dẫn đi qua có thể tạo ra các "
               "đường truyền dẫn chất dễ cháy từ khu vực này sang khu vực "
               "khác xuyên qua tường, v.v., vốn là những ranh giới ngăn cách "
               "các khu vực có mức rủi ro khác nhau. Ống dẫn có thể được bịt "
               "kín vào tường bằng cách xi măng thông thường vì chúng cứng "
               "và có thể tạo thành một phần của kết cấu tường cứng. Tình "
               "huống này không đúng đối với cáp, vốn mềm hơn. Cách dễ nhất "
               "để xử lý vấn đề này trong trường hợp tường là dùng hộp cát "
               "(sandbox) (xem Hình 18.10), qua đó cáp có thể đi qua mà không "
               "có nguy cơ truyền dẫn chất dễ cháy. Những hộp này có ưu điểm "
               "là tính linh hoạt rất cao, cho phép lắp đặt bổ sung và cải "
               "tạo mà không phải thay đổi. Tấm đầu nối (gland plate) sử dụng "
               "các bộ phận ngoài của đầu nối ép (xem Hình 18.11) cũng được "
               "chấp nhận, nhưng phải tính đến hiện tượng chảy nguội (cold "
               "flow), có thể là vấn đề đối với một số lớp cách điện, và "
               "chúng có thể kém linh hoạt hơn."))
    b.append(p("Khi cáp hoặc ống dẫn đi giữa các khu vực khác nhau trong "
               "rãnh, cách hiệu quả nhất để ngăn truyền dẫn là lấp đầy rãnh "
               "bằng cát, nhưng ở đây bãi cát phải đủ dài để bảo đảm tin cậy "
               "về sự bịt kín, hoặc phải có một số bố trí giữ cát (xem Hình "
               "18.12), vì có khả năng cát bị dịch chuyển."))
    b.append(p("Cũng có vấn đề kết nối không chủ ý giữa lớp giáp cáp hoặc ống "
               "dẫn với các vật kim loại kết cấu ngoại lai như máng cáp, v.v. "
               "Trong trường hợp ống dẫn, vốn cứng, đây không phải là vấn đề, "
               "và miễn là cẩn thận bảo đảm chất lượng liên kết tại mỗi điểm "
               "cố định (ví dụ, nơi ống dẫn được đỡ bằng một giá đỡ yên ngựa) "
               "và ống dẫn không tiếp xúc không chủ ý với kim loại khác ở nơi "
               "khác ngoài các điểm cố định sau khi lắp đặt, thì không cần "
               "hành động gì thêm."))
    b.append(p("Tuy nhiên, khi có lớp giáp, lớp che chắn và ống dẫn mềm thì "
               "tình huống lại không phải như vậy, và cần thực hiện các "
               "biện pháp phòng ngừa để ngăn kết nối không chủ ý."))
    b.append(p("Một vỏ bọc cách điện tổng thể là đủ đối với cáp lắp cố định "
               "và ống dẫn mềm ở những nơi không có mức độ cơ khí bất thường "
               "cao"))
    b.append(fig(10, F.fig_f1810()))

    # ---- printed p.519: Figs 18.11-18.12 at top, page-break continuation,
    # paragraph on joints.
    b.append(fig(11, F.fig_f1811()))
    b.append(fig(12, F.fig_f1812()))
    b.append(note("<b>Đặc điểm của nguyên bản trong các Hình "
                  "18.10–18.12.</b> Hình 18.10 in 'Impervious dividing wall' "
                  "với chữ 'I' hoa; Hình 18.11 có nhãn 'Sealing ring' không "
                  "xuất hiện trong lớp OCR; Hình 18.12 ghi các kích thước "
                  "'1 m min' và '2 m min'. Tất cả được giữ trong hình."))
    b.append(p("hoặc nguy cơ môi trường hiện diện, nhưng ở những nơi nguy cơ "
               "hư hỏng cao thì có thể cần bảo vệ bổ sung cho cáp hoặc ống "
               "dẫn mềm."))
    b.append(p("Các mối nối trong dây dẫn của cáp hoặc trong ống dẫn nên tránh "
               "tối đa, nhưng khi cần thiết thì phải thực hiện trong một hộp "
               "nối được bảo vệ thích hợp hoặc trong một thiết bị kết nối "
               "dạng bọc kín, bằng đầu nối ép, đầu nối vặn, hàn hoặc hàn cứng "
               "(brazing),"))

    # ---- printed p.520: continuation of joints, 18.4, 18.4.1, entry devices.
    b.append(p("và không được có ứng suất cơ học trên các dây dẫn đã kết "
               "thúc. Hàn thiếc cũng được chấp nhận, miễn là bản thân các dây "
               "dẫn được cố định cơ học với nhau bằng một phương tiện khác "
               "không phải thiếc hàn, khi đó thiếc hàn chỉ có tác dụng tạo "
               "kết nối điện cần thiết."))
    b.append(h3("18.4 Yêu cầu bổ sung hoặc nới lỏng đối với các khái niệm "
                "bảo vệ cụ thể",
                "18.4 Additional requirements or relaxations for particular "
                "protection concepts"))
    b.append(p("Có những cân nhắc khác cần được tính đến đối với các khái "
               "niệm bảo vệ cụ thể, có thể ở dạng các khuyến nghị bổ sung như "
               "trong trường hợp thiết bị an toàn tăng cường ‘e’, hoặc các "
               "sự nới lỏng như trong trường hợp loại bảo vệ ‘N’ (‘n’). "
               "Những điều này được thảo luận trong phần này của Chương 18, "
               "ngoại trừ áp lực ‘p’ (pressurization) được dùng rộng rãi cho "
               "các phòng và nhà phân tích (analyser houses) và do đó được "
               "đề cập trong Chương 19, và an toàn nội tại ‘i’ rất khác biệt "
               "ở chỗ nó hoạt động bằng hạn chế năng lượng thay vì bảo vệ "
               "mạch và được đề cập trong Chương 20."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'analyser houses' và các ký "
                  "hiệu bảo vệ.</b> Cách viết Anh 'analyser' và các ký hiệu "
                  "trong dấu ngoặc kép kiểu cong ‘e’, ‘N’ (‘n’), ‘p’, ‘i’ "
                  "được giữ như in."))
    b.append(h4("18.4.1 Thiết bị điện chống cháy ‘d’",
                "18.4.1 Flameproof electrical apparatus ‘d’"))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘d’.</b> Dấu ngoặc kép cong "
                  "đóng sau 'd' trong tiêu đề §18.4.1 có trong bản in dù bị "
                  "thiếu trong OCR; nó được giữ lại."))
    b.append(p("Việc lắp đặt thiết bị điện chống cháy hiện được đề cập trong "
               "BS 5345 part 3³ nhưng nay đang được thay thế bằng BS/EN "
               "60079². Do phương thức hoạt động đặc thù của nó, có các "
               "khuyến nghị bổ sung cụ thể, bao gồm những khuyến nghị liên "
               "quan đến chống chịu thời tiết, đi cáp và đầu nối cáp "
               "(glanding), và vị trí lắp đặt, cần được tuân thủ."))
    b.append(h4("Thiết bị đầu vào", "Entry devices"))
    b.append(p("Khi các vỏ chống cháy được nối qua hệ thống ống dẫn, các hệ "
               "thống này cần đáp ứng các yêu cầu đã nêu trong chương này. "
               "Ngoài ra, không nên dùng hệ thống ống dẫn mềm ở Vùng 0 hoặc "
               "1, và nên hạn chế tối đa việc dùng bất kỳ hệ thống ống dẫn nào "
               "ở khu vực ngoài trời do ảnh hưởng của các điều kiện môi "
               "trường ngoài trời thông thường đối với ống dẫn và các mối "
               "nối của nó. Để tăng cường an toàn, tất cả các khớp nối ống "
               "dẫn phải là khớp nối vặn ren (không được dùng khớp nối trượt "
               "— running coupler), và các khớp nối ren song song cùng các "
               "đầu kết thúc phải được lắp đai ốc hãm để bảo đảm chắc chắn. "
               "Việc ống dẫn cũng có thể truyền dẫn bất kỳ sự cháy nào bên "
               "trong vỏ chống cháy đòi hỏi phải dùng một hộp chặn (như hộp "
               "mô tả trong Hình 18.8) tại mỗi đầu vào của vỏ chống cháy, và "
               "phải nằm cách điểm đầu vào không quá 4,5 cms để ngăn truyền "
               "ngọn lửa."))
    b.append(note("<b>Đặc điểm của nguyên bản: 'a the enclosure' và '4.5 "
                  "cms'.</b> Cụm lặp 'a the' thực sự có trong bản in và không "
                  "được sửa ở đây; '4.5 cms' dùng 'cms' thay vì 'cm'. Cả hai "
                  "được giữ nguyên."))
    b.append(p("BS 31,⁵ BS 4568⁶ và IEC 614⁷ cho biết thêm thông tin về các "
               "loại ống dẫn và phụ kiện ống dẫn phù hợp."))
    b.append(note("<b>Đặc điểm của nguyên bản: các tiêu chuẩn ống dẫn.</b> "
                  "'BS 31,⁵' có dấu phẩy trước số chỉ số trên 5, và chữ '7' "
                  "trong 'IEC 614⁷' là số tham chiếu dạng chỉ số trên, không "
                  "phải một phần của số tiêu chuẩn. Tất cả được giữ như in."))
    b.append(p("Khi đầu vào là qua cáp thì tình huống phức tạp hơn vì loại "
               "cáp rất quan trọng, và cần xem xét những điều sau. Thứ nhất, "
               "đầu kết thúc"))

    # ---- printed p.521: continuation on mineral-insulated cables, second
    # case, Fig. 18.13 interrupting the paragraph.
    b.append(p("của cáp cách điện khoáng thường bao gồm việc dùng một thiết "
               "bị kết thúc đầy hợp chất, qua đó chỉ các lõi riêng lẻ của cáp "
               "nhô ra (xem Hình 18.13). Đầu nối này tạo tác động chặn cần "
               "thiết giữa vỏ và cáp, nhưng khi đi vào vỏ, cần tuân thủ các "
               "đường dẫn lửa (flamepaths) thông thường. Hình 18.13 cho thấy "
               "các đường dẫn lửa có thể có trong một đầu nối cáp khoáng "
               "thông thường phải đáp ứng các yêu cầu chống cháy (xem Chương "
               "10), và các đầu nối dùng cho mục đích này thường cần được "
               "chứng nhận hoặc phê duyệt (cũng như bản thân thiết bị)."))
    b.append(p("Thứ hai, khi dùng cáp nhiệt dẻo hoặc cáp elastomer có lớp lót "
               "đùn và vật liệu độn rắn không hút ẩm, sao cho khi cáp bị ép "
               "nó tạo thành một mặt cắt thực tế đặc rắn, thì có thể lắp các "
               "đầu nối ép thông thường, miễn là ren và cấu tạo tổng quát "
               "của chúng"))
    b.append(fig(13, F.fig_f1813()))
    b.append(note("<b>Đặc điểm của nguyên bản trong Hình 18.13.</b> Tiêu đề "
                  "phụ phía dưới ghi 'Increased safety mill gland' — 'mill' "
                  "là từ được in, không phải 'MICC' — và nhãn của nó ghi "
                  "'creepage requirements' ở số nhiều. Cả hai được giữ trong "
                  "hình."))

    # ---- printed p.522: Figs 18.14-18.15 at top, continuation, third case,
    # Table 18.1 cross-reference.
    b.append(fig(14, F.fig_f1814()))
    b.append(fig(15, F.fig_f1815()))
    b.append(p("đáp ứng các yêu cầu về đường dẫn lửa trong Chương 10. Một đầu "
               "nối điển hình được thể hiện trong Hình 18.4 và một cáp điển "
               "hình trong Hình 18.14."))
    b.append(note("<b>Đặc điểm của nguyên bản: phần tham chiếu 'Fig. "
                  "18.4'.</b> Văn bản trích dẫn 'A typical gland is shown in "
                  "Fig. 18.4' ngay sau khi thảo luận về đầu nối của Hình "
                  "18.13. Phần tham chiếu in được giữ nguyên và không được "
                  "sửa thầm lặng thành 18.13."))
    b.append(p("Thứ ba, đối với các cáp khác (như cáp bọc băng dính - xem "
               "Hình 18.15), phải giả định rằng có khả năng truyền ngọn lửa "
               "dọc theo cáp, điều sẽ làm mất hiệu lực của vỏ, và điều này "
               "phải được ngăn chặn. Một đầu nối dùng lớp kín bằng hợp chất "
               "được thể hiện trong Hình 18.16."))
    b.append(note("<b>Đặc điểm của nguyên bản: dấu gạch nối trước 'see Fig. "
                  "18.15'.</b> Bản in dùng dấu gạch nối thường, không phải "
                  "dấu gạch ngang dài, trong cụm 'tape bedded cables - see "
                  "Fig. 18.15'; nó được giữ nguyên."))
    b.append(p("Các thông tin nêu trên về lựa chọn đầu kết thúc cáp cho cáp "
               "dùng trong vỏ chống cháy được tóm tắt trong Bảng 18.1."))

    # ---- printed p.523: Fig. 18.16 above Table 18.1; table + its Notes.
    b.append(fig(16, F.fig_f1816()))
    b.append(table(T1.HEAD181_VI, T1.ROWS181_VI, T1.CAPTION181_VI))
    b.append(note(T1.NOTE181_VI))
    b.append(note("<b>Đặc điểm của nguyên bản trong Bảng 18.1.</b> Chú đề in "
                  "là 'Table 18.1 Choice of termination glands for cables "
                  "used in flameproof enclosures'. Bảng có tám cột đáp án "
                  "không có tiêu đề, và câu hỏi 'sub-group IIC' không có dấu "
                  "hỏi. Tất cả được giữ trong mô-đun bảng."))
    return "".join(b)


def body_en():
    b = []

    # ---- printed p.516: continuation of module B, rotating machines,
    # 'Transformers', heading 18.3.8, first conduit paragraph, Fig. 18.8.
    b.append(p("will operate within two hours at currents which exceed the "
               "maximum rated operating current on full load by 20 per cent "
               "or more."))
    b.append(note("<b>Continuation from printed p.515.</b> The rotating-"
                  "machines sentence cut off at the foot of the previous page "
                  "('…has a protective device which') is completed here."))
    b.append(p("Rotating machines powered by three-phase supplies are also "
               "required by BS/EN 60079–14 and by BS 5345³ to have electrical "
               "protection against loss of a single phase (single phasing) "
               "which could cause excessive heating in the machine due to "
               "rotational problems."))
    b.append(note("<b>Source quirks: 'BS/EN 60079–14' and 'BS 5345³'.</b> The "
                  "dash in '60079–14' is an en dash, longer than the hyphen "
                  "in 'three-phase'; the '3' in 'BS 5345³' is a superscript "
                  "reference numeral. Both are kept verbatim."))
    b.append(h4("Transformers", "Transformers"))
    b.append(p("BS/EN 60079² also identifies transformers needing to be "
               "provided with overload protection similar to that provided "
               "for rotating machines unless the transformer can itself "
               "withstand a short circuit of its secondary winding without "
               "exceeding the temperature rating of its insulation, in which "
               "case the more normal level of protection is admissible. "
               "Overload of transformers can also be ignored if the "
               "installation is such that overload due to external loads is "
               "not considered possible."))

    b.append(h3("18.3.8 Conduit and cable installation",
                "18.3.8 Conduit and cable installation"))
    b.append(p("The possibility of cables or conduits providing means of "
               "transmission of flammable materials between hazardous areas "
               "of different severity, and hazardous areas and non-hazardous "
               "areas needs to be considered."))
    b.append(p("In the case of conduits, because of the open interior of the "
               "conduit, this must always be considered as a possibility and "
               "a suitable sealing ‘stopper’"))
    b.append(note("<b>Source quirks: ‘stopper’ and the page break.</b> The "
                  "single word is printed inside curly quotation marks; the "
                  "sentence continues on printed p.517 after the Fig. 18.8 "
                  "artwork."))

    b.append(fig(8, F.fig_f1808()))

    # ---- printed p.517: continuation of the conduit paragraph, Fig. 18.9.
    b.append(p("box needs to be fitted to conduit installations in such cases "
               "at boundary points (see Fig. 18.8) wherever conduit is used. "
               "Cables offer more resistance to such fluid transmission and "
               "normally need no such stopping element if no significant "
               "pressure exists between the ends of the cable. Where a "
               "significant pressure may exist, for example, when a cable is "
               "terminated in apparatus into which flammable material under "
               "pressure is also fed and there is a possibility of leakage of "
               "this material pressurizing the enclosure, consideration must "
               "be given to interstice transmission. In such cases an "
               "extruded bedded cable with solid non-hygroscopic fillers which "
               "enters via a compression gland will usually provide "
               "sufficient sealing, but a tape bedded cable or one with no "
               "fillers or hollow fillers may not. In this latter case "
               "sufficient sealing can normally be achieved by utilization "
               "of sealing compound at the cable branching point which is "
               "normally the interior exit of the gland (see Fig. 18.9). A "
               "sealing type gland as used in flameproof enclosures (see "
               "later in this chapter) may also be used for this purpose."))
    b.append(note("<b>Printed terminology.</b> The compounds 'non-"
                  "hygroscopic', 'interstice transmission', 'extruded bedded' "
                  "and 'tape bedded' are retained as printed."))
    b.append(fig(9, F.fig_f1809()))

    # ---- printed p.518: walls, trenches, accidental connection, Fig. 18.10.
    b.append(p("In addition, the passage of cables or conduits may introduce "
               "possible routes for transmission of flammables from one area "
               "to another through walls, etc., which separate different "
               "areas of risk. Conduits may be sealed into walls by normal "
               "cementing as they are rigid and can form part of the rigid "
               "wall structure. This is not the case in respect of cables "
               "which are more flexible. The easiest method of dealing with "
               "this problem in the case of walls is by the use of a sandbox "
               "(see Fig. 18.10) through which cables may pass without the "
               "risk of flammable passage also. These have the advantage of a "
               "very high level of flexibility allowing for additional "
               "installations and modifications without change. Gland plates "
               "using the outer parts of compression glands (see Fig. 18.11) "
               "are also acceptable but they must take account of cold flow "
               "which can, in the case of some insulation, be a problem, and "
               "they may be less flexible."))
    b.append(p("Where cables or conduits traverse between different areas in "
               "trenches the most effective way of prevention of transmission "
               "is by filling the trench with sand, but here the sand bar "
               "must be long enough to give confidence of sealing or have "
               "some sand retention arrangements (see Fig. 18.12) as there is "
               "the possibility of sand migration."))
    b.append(p("There is also the problem of accidental connection between "
               "cable armouring or conduits with extraneous constructional "
               "metalwork such as cable trays, etc. In the case of a conduit, "
               "which is rigid, this is not a problem and provided care is "
               "taken to ensure the quality of bonding at each fixing point "
               "(e.g., where the conduit is supported by a saddle) and the "
               "conduit does not come into accidental contact with other "
               "metalwork at other than fixing points after installation, no "
               "further action is necessary."))
    b.append(p("Where there is armouring, screening, and a flexible conduit "
               "this is not, however, the case and precautions need to be "
               "taken to prevent accidental connection."))
    b.append(p("An overall insulating sheath will be sufficient, for "
               "permanently installed cables and flexible conduits where no "
               "unusually high level of mechanical"))
    b.append(fig(10, F.fig_f1810()))

    # ---- printed p.519: Figs 18.11-18.12 at top, page-break continuation,
    # paragraph on joints.
    b.append(fig(11, F.fig_f1811()))
    b.append(fig(12, F.fig_f1812()))
    b.append(note("<b>Source quirks in Figs 18.10–18.12.</b> Fig. 18.10 prints "
                  "'Impervious dividing wall' with a capital 'I'; Fig. 18.11 "
                  "includes a 'Sealing ring' label that is absent from the "
                  "OCR layer; Fig. 18.12 gives the dimensions '1 m min' and "
                  "'2 m min'. All are kept in the figures."))
    b.append(p("or environmental danger is present but where risk of damage "
               "is high, additional protection may be needed for the cable or "
               "flexible conduit."))
    b.append(p("Joints in conductors of cables or those in conduits should be "
               "avoided as far as possible, but where they are necessary they "
               "should be executed in an appropriately protected junction box "
               "or encapsulating type of connection device by compression "
               "connectors, screw connectors, welding or brazing,"))

    # ---- printed p.520: continuation of joints, 18.4, 18.4.1, entry devices.
    b.append(p("and there should be no mechanical stresses on the terminated "
               "conductors. Soldering is also acceptable provided the "
               "conductors themselves are mechanically secured together by a "
               "means other than the solder which then only has the effect of "
               "providing the necessary electrical connection."))
    b.append(h3("18.4 Additional requirements or relaxations for particular "
                "protection concepts",
                "18.4 Additional requirements or relaxations for particular "
                "protection concepts"))
    b.append(p("There are other considerations which need to be taken into "
               "account for particular protection concepts which may take the "
               "form of additional recommendations as in the case of increased "
               "safety apparatus ‘e’, or relaxations as in the case of type of "
               "protection ‘N’ (‘n’). These are discussed in this section of "
               "Chapter 18 with the exception of pressurization ‘p’ which is "
               "widely used for rooms and analyser houses and is thus dealt "
               "with in Chapter 19, and intrinsic safety ‘i’ which is very "
               "different in that it works by energy limitation instead of "
               "circuit protection and is dealt with in Chapter 20."))
    b.append(note("<b>Source quirks: 'analyser houses' and the protection "
                  "symbols.</b> The British 'analyser' and the curly-quoted "
                  "symbols ‘e’, ‘N’ (‘n’), ‘p’ and ‘i’ are as printed."))
    b.append(h4("18.4.1 Flameproof electrical apparatus ‘d’",
                "18.4.1 Flameproof electrical apparatus ‘d’"))
    b.append(note("<b>Source quirk: ‘d’.</b> The closing curly quote after "
                  "'d' in the §18.4.1 heading is present in the print though "
                  "missing in the OCR; it is retained."))
    b.append(p("Flameproof electrical apparatus installation is currently "
               "covered in BS 5345 part 3³ but this is now being replaced with "
               "BS/EN 60079². Because of its particular method of operation "
               "there are specific additional recommendations including those "
               "concerning weatherproofing, cabling and glanding, and siting "
               "which need to be observed."))
    b.append(h4("Entry devices", "Entry devices"))
    b.append(p("Where flameproof enclosures are connected via conduit systems "
               "these systems need to comply with the requirements already "
               "stated in this chapter. In addition, flexible conduit systems "
               "should not be used in Zone 0 or 1, and the use of any conduit "
               "systems in outdoor areas should be minimized because of the "
               "effect of normal outdoor environmental conditions on the "
               "conduit and its joints. To further provide security all "
               "conduit couplers should be screwed couplers (running couplers "
               "should not be used), and parallel threaded couplings and "
               "terminations should be fitted with locking nuts to ensure "
               "security. The fact that the conduits can also transmit any "
               "ignition within a flameproof enclosure requires the use of a "
               "stopper box (such as that described in Fig. 18.8) at each "
               "entry into a the enclosure, and must be no more than 4.5 cms "
               "from the entry point to prevent flame transmission."))
    b.append(note("<b>Source quirks: 'a the enclosure' and '4.5 cms'.</b> The "
                  "duplicate 'a the' is genuinely printed and is not "
                  "corrected here; '4.5 cms' uses 'cms' rather than 'cm'. Both "
                  "are kept verbatim."))
    b.append(p("BS 31,⁵ BS 4568⁶ and IEC 614⁷ give additional information on "
               "the types of conduit and conduit fittings appropriate."))
    b.append(note("<b>Source quirks: the conduit standards.</b> 'BS 31,⁵' has "
                  "a comma before the superscript 5, and the '7' in 'IEC "
                  "614⁷' is a superscript reference numeral, not part of the "
                  "standard number. All are as printed."))
    b.append(p("Where entry is via cables the situation is more complex as "
               "the type of cable is important and the following should be "
               "considered. First, the termination"))

    # ---- printed p.521: continuation on mineral-insulated cables, second
    # case, Fig. 18.13 interrupting the paragraph.
    b.append(p("of mineral insulated cables usually includes the use of a "
               "compound-filled termination device through which only the "
               "individual cores of the cable protrude (see Fig. 18.13). This "
               "gland provides the necessary stopping action between the "
               "enclosure and the cable but, in its entry into the enclosure, "
               "the normal flamepaths need to be observed. Fig. 18.13 shows "
               "the possible flamepaths in a normal mineral insulated cable "
               "gland which must comply with the flameproof requirements (see "
               "Chapter 10), and glands for this use normally require "
               "certification or approval (as does the apparatus itself)."))
    b.append(p("Second, where thermoplastic or elastomeric cables with "
               "extruded bedding and solid non-hygroscopic fillers are used, "
               "so that when the cable is compressed it forms an effectively "
               "solid cross-section, then normal compression glands can be "
               "fitted provided their threads and general"))
    b.append(fig(13, F.fig_f1813()))
    b.append(note("<b>Source quirks in Fig. 18.13.</b> The lower sub-caption "
                  "reads 'Increased safety mill gland' — 'mill' is the "
                  "printed word, not 'MICC' — and its label reads 'creepage "
                  "requirements' in the plural. Both are retained in the "
                  "figure."))

    # ---- printed p.522: Figs 18.14-18.15 at top, continuation, third case,
    # Table 18.1 cross-reference.
    b.append(fig(14, F.fig_f1814()))
    b.append(fig(15, F.fig_f1815()))
    b.append(p("assembly satisfy the requirements for flamepaths in Chapter "
               "10. A typical gland is shown in Fig. 18.4 and a typical cable "
               "in Fig. 18.14."))
    b.append(note("<b>Source quirk: the 'Fig. 18.4' cross-reference.</b> The "
                  "text cites 'A typical gland is shown in Fig. 18.4' "
                  "immediately after discussing the gland of Fig. 18.13. The "
                  "printed reference is kept and is not silently corrected to "
                  "18.13."))
    b.append(p("Third, for other cables (such as tape bedded cables - see Fig. "
               "18.15) it must be assumed that there is the possibility of "
               "flame transmission down the cable which would negate the "
               "effectiveness of the enclosure and this must be prevented. A "
               "gland using a compound seal is shown in Fig. 18.16."))
    b.append(note("<b>Source quirk: the hyphen before 'see Fig. 18.15'.</b> "
                  "The print uses a plain hyphen, not an en dash, in 'tape "
                  "bedded cables - see Fig. 18.15'; it is retained."))
    b.append(p("The foregoing information on the choice of cable terminations "
               "for cables in flameproof enclosures is synopsized in Table "
               "18.1."))

    # ---- printed p.523: Fig. 18.16 above Table 18.1; table + its Notes.
    b.append(fig(16, F.fig_f1816()))
    b.append(table(T1.HEAD181_EN, T1.ROWS181_EN, T1.CAPTION181_EN))
    b.append(note(T1.NOTE181_EN))
    b.append(note("<b>Source quirks in Table 18.1.</b> The printed caption "
                  "reads 'Table 18.1 Choice of termination glands for cables "
                  "used in flameproof enclosures'. The table has eight "
                  "unlabelled answer columns, and the 'sub-group IIC' question "
                  "has no question mark. All are retained in the table "
                  "module."))
    return "".join(b)
