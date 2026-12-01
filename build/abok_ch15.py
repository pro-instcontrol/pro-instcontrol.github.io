# -*- coding: utf-8 -*-
"""ABOK Unit 15 — Topic 15, Environmental.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 205-208
(printed pp. 203-206). One figure, three references and the singular author
bio are reproduced in EN and VI. No tables and no displayed equations.
"""
from abok_common import h2, h3, h4, p, ul, note, refs, fig
import abokfig15 as F

PAGES_SRC = 4
BYLINE = "Ian Verhappen · ISA, 2006 (2nd ed.)"
TITLE_EN = "Environmental"
TITLE_VI = "Môi trường"

REFERENCES = [
    "Sherman, R.E., ed. Analytical Instrumentation. Practical Guides for "
    "Measurement and Control Series. ISA, 1996.",
    "Pevoto, L.F. &amp; Converse, J.G. “Decisions to Change Analyzer "
    "Calibration Based on Statistical Quality Control Charts.” ISA "
    "Transactions Vol. 30, No. 1 (First Quarter, 1991).",
    "ISA SP71 Series of Standards. Environmental Conditions for Process "
    "Measurement and Control Systems.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> kiểm soát môi trường · "
                "giảm thiểu rủi ro · khuyến khích kinh tế · environment controls · "
                "control of buildings · Continuous Emission Monitoring System "
                "(CEMS) · Leak Detection and Repair (LDAR) · Environmental "
                "Protection Agency (EPA) · Code of Federal Regulations (CFR) · "
                "feed stock · environment/envelope · Statistical Quality "
                "Control (SQC) · maintain/verify · maintenance "
                "technicians/mechanics, engineers/technicians")
    return ("<b>Key terms in this unit.</b> environmental controls · risk "
            "reduction · economic incentives · environment controls · control "
            "of buildings · Continuous Emission Monitoring System (CEMS) · "
            "Leak Detection and Repair (LDAR) · Environmental Protection "
            "Agency (EPA) · Code of Federal Regulations (CFR) · feed stock · "
            "environment/envelope · Statistical Quality Control (SQC) · "
            "maintain/verify · maintenance technicians/mechanics, "
            "engineers/technicians")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch không đổi là −3: PDF trang "
            "205 mang số in 203, các trang in 203–206 liền nhau, và PDF trang "
            "209 / trang in 207 mở đầu Chủ đề 16 “Environmental Monitoring” của "
            "Joe Bingham. Đầu đề chạy là `ADVANCED CONTROL TOPICS – III` ở trang "
            "chẵn và `Chapter 15: Environmental` ở trang lẻ. Phần Điểm nổi bật "
            "của chủ đề có đúng bốn mục — Risk Reduction, Economic Incentives, "
            "Building Controls và Environmental Control Issues — không có mục "
            "Summary, dù 15.6 là Tài liệu tham khảo. Mở đầu 15.4 in `environment "
            "controls` (không phải `environmental controls`) và `control of "
            "buildings`; giữ nguyên cách diễn đạt này. Các cụm trong dấu nháy "
            "được giữ nguyên: `“carrot and stick”`, `“carrots”`, `“stick”`, "
            "`“given”`, `“clean”`, `“Sick Building Syndrome”`, `“air tight”`, "
            "`“clean environments”` và `“chase”`. Giữ nguyên từ viết tắt và "
            "cách viết đầy đủ: `Continuous Emission Monitoring System (CEMS)`, "
            "`Leak Detection and Repair (LDAR)`, `Environmental Protection "
            "Agency (EPA)`, `Code of Federal Regulations (CFR)` và `Statistical "
            "Quality Control (SQC)`. `feed stock` viết thành hai từ; giữ `you "
            "cannot control what you cannot measure`, `halving of the standard "
            "deviation`, `environment/envelope`, `maintain/verify` và "
            "`maintenance technicians/mechanics, engineers/technicians`. Câu "
            "tham chiếu trong 15.3 viết `Figure 15-1` mà không có dấu chấm "
            "cuối câu; giữ nguyên. Dấu câu tài liệu tham khảo giữ y hệt: "
            "`Sherman, R.E., ed.`, `Pevoto, L.F. &amp; Converse, J.G.` với dấu "
            "&amp; chữ cái, `ISA Transactions Vol. 30, No. 1 (First Quarter, "
            "1991)` và `ISA SP71 Series of Standards`. Tiểu sử giữ `ICE-Pros, "
            "Inc. an independent...` không có dấu phẩy sau `Inc.`, cùng với "
            "`process analyzer systems, fieldbus, and oil sands automation`, "
            "`since 1990`, `ISA’s Practical Guides for Measurement and Control "
            "Series`, `Instrument Engineer’s Handbook` và `jointly published by "
            "ISA and CRC Press`. Chú thích hình in với dấu hai chấm, bản dịch "
            "dùng dấu chấm giữa và không có dòng ghi nguồn. Mọi dấu &amp; trong "
            "HTML đều là `&amp;`. Không có ký tự CJK, không có từ cấm tiếng Tây "
            "Ban Nha và không có dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is unchanged at −3: PDF p.205 carries "
        "printed p.203, printed pp.203–206 are continuous, and PDF p.209 / "
        "printed p.207 begins Topic 16 “Environmental Monitoring” by Joe "
        "Bingham. The running heads are `ADVANCED CONTROL TOPICS – III` on even "
        "pages and `Chapter 15: Environmental` on odd pages. The Topic "
        "Highlights contain exactly four items — Risk Reduction, Economic "
        "Incentives, Building Controls and Environmental Control Issues — with "
        "no Summary item, although 15.6 is References. The 15.4 opener prints "
        "`environment controls` (not `environmental controls`) and `control of "
        "buildings`; retain that wording. The printed quoted terms keep their "
        "marks: `“carrot and stick”`, `“carrots”`, `“stick”`, `“given”`, "
        "`“clean”`, `“Sick Building Syndrome”`, `“air tight”`, "
        "`“clean environments”` and `“chase”`. Acronyms and exact expansions "
        "are retained: `Continuous Emission Monitoring System (CEMS)`, `Leak "
        "Detection and Repair (LDAR)`, `Environmental Protection Agency "
        "(EPA)`, `Code of Federal Regulations (CFR)` and `Statistical Quality "
        "Control (SQC)`. `feed stock` is two words; keep `you cannot control "
        "what you cannot measure`, `halving of the standard deviation`, "
        "`environment/envelope`, `maintain/verify` and `maintenance "
        "technicians/mechanics, engineers/technicians`. The cross-reference in "
        "15.3 reads `Figure 15-1` without a terminal period in that sentence; "
        "keep the printed wording. Reference punctuation is kept exactly: "
        "`Sherman, R.E., ed.`, `Pevoto, L.F. &amp; Converse, J.G.` with a literal "
        "ampersand, `ISA Transactions Vol. 30, No. 1 (First Quarter, 1991)` and "
        "`ISA SP71 Series of Standards`. The bio keeps `ICE-Pros, Inc. an "
        "independent...` with no comma after `Inc.`, along with `process "
        "analyzer systems, fieldbus, and oil sands automation`, `since 1990`, "
        "`ISA’s Practical Guides for Measurement and Control Series`, "
        "`Instrument Engineer’s Handbook` and `jointly published by ISA and "
        "CRC Press`. Figure captions are printed with a colon and use a middle "
        "dot here; there is no courtesy credit. Every literal ampersand is "
        "escaped as `&amp;`. There are no CJK characters, no Spanish guard hits "
        "and no Vietnamese leakage into the English prose."
    )


def body_vi():
    b = [h2("15 — " + TITLE_VI, "15 — " + TITLE_EN)]
    b.append(h3("Chủ đề 15 — Môi trường", "Topic 15 — Environmental"))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Giảm thiểu rủi ro",
        "Khuyến khích kinh tế",
        "Điều khiển tòa nhà",
        "Các vấn đề về kiểm soát môi trường",
    ]))

    b.append(h4("15.1 Giới thiệu", "15.1 Introduction"))
    b.append(p("Các hệ thống kiểm soát môi trường được lắp đặt vì nhiều lý do "
               "và động lực khác nhau. Chúng giống như cách tiếp cận truyền "
               "thống “carrot and stick” (cà rốt và cây gậy) nhằm thay đổi "
               "hành vi. Có thể có những phần thưởng đáng kể (carrots) nhờ các "
               "hệ thống kiểm soát môi trường, nhưng cũng có thể có những hình "
               "phạt đáng kể (sticks) do việc triển khai kém các hệ thống kiểm "
               "soát môi trường."))

    b.append(h4("15.2 Giảm thiểu rủi ro", "15.2 Risk Reduction"))
    b.append(p("Kiểm soát môi trường là một cách hạn chế trách nhiệm pháp lý và "
               "các hình phạt như tiền phạt và, có thể, việc bỏ tù. Giám sát "
               "môi trường như Continuous Emission Monitoring System (CEMS) "
               "— Hệ thống giám sát phát thải liên tục — và các hệ thống môi "
               "trường khác dùng để giám sát phát thải được kiểm soát và phát "
               "thải thoát ra ngoài từ một cơ sở là cách phổ biến nhất để đảm "
               "bảo cơ sở tuân thủ các giấy phép vận hành và quy định liên "
               "quan. Tại Hoa Kỳ, trách nhiệm của Environmental Protection "
               "Agency (EPA) — Cơ quan Bảo vệ Môi trường — là ban hành, thông "
               "qua Code of Federal Regulations (CFR) — Bộ luật Quy định "
               "Liên bang — thích hợp, các quy tắc và quy định về giới hạn "
               "chấp nhận được và phương pháp đo lường cho nhiều chất được coi "
               "là có hại cho môi trường. Trong nhiều trường hợp, các giới hạn "
               "vận hành này là một phần của giấy phép vận hành cơ sở, nghĩa là "
               "việc thiếu tuân thủ các quy định nêu trong giấy phép có thể "
               "dẫn đến đóng cửa tạm thời hoặc vĩnh viễn cơ sở."))
    b.append(p("Các chương trình Leak Detection and Repair (LDAR) — Phát hiện "
               "và Sửa chữa Rò rỉ — là một công cụ khác được pháp luật quy định "
               "nhằm giảm thiểu phát thải thoát ra ngoài từ một cơ sở. Chương "
               "trình này không chỉ là một “stick” vì nó đi kèm với “carrot” "
               "là nếu một cơ sở liên tục chứng minh mức phát thải thoát ra "
               "ngoài thấp, tần suất giám sát các điểm rò rỉ tiềm ẩn có thể "
               "được giảm bớt. Một hồ sơ môi trường liên tục “clean” không chỉ "
               "làm giảm khả năng của “stick,” mà nó còn là “carrot” đầu "
               "tiên trong nhiều “carrots.” Cộng đồng rộng lớn hơn nơi một "
               "công ty hoạt động ghi nhận các nỗ lực môi trường như của một "
               "công dân doanh nghiệp tốt, tạo giá trị cho một khu vực thông "
               "qua các cơ hội việc làm với tác động phụ tiêu cực không đáng "
               "kể."))

    b.append(h4("15.3 Khuyến khích kinh tế", "15.3 Economic Incentives"))
    b.append(p("Nhiều công ty đã nhận thấy rằng bằng cách theo dõi và giảm "
               "thiểu tổn thất của họ ra môi trường của nhiều chất, bao gồm cả "
               "sản phẩm mong muốn của họ, họ có thể cải thiện hoạt động của "
               "cơ sở. Rõ ràng, mỗi đơn vị sản phẩm không bị thất thoát ra môi "
               "trường sẽ làm tăng doanh thu, vì giờ nó đang được bán như sản "
               "phẩm. Ngoài ra, các cơ sở đang nhận thấy rằng bằng cách cô đặc "
               "dòng thải của mình, có thể bán phần cô đặc thu được như một "
               "sản phẩm chuyên dụng hoặc, thay vào đó, như một feed stock "
               "(nguyên liệu đầu vào) cho một cơ sở lân cận để chuyển đổi thành "
               "sản phẩm có giá trị cao hơn của chính họ."))
    b.append(p("Tính kinh tế, hay tính khả thi, của mỗi dự án thu hồi chỉ có "
               "thể được xác định tại chỗ. Tuy nhiên, điều “given” là đúng "
               "như câu you cannot control what you cannot measure (bạn không "
               "thể kiểm soát những gì bạn không thể đo lường), nên việc đo "
               "lường và kiểm soát đúng đắn quá trình, và đặc biệt là các "
               "thành phần đáng quan tâm của dòng chảy, là rất quan trọng. May "
               "mắn là công nghệ phân tích đang được phát triển và ngày càng "
               "sẵn có tiếp tục cải thiện về độ tin cậy, khả năng lặp lại, độ "
               "nhạy và độ chính xác."))
    b.append(p("Điều được chấp nhận rộng rãi và đã được chứng minh là việc "
               "chuyển một vòng quá trình từ điều khiển hở sang điều khiển vòng "
               "kín dẫn đến halving of the standard deviation (giảm một nửa độ "
               "lệch chuẩn) của hệ thống. Điều này được minh họa trong Figure "
               "15-1, cho thấy cách một quá trình sẽ tiếp tục có cùng số lần "
               "xảy ra sự cố khi vượt quá giới hạn vận hành, nhưng vì độ lệch "
               "chuẩn nhỏ hơn nên có thể chuyển giá trị trung bình — đại diện "
               "cho điểm đặt của quá trình — đến gần hơn giới hạn đó."))
    b.append(fig(1, F.fig_f1501()))

    b.append(h4("15.4 Điều khiển tòa nhà", "15.4 Building Controls"))
    b.append(p("Một thành phần thường bị bỏ qua của environment controls "
               "(kiểm soát môi trường) là control of buildings (việc điều khiển "
               "các tòa nhà) nơi nhân viên làm việc và, trong nhiều trường hợp, "
               "nơi các quá trình được bố trí."))
    b.append(p("Đối với nhân viên, điều quan trọng là duy trì một môi trường "
               "thoải mái với phạm vi nhiệt độ và không khí tươi hạn chế. "
               "“Sick Building Syndrome” (Hội chứng tòa nhà ốm) từng là vấn đề "
               "định kỳ trong quá khứ bởi—trong nỗ lực đạt hiệu quả năng lượng, "
               "bao gồm việc đảm bảo tòa nhà “air tight” (kín khí)—một số cơ "
               "sở được xây dựng mà không có đủ không khí tươi được trao đổi "
               "để ngăn ngừa sự tích tụ của các khí, chẳng hạn như carbon "
               "dioxide và hơi bay ra từ chính các thành phần của tòa nhà. "
               "Điều này khiến người ta bị đau đầu và các triệu chứng khác ảnh "
               "hưởng tiêu cực đến khả năng làm việc của họ."))
    b.append(p("Điều khiển tòa nhà cũng đang đảm một vai trò quan trọng hơn "
               "trong các ngành công nghiệp, đặc biệt là ngành dược phẩm và "
               "điện tử. Cả hai loại cơ sở đều có yêu cầu về “clean "
               "environments” (môi trường sạch) và, trong trường hợp cơ sở "
               "dược phẩm, nhiệt độ phải được duy trì trong một phạm vi hạn "
               "chế. Điện tử, đương nhiên, cũng yêu cầu duy trì độ ẩm của tòa "
               "nhà, cũng như một phương tiện để kiểm soát tĩnh điện."))
    b.append(p("Vì lý do này, nhiều cơ sở hiện có các hệ thống điều khiển dành "
               "riêng cho việc duy trì environment/envelope (môi trường/vỏ "
               "bọc) của tòa nhà, tương đương với các hệ thống dùng cho tự "
               "động hóa nhà máy, thường dùng chung các thành phần được dùng "
               "để điều khiển chính cơ sở vận hành."))

    b.append(h4("15.5 Các vấn đề về kiểm soát môi trường",
                "15.5 Environmental Control Issues"))
    b.append(p("Kiểm soát môi trường có nhiều điểm chung với các hệ thống điều "
               "khiển và thành phần khác của một cơ sở. Bên cạnh đó, nhiều máy "
               "phân tích dùng để phát hiện các thành phần môi trường cần được "
               "bảo trì định kỳ để bổ sung vật tư tiêu hao và maintain/verify "
               "(duy trì/kiểm chứng) độ chính xác của các phép đo mà pháp luật "
               "yêu cầu ở chúng."))

    b.append(h4("15.5.1 Độ chính xác", "15.5.1 Accuracy"))
    b.append(p("Trong hầu hết các hệ thống điều khiển, khả năng lặp lại quan "
               "trọng hơn độ chính xác. Tuy nhiên, trong trường hợp giám sát "
               "môi trường, độ chính xác cũng quan trọng. Độ chính xác của các "
               "hệ thống môi trường, được kiểm chứng bằng hiệu chuẩn và/hoặc "
               "đối chiếu với chuẩn, phải bao gồm toàn bộ hệ thống từ đầu dò "
               "lấy mẫu đến tín hiệu, như tín hiệu được hệ thống điều khiển "
               "tiếp nhận."))
    b.append(p("Một quy trình Statistical Quality Control (SQC) — Kiểm soát "
               "chất lượng thống kê — nên được dùng để giám sát mọi thay đổi, "
               "trong đó việc đưa mỗi mẫu khí chuẩn vào và việc thay đổi hệ số "
               "hiệu chuẩn của hệ thống chỉ được thực hiện khi sự thay đổi đó "
               "có ý nghĩa thống kê và lý do của sự thay đổi đã được xác định "
               "và giải quyết. Làm ngược lại sẽ khiến hệ thống tiếp tục "
               "“chase” (đuổi theo) khí hiệu chuẩn và hoàn toàn không cải "
               "thiện độ chính xác của hệ thống."))

    b.append(h4("15.5.2 Bảo trì", "15.5.2 Maintenance"))
    b.append(p("Mọi thiết bị và ứng dụng phần mềm đều cần bảo trì; các hệ "
               "thống môi trường cũng không ngoại lệ. Nếu không bảo trì, thiết "
               "bị sẽ xuống cấp và ngừng hoạt động. Vì tính chuyên biệt của "
               "thiết bị dùng để đo lường môi trường, đặc biệt là máy phân "
               "tích, cách hiệu quả nhất để đảm bảo tín hiệu tiếp tục đáng "
               "tin cậy là có một đội ngũ hỗ trợ chuyên trách. Đội ngũ này nên "
               "gồm maintenance technicians/mechanics, engineers/technicians "
               "(kỹ thuật viên bảo trì/thợ cơ khí, kỹ sư/kỹ thuật viên) và các "
               "nhà hóa học cùng làm việc để giữ hệ thống vận hành đúng như "
               "thiết kế. Một hệ thống được bảo trì kém là một trách nhiệm tài "
               "chính đối với một công ty, vì nó tốn tiền để lắp đặt mà không "
               "mang lại lợi ích dùng để bù đắp chi phí đó."))

    b.append(h4("15.6 Tài liệu tham khảo", "15.6 References"))
    b.append(refs(REFERENCES))

    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("Ian Verhappen là một Fellow của ISA và là Giám đốc tại "
               "ICE-Pros, Inc. an independent instrument and control engineering "
               "consulting firm specializing in process analyzer systems, "
               "fieldbus, and oil sands automation — một công ty tư vấn kỹ "
               "thuật dụng cụ và điều khiển độc lập chuyên về hệ thống máy phân "
               "tích quá trình, fieldbus và tự động hóa cát dầu."))
    b.append(p("Ông từng là giám đốc Phân ban Phân tích của ISA và là biên tập "
               "viên của bản tin của phân ban này since 1990 (từ năm 1990). Ông "
               "cũng đã đóng góp cho tập Analytical Instrumentation của "
               "ISA’s Practical Guides for Measurement and Control Series, cũng "
               "như các phiên bản mới nhất của Instrument Engineer’s Handbook, "
               "jointly published by ISA and CRC Press (do ISA và CRC Press "
               "đồng xuất bản)."))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("15 — " + TITLE_EN)]
    b.append(h3("Topic 15 — Environmental"))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Risk Reduction",
        "Economic Incentives",
        "Building Controls",
        "Environmental Control Issues",
    ]))

    b.append(h4("15.1 Introduction", "15.1 Introduction"))
    b.append(p("Environmental controls are installed for a variety of reasons "
               "and incentives. They are like the traditional “carrot and "
               "stick” approach to modify behavior. There are significant "
               "rewards (carrots) possible as a result of environmental "
               "controls, but there are also significant penalties (sticks) "
               "that can result from poor implementation of environmental "
               "controls."))

    b.append(h4("15.2 Risk Reduction", "15.2 Risk Reduction"))
    b.append(p("Environmental controls are one way of limiting liability and "
               "penalties such as fines and, potentially, incarceration. "
               "Environmental monitoring such as a Continuous Emission "
               "Monitoring System (CEMS) and other environmental systems for "
               "monitoring controlled and fugitive emissions from a facility "
               "are the most common way of ensuring a facility is in "
               "compliance with the associated operating licenses and "
               "regulations. In the United States, it is the responsibility of "
               "the Environmental Protection Agency (EPA) to mandate, through "
               "the appropriate Code of Federal Regulations (CFR), the rules "
               "and regulations regarding acceptable limits and measurement "
               "methods for a variety of substances considered harmful to the "
               "environment. In many cases, these operating limits form part "
               "of the license to operate a facility, meaning it is possible "
               "that lack of compliance with the regulations stipulated in "
               "the license can result in the temporary or permanent closure "
               "of a facility."))
    b.append(p("Leak Detection and Repair (LDAR) programs are another "
               "legislated tool used to minimize fugitive emissions from a "
               "facility. This program is not just a “stick” since it comes "
               "with the “carrot” that, if a facility consistently demonstrates "
               "low levels of fugitive emissions, the frequency at which the "
               "potential leak points need to be monitored can be reduced. A "
               "consistently “clean” environmental record not only reduces the "
               "potential of the “stick,” but it is also the first of many "
               "“carrots.” The broader community in which a company operates "
               "recognizes environmental efforts as those of a good corporate "
               "citizen adding value to a region through employment "
               "opportunities with negligible negative side effects."))

    b.append(h4("15.3 Economic Incentives", "15.3 Economic Incentives"))
    b.append(p("Many companies have found that by tracking and minimizing "
               "their losses to the environment of a variety of substances, "
               "including their desired product, they are able to improve the "
               "operation of their facility. Obviously, every unit of product "
               "not lost to the environment results in increased revenue, "
               "because it is now being sold as product. In addition, "
               "facilities are finding that, by concentrating their effluent "
               "stream, it is possible to sell the resulting concentrate as a "
               "specialty product or, alternately, as a feed stock to a nearby "
               "facility to convert to a higher value product of their own."))
    b.append(p("The economics, or feasibility, of each recovery project can "
               "only be determined locally. However, what is “given” is that "
               "you cannot control what you cannot measure, so proper "
               "measurement and control of the process, and especially the "
               "stream constituents of interest, is critical. Fortunately, "
               "the analytical technology that is under development and "
               "becoming available continues to improve in reliability, "
               "repeatability, sensitivity, and accuracy."))
    b.append(p("What is commonly accepted and has been demonstrated is that "
               "converting a process loop from open to closed loop control "
               "results in a halving of the standard deviation of the system. "
               "This is demonstrated in Figure 15-1 that shows how a process "
               "will continue to have the same number of incidents when it "
               "will exceed the operating constraint but because the standard "
               "deviation is less, it is possible to move the mean, "
               "representing the process setpoint closer to that limit."))
    b.append(fig(1, F.fig_f1501()))

    b.append(h4("15.4 Building Controls", "15.4 Building Controls"))
    b.append(p("An often overlooked component of environment controls is the "
               "control of buildings in which workers and, in many cases, "
               "processes are housed."))
    b.append(p("In the case of workers, it is important to maintain a "
               "comfortable environment with a limited range of temperature "
               "and fresh air. “Sick Building Syndrome” was a periodic problem "
               "in the past because—in the quest for energy efficiency that "
               "included ensuring a building was “air tight”—a number of "
               "facilities were built that did not have enough fresh air being "
               "exchanged to prevent the concentration of gases, such as "
               "carbon dioxide and vapors from the building components "
               "themselves. This resulted in people having headaches and "
               "other symptoms that negatively impacted their ability to "
               "work."))
    b.append(p("Building controls are also taking on a more important role in "
               "industries as well, especially in the pharmaceutical and "
               "electronics industries. Both types of facilities have "
               "requirements for “clean environments” and, in the case of "
               "pharmaceutical facilities, the temperature must be maintained "
               "within a limited range. Electronics, of course, also require "
               "maintenance of building humidity, as well as a means to "
               "control static electricity."))
    b.append(p("For this reason, many facilities now have control systems "
               "dedicated to maintenance of the building environment/envelope "
               "that are comparable to the ones used for plant automation, "
               "often sharing the same components used to control the "
               "operating facility itself."))

    b.append(h4("15.5 Environmental Control Issues",
                "15.5 Environmental Control Issues"))
    b.append(p("Environmental controls share many commonalities with other "
               "control systems and components of a facility. In addition, "
               "many analyzers used for detecting environmental constituents "
               "require regular maintenance to replenish consumables and "
               "maintain/verify the accuracy of measurements required of them "
               "by legislation."))

    b.append(h4("15.5.1 Accuracy", "15.5.1 Accuracy"))
    b.append(p("In most control systems, repeatability is more important than "
               "accuracy. However, in the case of environmental monitoring, "
               "accuracy is also important. Accuracy of environmental systems, "
               "as verified by calibration and/or reference checking, must "
               "include the entire system from sample probe through to the "
               "signal, as received by the control system."))
    b.append(p("A Statistical Quality Control (SQC) process should be used to "
               "monitor any change, with the introduction of each reference "
               "gas sample and a change to the system’s calibration factor "
               "made only when it is statistically significant and the reason "
               "for the change has been identified and resolved. Doing "
               "otherwise will result in the system continuing to “chase” the "
               "calibration gas and will not improve system accuracy at all."))

    b.append(h4("15.5.2 Maintenance", "15.5.2 Maintenance"))
    b.append(p("All equipment and software applications require maintenance; "
               "environmental systems are no different. Without maintenance, "
               "the equipment will deteriorate and cease to function. Because "
               "of the specialized nature of the equipment used for "
               "environmental measurement, especially analyzers, the most "
               "effective way of ensuring continued reliable signals is to "
               "have a dedicated support team in place. This team should be "
               "made up of maintenance technicians/mechanics, "
               "engineers/technicians, and chemists working together to keep "
               "systems operating as they should. A poorly maintained system "
               "is a liability to a company, since it costs money to install "
               "and does not provide the benefit used to offset this cost."))

    b.append(h4("15.6 References", "15.6 References"))
    b.append(refs(REFERENCES))

    b.append(h4("About the Author", "About the Author"))
    b.append(p("Ian Verhappen is an ISA Fellow and Director at ICE-Pros, Inc. "
               "an independent instrument and control engineering consulting "
               "firm specializing in process analyzer systems, fieldbus, and "
               "oil sands automation."))
    b.append(p("He is a past ISA Analysis Division director and has been "
               "editor of the division newsletter since 1990. He has also "
               "contributed to the Analytical Instrumentation volume of "
               "ISA’s Practical Guides for Measurement and Control Series, as "
               "well as the most recent editions of the Instrument Engineer’s "
               "Handbook, jointly published by ISA and CRC Press."))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — "
               "The Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
