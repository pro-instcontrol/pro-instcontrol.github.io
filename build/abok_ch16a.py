# -*- coding: utf-8 -*-
"""ABOK Unit 16 — Topic 16, Environmental Monitoring (prose writer A).

Opener plus sections 16.1-16.7 in Vietnamese and English. The integration
shell supplies the h2/h3, topic highlights, references, author bio, source
note and closing paragraph. There is no printed 16.4.4.5; the gap is kept.
"""
from abok_common import h4, p, ul, fig
import abokfig16 as F

BYLINE = "Joe Bingham · ISA, 2006 (2nd ed.)"


def body_vi():
    b = []
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))

    b.append(h4("16.1 Giới thiệu", "16.1 Introduction"))
    b.append(p("Ngày nay, chuyên gia tự động hóa không chỉ tham gia vào các hệ "
               "thống giám sát và điều khiển nhà máy của công ty mình, mà còn "
               "tham gia vào các hệ thống kiểm soát ô nhiễm không khí mà EPA "
               "(Environmental Protection Agency) — Cơ quan Bảo vệ Môi trường "
               "— đã quy định. Người này sẽ chịu trách nhiệm về nhiều khía cạnh "
               "của hệ thống giám sát môi trường: thiết kế, lắp đặt, vận hành, "
               "bảo trì và nâng cấp. Hiện nay, tại một số công ty, các hệ thống "
               "giám sát ô nhiễm không khí có tác động rất lớn đến vận hành, "
               "bảo trì và khả năng sinh lời (do các khoản tiền phạt có thể "
               "phát sinh)."))

    b.append(h4("16.2 Nguồn gốc", "16.2 Origins"))
    b.append(p("Năm 1955, sau khi nhiều chính quyền tiểu bang và địa phương đã "
               "ban hành luật liên quan đến ô nhiễm không khí, chính phủ liên "
               "bang quyết định rằng vấn đề này cần được giải quyết ở cấp quốc "
               "gia. Quốc hội đã thông qua Air Pollution Control Act — Đạo luật "
               "Kiểm soát Ô nhiễm Không khí — đạo luật liên bang đầu tiên của "
               "quốc gia. Dự luật xác định ô nhiễm không khí là một vấn đề quốc "
               "gia và kêu gọi nghiên cứu cùng các bước bổ sung để cải thiện "
               "tình hình. Đây là một đạo luật nhằm nâng cao nhận thức của quốc "
               "gia về mối nguy hiểm môi trường này."))
    b.append(p("Dù các tiền lệ lập pháp quan trọng đã được thiết lập, các luật "
               "hiện hành vẫn được cho là chưa đầy đủ. Đến năm 1970, vấn đề ô "
               "nhiễm không khí lại được giải quyết với việc ban hành Clean Air "
               "Act of 1970 — Đạo luật Không khí Sạch năm 1970. Dù về mặt kỹ "
               "thuật đây là một sửa đổi, Clean Air Act of 1970 là một sửa đổi "
               "lớn và đặt ra các tiêu chuẩn khắt khe hơn nhiều."))
    b.append(p("Năm 1990, sau một thời gian dài không hoạt động, chính phủ liên "
               "bang cho rằng cần sửa đổi lại Clean Air Act do những lo ngại "
               "ngày càng tăng về môi trường. Clean Air Act of 1990 ra đời, "
               "giải quyết năm lĩnh vực chính: tiêu chuẩn chất lượng không khí, "
               "khí thải phương tiện giao thông cơ giới và nhiên liệu thay "
               "thế, các chất ô nhiễm không khí độc hại, mưa axit và sự suy "
               "giảm ozone tầng bình lưu. Theo nhiều cách, luật này nhằm củng "
               "cố và cải thiện các quy định hiện hành."))

    b.append(h4("16.3 Các công ty bị ảnh hưởng", "16.3 Affected Companies"))
    b.append(p("Dù chuyên gia tự động hóa sẽ đối mặt với rất nhiều vấn đề giám "
               "sát môi trường, giám sát khí thải ống khói và những ảnh hưởng "
               "của nó sẽ là mối bận tâm chính và thường xuyên."))
    b.append(p("Clean Air Act quy định các cơ sở dầu khí, hóa dầu, phát điện, "
               "tiện ích và công nghiệp phải giám sát khí thải ống khói của "
               "mình đối với một số chất ô nhiễm không đạt chuẩn. Ngoài ra, "
               "các cơ sở này được yêu cầu duy trì mức phát thải ở giới hạn "
               "của tiểu bang, địa phương và/hoặc liên bang, bằng cách sử dụng "
               "Continuous Emission Monitoring System (CEMS) — Hệ thống Giám "
               "sát Phát thải Liên tục. CEMS đề cập đến một hệ thống trọn gồm "
               "các máy phân tích khí, hệ thống lấy mẫu khí, thiết bị đo lưu "
               "lượng và nhiệt độ. Các yêu cầu kỹ thuật đối với CEMS có thể "
               "được tìm thấy trong 40 CFR (Code of Federal Regulations) part "
               "60 và CFR part 75. Kế hoạch thực hiện của tiểu bang dựa trên "
               "thẩm quyền quản lý của EPA trong 40 CFR, dù có một số khác biệt "
               "về kỹ thuật giữa các tiểu bang và các Air Pollution Control "
               "District (APCD) địa phương. Dưới đây là danh sách cơ bản về "
               "các ngành công nghiệp và chất ô nhiễm mà họ được yêu cầu giám "
               "sát:"))
    b.append(ul([
        "Nhà máy lọc dầu – Nox/SO2/CO/ hoặc CO2 và lưu lượng;",
        "Nhà máy hóa chất – NO/NOx/ NH3 (dưới dạng CO2);",
        "Khí hóa &amp; nhà máy khí – NOx/O2/CO/CO2/ và Lưu lượng;",
        "Nhà máy điện tua-bin khí – NOx/CO/CO2/O2/ và Lưu lượng;",
        "Đồng phát -- NOx/CO/CO2/O2/ và Lưu lượng;",
        "Nhà máy điện đốt than -- NOx/CO/CO2/O2/Lưu lượng và Độ mờ;",
        "Thép và Xi măng -- NOx/CO/CO2/O2/Lưu lượng và Độ mờ;",
        "Luyện đồng – SO2; và",
        "Chất bán dẫn – VOC (Hợp chất hữu cơ bay hơi);",
    ]))
    b.append(p("Đây chỉ là những ngành và chất ô nhiễm phổ biến nhất cần giám "
               "sát. Các APCD tiểu bang và địa phương có thể áp đặt thêm các "
               "yêu cầu giám sát."))

    b.append(h4("16.4 Phần cứng CEMS dạng chiết xuất",
                "16.4 Extractive CEMS Hardware"))
    b.append(p("Tất cả các yêu cầu giám sát đối với CEMS đều có cấu hình tương "
               "tự. (Xem Hình 16-1.) Một hệ thống CEMS dạng chiết xuất điển "
               "hình sẽ gồm đầu dò ống khói, đường dẫn mẫu, hệ thống điều hòa "
               "mẫu, máy phân tích, PLC hoặc bộ điều khiển khác để hiệu chuẩn, "
               "và Data Acquisition System (DAS) — Hệ thống Thu thập Dữ liệu."))
    b.append(fig(1, F.fig_f1601()))

    b.append(h4("16.4.1 Đầu dò ống khói", "16.4.1 Stack Probes"))
    b.append(p("Đầu dò ống khói là điểm kết nối chính với nguồn được giám sát "
               "và thường được chế tạo bằng thép không gỉ 316. Một số vật liệu "
               "đặc biệt gồm:"))
    b.append(ul([
        "Inconel,",
        "Hastalloy, và",
        "Monel.",
    ]))
    b.append(p("Mặt bích RF 4 inch, ANSI Class 150, được dùng để gắn đầu dò "
               "vào dòng quá trình hoặc dòng khí thải. Hầu hết đầu dò ống khói "
               "được gia nhiệt để giữ khí mẫu ở trên điểm sương. Một đầu dò "
               "ống khói điển hình có bộ lọc sơ cấp khoảng 10 micron làm bằng "
               "thép không gỉ 316 để ngăn các hạt lớn làm tắc đường dẫn mẫu, "
               "hệ thống điều hòa mẫu và/hoặc các máy phân tích. Đầu dò cơ bản "
               "cũng có kết nối van một chiều để cho khí hiệu chuẩn tràn vào "
               "đầu dò (còn gọi là hiệu chuẩn pha loãng) hoặc một van điện từ "
               "để hệ thống thực hiện hiệu chuẩn. (Xem Hình 16-2.)"))
    b.append(fig(2, F.fig_f1602()))
    b.append(p("Một số quá trình rất bẩn và cần một kết nối bổ sung tới đầu dò "
               "để vệ sinh đầu dò theo lịch trình định kỳ. Thường dùng khí "
               "công cụ (instrument air) cho quá trình này, do một van điện từ "
               "điều khiển."))

    b.append(h4("16.4.2 Đường dẫn mẫu", "16.4.2 Sample Lines"))
    b.append(p("Đường dẫn mẫu vận chuyển khí đang được lấy mẫu đến hệ thống "
               "điều hòa mẫu và các máy phân tích. (Xem Hình 16-3.)"))
    b.append(fig(3, F.fig_f1603()))
    b.append(p("Đường dẫn được gia nhiệt để ngăn sự hình thành hơi ẩm và sự "
               "ngưng tụ khí axit trong quá trình lấy và vận chuyển mẫu, bảo "
               "toàn tính toàn vẹn của mẫu khí để đo lường chính xác. Một đường "
               "dẫn mẫu gồm nhiều phần và thường có đường kính ba đến bốn inch. "
               "Nó chứa đường dẫn mẫu, đường dẫn khí hiệu chuẩn, đường dẫn "
               "thổi ngược, tín hiệu điện có thể có và một phần tử gia nhiệt "
               "chạy dọc chiều dài đường dẫn mẫu. Đường dẫn mẫu và đường dẫn "
               "khí hiệu chuẩn thường làm bằng ống PFA hoặc FEP, có khả năng "
               "chống hấp thụ hóa chất cao. Nếu sự hấp thụ xảy ra do hơi ẩm "
               "hoặc tạp chất, mẫu khí sẽ cho kết quả đọc sai. Có hai phương "
               "pháp gia nhiệt dạng băng (heat tracing) cho đường dẫn mẫu được "
               "gia nhiệt để giữ mẫu dưới điểm sương trước khi phân tích mẫu "
               "khí: tự giới hạn và công suất không đổi."))
    b.append(p("Gia nhiệt dạng tự giới hạn (không có bộ điều khiển nhiệt độ) "
               "trở nên có điện trở cao hơn khi nhiệt độ tăng, hạn chế công "
               "suất cung cấp. Phương pháp này chỉ chấp nhận được ở nhiệt độ "
               "lên tới 250 độ Fahrenheit."))
    b.append(p("Gia nhiệt công suất không đổi (có bộ điều khiển nhiệt độ) cho "
               "phép nhiệt độ vận hành cao hơn. Nó được dùng cho các hệ thống "
               "lấy mẫu cần nhiệt độ trên 250 độ Fahrenheit, hoặc trong các "
               "ứng dụng mà nhiệt độ phải được kiểm soát chặt chẽ."))

    b.append(h4("16.4.3 Hệ thống điều hòa mẫu",
                "16.4.3 Sample Conditioning System"))
    b.append(p("Mẫu khí phải được đưa đến máy phân tích khí kịp thời và phải "
               "sạch mọi tạp chất từ chất lỏng đã ngưng tụ, hơi nước có thể "
               "ngưng tụ và hạt vật chất. Hệ thống điều hòa mẫu được thiết kế "
               "để loại bỏ hơi ẩm và hạt vật chất, cũng như xử lý các khí hiệu "
               "chuẩn. Một bộ làm lạnh mẫu (sample chiller) được dùng để đưa "
               "mẫu khí xuống dưới điểm sương và ngưng tụ hơi ẩm. Hơi ẩm sau "
               "đó được loại bỏ bằng bơm nhu động (peristaltic pump). Bộ lọc "
               "nội tuyến (inline filters) được dùng để loại bỏ hạt vật chất, "
               "cũng như bất kỳ hơi ẩm mà bộ làm lạnh mẫu không loại bỏ được."))
    b.append(p("Hệ thống điều hòa mẫu cũng xử lý các khí hiệu chuẩn, dùng van "
               "điện từ để chọn khí hiệu chuẩn nào được gửi tới đầu dò qua "
               "đường dẫn hiệu chuẩn. Điều này tạo ra hiệu chuẩn thiên vị (bias "
               "calibration). Loại hiệu chuẩn này gửi khí hiệu chuẩn qua đường "
               "dẫn hiệu chuẩn tới đầu dò mẫu và làm đầu dò tràn đầy khí, sao "
               "cho chỉ khí hiệu chuẩn được hút qua đường dẫn mẫu và hệ thống "
               "điều hòa mẫu. Hiệu chuẩn thiên vị kiểm tra gián tiếp toàn bộ "
               "hệ thống vận chuyển mẫu khí. Nếu có rò rỉ, các máy phân tích "
               "không thể vượt qua hiệu chuẩn riêng của chúng. Hiệu chuẩn nội "
               "bộ (internal calibration) cũng sẵn có để thực hiện nhiều lần "
               "hiệu chuẩn mà không cần gửi khí hiệu chuẩn tận tới đầu dò rồi "
               "quay lại. Loại hiệu chuẩn này thường được thực hiện trong thời "
               "gian bảo trì hoặc sửa chữa."))

    b.append(h4("16.4.4 Máy phân tích", "16.4.4 Analyzers"))
    b.append(p("Có nhiều nhãn hiệu máy phân tích dùng nhiều phương pháp khác "
               "nhau để phát hiện một hoặc một số chất ô nhiễm (Hình 16-4)."))
    b.append(fig(4, F.fig_f1604()))
    b.append(p("Các máy phân tích ngày càng tinh vi hơn. Máy phân tích hiện "
               "đại ngày nay gần như giống một hệ thống giám sát nhà máy điển "
               "hình. Chúng có Human Machine Interfaces (HMI’s) — Giao diện "
               "Người–Máy —, mạng nội bộ giữa các thành phần, van điều khiển "
               "và đồng hồ đo lưu lượng. Dưới đây là danh sách các loại chất ô "
               "nhiễm và phương pháp phát hiện tốt nhất và/hoặc phổ biến nhất:"))

    b.append(h4("16.4.4.1 NOX", "16.4.4.1 NOX"))
    b.append(p("Máy phân tích phát quang hóa học (chemiluminescence) chính xác "
               "hơn và được dùng rộng rãi hơn máy phân tích hồng ngoại. Phương "
               "pháp này được phát triển để đo NO và O3, dùng một thuốc thử "
               "đặc biệt phản ứng với NO hoặc O3 để tạo ra ánh sáng (phát "
               "quang hóa học)."))

    b.append(h4("16.4.4.2 CO", "16.4.4.2 CO"))
    b.append(p("Hấp thụ hồng ngoại là phương pháp phổ biến nhất để phát hiện "
               "carbon monoxide. Các vật chất khí thường chứa các phân tử hấp "
               "thụ đặc trưng của vùng hồng ngoại. CO là một trong những khí "
               "hoạt tính hồng ngoại. Máy phân tích khí hồng ngoại không phân "
               "tán (non-dispersive infrared gas analyzer, NDIR), với một buồng "
               "tham chiếu được bịt kín bằng thành phần đo hoặc các khí khác "
               "có phổ hấp thụ giống hệt thành phần đo, phát hiện sự thay đổi "
               "về độ hấp thụ tia hồng ngoại ở một bước sóng nhất định trong "
               "buồng mẫu. Để đo nồng độ khí trong không khí môi trường hoặc "
               "trong khí ống khói, máy phân tích khí hồng ngoại không phân "
               "tán này thường được sử dụng."))

    b.append(h4("16.4.4.3 SO2", "16.4.4.3 SO2"))
    b.append(p("Có ba loại máy phân tích để đo sulfur dioxide: độ dẫn của dung "
               "dịch, hấp thụ hồng ngoại và điện phân thế không đổi (constant "
               "potential electrolysis). Hiện nay, hệ thống hấp thụ hồng ngoại "
               "được sử dụng phổ biến nhất."))

    b.append(h4("16.4.4.4 O2", "16.4.4.4 O2"))
    b.append(p("Oxygen cư xử như một khí thuận từ (paramagnetic) trong từ "
               "trường không đều. Khi một từ trường không đều được áp dụng cho "
               "khí thuận từ, khí bị hút về vùng mạnh nhất của từ trường, làm "
               "tăng áp suất tại vùng đó. Mẫu khí chứa thể tích lớn oxygen sẽ "
               "chuyển động mạnh trong từ trường dao động mạnh. Mẫu chứa thể "
               "tích oxygen tương đối nhỏ sẽ chuyển động ít hơn, và mẫu không "
               "chứa oxygen sẽ không thay đổi áp suất trong từ trường. Máy phân "
               "tích thuận từ kích thích một nam châm điện để tạo ra các thay "
               "đổi áp suất trong buồng đo (measurement call). Một micro tụ "
               "điện (capacitor microphone) phát hiện các thay đổi áp suất và "
               "chuyển chúng thành tín hiệu điện. Đầu ra của bộ phát hiện tỷ "
               "lệ tuyến tính với nồng độ oxygen."))

    b.append(h4("16.4.4.6 Lưu lượng", "16.4.4.6 Flow"))
    b.append(p("Đồng hồ đo lưu lượng khối (mass flow meter) hoặc đồng hồ đo "
               "lưu lượng kiểu tấm chắn (orifice meter) thường được dùng để đo "
               "lưu lượng nhiên liệu và được dùng để tính toán lưu lượng ống "
               "khói. Đồng hồ đo lưu lượng quang học không phụ thuộc vào áp "
               "suất, nhiệt độ và mật độ của khí ống khói. Chúng có chu trình "
               "kiểm tra hiệu chuẩn tự động chạy theo khoảng thời gian định kỳ "
               "và rất ít hoặc không cần hiệu chuẩn."))

    b.append(h4("16.5 Hiệu chuẩn", "16.5 Calibrations"))
    b.append(p("EPA yêu cầu mọi hệ thống CEM phải vượt qua hiệu chuẩn hàng "
               "ngày. Điều này đảm bảo CEMS của cơ sở luôn chính xác và nằm "
               "trong mức sai số hợp lý. CEMS sẽ được trang bị Programmable "
               "Logic Controller (PLC) — Bộ điều khiển logic lập trình được — "
               "hoặc máy phân tích sẽ có bộ điều khiển hiệu chuẩn tiên tiến "
               "tích hợp. Mỗi chất ô nhiễm phải được hiệu chuẩn ở điểm zero và "
               "span, và phải đạt trong vòng năm phần trăm của mỗi điểm. Nếu "
               "hiệu chuẩn thất bại, hệ thống được xem là mất kiểm soát, và "
               "hệ thống DAS sẽ thay thế dữ liệu thiếu cho đến khi chất ô "
               "nhiễm cuối cùng vượt qua hiệu chuẩn bắt buộc của nó."))

    b.append(h4("16.6 Hệ thống DAS/RTU", "16.6 DAS/RTU Systems"))
    b.append(p("Mỗi CEM System được yêu cầu có Data Acquisition "
               "System/Remote Terminal Unit (DAS/RTU) — Hệ thống Thu thập Dữ "
               "liệu/Đơn vị Từ xa — ghi lại tất cả các chất ô nhiễm được CEMS "
               "giám sát, các lần hiệu chuẩn CEMS và mọi giám sát khác được "
               "yêu cầu (tức là lưu lượng nhiên liệu, nhiệt độ nhiên liệu, "
               "nhiệt độ nhiên liệu, lưu lượng ống khói – tính toán hoặc suy "
               "ra, và trạng thái bật/tắt của thiết bị, v.v.). HMI (Human "
               "Machine Interface) của DAS/RTU sẽ cho phép chuyên gia tự động "
               "hóa xem tất cả dữ liệu được giám sát, các lần hiệu chuẩn CEMS "
               "và các báo cáo yêu cầu."))
    b.append(p("Phần RTU của HMI chịu trách nhiệm truyền dữ liệu giám sát yêu "
               "cầu tới APCD địa phương hoặc EPA. HMI cũng cho phép người vận "
               "hành xem các báo cáo, thấy thời điểm chúng được truyền đi và "
               "truyền lại khi cần thiết."))

    b.append(h4("16.7 Máy ghi biểu đồ", "16.7 Chart Recorders"))
    b.append(p("Máy ghi biểu đồ dạng giấy (còn gọi là strip chart recorder) "
               "hoặc dạng số được yêu cầu làm bản sao lưu cho hệ thống DAS và "
               "được coi là một phần quan trọng của toàn bộ hệ thống DAS. Hỏng "
               "máy ghi được xem là hỏng DAS, và dữ liệu thiếu phải được sử "
               "dụng trong thời gian máy ghi ngừng hoạt động."))
    b.append(p("Máy ghi được yêu cầu giám sát các chất ô nhiễm, áp suất, lưu "
               "lượng ống khói, lưu lượng nhiên liệu, nhiệt độ và tín hiệu "
               "trạng thái (cho bắt đầu/kết thúc hiệu chuẩn, báo động, thiết "
               "bị bật/tắt, v.v.) song song với DAS/RTU."))

    return "".join(b)


def body_en():
    b = []
    b.append(p("<i>By " + BYLINE + "</i>"))

    b.append(h4("16.1 Introduction", "16.1 Introduction"))
    b.append(p("Today’s automation professional is not only involved with his "
               "company’s plant monitoring and control systems, but also the "
               "air pollution control systems that the EPA (Environmental "
               "Protection Agency) has mandated. He will be responsible for "
               "many aspects of the environmental monitoring system design, "
               "installation, operations, maintenance, and upgrades. Currently "
               "within some companies, the air pollution monitoring systems "
               "have a huge impact on operations, maintenance, and profitability "
               "(due to possible fines)."))

    b.append(h4("16.2 Origins", "16.2 Origins"))
    b.append(p("In 1955, after many state and local governments had passed "
               "legislation dealing with air pollution, the federal government "
               "decided that this problem needed to be dealt with on a national "
               "level. Congress passed the Air Pollution Control Act, the "
               "nation's first piece of federal legislation. The bill identified "
               "air pollution as a national problem and called for research and "
               "additional steps to improve the situation. It was an act to "
               "make the nation more aware of this environmental hazard."))
    b.append(p("Although important legislative precedents had been set, the "
               "existing laws were deemed inadequate. By 1970, the issue of air "
               "pollution was addressed again with the introduction of the "
               "Clean Air Act of 1970. Though this act was technically an "
               "amendment, the Clean Air Act of 1970 was a major revision and "
               "set much more demanding standards."))
    b.append(p("In 1990, after a lengthy period of inactivity, the federal "
               "government believed that they should again revise the Clean "
               "Air Act due to growing environmental concerns. The Clean Air "
               "Act of 1990 emerged, addressing five main areas: air-quality "
               "standards, motor vehicle emissions and alternative fuels, toxic "
               "air pollutants, acid rain, and stratospheric ozone depletion. "
               "In many ways, this law set out to strengthen and improve "
               "existing regulations."))

    b.append(h4("16.3 Affected Companies", "16.3 Affected Companies"))
    b.append(p("Though an automation professional will face a great deal of "
               "environmental monitoring issues, stack gas monitoring and its "
               "affects, will be a primary and frequent concern."))
    b.append(p("The Clean Air Act mandates that the oil, gas, petrochemical, "
               "power generation, utilities, and industrial facilities monitor "
               "their stack emissions for certain non-attainment pollutants. In "
               "addition, these facilities are required to maintain their "
               "emission levels at the state, local, and/or federal limits, "
               "utilizing a Continuous Emission Monitoring System (CEMS). A "
               "CEMS refers to a packaged system of gas analyzers, gas sampling "
               "system, flow, and temperature monitors. Technical requirements "
               "for CEMS can be found in 40 CFR (Code of Federal Regulations) "
               "part 60 and CFR part 75. State implementation plans are based "
               "on the EPA’s regulatory authority in 40 CFR, though some "
               "technical variations exist from each state and local Air "
               "Pollution Control Districts (APCDs). Here is a basic list of "
               "industries and the pollutant(s) that they are required to "
               "monitor:"))
    b.append(ul([
        "Refineries – Nox/SO2/CO/ or CO2 and flow;",
        "Chemical Plants – NO/NOx/ NH3 (as CO2);",
        "Gasification &amp; Gas Plants – NOx/O2/CO/CO2/ and Flow;",
        "Gas Turbine Power Plants – NOx/CO/CO2/O2/ and Flow;",
        "Cogeneration -- NOx/CO/CO2/O2/ and Flow;",
        "Coal Fired Power Plants -- NOx/CO/CO2/O2/Flow and Opacity;",
        "Steel and Cement -- NOx/CO/CO2/O2/Flow and Opacity;",
        "Copper Smelting – SO2; and",
        "Semiconductor – VOC (Volatile Organic Compounds);",
    ]))
    b.append(p("These are but the most common industries and pollutants to be "
               "monitored. State and local APCD's may require additional "
               "monitoring requirements."))

    b.append(h4("16.4 Extractive CEMS Hardware",
                "16.4 Extractive CEMS Hardware"))
    b.append(p("All of the monitoring requirements for CEMS have similar "
               "configurations. (See Figure 16-1.) A typical extractive CEMS "
               "will be comprised of a stack probe, sample line, sample "
               "conditioning system, analyzers, PLC or other controller for "
               "calibrations, and Data Acquisition System (DAS)."))
    b.append(fig(1, F.fig_f1601()))

    b.append(h4("16.4.1 Stack Probes", "16.4.1 Stack Probes"))
    b.append(p("A stack probe is the primary connection to the source being "
               "monitored and is typically made out of 316 stainless steel. "
               "Some special materials include:"))
    b.append(ul([
        "Inconel,",
        "Hastalloy, and",
        "Monel.",
    ]))
    b.append(p("An ANSI Class 150, 4-inch RF flange is used to attach the probe "
               "to the process or exhaust stream. Most stack probes are heated "
               "to keep the sample gas above dew point. A typical stack probe "
               "will have a primary filter around 10 microns and made up of 316 "
               "Stainless Steel to keep any large particulate from clogging the "
               "sample line, sample conditioning system and/or the analyzers. "
               "The basic probe will also have a one-way check valve connection "
               "to allow for calibration gas to flood the probe (also known as "
               "a dilution calibration) or a solenoid in order for the system "
               "to perform a calibration. (See Figure 16-2.)"))
    b.append(fig(2, F.fig_f1602()))
    b.append(p("Some processes are extremely dirty and require an additional "
               "connection to the probe in order to provide a regularly "
               "scheduled cleaning of the probe. Instrument air is normally "
               "used for this process, and controlled by a solenoid valve."))

    b.append(h4("16.4.2 Sample Lines", "16.4.2 Sample Lines"))
    b.append(p("The sample line transports the gas that is being sampled to "
               "the sample conditioning system and analyzers. (See Figure "
               "16-3.)"))
    b.append(fig(3, F.fig_f1603()))
    b.append(p("The line is heated to prevent the formation of moisture and "
               "acid gas condensation during sample extraction and transport, "
               "preserving the integrity of the gas sample for accurate "
               "measurement. A sample line is made up of many pieces and is "
               "typically three to four inches in diameter. It contains the "
               "sample line, calibration line, blow back line, possible "
               "electrical signal and a heating element running the length of "
               "the sample line. The sample line and the calibration line are "
               "usually made of PFA or FEP tubing, which has a high resistance "
               "to chemical absorption. If absorption occurs due to moisture "
               "or containments, it will cause the sample gas to read "
               "incorrectly. There are two methods of heat tracing available "
               "for heated sample lines to keep the sample under dew point "
               "prior to sample gas analysis: self-limiting and constant "
               "wattage."))
    b.append(p("Self-Limiting (has no temperature controller) heat tracing "
               "becomes more resistive as its temperature rises, limiting power "
               "delivery. It is only acceptable for temperatures up to 250 "
               "degrees Fahrenheit."))
    b.append(p("Constant wattage (has a temperature controller) heat tracing "
               "allows for higher operational temperatures. It is used for "
               "sample systems requiring temperatures above 250 degrees "
               "Fahrenheit, or in applications where temperature must be "
               "closely controlled."))

    b.append(h4("16.4.3 Sample Conditioning System",
                "16.4.3 Sample Conditioning System"))
    b.append(p("The gas sample must be delivered to gas analyzers in a timely "
               "manner and must be clear of all contamination from condensed "
               "liquids, condensable water vapor, and particulate matter. The "
               "sample conditioning system is designed to remove moisture and "
               "particulate matter and to handle the calibration gases. A "
               "sample chiller is used to drop the sample gas below dew point "
               "and condense out the moisture. The moisture is then removed by "
               "a peristaltic pump. Inline filters are used to remove "
               "particulate matter, as well as any moisture the sample chiller "
               "was unable to remove."))
    b.append(p("The sample conditioning system also handles the calibration "
               "gases, using solenoids to select which calibration gas is sent "
               "to the probe through the calibration line. This provides a "
               "bias calibration. This type of calibration sends the calibration "
               "gas through the calibration line to the sample probe and floods "
               "the probe so that only the calibration gas is drawn through the "
               "sample line and the sample conditioning system. Bias "
               "calibrations indirectly check the entire sample gas transport "
               "system. If there are any leaks, the analyzers are unable to "
               "pass their individual calibrations. An internal calibration is "
               "also available to allow for multiple calibrations without "
               "sending the calibration gas all the way to the probe and back. "
               "This type of calibration is typically performed during "
               "maintenance or repair periods."))

    b.append(h4("16.4.4 Analyzers", "16.4.4 Analyzers"))
    b.append(p("There are many brands of analyzers that employ multiple types "
               "of methods to detect a single, or several different pollutants "
               "(Figure 16-4)."))
    b.append(fig(4, F.fig_f1604()))
    b.append(p("Analyzers are becoming more and more sophisticated. Today’s "
               "modern analyzers are almost like your typical plant monitoring "
               "system. They have Human Machine Interfaces (HMI’s), internal "
               "networks between each component, control valves, and flow "
               "meters. Below is a list of the different types of pollutants "
               "and the best and/or most common detecting methods:"))

    b.append(h4("16.4.4.1 NOX", "16.4.4.1 NOX"))
    b.append(p("Chemiluminescence analyzers are more accurate and widely used "
               "over infrared analyzers. This method has been developed for "
               "measurement of NO and O3, using a specific reagent which reacts "
               "with NO or O3 to produce a light (chemiluminescence)."))

    b.append(h4("16.4.4.2 CO", "16.4.4.2 CO"))
    b.append(p("Infrared absorption is the most common method of detecting "
               "carbon monoxide. Gaseous materials normally contain absorption "
               "molecules peculiar to the infrared region. CO is one of the "
               "infrared active gases. A non-dispersive infrared gas analyzer "
               "(NDIR), with a reference cell sealed with the measuring "
               "component or other gases having absorption spectrum identical "
               "with the measuring component, and detects the change in the "
               "absorption of infrared rays at particular wavelength in a "
               "sample cell. To measure the concentration of gases in ambient "
               "air or in flue gas this non-dispersive infrared gas analyzer is "
               "normally used."))

    b.append(h4("16.4.4.3 SO2", "16.4.4.3 SO2"))
    b.append(p("There are three categories of analyzers for measuring sulfur "
               "dioxide. They are solution conductivity, infrared absorption, "
               "and constant potential electrolysis. Currently, infrared "
               "absorption systems are the most commonly used."))

    b.append(h4("16.4.4.4 O2", "16.4.4.4 O2"))
    b.append(p("Oxygen behaves as a paramagnetic gas in the presence of an "
               "uneven field. When an uneven magnetic field is applied to a "
               "paramagnetic gas, the gas is attracted towards the strongest "
               "region of the field, raising the pressure in that region. A "
               "sample gas containing a large volume of oxygen will move "
               "vigorously in the presence of a strong oscillating magnetic "
               "field. A sample containing a relatively small volume of oxygen "
               "will move relatively less, and a sample containing no oxygen "
               "will not change pressure in a magnetic field. A paramagnetic "
               "analyzer excites an electromagnet to create pressure changes "
               "in the measurement call. A capacitor microphone detects the "
               "pressure changes and converts them to an electrical signal. "
               "The output of the detector is linear with the concentration of "
               "oxygen."))

    b.append(h4("16.4.4.6 Flow", "16.4.4.6 Flow"))
    b.append(p("A mass flow meter, or orifice meter, is typically used to "
               "measure fuel flow and is used for the calculation for stack "
               "flow. Optical flow meters are independent of the pressure, "
               "temperature, and density of the flue gas. They have an "
               "automatic calibration check that runs at a regular interval "
               "and require very little, or no calibration."))

    b.append(h4("16.5 Calibrations", "16.5 Calibrations"))
    b.append(p("The EPA requires all CEM systems to pass a daily calibration. "
               "This guarantees that the facility CEMS will always be accurate "
               "and within a reasonable degree of error. The CEMS will be "
               "equipped with a Programmable Logic Controller (PLC) or the "
               "analyzer will have a built-in advanced calibration controller. "
               "Each pollutant will have to be calibrated for zero and span, "
               "and pass within five percent of each. If a calibration fails, "
               "the system is seen as being out of control, and the DAS system "
               "will substitute missing data until the pollutant finally "
               "passes its required calibration."))

    b.append(h4("16.6 DAS/RTU Systems", "16.6 DAS/RTU Systems"))
    b.append(p("Each CEM System is required to have a Data Acquisition "
               "System/Remote Terminal Unit (DAS/RTU) recording all of the CEMS "
               "monitored pollutants, the CEMS calibrations, and all other "
               "required monitoring (i.e. fuel flows, fuel temperature, fuel "
               "temperature, stack flow – calculated or derived, and equipment "
               "on/off status, etc.). The DAS/RTU’s HMI (Human Machine "
               "Interface) will give the automation professional the ability "
               "to view all of the monitored data, CEMS calibrations, and "
               "required reports."))
    b.append(p("The RTU portion of the HMI is responsible for transmitting the "
               "required monitored data to the local APCD or the EPA. The HMI "
               "will also provide the operator the ability to view the "
               "reports, see when they were transmitted, and retransmit them "
               "as necessary."))

    b.append(h4("16.7 Chart Recorders", "16.7 Chart Recorders"))
    b.append(p("A paper (also known as a strip chart recorder) or digital based "
               "chart recorder is required as a backup to the DAS system and is "
               "considered a critical part of the overall DAS system. Recorder "
               "failure is seen as a DAS failure, and missing data is required "
               "to be used during the time the recorder was down."))
    b.append(p("The recorder is required to monitor the pollutants, pressures, "
               "stack flows, fuel flows, temperatures, and status signals (for "
               "calibrations start/stop, alarms, equipment on/off, etc.) in "
               "parallel with the DAS/RTU."))

    return "".join(b)
