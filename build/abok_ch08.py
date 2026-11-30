# -*- coding: utf-8 -*-
"""ABOK Unit 8 — Topic 8, Discrete Input & Output Devices and General
Manufacturing Measurements.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 109-121
(printed pp. 103-115). Four figures, one numbered equation with three
definition lines, twelve references and the author bio are reproduced in
EN and VI. No tables.
"""
from abok_common import h2, h3, h4, p, ul, note, refs, eq, fig
import abokfig08 as F

PAGES_SRC = 13
BYLINE = "Kenneth C. Crater · ISA, 2006 (2nd ed.)"
TITLE_EN = "Discrete input/output devices and general manufacturing measurements"
TITLE_VI = "Thiết bị vào/ra rời rạc và đo lường sản xuất nói chung"

E1 = "F = PA"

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
    "Liptak, Bela G., Editor-in-Chief. <i>Instrument Engineer’s Handbook: "
    "Volume 1 - Process Measurement and Analysis</i>. Fourth Edition. CRC Press "
    "and ISA, 2003.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<b>Thuật ngữ chính của đơn vị.</b> I/O rời rạc · cơ cấu chấp hành · "
                "van điện từ · năng lượng chất lỏng · proportionate control valves · "
                "đầu ra open-collector · sourcing/sinking · triac · mạng snubber · "
                "công tắc hành trình · bộ mã hóa · cảm biến từ giảo · "
                "RFID (Radio Frequency IDentification) · thị giác máy · "
                "I/O từ xa và theo mạng")
    return ("<b>Key terms in this unit.</b> discrete I/O · actuation · solenoid valves · "
            "fluid power · proportionate control valves · open-collector outputs · "
            "sourcing/sinking · triacs · snubber networks · limit switches · encoders · "
            "magnetostrictive sensing · RFID (Radio Frequency IDentification) · "
            "machine vision · remote and networked I/O")


def _source_note(lang):
    if lang == "vi":
        return ("<b>Đặc điểm của nguyên bản.</b> PDF trang 109 mang số in 103, nên từ "
                "Chủ đề 8 trở đi trang in = trang PDF − 6 (Chủ đề 7 vẫn dùng − 8); "
                "các trang in 101 và 102 không có trong sách, trang in 116 cũng thiếu, "
                "vì đơn vị này kết thúc tại PDF trang 121 / trang in 115, còn PDF "
                "trang 122 mang số in 117 và mở đầu Chủ đề 9. Đầu đề chạy là "
                "`BASIC DISCRETE, SEQUENCING, AND MANUFACTURING CONTROL – II`. "
                "Danh sách cơ cấu chấp hành giữ nguyên sự không nhất quán về dấu cách "
                "sau ký tự đầu dòng in: `▪ Fluid power devices` có dấu cách, nhưng "
                "`▪DC motors` và `▪Servo motors` thì không. Giữ nguyên "
                "`0.5 cu. in. (8 cc)`, `0 to ±10 VDC`, `24 VDC`, `120 VAC`, "
                "`60 Hz (or 50 Hz)`, `16, or even 32 outputs`, "
                "`proportionate control valves`, `piezoconstrictive devices`, "
                "`voicecoil actuators`, `lead screw`, cùng cả `back EMF` lẫn "
                "`back-EMF`. Cũng giữ `“is the part upside down?”`, dấu ngoặc kép "
                "cong trong `”tag”` (RFID), `potentially-damaging`, "
                "`voltage limiting devices`, `metal-oxide varistors (MOVs)`, "
                "`optoisolation`, `RS-232`, `RFID (Radio Frequency IDentification)` "
                "và `Data Matrix code`. Hình 8-2 và 8-3 giữ nhãn tiếng Anh in trên "
                "hình `+24 V.D.C.`, `LOAD (E.G., SOLENOID VALVE)`, "
                "`R-C SNUBBER NETWORK` và `LEAKAGE PATH`, kèm tín nhận của "
                "Clippard Instrument Laboratory, Inc. và Omron Electronics LLC. "
                "Phương trình 8-1 giữ cách in `F = PA` với ba dòng định nghĩa. Dấu "
                "câu tài liệu tham khảo được giữ nguyên, kể cả `IEC 61131 –`, "
                "`Ed. 2.0 en:2003`, `Ed. 1.0 b:2000`, `IEC/TR` và dấu gạch ngang "
                "thường trong `Volume 1 - Process Measurement and Analysis`; nhan "
                "đề sách và các phần vẫn in nghiêng. Tiểu sử giữ `Kenneth C. Crater`, "
                "`Control Technology Corp.`, `Hopkinton, Mass.`, `Modbus-IDA`, "
                "`Industrial Computing Society` và sáu bằng sáng chế.")
    return ("<b>Source quirks.</b> PDF p. 109 carries printed p. 103, so from Topic 8 "
            "onward printed page = PDF page − 6 (Topic 7 used − 8); printed pp. 101 "
            "and 102 are absent, and printed p. 116 is also absent, so this unit ends "
            "at PDF p. 121 / printed p. 115, with PDF p. 122 carrying printed p. 117 "
            "and beginning Topic 9. The running head is `BASIC DISCRETE, SEQUENCING, "
            "AND MANUFACTURING CONTROL – II`. The actuation list keeps the printed "
            "bullet-spacing inconsistency: `▪ Fluid power devices` has a space after "
            "the glyph, while `▪DC motors` and `▪Servo motors` do not. Retained as "
            "printed: `0.5 cu. in. (8 cc)`, `0 to ±10 VDC`, `24 VDC`, `120 VAC`, "
            "`60 Hz (or 50 Hz)`, `16, or even 32 outputs`, "
            "`proportionate control valves`, `piezoconstrictive devices`, "
            "`voicecoil actuators`, `lead screw`, and both `back EMF` and "
            "`back-EMF`. Also kept: `“is the part upside down?”`, the curly quote in "
            "`”tag”` (RFID), `potentially-damaging`, `voltage limiting devices`, "
            "`metal-oxide varistors (MOVs)`, `optoisolation`, `RS-232`, "
            "`RFID (Radio Frequency IDentification)` and `Data Matrix code`. Figures "
            "8-2 and 8-3 retain their printed English labels `+24 V.D.C.`, "
            "`LOAD (E.G., SOLENOID VALVE)`, `R-C SNUBBER NETWORK` and `LEAKAGE PATH`, "
            "with credits to Clippard Instrument Laboratory, Inc. and Omron "
            "Electronics LLC. Equation 8-1 keeps the printing `F = PA` with its "
            "three definition lines. Reference punctuation is kept exactly, "
            "including `IEC 61131 –`, `Ed. 2.0 en:2003`, `Ed. 1.0 b:2000`, "
            "`IEC/TR` and the plain hyphen in `Volume 1 - Process Measurement and "
            "Analysis`; the book and part titles remain italic. The bio keeps "
            "`Kenneth C. Crater`, `Control Technology Corp.`, `Hopkinton, Mass.`, "
            "`Modbus-IDA`, `Industrial Computing Society` and the six patents.")


def body_vi():
    b = [h2("8 — " + TITLE_VI, "8 — " + TITLE_EN)]
    b.append(h3("Chủ đề 8 — Thiết bị vào/ra rời rạc và đo lường sản xuất nói chung",
                "Topic 8 — Discrete Input &amp; Output Devices and General "
                "Manufacturing Measurements"))
    b.append(p("<i>Tác giả: Kenneth C. Crater.</i>"))
    b.append(p("<b>Điểm nổi bật của chủ đề:</b>"))
    b.append(ul([
        "Công nghệ chấp hành và điều khiển chúng",
        "Công nghệ cảm biến và kỹ thuật giao tiếp",
        "I/O từ xa và theo mạng",
    ]))

    b.append(h4("8.1 Giới thiệu", "8.1 Introduction"))
    b.append(p("Theo lịch sử, thực hành điều khiển rời rạc phát triển rất khác với "
               "điều khiển quá trình liên tục, với rất ít điểm chung về công nghệ và "
               "nguyên lý áp dụng. Những máy sản xuất rời rạc sớm nhất là các cơ cấu "
               "hoàn toàn cơ khí, khai thác sức nước qua những kết hợp khéo léo của "
               "trục truyền động, cam và đòn bẩy để thực hiện các mục tiêu tự động "
               "hóa ngày càng phức tạp."))
    b.append(p("Sự xuất hiện của động cơ điện ban đầu gây ra rất ít thay đổi, vì điều "
               "khiển cơ khí vẫn là chuẩn phổ biến. Các hệ thống lắp ráp và chế tạo "
               "có mức độ tự động hóa cao thường dựa trên một trục cam trung tâm do "
               "động cơ dẫn động, với toàn bộ trình tự của hệ thống được xác định "
               "bằng một vòng quay duy nhất của trục cam. Mọi chuyển động đều do các "
               "cam trên trục này dẫn động, với các thùy cam kích hoạt hoạt động vào "
               "thời điểm thích hợp."))

    b.append(h4("8.1.1 Tách chức năng điều khiển", "8.1.1 Separating the Control Function"))
    b.append(p("Sự tách biệt thực sự đầu tiên giữa điều khiển và chấp hành xuất hiện "
               "khi rơ le cơ–điện được dùng ngày càng rộng rãi, đặc biệt trong ngành "
               "ô tô. Điều này cuối cùng dẫn đến các cấu hình điều khiển phức tạp của "
               "những rơ le được sắp xếp để tạo ra các chốt (latch) và hàm tổ hợp, tạo "
               "chuyển động thông qua các van thủy lực hoặc khí nén dẫn động bằng điện "
               "(van điều khiển bằng điện từ, hay đơn giản là van điện từ)."))
    b.append(p("Trong thế giới mới này của điều khiển và chấp hành tách riêng, một số "
               "chức năng thực ra đã bị mất. Các công nghệ chấp hành còn thô sơ và "
               "đơn giản: xi lanh khí nén và thủy lực khi van điện từ tương ứng được "
               "kích hoạt sẽ chỉ dãn ra một cách thụ động đến giới hạn hành trình do "
               "một điểm dừng cơ khí xác định. Tốc độ di chuyển của các cơ cấu chấp "
               "hành này có thể được kiểm soát ở một mức độ nhất định bằng cách lắp "
               "van tiết lưu hoặc bộ điều chỉnh áp suất trong đường cấp khí hoặc chất "
               "lỏng, và các bộ này có thể chỉnh tay."))
    b.append(p("Nhưng khả năng kiểm soát chặt chẽ gia tốc và giảm tốc trong suốt hành "
               "trình, vốn đã đạt được bởi những người lành nghề với công nghệ cam, "
               "đã bị mất và chỉ được khôi phục khi có các công nghệ chấp hành mới."))
    b.append(p("Bắt đầu từ đầu những năm 1980 ở một số ngành, sự tinh vi hơn nữa của "
               "chấp hành và điều khiển ngày càng trở nên cần thiết. Thúc đẩy bởi nhu "
               "cầu tự động hóa hơn do chi phí lao động tăng, cũng như yêu cầu ngày "
               "càng cao của người tiêu dùng về nhiều lựa chọn sản phẩm và tùy biến, "
               "những người làm tự động hóa được yêu cầu tạo ra các máy linh hoạt "
               "hơn. Thường thì các máy này phải có khả năng cấu hình mềm—tự động "
               "điều chỉnh dưới điều khiển điện tử để chế tạo sản phẩm hơi khác đi, "
               "hoặc sản phẩm có kích thước khác nhau."))
    b.append(p("Xu hướng này dẫn đến việc dùng các công nghệ chấp hành linh hoạt hơn, "
               "gồm động cơ servo, động cơ bước và thủy lực điều khiển servo. Cùng với "
               "những tiến bộ tương ứng trong điều khiển, các công nghệ này đã lấy lại "
               "khả năng kiểm soát chính xác chuyển động, đồng thời mang thêm lợi ích "
               "là tự động điều chỉnh dưới điều khiển phần mềm."))

    b.append(h4("8.1.2 Sự phát triển của công nghệ cảm biến",
                "8.1.2 Evolution in Sensing Technologies"))
    b.append(p("Một xu hướng song song đã ảnh hưởng mạnh mẽ đến công nghệ cảm biến "
               "dùng trong điều khiển rời rạc. Trong các hệ thống sớm, công tắc hành "
               "trình thường được dùng để cảm nhận điểm cuối hành trình của các "
               "chuyển động cơ khí do xi lanh khí nén đơn giản dẫn động. Thường thì "
               "các công tắc hành trình này được đưa trực tiếp vào sơ đồ điều khiển "
               "để kích hoạt chức năng tiếp theo trong trình tự."))
    b.append(p("Tuy nhiên, máy móc linh hoạt kéo theo yêu cầu cảm biến linh hoạt hơn. "
               "Trong nhiều trường hợp, việc chỉ cảm nhận khi cơ cấu chấp hành đạt "
               "một vị trí duy nhất không còn đủ; thay vào đó cần cảm nhận nhiều vị "
               "trí, hoặc liên tục cảm nhận vị trí tuyệt đối của cơ cấu chấp hành mọi "
               "lúc. Các thiết bị cảm biến như bộ mã hóa (encoder), chiết áp tuyến "
               "tính và cảm biến từ giảo bắt đầu được dùng rộng rãi hơn để đạt mục "
               "tiêu này."))
    b.append(p("Công nghệ cảm biến cũng được thúc đẩy bởi một xu hướng song song—xu "
               "hướng áp đặt yêu cầu chất lượng ngày càng cao, kèm theo nhu cầu đo và "
               "điều khiển mọi thông số liên quan đến việc chế tạo sản phẩm. Ngày nay, "
               "thiết bị sản xuất rời rạc thường đo nhiệt độ và áp suất thủy lực hoặc "
               "khí nén hiện có tại thời điểm chế tạo sản phẩm, cũng như thực hiện "
               "các phép đo kích thước quan trọng của sản phẩm trong quá trình hoặc "
               "sau khi hoàn thành. Dữ liệu này sau đó được dùng trong sơ đồ điều "
               "khiển để đạt mục tiêu chất lượng, hoặc được lưu làm bằng chứng về "
               "chất lượng sản phẩm."))
    b.append(p("Vì vậy, ở nơi trước đây đầu vào số (chỉ có thể cảm nhận trạng thái "
               "“bật” hoặc “tắt”) được dùng trong điều khiển rời rạc, thì giờ đầu vào "
               "tương đang được dùng ngày càng rộng rãi để cảm nhận nhiều biến số mà "
               "kỹ sư điều khiển quan tâm."))
    b.append(p("Phần còn lại của chủ đề này sẽ xem xét kỹ hơn các công nghệ và thiết "
               "bị đã nêu ở trên."))

    b.append(h4("8.2 Công nghệ chấp hành và điều khiển chúng",
                "8.2 Actuation Technologies and Their Control"))
    b.append(p("Các công nghệ chấp hành thường dùng hiện nay gồm những loại sau:"))
    b.append(ul([
        "▪ Fluid power devices",
        "▪ Pneumatic cylinders, rotary actuators, and air motors",
        "▪ Hydraulic cylinders and motors",
        "▪ Electrical motors",
        "▪DC motors",
        "▪ AC synchronous motors and variable frequency drives",
        "▪Servo motors",
        "▪ Stepping motors",
        "▪ There are also a number of specialty actuators in use, such as "
        "piezoconstrictive devices and voicecoil actuators, which will be described "
        "in passing.",
    ]))
    b.append(p("Việc lựa chọn công nghệ chấp hành thường do đặc điểm của từng công "
               "nghệ và mức độ phù hợp của các đặc điểm đó với nhu cầu và hoàn cảnh "
               "của ứng dụng quyết định. Ví dụ:"))
    b.append(p("Xi lanh khí nén có thể tạo chuyển động tuyến tính với lực tương đối "
               "lớn trong không gian nhỏ. Lượng lực đạt được do áp suất khí áp dụng "
               "nhân với diện tích piston của xi lanh, như trong Phương trình 8-1: "
               "Force Obtained from a Cylinder Actuator."))
    b.append(eq(E1, "8-1"))
    b.append(p("F = Lực tính bằng pound<br>P = Áp suất tác dụng tính bằng PSI<br>"
               "A = Diện tích xi lanh tính bằng inch vuông"))
    b.append(p("Với nguồn khí đầy đủ, tốc độ chấp hành cao cũng khả thi, khiến chấp "
               "hành khí nén phù hợp với nhiều hệ thống tự động hóa nhỏ, tốc độ cao; "
               "thực tế công nghệ này được dùng rộng rãi nhờ những ưu điểm của nó."))
    b.append(p("Tuy nhiên, trong các ứng dụng cần lực rất lớn, hai hạn chế của chấp "
               "hành khí nén trở nên rõ rệt. Thứ nhất là tính nén được vốn có của môi "
               "trường chấp hành, tức không khí. Điều này có nghĩa là luôn có ít nhất "
               "một chút đàn hồi trong hệ thống khí nén."))
    b.append(p("Hạn chế thứ hai là áp suất sẵn có để chấp hành. Vì lý do an toàn và "
               "thực tế, áp suất khí trong các hệ thống “khí xưởng” điển hình bị "
               "giới hạn khoảng 80 PSI (5,5 bar). Với một đường kính xi lanh nhất "
               "định, điều này đặt ra giới hạn trên cho lực có thể đạt được."))
    b.append(p("Với ứng dụng cần lực lớn hơn, người ta thường dùng hệ thống thủy lực "
               "với áp suất tới 5000 PSI (345 bar). Nhược điểm gồm chi phí, vì thường "
               "cần bơm thủy lực cục bộ, và sự rò rỉ không tránh khỏi của chất lỏng "
               "thủy lực, khiến không thể dùng công nghệ này trong môi trường sạch."))
    b.append(p("Khi chi phí công nghệ điều khiển liên quan giảm, chấp hành điện được "
               "dùng ngày càng nhiều, gồm động cơ servo và động cơ bước. Với bộ giảm "
               "tốc phù hợp, các thiết bị này có thể tạo ra lực rất lớn, dù lực đó "
               "thường ở dạng chuyển động quay. Để có chuyển động tuyến tính—vốn thường "
               "là yêu cầu trong hệ thống tự động—người ta thường dùng lead screw hoặc "
               "bộ truyền dây đai. Chi phí truyền động và điều khiển, cùng chi phí "
               "chuyển đổi từ quay sang tuyến tính, có thể là trở ngại đáng kể cho "
               "việc dùng chấp hành bằng động cơ điện, nhưng tính sạch sẽ và mức độ "
               "điều khiển có được thường là yếu tố quyết định."))

    b.append(h4("8.2.1 Điều khiển chấp hành năng lượng chất lỏng",
                "8.2.1 Control of Fluid Power Actuation"))
    b.append(p("Cách phổ biến nhất để giao tiếp các cơ cấu chấp hành năng lượng chất "
               "lỏng (thủy lực hoặc khí nén) với hệ thống điều khiển là dùng van điện "
               "từ. Đây là những van được kích hoạt bằng một cuộn điện từ—việc cấp "
               "điện cho một cuộn dây tạo ra từ trường, tác động lên một cơ cấu chấp "
               "hành bằng kim loại để chuyển đổi trạng thái van."))

    b.append(h4("8.2.2 Cấu hình của van điện từ", "8.2.2 Configurations of Solenoid Valves"))
    b.append(p("Van khí nén dùng cho điều khiển thường được phân loại thành van hai "
               "chiều, ba chiều hoặc bốn chiều. Van hai chiều có hai cổng để nối khí. "
               "Khi được kích hoạt, van tạo ra kết nối giữa hai cổng (giả thiết van "
               "được thiết kế “thường đóng”), cho phép dòng chảy xảy ra. Một van như "
               "vậy có thể dùng trong động cơ khí, ví dụ nơi dòng khí được cấp để làm "
               "động cơ quay và được ngắt để làm động cơ dừng."))
    b.append(p("Van ba chiều có ba cổng. Một trong số đó (cổng “tải”) được chuyển đổi "
               "giữa kết nối tới cổng “xả” và, khi được kích hoạt, cổng “cấp”. Những "
               "van này thường dùng để điều khiển xi lanh khí nén tác động đơn. Đây là "
               "loại xi lanh chỉ được dẫn động bằng khí nén theo một hướng và được "
               "trang bị lò xo để đưa về vị trí nghỉ. Nguồn khí nén được nối vào cổng "
               "cấp, còn xi lanh được nối vào cổng tải. Khi kích hoạt, hai cổng này "
               "được thông với nhau, cho khí nén chảy tới xi lanh, thắng lò xo và làm "
               "xi lanh dãn ra. Tuy nhiên, khi ngắt kích hoạt, áp suất sau piston của "
               "xi lanh phải được xả, nếu không xi lanh sẽ không thu về được. Điều này "
               "được thực hiện bằng cách để cổng xả của van hở ra khí quyển. Khi van "
               "trở về vị trí ngắt, cổng tải (nối với xi lanh có áp) lại được nối về "
               "cổng xả, cho phép áp suất xả ra khí quyển."))
    b.append(p("Van bốn chiều thường dùng để điều khiển xi lanh tác động kép—loại có "
               "kết nối khí nén ở cả hai phía piston. Van có hai cổng cho xả và cấp, "
               "cộng thêm hai cổng nối với hai đầu của xi lanh được điều khiển. Ở một "
               "vị trí, van nối một đầu xi lanh với áp suất cấp và đầu kia với cổng "
               "xả. Khi van chuyển đổi, các kết nối này được đảo ngược."))
    b.append(p("Van thủy lực hoạt động tương tự, chỉ khác là thay vì xả khí nén ra "
               "khí quyển, chất lỏng thủy lực đã giảm áp được đưa qua đường ống về "
               "bồn chứa."))
    b.append(p("Van điện từ cỡ nhỏ dành cho máy tự động nhỏ có thể rất nhỏ—chỉ "
               "0.5 cu. in. (8 cc)—và thường được lắp trên các bảng phân phối khí "
               "(air manifold) cấp khí chung cho các van mà không cần đường ống riêng. "
               "Một số nhà cung cấp cung cấp cụm van lắp trên bo mạch in, đơn giản hóa "
               "cả kết nối khí nén lẫn điện của thiết bị."))
    b.append(p("Khi cần lưu lượng khí hoặc chất lỏng lớn hơn mức các van nhỏ công suất "
               "thấp có thể đạt, có hai lựa chọn. Cách thứ nhất rõ ràng: dùng van lớn "
               "hơn, được chuyển đổi bằng cuộn điện từ công suất cao hơn, thường cần "
               "giao tiếp điện bổ sung để cung cấp dòng cần thiết. Cách khác là dùng "
               "van điều khiển (piloted valve)—van được kích hoạt bằng áp suất khí nén "
               "hoặc thủy lực—và dùng một van điện từ công suất thấp để cấp áp suất "
               "chấp hành cần thiết."))
    b.append(p("Giao tiếp điện với van điện từ phụ thuộc vào yêu cầu điện áp và dòng "
               "điện của nó. Dù van chạy AC (ví dụ 120 VAC) từng là chuẩn phổ biến, "
               "sự phổ biến gần như tuyệt đối của điều khiển điện tử đã khiến van "
               "24 VDC chiếm ưu thế, trong đó van điện áp thấp hơn cũng thường gặp "
               "trong một số dạng thiết bị. Dù sao, van điện từ thường được điều "
               "khiển qua các đầu ra số có công suất phù hợp trên bộ điều khiển logic "
               "lập trình được (PLC) hoặc hệ thống điều khiển khác (xem 8.2.6: Kỹ "
               "thuật giao tiếp đầu ra)."))

    b.append(h4("8.2.3 Van điều khiển tỉ lệ", "8.2.3 Proportionate Control Valves"))
    b.append(p("Trong các ứng dụng năng lượng chất lỏng cần kiểm soát chặt chẽ hơn "
               "đặc tính chuyển động, đôi khi người ta dùng proportionate control "
               "valves. Các van này về nguyên lý giống van điện từ thường như đã mô "
               "tả ở trên, nhưng được chế tạo và điều khiển sao cho có thể đạt các "
               "trạng thái trung gian giữa hai vị trí cực đoan của van. Có thể điều "
               "khiển van để cấp khí hoặc chất lỏng thủy lực chậm dần vào xi lanh, cho "
               "phép kiểm soát chuyển động nhịp nhàng hơn, tất cả dưới điều khiển điện "
               "tử. Khi dùng cùng cảm nhận vị trí trong một vòng phản hồi, cũng có thể "
               "đạt điều khiển vị trí chính xác."))
    b.append(fig(1, F.fig_f801()))
    b.append(p("Đôi khi proportionate control valves được trang bị điện tử điều "
               "khiển riêng và thường yêu cầu tín hiệu tương (ví dụ 0 to ±10 VDC) làm "
               "đầu vào điều khiển."))

    b.append(h4("8.2.4 Điều khiển chấp hành bằng điện",
                "8.2.4 Electrical Actuation Control"))
    b.append(p("Một số dạng chấp hành điện thường được áp dụng trong tự động hóa công "
               "nghiệp hiện nay, trong đó có, đương nhiên, các loại động cơ AC và DC "
               "khác nhau và, ngày càng nhiều, động cơ tuyến tính."))
    b.append(p("Động cơ cảm ứng AC là công nghệ động cơ thường dùng trong các ứng "
               "dụng không đòi hỏi cao. Chúng thường được điều khiển qua bộ khởi động "
               "động cơ (motor starter)—cụm con hệ thống thường gồm cơ chế đóng cắt và "
               "một dạng bảo vệ quá tải. Thường thì bộ khởi động được trang bị mạch— "
               "thường là điện trở hoặc cuộn cảm—giới hạn dòng khởi động ban đầu mà "
               "động cơ hút. Sau khi động cơ đã chạy, một công tắc bổ sung được kích "
               "hoạt để nối tắt bộ giới hạn, đưa bộ này ra khỏi mạch."))
    b.append(p("Do lượng năng lượng tiêu thụ của động cơ AC, chúng là trọng tâm của "
               "nhiều đổi mới và phát triển sản phẩm trong những năm gần đây, chi tiết "
               "có thể lấp đầy nhiều tập sách. Động cơ cảm ứng AC phổ thông vẫn có thể "
               "là “con ngựa thồ” của công nghiệp, nhưng tại nhiều ứng dụng nó đã nhường "
               "chỗ cho công nghệ tiên tiến hơn."))
    b.append(p("Một trong những xu hướng mạnh nhất là sử dụng rộng rãi hơn bộ truyền "
               "tần số thay đổi (VFD), thay vì dẫn động động cơ bằng dạng sóng AC không "
               "đổi 60 Hz (or 50 Hz), chúng dùng mạch điện tử để thay đổi tần số nguồn "
               "cấp cho động cơ, từ đó thay đổi tốc độ. Trong ứng dụng mà đầu ra cần "
               "của động cơ thay đổi nhiều và thường nhỏ hơn công suất định mức, VFD "
               "có thể mang lại tiết kiệm năng lượng đáng kể."))

    b.append(h4("8.2.5 Công nghệ động cơ DC", "8.2.5 DC Motor Technologies"))
    b.append(p("Tuy nhiên, với nhiều ứng dụng trong sản xuất rời rạc, thường cần "
               "động cơ nhỏ hơn nhiều, và đó thường là động cơ DC. Với chi phí công "
               "nghệ truyền động và năng lực tính toán giảm, động cơ bước và động cơ "
               "servo đang được dùng ngày càng rộng rãi. Động cơ được trình bày chi "
               "tiết hơn trong Chủ đề 10, Điều khiển động cơ và truyền động, trong "
               "cuốn sách này."))
    b.append(p("Những ưu điểm của các công nghệ này gồm khả năng định vị cơ cấu chấp "
               "hành nhanh và chính xác dưới điều khiển chương trình, khiến chúng lý "
               "tưởng cho robot và các ứng dụng mà tính linh hoạt là tối quan trọng. "
               "Ngay cả nhu cầu chuyển động tuyến tính—từ lâu là điểm yếu của động cơ "
               "vốn quay tự nhiên—cũng đã được giải quyết nhờ phát triển động cơ "
               "tuyến tính. Chúng thường được tạo theo mẫu động cơ bước, nhưng với "
               "stator kéo dài thành dạng tuyến tính."))
    b.append(p("Các dạng chấp hành điện tiên tiến và rất chuyên biệt khác được dùng "
               "trong các ngành cụ thể như vi điện tử, nơi có yêu cầu đặc biệt khắt "
               "khe. Đó là piezoconstrictive devices, khai thác những thay đổi kích "
               "thước cực nhỏ của một số vật liệu khi có dòng điện chạy qua, và "
               "voicecoil actuators, dùng nguyên lý làm chuyển động màng loa."))

    b.append(h4("8.2.6 Kỹ thuật giao tiếp đầu ra", "8.2.6 Output Interfacing Techniques"))
    b.append(p("Hầu như mọi thiết bị chấp hành đã nêu trong phần này cuối cùng đều cần "
               "được đặt dưới điều khiển điện tử, thường là bằng bộ điều khiển lập "
               "trình hoặc hệ thống máy tính khác. Trường hợp bộ điều khiển lập trình, "
               "một vài loại thiết bị đầu ra thường được dùng cho chức năng này, thường "
               "ở dạng mô-đun đầu ra cắm vào hệ thống bộ điều khiển lập trình. Các "
               "thiết bị đầu ra này sẽ được thảo luận ngắn gọn tại đây."))

    b.append(h4("8.2.7 Đầu ra DC", "8.2.7 DC Outputs"))
    b.append(p("Dù một số ngành từng ưa dùng thiết bị chạy AC, thiết bị DC điện áp "
               "thấp thường được ưu tiên cho ứng dụng mới, với 24 VDC là điện áp điều "
               "khiển thường dùng. Lý do của lựa chọn này gồm an toàn, tiêu chuẩn "
               "đấu dây nới lỏng thường khả thi với thiết bị điện áp thấp, và sự dễ "
               "dàng cùng chi phí thấp khi giao tiếp các thiết bị đó với hệ thống "
               "điện tử. Mô-đun đầu ra DC của bộ điều khiển lập trình chứa 16, hoặc "
               "thậm chí 32 đầu ra hiện có sẵn phổ biến, làm tăng đáng kể mật độ điều "
               "khiển có thể đạt."))
    b.append(p("Hai dạng đầu ra DC phổ biến nhất là đầu ra bóng bán dẫn open-collector "
               "và đầu ra bóng bán dẫn hiệu ứng trường (FET). Cách dùng của hai dạng "
               "này tương tự nhau, dù thuật ngữ có thể khác, nên trong phần lớn thảo "
               "luận ở đây chúng được xem xét như nhau."))
    b.append(p("Đầu ra open-collector dùng các linh kiện bóng bán dẫn bên trong làm "
               "công tắc để đóng cắt nguồn tới tải bên ngoài (ví dụ van điện từ, v.v.). "
               "Bóng bán dẫn có ba cực gọi là base, collector và emitter (trong FET "
               "gọi là gate, source và drain). Ở đầu ra open-collector, base và emitter "
               "được nối vào mạch bên trong của mô-đun đầu ra. Base là cực điều khiển, "
               "thường nối với mạch vi xử lý tạo nên logic của bộ điều khiển, còn "
               "emitter đóng vai trò cực chung, thường được nối chung với emitter của "
               "các kênh đầu ra khác trên cùng mô-đun. Cực collector được đưa ra ngoài "
               "để kết nối bên ngoài, vì có tên gọi open-collector."))

    b.append(h4("8.2.8 Dùng đầu ra open-collector", "8.2.8 Using Open-Collector Outputs"))
    b.append(p("Bên ngoài, tải được điều khiển được nối giữa cực collector và một cực "
               "của nguồn cấp, cực còn lại của nguồn được nối tới cực chung trên mô-đun "
               "đầu ra. Khi vi xử lý gửi tín hiệu bật bóng bán dẫn, bóng bán dẫn cho "
               "dòng chảy từ collector tới emitter, về bản chất hoạt động như một công "
               "tắc đã được bật. Mạch được hoàn tất, đưa điện tới thiết bị tải bên "
               "ngoài."))
    b.append(fig(2, F.fig_f802()))
    b.append(p("Có hai dạng mô-đun đầu ra open-collector—sourcing và sinking. Với đầu "
               "ra sourcing, cực chung được nối với cực dương của nguồn DC; các bóng "
               "bán dẫn khi được đóng sẽ cấp (source) điện áp dương đó tới thiết bị "
               "tải. Trong trường hợp này, phía kia của mỗi thiết bị tải được nối với "
               "cực âm của nguồn."))
    b.append(p("Với đầu ra sinking, cực chung được nối với cực âm của nguồn. Các bóng "
               "bán dẫn khi bật sẽ kéo (sink) một cực của thiết bị tải xuống điện áp âm "
               "này (thường gọi là ground hoặc common). Giả sử phía kia của tải bên "
               "ngoài được nối cố định với cực dương của nguồn, thiết bị sẽ bật."))

    b.append(h4("8.2.9 Phòng ngừa cho đầu ra DC", "8.2.9 DC Output Precautions"))
    b.append(p("Nhìn chung người ta ưa dùng đầu ra sourcing, vì cực âm của nguồn đôi "
               "khi được nối với đất điện và do đó với khung của hệ thống tự động. "
               "Trong cấu hình sourcing, tải được nối cố định với cực âm, nên một cú "
               "chập ngẫu nhiên giữa dây dẫn tới thiết bị tải và kim loại bên ngoài "
               "sẽ không gây kích hoạt ngoài ý muốn cơ cấu chấp hành. Tuy nhiên, với "
               "cấu hình sinking, một phía của mỗi thiết bị tải luôn nối với nguồn "
               "điện áp dương, nên một cú chập ngẫu nhiên từ cực kia của thiết bị tải "
               "xuống đất sẽ làm thiết bị bật."))
    b.append(p("Thêm vào đó, phải nhận ra rằng bóng bán dẫn không phải công tắc hoàn "
               "hảo. Khi được cấp điện, có một điện áp bù nhỏ trên bóng bán dẫn, sinh "
               "nhiệt bằng tích của dòng và điện áp. Lượng nhiệt này xác định định mức "
               "dòng tối đa của đầu ra, phải tuân thủ cẩn thận."))
    b.append(p("Tương tự, đầu ra bóng bán dẫn có định mức điện áp tối đa. Thường thì "
               "điện áp của nguồn DC và thiết bị điều khiển được chọn dựa trên định "
               "mức này. Dù vậy, định mức vẫn có thể bị vượt ngoài ý muốn. Các thiết "
               "bị cảm ứng như cuộn van điện từ, động cơ, thậm chí rơ le cơ–điện, sẽ "
               "sinh điện áp cao khi dòng qua thiết bị bị ngắt, chẳng hạn khi tắt "
               "thiết bị. Điện áp này gọi là back EMF, có thể đủ cao để phá hủy đầu ra "
               "bóng bán dẫn nếu không có biện pháp phòng ngừa."))
    b.append(p("Thường thì một diode bảo vệ được nối ngược cực trên tải cảm ứng, tạo "
               "đường xả vô hại cho back-EMF này và bảo vệ bóng bán dẫn đầu ra. Một số "
               "mô-đun đầu ra có diode bảo vệ tích hợp, khiến không cần phòng ngừa "
               "này."))
    b.append(p("Một nguồn hỏng hóc tiềm ẩn khác—của bóng bán dẫn đầu ra hoặc của hệ "
               "thống điều khiển chứa nó—là phóng tĩnh điện (ESD) và nhiễu điện cảm "
               "ứng. Nhiều quá trình, đặc biệt là quá trình tốc độ cao liên quan đến "
               "màng nhựa, có thể sinh mức tĩnh điện cao, cũng như con người đi lại trên "
               "thảm len bằng giày đế cao su. Khi đường xả cuối cùng của tĩnh điện này "
               "đi qua mạch đầu ra hoặc đầu vào hở của hệ thống điều khiển, có thể gây "
               "hư hỏng. Trong môi trường đó, voltage limiting devices như "
               "metal-oxide varistors (MOVs) có thể được dùng để bảo vệ ở mức độ nào "
               "đó, như che chắn dây dẫn hở cũng có tác dụng tương tự."))
    b.append(p("Một nguồn điện áp cao giả tạo và potentially-damaging khác là nhiễu "
               "điện có thể ghép từ dây dẫn lân cận. Thực hành phổ biến là tách riêng "
               "về vật lý dây điện áp thấp và điện áp cao để tránh hoặc hạn chế mức độ "
               "ghép cảm ứng hoặc ghép điện dung vào mạch nhạy cảm."))
    b.append(p("Kỹ thuật bảo vệ gần như phổ biến để tránh hư hỏng hoặc trục trặc của "
               "hệ thống điều khiển vi xử lý là dùng cách ly quang giữa mọi kết nối bên "
               "ngoài (đầu vào hoặc đầu ra) và mạch vi xử lý bên trong. Vi xử lý rất "
               "nhạy với cả biến động điện áp nhỏ, có thể khiến chúng đặt lại hoặc thực "
               "thi ngẫu nhiên, và optoisolation cung cấp một lớp che chắn bảo vệ quan "
               "trọng giữa môi trường công nghiệp nhiều nhiễu điện và mạch nhạy cảm "
               "này."))

    b.append(h4("8.2.10 Đầu ra AC", "8.2.10 AC Outputs"))
    b.append(p("Hệ thống điều khiển điện tử dùng hai công nghệ khác nhau để điều "
               "khiển thiết bị tải AC: triac và rơ le cơ–điện. Người ta cho rằng rơ le "
               "cơ–điện đã được hiểu rõ—hệ thống điều khiển cấp điện cho cuộn của rơ "
               "le, cuộn này đóng cắt một công tắc cơ học bằng điện từ, công tắc đó lại "
               "được dùng để điều khiển thiết bị tải bên ngoài. Nhược điểm của rơ le "
               "cũng đã được biết rõ. Theo thời gian, các tiếp điểm có thể bị rỗ và mòn, "
               "đặc biệt khi dùng để điều khiển tải phản ứng, và thường cần thay thế "
               "trước rất lâu so với các thiết bị tương đương bán dẫn."))
    b.append(p("Triac là công tắc bán dẫn khi được kích hoạt có thể cho dòng chảy theo "
               "cả hai hướng, khiến chúng rất phù hợp để điều khiển thiết bị tải AC. "
               "Tuy nhiên, một số đặc tính riêng của triac đáng được lưu ý, vì chúng "
               "có thể ảnh hưởng đến thành công và độ tin cậy của một lắp đặt."))
    b.append(p("Khi tín hiệu điều khiển được rút khỏi triac, triac vẫn giữ trạng thái "
               "dẫn cho đến khi dòng qua nó giảm về gần zero. Tại thời điểm đó, điện "
               "áp trên triac cũng phải gần zero, nếu không sự tăng nhanh điện áp trên "
               "linh kiện có thể kích hoạt nó dẫn lại một cách giả tạo. Thật không may, "
               "khi dẫn tải cảm ứng (như van điện từ, động cơ, rơ le, hoặc gần như bất "
               "kỳ thiết bị nào thường được dẫn bằng triac), tải tạo ra dịch pha giữa "
               "dạng sóng điện áp và dòng, khiến triac không thể tắt. Để triac hoạt động "
               "đúng, một mạng snubber gồm điện trở và tụ nối tiếp thường được mắc "
               "trên các cực chính của triac, kiểm soát tốc độ tăng điện áp trên linh "
               "kiện và cho phép nó tắt."))
    b.append(p("Một tác dụng phụ không may của mạng snubber là nó luôn rò một lượng "
               "nhỏ dòng. Dù nhỏ, dòng này đôi khi đủ giữ một thiết bị công suất rất "
               "thấp, như van điện từ nhỏ, ở trạng thái chấp hành ngay cả khi đầu ra "
               "triac đã được tắt. Điều này cũng có nghĩa là"))
    b.append(fig(3, F.fig_f803()))
    b.append(p("một chiến lược nối đầu ra triac vào đầu vào AC của bộ điều khiển để "
               "báo tín hiệu thường sẽ thất bại, vì yêu cầu dòng thấp của đầu vào "
               "thường được đáp ứng bởi dòng rò từ mạng snubber, bất kể đầu ra triac "
               "đang bật hay không."))
    b.append(p("Ngay cả với khuyết điểm này, triac và các thiết bị bán dẫn liên quan "
               "vẫn là lựa chọn phổ biến và thành công cho điều khiển AC, khi được áp "
               "dụng cẩn thận với hiểu biết về những hạn chế của chúng."))

    b.append(h4("8.3 Công nghệ cảm biến và kỹ thuật giao tiếp",
                "8.3 Sensing Technologies and Interfacing Techniques"))
    b.append(p("Thiết bị cảm biến đã tăng mạnh về độ tinh vi khi động lực sử dụng "
               "chúng thay đổi qua các năm. Ban đầu, công tắc hành trình đơn giản chỉ "
               "phục vụ phát hiện sự hoàn thành của một chuyển động cơ khí trước khi "
               "bắt đầu chuyển động tiếp theo, nhờ đó ngăn hư hỏng và cho phép máy "
               "chạy với tốc độ chỉ do khả năng cơ khí của chính nó quyết định."))
    b.append(p("Với sự xuất hiện của máy móc linh hoạt, các công nghệ cảm biến mới như "
               "bộ mã hóa (encoder) được dùng để cho phép một cơ cấu duy nhất chấp "
               "nhận nhiều kích thước hoặc cấu hình phôi khác nhau. Sau đó, khi các vấn "
               "đề chất lượng bắt đầu chiếm ưu thế trong tự động hóa công nghiệp, các "
               "công nghệ còn tinh vi hơn như hệ thống thị giác máy được triển khai để "
               "tự động kiểm tra trong quá trình với tốc độ cao."))
    b.append(p("Sự tiến triển này phản ánh việc con người dần bị thay thế trong quá "
               "trình sản xuất. Thực tế, những “cảm biến” sớm nhất chính là mắt và tai "
               "của người vận hành, người sau đó điều khiển máy bằng các công tắc tay. "
               "Dù chắc chắn có nhiều lĩnh vực mà cảm biến điện tử vượt trội con người "
               "về tốc độ, độ chính xác hoặc tính nhất quán, một số phán đoán căn bản "
               "do con người đưa ra đã mất hàng thập kỷ để công nghệ đạt được hiệu "
               "năng tương tự. Câu hỏi đơn giản “is the part upside down?” có thể không "
               "đơn giản chút nào đối với một cảm biến."))

    b.append(h4("8.3.1 Công tắc hành trình", "8.3.1 Limit Switches"))
    b.append(p("Theo nghĩa gốc, công tắc hành trình là công tắc được đặt để cảm nhận "
               "khi một cơ cấu đã đạt đến điểm cuối, hay giới hạn, của hành trình. Dù "
               "một số hệ thống tự động được thiết kế chỉ dựa vào sự trôi qua của thời "
               "gian để suy ra rằng một chuyển động đã hoàn thành, người ta thường coi "
               "việc cảm nhận sự hoàn thành thực tế của chuyển động trước khi bắt đầu "
               "phần tiếp theo của trình tự là an toàn hơn."))
    b.append(fig(4, F.fig_f804()))
    b.append(p("Điều này đặc biệt đúng nếu có thể xảy ra hư hỏng cơ khí hoặc nguy hiểm "
               "cho người vận hành khi bị kẹt mà không được phát hiện."))
    b.append(p("Dạng đơn giản nhất của công tắc hành trình là công tắc cơ khí được "
               "thiết kế lắp vào một bộ phận của máy. Thường thì chúng được trang bị "
               "bộ truyền động cho phép một mức vượt hành trình nhất định mà không làm "
               "hỏng công tắc. Tùy yêu cầu về môi trường và quy định của ứng dụng, công "
               "tắc hành trình có thể là thiết bị vỏ nhựa với cực điện hở, hoặc thiết "
               "bị bọc kim loại hoàn toàn được làm kín chống ẩm."))
    b.append(p("Được thúc đẩy phần lớn bởi lo ngại về độ tin cậy, có xu hướng mạnh "
               "chuyển sang dùng cảm biến điện tử không tiếp xúc thay cho công tắc cơ "
               "khí truyền thống. Ví dụ, cảm biến Hall cảm nhận sự hiện diện của từ "
               "trường gần đó, và công tắc tiệm cận có sẵn để cảm nhận nhiều vật liệu "
               "kể cả vật không kim loại. Cảm biến quang điện phát ra một chùm sáng— "
               "thường là hồng ngoại—và cảm nhận sự phản xạ của chùm này từ một vật thể "
               "đang đến gần. "
               "Chùm sáng thường được điều chế để ánh sáng môi trường có thể bị lọc "
               "hiệu quả khỏi tín hiệu phản xạ."))
    b.append(p("Mỗi loại cảm biến có ứng dụng riêng:"))
    b.append(ul([
        "▪ Một số nhà cung cấp trang bị cho piston bên trong xi lanh khí nén hoặc thủy "
        "lực một phần tử từ, cho phép lắp cảm biến Hall ở bên ngoài xi lanh để cảm nhận "
        "piston tại các điểm khác nhau trong hành trình.",
        "▪ Cảm biến tiệm cận có thể dùng để phân biệt giữa các vật liệu khác nhau, hoặc "
        "cảm nhận vật thể trong môi trường mà cảm nhận quang học có thể không đáng tin "
        "do bụi, dầu hoặc chất gây nhiễm khác.",
        "▪ Cảm biến quang điện có thể dùng để cảm nhận qua khoảng cách hoặc, dùng công "
        "nghệ sợi quang, ở những chỗ chật hẹp mà các dạng cảm nhận khác không thực tế.",
    ]))

    b.append(h4("8.3.2 Vấn đề giao tiếp với công tắc hành trình",
                "8.3.2 Interfacing Concerns with Limit Switches"))
    b.append(p("Phải chú ý cẩn thận đến đặc tính điện của công tắc hành trình để xác "
               "định cách đúng nối nó với hệ thống điều khiển điện tử. Điều này đúng "
               "ngay cả với công tắc cơ khí—điện áp thấp dùng trong một số hệ thống "
               "điều khiển có thể không đủ để xuyên qua lớp ô xi hóa hoặc cặn bẩn đọng "
               "trên tiếp điểm cơ khí, làm chúng không đáng tin. Vì lý do này, tiếp "
               "điểm mạ vàng thường được dùng cho công tắc cơ khí định nối giao tiếp với "
               "hệ thống điều khiển."))
    b.append(p("Dù một số thiết bị cảm biến—đáng chú ý là một số cảm biến quang điện— "
               "được trang bị rơ le bên trong để giao tiếp, hầu hết thiết bị có đầu ra "
               "bán dẫn với những hạn chế cần tuân thủ. Thiết bị hai dây và ba dây đều "
               "có sẵn phổ biến. Thiết bị hai dây dựa vào một mức dòng nhỏ liên tục chạy "
               "qua thiết bị để cấp năng lượng cho mạch điện tử bên trong. Vì lý do này, "
               "hệ thống điện tử mà nó được nối tới phải cho phép dòng “rò rỉ” này mà "
               "không kích hoạt sai. Khi cảm biến vào trạng thái hoạt động, nó hút thêm "
               "dòng đủ để đưa điện áp trên cảm biến xuống vài volt—một lần nữa hệ "
               "thống điều khiển phải nhận biết chắc chắn trạng thái này là trạng thái "
               "bật, ngay cả khi có điện áp bù đó."))
    b.append(p("Giao tiếp cảm biến ba dây ít khắt khe hơn, vì ba dây dẫn tới cảm biến "
               "cho phép có nguồn cấp, một kết nối chung và một kết nối đầu ra riêng từ "
               "cảm biến tới hệ thống điều khiển. Đầu ra thường thuộc dạng open-collector "
               "và có thể là sinking hoặc sourcing. Đương nhiên phải tôn trọng định "
               "mức dòng và điện áp, nhưng các mối lo thêm về dòng rò và điện áp bù "
               "thường không phải yếu tố đáng kể."))

    b.append(h4("8.3.3 Công nghệ cảm nhận vị trí",
                "8.3.3 Position-Sensing Technologies"))
    b.append(p("Hiện nay thường cần có thông tin vị trí vượt quá chỉ báo điểm cuối "
               "hành trình đơn giản do công tắc hành trình cung cấp. Ví dụ:"))
    b.append(ul([
        "▪ Xác nhận phản hồi của định vị cơ khí (ví dụ cánh tay robot, bàn định vị X-Y, "
        "v.v.)",
        "▪ Kích hoạt sự kiện phụ tại những điểm cụ thể trong một chuyển động chính.",
        "▪ Phản hồi điều khiển vận tốc, thông qua vi phân các chỉ báo vị trí liên tiếp.",
    ]))
    b.append(p("Ứng dụng phổ biến nhất của cảm nhận vị trí dạng này là liên quan đến "
               "động cơ servo (xem Chủ đề 11), và các công nghệ dùng cho mục đích này "
               "là bộ mã hóa tăng dần và tuyệt đối cùng bộ giải góc (resolver)."))
    b.append(p("Hai công nghệ cảm nhận vị trí khác đáng được lưu ý, dù phạm vi ứng dụng "
               "có phần chuyên biệt hơn. Cảm nhận bằng chiết áp dùng chiết áp tuyến tính "
               "hoặc quay, gồm một phần tử điện trở và một tiếp điểm điện trượt trên đó. "
               "Thường thì hai đầu cực đoan của phần tử điện trở được nối qua một điện "
               "áp cố định chính xác, và điện áp cảm nhận được tại tiếp điểm di chuyển "
               "tương ứng với vị trí của nó dọc phần tử. Cách này cho điện áp tương tỉ "
               "lệ trực tiếp với vị trí (tùy tuyến tính của phần tử điện trở). Tuy nhiên, "
               "cần lưu ý điểm yếu là tuổi thọ tương đối hạn chế của phần tử điện trở do "
               "mòn vì tiếp điểm di chuyển."))
    b.append(p("Cuối cùng, cảm nhận từ giảo đôi khi được dùng để cảm nhận vị trí "
               "tuyến tính của các xi lanh thủy lực dài. Kỹ thuật này dùng một ống dẫn "
               "sóng dài, trong đó một xung tham chiếu điện từ được tạo ra. Một nam "
               "châm vĩnh cửu, thường nối với một phần tử cơ khí chuyển động (ví dụ "
               "piston trong xi lanh thủy lực), trượt trên ống dẫn sóng này; khi xung "
               "tham chiếu tới trường từ của nam châm, một xung biến ứng suất được tạo "
               "ra và đi ngược lại dọc ống dẫn sóng. Đo thời gian chính xác giữa lúc "
               "tạo xung tham chiếu và lúc nhận xung biến ứng suất cho biết vị trí của "
               "nam châm, và do đó của piston. Cảm nhận từ giảo cho phép các phần tử "
               "cảm biến được làm kín hoàn toàn, nên là công nghệ phù hợp cho nhiều môi "
               "trường công nghiệp."))

    b.append(h4("8.3.4 Cảm nhận các biến vật lý khác",
                "8.3.4 Sensing Other Physical Variables"))
    b.append(p("Tự động hóa các quá trình sản xuất rời rạc ngày nay thường kéo theo "
               "nhu cầu cảm nhận rất nhiều biến vật lý. Thường thì việc này nhằm tạo "
               "hồ sơ vĩnh viễn về điều kiện sản xuất liên quan đến một phôi nhất định. "
               "Vào những lúc khác, phép đo được dùng trực tiếp làm phản hồi cho quá "
               "trình đang được điều khiển. Chủ đề 1 trong cuốn sách này thảo luận về "
               "đo áp suất và nhiệt độ."))

    b.append(h4("8.3.5 Theo dõi sản phẩm bằng nhận dạng điện tử",
                "8.3.5 Tracking Product Using Electronic Identification"))
    b.append(p("Trong nhiều trường hợp, hệ thống tự động phải có khả năng nhận dạng "
               "một phôi cụ thể đang được xử lý. Điều này đúng khi cần tùy biến từng "
               "sản phẩm theo thông số kỹ thuật của khách hàng, và cũng đúng khi cơ "
               "quan quản lý yêu cầu theo dõi và ghi lại dữ liệu sản xuất."))
    b.append(p("Một cách theo dõi sản phẩm là dùng công nghệ mã vạch, bằng cách gắn "
               "mã vạch duy nhất hoặc Data Matrix code lên sản phẩm hoặc giá mang sản "
               "phẩm. Máy đọc mã vạch cố định sau đó được dùng để đọc và truyền thông "
               "tin mã vạch tới hệ thống điều khiển, thường qua giao tiếp nối tiếp "
               "RS-232."))
    b.append(p("Một công nghệ theo dõi khác có một số ưu điểm cho ứng dụng công nghiệp "
               "là RFID (Radio Frequency IDentification). Cách này gồm một ”tag” có "
               "khả năng truyền số nhận dạng duy nhất về một bộ thu phát ở gần đó. "
               "Thẻ thụ động chỉ gồm một anten được khắc và một mạch tích hợp, và lấy "
               "đủ năng lượng từ năng lượng RF do anten nhận được để cấp cho IC gửi "
               "phản hồi. Thẻ chủ động chứa nguồn năng lượng bên trong (vì thế lớn hơn "
               "một chút) và thường có khả năng lưu thông tin bổ sung nhận được từ bộ "
               "thu phát. Trong môi trường không thể có mạng nhà máy phủ khắp, điều "
               "này cho phép một phôi được gắn thẻ như vậy tích lũy dữ liệu về quá trình "
               "chế tạo của nó khi đi qua các công đoạn sản xuất."))

    b.append(h4("8.3.6 Thị giác máy", "8.3.6 Machine Vision"))
    b.append(p("Thị giác máy là công nghệ cảm biến đang được quan tâm và ứng dụng "
               "ngày càng nhiều nhờ tiềm năng mở rộng phạm vi tự động hóa vào những "
               "thao tác từng cần con người can thiệp. Ứng dụng của thị giác máy hiện "
               "nay gồm kiểm tra tự động cho nhiều đặc tính như vị trí đặt, đo kích "
               "thước, khuyết tật bề mặt và phân loại màu, cũng như cung cấp phản hồi "
               "thị giác cho định vị robot và hướng của linh kiện."))
    b.append(p("Các hệ thống có sẵn trải trên phạm vi chi phí và năng lực rộng, từ hệ "
               "thống tương đối đơn giản, rẻ tiền có thể thực hiện một số đối sánh mẫu "
               "và định hướng cơ bản, đến camera thông minh tích hợp bộ xử lý cho phép "
               "một số chức năng tiên tiến hơn, đến hệ thống lớn và phức tạp hơn có thể "
               "được lập trình riêng cho các tác vụ rất tinh vi. Loại sau thường cần "
               "kỹ năng chuyên môn của một người tích hợp hệ thống có kinh nghiệm "
               "thiết kế hệ thống thị giác để ứng dụng thành công."))
    b.append(p("Giao tiếp điện của hệ thống thị giác máy gồm hai khía cạnh. Thứ nhất, "
               "thường có một đầu vào kích hoạt, có thể là tín hiệu từ cảm biến phát "
               "hiện sự hiện diện của phôi hoặc một lệnh từ hệ thống điều khiển. Thường "
               "thì hệ thống thị giác được trang bị đầu vào kích hoạt tốc độ cao để "
               "phù hợp với máy có nhịp sản xuất cao và sản phẩm chuyển động nhanh."))
    b.append(p("Đầu ra của hệ thống thị giác thường có một trong hai dạng—tín hiệu "
               "“tốt/xấu” đơn giản, hoặc dữ liệu phức tạp hơn có thể gồm ảnh chụp để xử "
               "lý hoặc lưu trữ sau này. Hệ thống thường có đầu ra rời rạc có thể được "
               "lập trình để báo tín hiệu, ví dụ khi một mẫu lưu trữ được khớp, và "
               "thường có thêm khả năng truyền thông (nối tiếp hoặc Ethernet) để gửi "
               "thông tin cấp cao hơn tới hệ thống điều khiển."))

    b.append(h4("8.4 I/O từ xa và theo mạng", "8.4 Remote and Networked I/O"))
    b.append(p("Thảo luận về công nghệ vào/ra dùng trong điều khiển tự động hóa sẽ "
               "chưa đầy đủ nếu không nhắc đến sự thay đổi mạnh mẽ về kiến trúc I/O "
               "đang diễn ra hiện nay, được thúc đẩy bởi sự phổ biến của công nghệ mạng "
               "trong môi trường nhà máy. Trước đây mọi cảm biến, van và thiết bị điều "
               "khiển khác đều được đấu dây về một bộ điều khiển lập trình duy nhất, "
               "thì nay một dạng kết nối phân tán hơn đang được áp dụng ngày càng nhiều."))
    b.append(p("Bước đầu tiên trong tiến trình này là dùng các mạng “cấp thiết bị” như "
               "Modbus, Profibus và DeviceNet, cung cấp cách giảm chi phí dây dẫn bằng "
               "cách gom thiết bị trên một mạng nối tiếp chung. Việc dùng rộng rãi các "
               "công nghệ bus này khuyến khích phát triển các cụm con chức năng—ví dụ "
               "bộ điều khiển chuyển động và bộ điều khiển nhiệt độ—để thông tin nhạy "
               "về thời gian không phải chuyển ngược về bộ điều khiển trung tâm, và "
               "các tác vụ cấp thấp có thể được chuyển sang năng lực xử lý cục bộ của "
               "cụm con. Các cụm con này sau đó nhận lệnh cấp cao từ và gửi kết quả cấp "
               "cao tới bộ điều khiển trung tâm qua bus."))
    b.append(p("Với sự chấp nhận gần như phổ biến của Ethernet trong truyền thông dữ "
               "liệu nhà máy, các biến thể của từng giao thức mạng nối tiếp cấp thiết "
               "bị đã được phát triển để dùng qua Ethernet. Dù động lực ban đầu của "
               "việc chuyển đổi này là tiết kiệm chi phí—đạt được sự thống nhất về "
               "thiết bị và dây dẫn với những gì đã dùng trong nhà máy—kết quả là một "
               "lần suy nghĩ lại nữa về kiến trúc I/O."))
    b.append(p("Khi cảm nhận và chấp hành không còn bị gắn cứng về mặt vật lý với một "
               "hệ thống điều khiển ở gần, ranh giới giữa chấp hành và điều khiển lại "
               "mờ đi, khiến cảm biến thông minh và cơ cấu chấp hành thông minh được "
               "dùng rộng rãi. Xử lý cục bộ—trong một số trường hợp, điều khiển cục "
               "bộ—đã và sẽ tiếp tục làm thay đổi bộ mặt của cảm nhận và chấp hành "
               "trong sản xuất rời rạc. Các chức năng nêu trong phần này sẽ ngày càng "
               "xuất hiện dưới dạng gộp thành các cụm con trên mạng, trao đổi thông tin "
               "cấp cao với các hệ thống ngang hàng và giám sát—một xu hướng rất đáng "
               "theo dõi."))
    b.append(p("Để biết thêm thông tin về công nghệ mạng, xem Chủ đề 22, "
               "<i>Digital Communications</i>, và Chủ đề 23, <i>Industrial Networks</i>."))

    b.append(h4("Tài liệu tham khảo", "References"))
    b.append(refs(REFERENCES))

    b.append(h4("Về tác giả", "About the Author"))
    b.append(p("<b>Kenneth C. Crater</b> là Chủ tịch của Control Technology Corp., một "
               "nhà sản xuất bộ điều khiển tự động hóa hỗ trợ web tại Hopkinton, Mass. "
               "Ông cũng là người sáng lập và Chủ tịch của Modbus-IDA, một hiệp hội "
               "thương mại cho giao thức Modbus. Từng hoạt động tích cực với ISA trong "
               "quá khứ, ông đã giữ chức Giám đốc của ISA Services Inc. và là đồng "
               "sáng lập cùng Chủ tịch đầu tiên của Industrial Computing Society hợp "
               "tác với ISA. Ông có sáu bằng sáng chế trong lĩnh vực điều khiển tự động "
               "hóa công nghiệp."))

    b.append(note(_source_note("vi")))
    b.append(p("<i>Bản dịch không chính thức để học tập. Nội dung gốc © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)


def body_en():
    b = [h2("8 — " + TITLE_EN, "8 — " + TITLE_EN)]
    b.append(h3("Topic 8 — Discrete Input &amp; Output Devices and General "
                "Manufacturing Measurements",
                "Topic 8 — Discrete Input &amp; Output Devices and General "
                "Manufacturing Measurements"))
    b.append(p("<i>By Kenneth C. Crater.</i>"))
    b.append(p("<b>Topic highlights:</b>"))
    b.append(ul([
        "Actuation Technologies and Their Control",
        "Sensing Technologies and Interfacing Techniques",
        "Remote and Networked I/O",
    ]))

    b.append(h4("8.1 Introduction", "8.1 Introduction"))
    b.append(p("Historically, the practice of discrete control evolved quite "
               "differently from continuous process control, with very little overlap "
               "in technologies and applied principles. Early discrete manufacturing "
               "machines were wholly mechanical contrivances, harnessing waterpower "
               "through ingenious combinations of drive shafts, cams, and levers to "
               "accomplish ever more complex automation goals."))
    b.append(p("The advent of electrical motors caused little change at first, with "
               "mechanical control still the norm. Highly automated assembly and "
               "fabrication systems were often based on a central camshaft driven by a "
               "motor, with the entire sequence of the system defined by a single turn "
               "of the camshaft. All motions were driven by cams on this shaft, with "
               "lobes triggering activity at the appropriate interval."))

    b.append(h4("8.1.1 Separating the Control Function",
                "8.1.1 Separating the Control Function"))
    b.append(p("The first real separation of control and actuation came with the "
               "increasing use of electromechanical relays, especially in the "
               "automotive industry. This ultimately led to complex control "
               "configurations of these relays arranged to create latches and "
               "combinatorial functions, creating motion through the use of electrically "
               "driven hydraulic or pneumatic valves (solenoid-actuated valves or, "
               "simply, solenoid valves)."))
    b.append(p("In this new world of separate control and actuation, some functionality "
               "was actually lost. The actuation technologies were crude and simple: "
               "pneumatic and hydraulic cylinders which, when the related solenoid "
               "valve was triggered, would dumbly extend to the limit of their travel "
               "as defined by a mechanical stop. Speed of travel of these actuators "
               "could be controlled to some degree by installing a flow valve or "
               "pressure regulator in the hydraulic or pneumatic supply line, and these "
               "could be adjusted manually."))
    b.append(p("But the exacting control of acceleration and deceleration through the "
               "entirety of the stroke, which had been possible by skilled practitioners "
               "of cam technology, had been lost and would not be regained until new "
               "actuation technologies were introduced."))
    b.append(p("Beginning in some industries as early as the 1980s, additional "
               "sophistication of actuation and control became increasingly necessary. "
               "Compelled by the need for further automation spurred by increasing labor "
               "costs, as well as by increasing demands among consumers for broad "
               "product choices and customization, automation practitioners were "
               "required to produce more flexible machines. Often these machines were "
               "required to be soft-configurable—automatically adjustable under "
               "electronic control to manufacture slightly different products, or "
               "products of different sizes."))
    b.append(p("This trend led to the use of more flexible actuation technologies, "
               "including servo motors, stepping motors, and servo-controlled "
               "hydraulics. With corresponding advances in control, these technologies "
               "regained the precise control over motion, adding the benefit of "
               "automatic adjustment under software control."))

    b.append(h4("8.1.2 Evolution in Sensing Technologies",
                "8.1.2 Evolution in Sensing Technologies"))
    b.append(p("A simultaneous trend dramatically affected the sensing technologies "
               "used in discrete control. In early systems, limit switches were often "
               "employed to sense the end of travel of mechanical motions driven by "
               "simple pneumatic cylinders. Often these limit switches were incorporated "
               "directly into a control scheme to trigger the next function in "
               "sequence."))
    b.append(p("Flexible machinery, however, brought with it the requirement for more "
               "flexible sensing. In many cases it was no longer adequate to sense when "
               "an actuator reached a single position; rather, it became necessary to "
               "sense multiple positions, or to continuously sense the absolute "
               "position of an actuator at all times. Sensing devices such as encoders, "
               "linear potentiometers, and magnetostrictive transducers came into more "
               "widespread use to accomplish this goal."))
    b.append(p("Sensing technology has also been driven by a parallel trend—that toward "
               "the imposition of ever-greater quality requirements, with the "
               "corresponding need to measure and control all relevant parameters "
               "relating to the manufacture of a product. It is now common for discrete "
               "manufacturing equipment to measure temperatures and hydraulic or "
               "pneumatic pressures present at the time of a product’s manufacture, as "
               "well as to take critical dimensional measurements of a product either "
               "in-process or upon completion. This data is then used either in a "
               "control scheme to meet qualitative goals, or is stored as proof of "
               "product quality."))
    b.append(p("Therefore, where previously digital inputs (those capable of sensing "
               "only “on” or “off” states) were employed in discrete control, now "
               "analog inputs are increasing in widespread use to sense the many "
               "variables of interest to the control engineer."))
    b.append(p("The rest of this topic will look at the technologies and devices "
               "mentioned above in greater detail."))

    b.append(h4("8.2 Actuation Technologies and Their Control",
                "8.2 Actuation Technologies and Their Control"))
    b.append(p("Actuation technologies in common use today include the following:"))
    b.append(ul([
        "▪ Fluid power devices",
        "▪ Pneumatic cylinders, rotary actuators, and air motors",
        "▪ Hydraulic cylinders and motors",
        "▪ Electrical motors",
        "▪DC motors",
        "▪ AC synchronous motors and variable frequency drives",
        "▪Servo motors",
        "▪ Stepping motors",
        "▪ There are also a number of specialty actuators in use, such as "
        "piezoconstrictive devices and voicecoil actuators, which will be described "
        "in passing.",
    ]))
    b.append(p("The choice of an actuation technology is typically dictated by the "
               "characteristics of each technology and how those characteristics match "
               "the needs and circumstances of an application. For example:"))
    b.append(p("Pneumatic cylinders can create linear motion with reasonably high "
               "degrees of force in a small space. The amount of force achievable is "
               "determined by the air pressure applied multiplied by the area of the "
               "cylinder’s piston, as shown in Equation 8-1: Force Obtained from a "
               "Cylinder Actuator."))
    b.append(eq(E1, "8-1"))
    b.append(p("F = Force in pounds<br>P = Applied pressure in PSI<br>"
               "A = Area of cylinder in square inches"))
    b.append(p("With adequate air supply, high actuation speeds are also possible, "
               "making pneumatic actuation suitable for many small, high-speed "
               "automation systems, and indeed the technology is in widespread use "
               "because of its advantages."))
    b.append(p("In applications requiring great levels of force, however, two "
               "limitations of pneumatic actuation become prominent. The first is the "
               "inherent compressibility of the actuation medium, air. This implies "
               "that there will be at least a small amount of resilience present in a "
               "pneumatic system."))
    b.append(p("The second limitation is the pressure available for actuation. For "
               "reasons of safety and practicality, air pressure as distributed in "
               "typical “shop air” systems is limited to roughly 80 PSI (5.5 bar). For "
               "a given cylinder diameter, this puts an upper limit on the amount of "
               "force achievable."))
    b.append(p("For higher force applications, hydraulic systems are often employed "
               "with pressures up to 5000 PSI (345 bar). Disadvantages include cost, "
               "since localized hydraulic pumps are often required, and the inevitable "
               "leakage of hydraulic fluid, which precludes use of the technology in "
               "clean environments."))
    b.append(p("As the cost of related control technology declines, increasing use is "
               "being made of electrical actuation technologies, including servo "
               "motors and stepping motors. With appropriate gearing, these devices "
               "can generate great amounts of force, although the force is typically "
               "in the form of rotary motion. To obtain linear motion, which is often "
               "the requirement in automated systems, a lead screw or belt drive is "
               "frequently employed. Drive and control costs, as well as the cost of "
               "conversion of rotary to linear motion, can be a substantial impediment "
               "to using electrical motor actuation, but the cleanliness and extent "
               "of control that are possible are often overriding factors."))

    b.append(h4("8.2.1 Control of Fluid Power Actuation",
                "8.2.1 Control of Fluid Power Actuation"))
    b.append(p("The most common method of interfacing fluid power (hydraulic or "
               "pneumatic) actuators to a control system is through the use of solenoid "
               "valves. These are valves which are actuated by means of an electric "
               "solenoid—application of electrical power to a coil of wire generates a "
               "magnetic field, which acts upon a metallic actuator that switches the "
               "valve."))

    b.append(h4("8.2.2 Configurations of Solenoid Valves",
                "8.2.2 Configurations of Solenoid Valves"))
    b.append(p("Pneumatic valves for control purposes are often categorized as "
               "two-way, three-way or four-way valves. A two-way valve possesses two "
               "ports to which pneumatic connections may be made. When actuated, the "
               "valve creates a connection between the two ports (assuming “normally "
               "closed” design of the valve) allowing flow to take place. Such a valve "
               "might be used in an air motor, for example, where air flow is applied "
               "to make the motor turn, and removed to make it come to a stop."))
    b.append(p("Three-way valves are outfitted with three ports. One of these (the "
               "“load” port) is switched between a connection to the “exhaust” port and, "
               "when actuated, the “supply” port. Such valves are often used to control "
               "single-acting pneumatic cylinders. These are cylinders driven by "
               "compressed air in only one direction, and are outfitted with a spring "
               "that will return them to a rest position. A source of compressed air "
               "is connected to the supply port, and the cylinder is connected to the "
               "load port. Upon actuation, these two ports are interconnected, allowing "
               "compressed air to flow to the cylinder, which overcomes its spring and "
               "extends. Upon deactivation, however, the pressure behind the cylinder’s "
               "piston must be relieved or the cylinder will fail to retract. This is "
               "accomplished by leaving the exhaust port of the valve open to "
               "atmosphere. When the valve returns to its deactivated position, the "
               "load port (connected to the pressurized cylinder) is connected back to "
               "the exhaust port, allowing the pressure to release to atmosphere."))
    b.append(p("Four-way valves are typically used to control double-acting "
               "cylinders—those having pneumatic connections on either side of the "
               "piston. Two valve connections are provided for exhaust and supply, and "
               "two more for the two ends of the cylinder under control. In one "
               "position, the valve connects one end of the cylinder to the supply "
               "pressure and the other to exhaust. When the valve is switched, these "
               "connections are reversed."))
    b.append(p("Hydraulic valves work similarly, except that instead of exhausting "
               "compressed air to atmosphere, depressurized hydraulic fluid is "
               "returned via plumbing to a reservoir tank."))
    b.append(p("Miniature solenoid valves intended for small automated machines can "
               "be quite small—as little as 0.5 cu. in. (8 cc)—and are often mounted on "
               "air manifolds that provide a common air supply to the valves without "
               "individual plumbing. Some suppliers provide valve assemblies mounted "
               "on printed circuit boards, simplifying both pneumatic and electrical "
               "connection of the devices."))
    b.append(p("Where greater air or hydraulic flows are required than are possible "
               "with small low-power valves, two options exist. The first is obvious: "
               "use a larger valve, switched by a higher-power solenoid, often "
               "requiring additional electrical interfacing to provide the necessary "
               "current. An alternative is to use a piloted valve—a valve which is "
               "actuated by pneumatic or hydraulic pressure—and use a low-power "
               "solenoid valve to supply the required actuation pressure."))
    b.append(p("The electrical interface to a solenoid valve depends on its voltage "
               "and current requirements. Although AC-powered valves (e.g., 120 VAC) "
               "were formerly the norm, the near universality of electronic control "
               "has resulted in 24 VDC valves predominating, with lower voltage valves "
               "common in some forms of equipment. In any case, solenoid valves are "
               "typically controlled through digital outputs of appropriate rating on "
               "a programmable logic controller (PLC) or other control system (see "
               "8.2.6: Output Interfacing Techniques)."))

    b.append(h4("8.2.3 Proportionate Control Valves",
                "8.2.3 Proportionate Control Valves"))
    b.append(p("In fluid power applications requiring more exacting control of motion "
               "characteristics, proportionate control valves are sometimes employed. "
               "These valves are similar in principle to standard solenoid valves, as "
               "described above, but are constructed and controlled such that "
               "intermediate states between the valve’s two extreme positions are "
               "possible. The valve can be controlled to slowly meter air or hydraulic "
               "fluid to a cylinder, thus allowing more gradual control of the motion, "
               "all under electronic control. When used in conjunction with position "
               "sensing in a feedback loop, exacting control of position is also "
               "possible."))
    b.append(fig(1, F.fig_f801()))
    b.append(p("Proportionate control valves are sometimes provided with their own "
               "control electronics, and typically require an analog signal (e.g., 0 "
               "to ±10 VDC) as a control input."))

    b.append(h4("8.2.4 Electrical Actuation Control",
                "8.2.4 Electrical Actuation Control"))
    b.append(p("Several forms of electrical actuation are commonly applied in "
               "industrial automation today including, of course, AC and DC motors of "
               "various sorts and, increasingly, linear motors."))
    b.append(p("A common motor technology used in undemanding applications is the AC "
               "induction motor. These are commonly controlled through the use of "
               "motor starters, subsystems which typically include a switching "
               "mechanism and some form of overload protection. Often, motor starters "
               "are equipped with circuitry—typically resistors or inductors—which "
               "limit the initial starting current drawn by the motor. Once the motor "
               "has begun running, an additional switch is triggered which bridges the "
               "limiter, taking it out of the circuit."))
    b.append(p("Because of the amount of energy used in AC motors, they have been the "
               "focus of much innovation and product development in recent years, the "
               "details of which would fill many volumes. The common AC induction "
               "motor may still be the workhorse of industry, but it has given way in "
               "many applications to more advanced technologies."))
    b.append(p("One of the strongest trends has been toward the more widespread use "
               "of variable frequency drives (VFDs) which, instead of driving a motor "
               "with a constant 60 Hz (or 50 Hz) AC waveform, use electronic circuitry "
               "to vary the frequency of the power being supplied to the motor, thus "
               "varying its speed. In applications where the required output from the "
               "motor varies greatly and is often less than full output, the VFD can "
               "result in considerable savings of energy."))

    b.append(h4("8.2.5 DC Motor Technologies", "8.2.5 DC Motor Technologies"))
    b.append(p("For many applications in discrete manufacturing, however, much smaller "
               "motors are often required, and these are often DC motors. With "
               "declining cost in drive technologies and computing power, stepping "
               "motors and servo motors are becoming increasingly widespread in use. "
               "Motors are covered in more detail in Topic 10, Motor and Drive Control, "
               "in this book."))
    b.append(p("The advantages offered by these technologies include the ability to "
               "position actuators quickly and accurately under program control, "
               "making them ideal for robotics and other applications in which "
               "flexibility is paramount. Even the need for linear motion—long a "
               "drawback of motors whose motion is inherently rotary—has been addressed "
               "through the development of linear motors. These are often patterned "
               "after stepping motors, but with the stator stretched out in linear "
               "form."))
    b.append(p("Other advanced and highly specialized forms of electrical actuation "
               "are employed in specific industries, such as microelectronics, where "
               "unusually demanding requirements are present. Such technologies "
               "include piezoconstrictive devices, which make use of microscopic "
               "dimensional changes in certain materials when an electrical current "
               "is applied, and voicecoil actuators, which make use of the same "
               "principle that moves the cone of a loudspeaker."))

    b.append(h4("8.2.6 Output Interfacing Techniques",
                "8.2.6 Output Interfacing Techniques"))
    b.append(p("Virtually all of the actuation devices mentioned in this section will "
               "ultimately need to be made subject to electronic control, typically by "
               "a programmable controller or other computer-based system. In the case "
               "of programmable controllers, several types of output devices are "
               "commonly used for this function, typically in the form of output "
               "modules to be inserted into the programmable controller system. These "
               "output devices will be briefly discussed here."))

    b.append(h4("8.2.7 DC Outputs", "8.2.7 DC Outputs"))
    b.append(p("Although some industries historically have favored the use of "
               "AC-powered devices, low voltage DC devices are typically preferred "
               "for new applications, with 24 VDC being a commonly used control "
               "voltage. The reasons for this choice include safety, the relaxed "
               "wiring standards that are often possible with low-voltage devices, "
               "and the ease and low cost of interfacing such devices to electronic "
               "systems. Programmable controller DC output modules containing 16, or "
               "even 32 outputs are commonly available, greatly increasing the density "
               "of control possible."))
    b.append(p("The two most common forms of DC outputs are open-collector transistor "
               "and field effect transistor (FET) outputs. The application of these "
               "two forms is similar, although the terminology used may differ, so "
               "they will be treated identically for most of this discussion."))
    b.append(p("Open-collector outputs employ transistor devices internally as "
               "switches, which are used to switch power to the external load (e.g., "
               "solenoid valve, etc.). Transistors are supplied with three terminals, "
               "named the base, collector, and emitter (in an FET, they are called the "
               "gate, source, and drain). In an open-collector output, the base and "
               "emitter are connected to internal circuitry in the output module. The "
               "base is the control terminal, often connected to microprocessor "
               "circuitry comprising the controller’s logic, and the emitter acts as "
               "a common terminal, typically connected together with emitters of the "
               "other output channels on a given module. The collector terminal is "
               "brought out for external connection, hence the term open-collector."))

    b.append(h4("8.2.8 Using Open-Collector Outputs",
                "8.2.8 Using Open-Collector Outputs"))
    b.append(p("Externally, the load being controlled is connected between the "
               "collector and one pole of a power supply, the other pole of the power "
               "supply being connected to a common terminal on the output module. When "
               "a signal is sent from the microprocessor to turn on the transistor, "
               "the transistor allows current to flow from the collector to the "
               "emitter, essentially acting like a switch which has been turned on. "
               "This completes the circuit, sending power to the external load device."))
    b.append(fig(2, F.fig_f802()))
    b.append(p("There are two forms of open-collector output modules available—sourcing "
               "and sinking. In the case of sourcing outputs, the common terminal is "
               "connected to the positive pole of the DC power supply; the transistors, "
               "when switched, will source this positive voltage to the load device. "
               "In such a case, the other side of each load device is connected to the "
               "negative pole of the power supply."))
    b.append(p("With sinking outputs, the common terminal is connected to the negative "
               "pole of the power supply. The transistors, when switched on, will sink "
               "one terminal of the load device to this negative voltage (often "
               "referred to as ground, or common). Assuming the other side of the "
               "external load has a fixed connection to the positive pole of the power "
               "supply, it will then turn on."))

    b.append(h4("8.2.9 DC Output Precautions", "8.2.9 DC Output Precautions"))
    b.append(p("There is a general preference toward the use of sourcing outputs, due "
               "to the fact the negative terminal of the power supply is sometimes "
               "connected to electrical ground and, therefore, to the frame of an "
               "automated system. In the sourcing configuration, the loads have a fixed "
               "connection to the negative terminal, and, therefore, an accidental "
               "short circuit between a wire leading to a load device and the external "
               "metalwork will not cause the unintentional energization of an "
               "actuator. With sinking configurations, however, one side of each load "
               "device is always connected to a positive voltage source, such that an "
               "inadvertent short circuit leading from the other connection on the "
               "load device to ground would cause the device to turn on."))
    b.append(p("In addition, it must be realized that transistors are not perfect "
               "switches. When energized, there is a small offset voltage across the "
               "transistor, which generates heat equal to the product of current and "
               "voltage. This heat determines a maximum current rating for the output, "
               "which must be carefully obeyed."))
    b.append(p("Similarly, transistor outputs have a maximum voltage rating. Usually, "
               "the voltage of the DC power supply and control devices used is selected "
               "based on this rating. Even so, however, the rating can be inadvertently "
               "violated. Inductive devices, such as solenoid coils, motors, or even "
               "electromechanical relays, will generate a high voltage when current to "
               "the device is interrupted, such as when they are turned off. This "
               "voltage, called back EMF, can be high enough to destroy a transistor "
               "output unless precautionary measures are taken."))
    b.append(p("Often, a protection diode will be connected in reverse polarity across "
               "an inductive load, providing a harmless discharge path for this "
               "back-EMF and protecting the output transistor. Some output modules have "
               "integrated protection diodes, making this precaution unnecessary."))
    b.append(p("Another potential source of failure—either of an output transistor or "
               "the control system it is part of—is electrostatic discharge (ESD) and "
               "inducted electrical noise. Many processes, particularly high-speed "
               "processes involving plastic films, can generate high levels of static "
               "electricity, as can human beings walking across a wool carpet in "
               "rubber-soled shoes. When the eventual discharge path for this static "
               "electricity includes the exposed output or input circuitry of a control "
               "system, damage can result. In such environments, voltage limiting "
               "devices such as metal-oxide varistors (MOVs) may be used to provide "
               "some degree of protection, as can shielding of exposed wiring."))
    b.append(p("Another source of spurious and potentially-damaging high voltage is "
               "electrical noise that can be coupled from adjacent wiring. It is common "
               "practice to physically separate low-voltage and high-voltage wiring to "
               "avoid or limit the amount of inductive or capacitive coupling to "
               "sensitive circuits."))
    b.append(p("An almost universal protection technique used to avoid damage to or "
               "malfunction of microprocessor-based control systems is the use of "
               "optical isolation between any external connections (inputs or outputs) "
               "and the internal microprocessor circuitry. Microprocessors are highly "
               "susceptible to even minor fluctuations in voltage, which can cause them "
               "to reset or execute randomly, and optoisolation provides an important "
               "protective shield between the electrically noisy industrial "
               "environment and this sensitive circuitry."))

    b.append(h4("8.2.10 AC Outputs", "8.2.10 AC Outputs"))
    b.append(p("Electronic control systems employ two different technologies for "
               "controlling AC load devices: triacs and electromechanical relays. It is "
               "assumed that electromechanical relays are well understood—the control "
               "system energizes the relay’s coil, which electromagnetically switches "
               "a mechanical switch, which in turn may be used to control an external "
               "load device. The drawbacks of relays are also well known. Over time, "
               "the contacts may become pitted and worn, particularly when used to "
               "control reactive loads, and will often require replacement well in "
               "advance of their solid-state counterparts."))
    b.append(p("Triacs are semiconductor switches that, when triggered, can pass "
               "current in both directions, making them well suited to the control of "
               "AC load devices. Some specific characteristics of triacs deserve "
               "attention, however, as they can affect the success and reliability of "
               "an installation."))
    b.append(p("When the control signal is removed from a triac, it will remain turned "
               "on until such time as the current through it falls to near zero. At "
               "this time, the voltage across it must also be near zero or the rapid "
               "rise in voltage across the device could spuriously trigger it into "
               "conduction again. Unfortunately, when driving an inductive load (such "
               "as a solenoid valve, motor, relay, or just about any other device you "
               "would typically drive with a triac), the load creates a phase shift "
               "between the voltage and current waveforms, such that the triac is "
               "unable to turn off. To allow for the triac’s proper operation, a "
               "snubber network composed of a serially connected resistor and capacitor "
               "is typically connected across the triac’s main terminals, controlling "
               "the rate of voltage rise across the device and allowing it to turn off."))
    b.append(p("An unfortunate side-effect of this snubber network is that it will "
               "always leak a small amount of current. Although small, this current "
               "will sometimes be enough to keep a very-low-power device, such as a "
               "small solenoid valve, actuated even when the triac output has been "
               "turned off. This also means that"))
    b.append(fig(3, F.fig_f803()))
    b.append(p("a strategy of connecting a triac output to a controller’s AC input for "
               "signaling purposes will often fail, because the low current requirement "
               "of the input will often be met by the leakage current provided by the "
               "snubber network, whether the triac output is turned on or not."))
    b.append(p("Even with this shortcoming, however, triacs and related semiconductor "
               "devices are popular and successful choices for AC control, when "
               "carefully applied with an understanding of their limitations."))

    b.append(h4("8.3 Sensing Technologies and Interfacing Techniques",
                "8.3 Sensing Technologies and Interfacing Techniques"))
    b.append(p("Sensing devices have increased dramatically in sophistication as the "
               "impetus for their use has evolved over the years. Simple limit switches "
               "originally served to detect the completion of a mechanical motion prior "
               "to initiation of the next motion, thus preventing damage and allowing "
               "a machine to operate at a speed determined solely by its mechanical "
               "capabilities."))
    b.append(p("With the advent of flexible machinery, new sensing technologies such as "
               "encoders were employed to allow a single mechanism to accommodate "
               "different sizes or configurations of workpieces. Then, as quality "
               "issues began to predominate in industrial automation, still more "
               "sophisticated technologies such as machine vision systems were deployed "
               "to automate high-speed in-process inspection."))
    b.append(p("This progression represents a gradual supplanting of human involvement "
               "in the manufacturing process. Indeed, the earliest “sensors” were the "
               "eyes and ears of the operator, who then operated the machine through "
               "manual control switches. Although there are certainly a number of areas "
               "where electronic sensors exceeded human capabilities—in speed, "
               "exactitude, or consistency—some of the more basic judgments made by the "
               "human counterpart have taken decades to evolve technology with "
               "comparable performance. The simple question, “is the part upside "
               "down?” may not be so simple for a sensor to answer."))

    b.append(h4("8.3.1 Limit Switches", "8.3.1 Limit Switches"))
    b.append(p("In its original meaning, a limit switch is a switch placed to sense "
               "when a mechanism has reached the end, or limit, of its travel. Although "
               "some automated systems are designed to rely on the passage of time "
               "alone to infer that a motion has been completed, it is generally "
               "considered a safer technique to sense the actual completion of a motion "
               "prior to commencing the next part of a sequence of operation."))
    b.append(fig(4, F.fig_f804()))
    b.append(p("This is especially true if mechanical damage or danger to an operator "
               "could occur in the event of an undetected jam."))
    b.append(p("The simplest form of limit switch is a mechanical switch designed to be "
               "mounted to a machine component. Often, these are equipped with "
               "actuators that allow some degree of overtravel without damage to the "
               "switch. Depending on the environmental and regulatory requirements of "
               "an application, limit switches may be plastic-encased devices with "
               "exposed electrical terminals, or fully metal-enclosed devices sealed "
               "against moisture."))
    b.append(p("Driven in large part by reliability concerns, there is a strong trend "
               "to the use of non-contact electronic sensors in place of conventional "
               "mechanical switches. Hall-effect sensors, for example, sense the "
               "proximity of a magnetic field, and proximity switches are available to "
               "sense a variety of materials including non-metallics. Photoelectric "
               "sensors send out a beam of light—typically infrared—and sense its "
               "reflection off an approaching object. The light beam is often modulated "
               "so that ambient light can be effectively filtered from the reflected "
               "signal."))
    b.append(p("Each type of sensor has its applications:"))
    b.append(ul([
        "▪ Some suppliers equip the piston inside a pneumatic or hydraulic cylinder "
        "with a magnetic element, allowing Hall-effect sensors to be mounted on the "
        "outside of the cylinder to sense the piston at various points in its stroke.",
        "▪ Proximity sensors can be applied to discriminate between various materials, "
        "or to sense objects in environments where optical sensing might be unreliable "
        "due to dust, oil or other contaminants.",
        "▪ Photoelectric sensors can be employed to sense across distances or, using "
        "fiber optic technology, in tight quarters where other types of sensing would "
        "not be practical.",
    ]))

    b.append(h4("8.3.2 Interfacing Concerns with Limit Switches",
                "8.3.2 Interfacing Concerns with Limit Switches"))
    b.append(p("Careful attention must be paid to the electrical characteristics of a "
               "limit switch to determine the proper way to interface it to an "
               "electronic control system. This is true even with mechanical switches— "
               "the low voltages used in some control systems may not be sufficient to "
               "break through the layer of oxidation or contamination buildup on "
               "mechanical switch contacts, rendering them unreliable. For this reason, "
               "gold-plated contacts are frequently used on mechanical switches "
               "intended for interfacing to a control system."))
    b.append(p("Although some sensing devices—notably certain photoelectric "
               "sensors—are equipped with internal relays for interfacing, most devices "
               "instead have solid-state outputs with limitations that must be obeyed. "
               "Two-wire and three-wire devices are commonly available. Two-wire "
               "devices rely on a low level of current constantly passing through the "
               "device to power its internal electronics. For this reason, the "
               "electronic system to which it is connected must allow for this "
               "“leakage” current without falsely triggering. When the sensor enters "
               "its active state, it draws sufficient additional current to bring the "
               "voltage across the sensor down to a few volts—again, the control system "
               "must reliably see this state as an on condition, even in the presence "
               "of this offset voltage."))
    b.append(p("Interfacing three-wire sensors is less exacting, since the three wires "
               "leading to the sensor allow for power, a common connection, and a "
               "separate output connection from the sensor to the control system. The "
               "output is often of the open-collector variety and may be sinking or "
               "sourcing. Current and voltage ratings must be respected, of course, but "
               "the additional concerns of leakage and offset voltage tend not to be "
               "significant factors."))

    b.append(h4("8.3.3 Position-Sensing Technologies",
                "8.3.3 Position-Sensing Technologies"))
    b.append(p("There is now frequently a need to obtain position information beyond "
               "the simple end-of-stroke indication provided by limit switches. "
               "Examples include:"))
    b.append(ul([
        "▪ Feedback confirmation of mechanical positioning (e.g., for robotic arms, "
        "X-Y positioning tables, etc.)",
        "▪ Triggering secondary events at specific points in a primary motion.",
        "▪ Velocity control feedback, through differentiation of successive position "
        "indications.",
    ]))
    b.append(p("The most common application for position sensing of this sort is in "
               "connection with servo motors (see Topic 11), and the technologies "
               "employed for this purpose are incremental and absolute encoders and "
               "resolvers."))
    b.append(p("Two other position sensing technologies are worthy of note, although "
               "their application is somewhat more specialized. Potentiometric sensing "
               "makes use of a linear or rotary potentiometer, which consists of an "
               "electrically resistive element on which an electrical contact rides. "
               "Often, the extreme ends of the resistive element are connected across "
               "a precise fixed voltage, at which point the voltage sensed on the "
               "moving contact is analogous to its position along the element. This "
               "approach provides an analog voltage directly proportionate to position "
               "(subject to the linearity of the resistive element). One drawback to "
               "be aware of, however, is the relatively limited life of the resistive "
               "element due to wear from the moving contact."))
    b.append(p("Finally, magnetostrictive sensing is sometimes applied for linear "
               "position sensing of long hydraulic cylinders, for example. This "
               "technique uses a long waveguide, down which an electromagnetic "
               "reference pulse is induced. A permanent magnet, typically connected to "
               "a moving mechanical element (e.g., a piston in a hydraulic cylinder) "
               "rides on this waveguide and, when the reference pulse reaches the "
               "magnetic field of this magnet a strain pulse is generated which travels "
               "back down the waveguide. Precise timing measurement between the "
               "induction of the reference pulse and the receipt of the strain pulse "
               "provides the position of the magnet, and therefore the piston. "
               "Magnetostrictive sensing allows the sensing elements to be completely "
               "sealed, making it an appropriate technology for many industrial "
               "environments."))

    b.append(h4("8.3.4 Sensing Other Physical Variables",
                "8.3.4 Sensing Other Physical Variables"))
    b.append(p("Automation of discrete manufacturing processes today often carries "
               "with it the need for sensing a very broad range of physical variables. "
               "Often, this is to create a permanent record of manufacturing conditions "
               "relating to a given workpiece. Other times, the measurement is used "
               "directly as feedback for the process being controlled. Topic 1 in this "
               "book discusses pressure and temperature measurements."))

    b.append(h4("8.3.5 Tracking Product Using Electronic Identification",
                "8.3.5 Tracking Product Using Electronic Identification"))
    b.append(p("In many cases, automated systems must be able to identify a specific "
               "workpiece being acted upon. This is true where customization of "
               "individual products to a customer’s specification is required, and "
               "also where regulatory authorities require tracking and recording of "
               "manufacturing data."))
    b.append(p("One approach to product tracking is the use of barcode technology, "
               "through the application of a unique barcode or Data Matrix code to a "
               "product or product carrier. Fixed-mount barcode readers are then "
               "employed to read and transmit the barcode information to a control "
               "system, typically via an RS-232 serial interface."))
    b.append(p("Another tracking technology that has some advantages for industrial "
               "application is RFID (Radio Frequency IDentification). This approach "
               "consists of a ”tag” capable of transmitting a unique identification "
               "number back to a nearby transceiver. Passive tags consist simply of an "
               "etched antenna and an integrated circuit, and derive sufficient power "
               "from the RF energy received by the antenna to power the IC to send a "
               "response. Active tags contain an internal power source (and are "
               "therefore slightly larger) and often have the capability to store "
               "additional information received from the transceiver. In environments "
               "where a ubiquitous plant network is not feasible, this allows a "
               "workpiece equipped with such a tag to accumulate data about its "
               "manufacture as it progresses through stages of production."))

    b.append(h4("8.3.6 Machine Vision", "8.3.6 Machine Vision"))
    b.append(p("Machine vision is a sensing technology which is seeing increasing "
               "interest and application due to its potential to extend the reach of "
               "automation into operations which formerly required human intervention. "
               "Applications for machine vision today include automated inspection for "
               "a wide range of characteristics such as placement, dimensional "
               "measurements, surface defects and color grading, as well as providing "
               "visual feedback for robotic positioning and component orientation."))
    b.append(p("Available systems span a broad range of cost and capability, from "
               "relatively simple and inexpensive systems capable of performing some "
               "pattern matching and basic orientation, to smart cameras incorporating "
               "integrated processors allowing some more advanced functionality, to "
               "larger and more complex systems which may be custom programmed for a "
               "highly sophisticated tasks. The latter often require the specialized "
               "skills of a system integrator experienced in vision system design for "
               "successful application."))
    b.append(p("The electrical interface of a machine vision system involves two "
               "aspects. First, a trigger input is typically provided, which may be a "
               "signal from a sensor detecting the presence of a workpiece, or a "
               "command from a control system. Often, vision systems are provided with "
               "high-speed trigger inputs to accommodate machines with high production "
               "rates and fast-moving product."))
    b.append(p("The output from a vision system often takes one of two forms—a simple "
               "“good/bad” signal, or more complex data which may include a captured "
               "image for subsequent processing or storage. Systems often incorporate "
               "discrete outputs which may be programmed to signal, for example, when "
               "a stored pattern is matched, and often have additional communications "
               "capabilities (serial or Ethernet) to communicate higher-level "
               "information to a control system."))

    b.append(h4("8.4 Remote and Networked I/O", "8.4 Remote and Networked I/O"))
    b.append(p("A discussion of input/output technologies used in automation control "
               "would not be complete without mention of the dramatic shift in I/O "
               "architecture taking place today, driven by the prevalence of networking "
               "technologies in the plant environment. Where formerly all sensors, "
               "valves, and other control devices would be wired back to a single "
               "programmable controller, increasingly a more distributed form of "
               "connectivity is being applied."))
    b.append(p("The first step in this progression was the use of “device-level” "
               "networks such as Modbus, Profibus and DeviceNet, which provided a means "
               "of reducing wiring costs by combining devices on a common serial "
               "network. Widespread use of these bus technologies encouraged the "
               "development of functional subsystems—for example, motion controllers "
               "and temperature controllers—such that time-critical information did "
               "not have to be relayed back to a central controller, and low level "
               "tasks could be offloaded to the local processing capability of the "
               "subsystem. These subsystems would then take their high-level commands "
               "from, and provide their high-level results to, the central controller "
               "across the bus."))
    b.append(p("With the near-universal acceptance of Ethernet for plant data "
               "communications, variants of each of the device-level serial networking "
               "protocols have been developed that may be used across Ethernet. "
               "Although the initial impetus for this migration was cost savings—to "
               "achieve commonality of equipment and wiring with that already used in "
               "the plant—the result has been another rethinking of I/O architecture."))
    b.append(p("With sensing and actuation no longer tied physically to a proximate "
               "control system, there is once more a blurring of actuation and control, "
               "such that smart sensors and smart actuators are coming into broad use. "
               "Localized processing—in some cases, localized control—has changed and "
               "will continue to change the face of sensing and actuation in discrete "
               "manufacturing. The functions mentioned in this section will increasingly "
               "appear in aggregated form as subsystems on a network, interchanging "
               "high-level information with peer and supervisory systems, a most "
               "interesting trend to watch."))
    b.append(p("For more information on networking technology, refer to Topic 22, "
               "<i>Digital Communications</i>, and Topic 23, <i>Industrial Networks</i>."))

    b.append(h4("References", "References"))
    b.append(refs(REFERENCES))

    b.append(h4("About the Author", "About the Author"))
    b.append(p("<b>Kenneth C. Crater</b> is Chairman of Control Technology Corp., a "
               "Hopkinton, Mass. manufacturer of web-enabled automation controllers. He "
               "is also founder and President of Modbus-IDA, a trade association for "
               "the Modbus protocol. Active in the past with ISA, he served as a "
               "Director of ISA Services Inc. and was a co-founder and first President "
               "of the Industrial Computing Society in partnership with ISA. He holds "
               "six patents in the field of industrial automation control."))

    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2006 ISA — The "
               "Instrumentation, Systems, and Automation Society.</i>"))
    return "".join(b)
