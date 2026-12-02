# -*- coding: utf-8 -*-
"""ABOK Unit 21 - Topic 21, Electrical Installations (prose writer A).

Sections 21.1 through 21.4.7 in Vietnamese and English. The integration shell
supplies the h2/h3, topic highlights, sections 21.5-21.12, the author bios,
source note and copyright. Printed specifics such as NEC Article 250-4(A)(1),
the 25/10/5 ohm figures, 3 m (10 ft) triads and the 1/20-wavelength rule are
retained. Figures 21-1 through 21-4 come from abokfig21_a.
"""
from abok_common import h4, p, ul, fig
import abokfig21_a as FA


def body_vi():
    b = []

    b.append(h4("21.1 Giới thiệu", "21.1 Introduction"))
    b.append(p("Chương này đề cập đến các hệ thống lắp đặt điện (electrical "
               "installations - EI) trong các cơ sở công nghiệp. Mục tiêu là "
               "cung cấp thông tin cần thiết để bảo đảm các quá trình tự động "
               "hóa không bị hỏng do những thực hành lắp đặt điện sai kỹ thuật."))
    b.append(p("Chương này trình bày những kiến thức cơ bản về tiếp địa, cả về "
               "an toàn lẫn giảm nhiễu tín hiệu, bao gồm các khía cạnh nổi bật "
               "như chất lượng điện năng và hệ thống nguồn không gián đoạn "
               "(uninterruptible power supply - UPS), cùng với cái nhìn sơ "
               "lược về bảo vệ mạch điện và vỏ bọc thiết bị."))

    b.append(h4("21.2 Phạm vi", "21.2 Scope"))
    b.append(p("Mục này đề cập đến các tiêu chí then chốt về lắp đặt điện cần "
               "thiết để có được hệ thống lắp đặt điện tin cậy trong một cơ sở "
               "sản xuất công nghiệp sử dụng các quá trình tự động. Các tiêu "
               "chí EI này gồm chất lượng điện năng, phân phối điện ở cấp nhà "
               "máy, tiếp địa, ghép nối điện từ (electromagnetic coupling - "
               "EMC), điều hòa đường dây điện và đặc tính nhiễu."))
    b.append(p("Xin lưu ý rằng mục này không xem xét các yêu cầu EI đối với "
               "tòa nhà văn phòng hoặc các cơ sở máy tính lớn, chẳng hạn như "
               "những nơi thuộc bộ phận hệ thống thông tin."))

    b.append(h4("21.3 Tiếp địa và Liên kết", "21.3 Grounding and Bonding"))
    b.append(p("Tiếp địa đóng vai trò quan trọng đối với khả năng hoạt động "
               "an toàn và đúng đắn của EI."))
    b.append(p("Các hệ thống lắp đặt điện được tiếp địa đúng cách cho phép "
               "thiết bị bảo vệ - ví dụ cầu chì, cầu dao ngắt mạch, thiết bị "
               "đo lường, bộ ngắt mạch rò điện (ground fault interrupters - "
               "GFIs), cột thu lôi và thiết bị chống quá điện áp - hoạt động "
               "đúng chức năng. Một hệ thống EI được tiếp địa và thiết kế đúng "
               "cách sẽ đưa mạch điện về trạng thái an toàn, hở mạch (không có "
               "điện) trong các trường hợp:"))
    b.append(ul([
        "quá tải,",
        "ngắn mạch (trước khi thiết bị phát nổ),",
        "rò điện xuống đất, và",
        "quá điện áp đột biến (do ví dụ như sét đánh).",
    ]))
    b.append(p("An toàn nhân sự được quy định trong Bộ luật Điện Quốc gia "
               "(National Electrical Code - NEC) của Hiệp hội Phòng cháy "
               "Chữa cháy Quốc gia (National Fire Protection Association - "
               "NFPA) và Bộ luật Điện Canada (Canadian Electrical Code - CEC); "
               "cần hiểu đầy đủ và tích hợp những quy định này vào thiết kế EI."))

    b.append(h4("21.3.1 Tiếp địa", "21.3.1 Grounding"))
    b.append(p("Hệ thống điện được tiếp địa thì phải được nối với đất theo "
               "cách hạn chế điện áp do sét, sóng quá điện áp trên đường dây "
               "hoặc do chạm không chủ ý vào dây có điện áp cao hơn gây ra, "
               "đồng thời ổn định điện áp đối với đất trong điều kiện vận hành "
               "bình thường. (NEC Article 250-4(A)(1))"))

    b.append(h4("21.3.2 Được tiếp địa", "21.3.2 Grounded"))
    b.append(p("“Được tiếp địa” nghĩa là được nối với đất hoặc với một vật "
               "dẫn đóng vai trò thay thế cho đất. (NEC Article 100)"))

    b.append(h4("21.3.3 Dây dẫn tiếp địa", "21.3.3 Grounding Conductor"))
    b.append(p("Dây dẫn dùng để nối các bộ phận kim loại không mang dòng của "
               "thiết bị, máng dẫn và các vỏ bọc khác với dây dẫn được tiếp "
               "địa của hệ thống, với dây dẫn điện cực tiếp địa, hoặc với cả "
               "hai, tại thiết bị cấp điện (service equipment) hoặc tại nguồn "
               "của hệ thống được hình thành riêng. (NEC Article 100)"))

    b.append(h4("21.3.4 Liên kết", "21.3.4 Bonding"))
    b.append(p("Liên kết là sự nối vĩnh viễn các bộ phận kim loại với nhau để "
               "tạo thành một đường dẫn điện, bảo đảm tính liên tục về điện "
               "và khả năng dẫn an toàn mọi dòng điện có thể xuất hiện. (NEC "
               "Article 100)"))

    b.append(h4("21.4 Hệ thống tiếp địa", "21.4 Grounding Systems"))
    b.append(p("NEC yêu cầu phải thiết lập tiếp địa cho hệ thống (tốt nhất là "
               "tại điểm đầu vào dịch vụ) và chủ yếu quan tâm đến an toàn nhân "
               "sự cùng phòng cháy. Việc thiết lập điểm tham chiếu 0 V cho tín "
               "hiệu phải phối hợp với NEC. Điểm tham chiếu 0 V cần thiết để "
               "giảm nhiễu và các vòng tiếp địa, vốn không phải là mục tiêu "
               "mà NEC được xây dựng để quy định. Dù hai mục đích này nhìn "
               "chung hài hòa với nhau, đôi khi vẫn phát sinh vấn đề khi muốn "
               "đạt đồng thời cả hai. Mặc dù chương này sẽ đề cập đến một số "
               "cân nhắc và thực hành về tiếp địa (đây không phải là tài liệu "
               "tham khảo dứt khoát về tiếp địa), cần hiểu rằng chương chủ yếu "
               "quan tâm đến cách hệ thống tiếp địa hỗ trợ hiệu năng của các "
               "hệ thống tự động hóa."))
    b.append(p("Mục tiêu chính của mọi hệ thống tiếp địa tín hiệu là xây dựng "
               "được mặt phẳng tiếp địa sử dụng được. Do các tín hiệu tần số "
               "cao xuất hiện khắp nơi trong hệ thống điều khiển hiện đại, "
               "mục tiêu là thiết lập một điểm đẳng thế - thực chất là một "
               "khu vực lớn có cùng trở kháng - với nhiều điểm tiếp địa, bao "
               "gồm cả điểm đầu vào dịch vụ. Có nhiều cách để làm điều này và "
               "sẽ được đề cập tại những phần thích hợp của chương."))

    b.append(h4("21.4.1 Điện cực tiếp địa", "21.4.1 Grounding Electrode"))
    b.append(p("Phần tử tiếp địa chính cho tiếp địa của một cơ sở nhỏ là một "
               "điện cực đơn gồm thanh, ống hoặc tấm (điện cực chế tạo). Lưu ý "
               "rằng nếu điện cực tiếp địa đơn (tại đầu vào dịch vụ hoặc điểm "
               "vào của tiếp địa riêng biệt) có điện trở lớn hơn 25 ôm thì nên "
               "bổ sung thêm một điện cực khác. Tuy nhiên, NEC không nêu rõ "
               "phải làm gì nếu điện trở vẫn còn trên 25 ôm. Trên thực tế, "
               "hầu hết EI nên có điện trở tiếp địa 10 ôm (MIL HDBK 419A) và "
               "trong thực hành là 5 ôm hoặc thấp hơn."))

    b.append(h4("21.4.2 Bộ ba cọc tiếp địa", "21.4.2 Grounding Triads"))
    b.append(p("Một cọc tiếp địa đơn khó có thể thiết lập được mặt phẳng đẳng "
               "thế, thậm chí còn khó tạo được một tiếp địa hiệu quả. Trên "
               "thực tế, hầu hết các hệ thống công nghiệp dùng một bộ ba cọc "
               "(triad). Bộ ba gồm ba cọc tiếp địa (dài tối thiểu 3 m [10 ft] "
               "- dài hơn ở đất có điện trở suất cao) đóng xuống đất theo "
               "hình tam giác, cách nhau tối thiểu 3 m (10 ft). Sau đó các cọc "
               "được liên kết với nhau và dùng như một cọc duy nhất."))
    b.append(fig(1, FA.fig_f211()))

    b.append(h4("21.4.3 Mặt phẳng đẳng thế", "21.4.3 The Equipotential Plane"))
    b.append(p("Mặt phẳng đẳng thế là một bề mặt (thường) nằm bên dưới khu vực "
               "vận hành, gồm các tấm dẫn mỏng hoặc lưới đồng được liên kết "
               "với nhau tại nhiều điểm, thường bằng các bộ ba cọc. Mặt phẳng "
               "này bao gồm cả tiếp địa dịch vụ. Khu vực này có trở kháng rất "
               "thấp và về thực chất là một vùng tiếp địa lớn duy nhất."))
    b.append(p("Môi trường dẫn điện dùng cho mặt phẳng đẳng thế có thể là "
               "(a) lưới đồng chôn trong sàn bê tông, (b) sàn kim loại nâng "
               "như sàn máy tính, (c) lớp sàn phụ bằng lưới nhôm, đồng, đồng "
               "thiếc phốt pho hoặc tấm kim loại đặt bên dưới gạch hoặc thảm, "
               "hoặc (d) trần lưới phía trên thiết bị đặt trên sàn gạch. Kích "
               "thước ô lưới không được lớn hơn 1/20 bước sóng ở tần số cao "
               "nhất cần xét, và tối đa là bốn inch. Theo mục tiêu thiết kế, "
               "ô lưới không được lớn hơn bốn inch. (Mil HDBK 419A)"))
    b.append(p("Ở tần số cao, bề mặt dẫn điện lớn đặt dưới thiết bị cần tiếp "
               "địa sẽ có trở kháng đặc trưng thấp hơn nhiều so với một dây "
               "dẫn đơn. Điều này là do trở kháng đặc trưng (Z0) là hàm của "
               "L/C. Khi điện dung đối với đất tăng, Z0 sẽ giảm. Thông thường, "
               "điện dung đối với đất của mặt phẳng dẫn cao hơn của một dây "
               "dẫn đơn. Nếu kích thước mặt phẳng dẫn được tăng lên để bao "
               "phủ thêm diện tích, điện dung sẽ tăng. Ngoài ra, độ tự cảm "
               "sinh ra do chiều dài của tấm dẫn sẽ giảm khi chiều rộng tăng, "
               "làm Z0 giảm thêm."))
    b.append(p("Việc tăng đáng kể kích thước của một tấm dẫn (như trường hợp "
               "mặt phẳng dẫn) làm cho trở kháng đặc trưng tiến về một giá trị "
               "rất thấp. Trở kháng này duy trì ở mức thấp trong một phần lớn "
               "dải tần. Điều đó thiết lập mặt phẳng tham chiếu đẳng thế cho "
               "mọi thiết bị được liên kết vào đó. Bất kỳ dây dẫn “nhiễu” nào "
               "đi xuyên hoặc chạy dọc theo mặt phẳng tiếp địa đẳng thế sẽ có "
               "trường bị giới hạn giữa dây dẫn và mặt phẳng tiếp địa. (Tư liệu "
               "về mặt phẳng đẳng thế được trích và diễn giải từ Mil HDBK "
               "419A.)"))

    b.append(h4("21.4.4 Tiếp địa riêng biệt",
                "21.4.4 Separately Derived Grounds"))
    b.append(p("Trong kiểu tiếp địa chắc (solid ground) tại điểm đầu vào dịch "
               "vụ thông thường, dây trung tính và dây tiếp địa an toàn được "
               "nối trực tiếp vào điện cực tiếp địa tại điểm này, và đây là "
               "điểm duy nhất chúng kết nối với nhau trong toàn hệ thống. Việc "
               "này được thực hiện để khi có rò điện xuống đất trong hệ thống, "
               "thiết bị ngắt mạch (cầu dao ngắt mạch hoặc cầu chì) sẽ tác "
               "động, bảo vệ mạch. Ở một số quy trình điều này có thể gây vấn "
               "đề, đặc biệt nếu rò điện làm gián đoạn thiết bị điều khiển quy "
               "trình. Việc dừng ngay một quy trình nhìn chung không phải là ý "
               "hay. Thường thì người ta dùng tiếp địa riêng biệt."))
    b.append(fig(2, FA.fig_f212()))
    b.append(p("Lưu ý rằng đầu vào từ máy biến áp delta không có kết nối kim "
               "loại với hệ thống đã tiếp địa (có thể dùng máy phát điện thay "
               "cho máy biến áp), do đó tiếp địa là riêng biệt. Thay vì dây "
               "dẫn liền đến dây tiếp địa, có thể dùng trở kháng hoặc điện "
               "trở, khi đó rò điện xuống đất vẫn có thể tồn tại mà không làm "
               "ngắt hệ thống. Yêu cầu duy nhất là phải có hệ thống phát hiện "
               "rò điện (và đội ngũ nhân sự có năng lực)."))

    b.append(fig(3, FA.fig_f213()))

    b.append(h4("21.4.5 Khuyến nghị khác", "21.4.5 Other Recommendations"))
    b.append(p("Các tòa nhà có khung thép phải được thiết kế sao cho thép "
               "liên tục về điện."))
    b.append(p("Nên dùng tiếp địa một điểm cho các tủ điện cấp nguồn cho thiết "
               "bị đo và các máy biến áp phân phối cung cấp cho các thiết bị "
               "điện tử lập trình được (programmable electronic - PE)."))
    b.append(p("Mọi dây thông tin liên lạc giữa các mặt phẳng tiếp địa, chẳng "
               "hạn như giữa các tòa nhà hoặc các hệ thống có cách tiếp địa "
               "khác nhau, phải là loại không kim loại - ví dụ cáp quang có "
               "bộ phận chịu lực không kim loại."))
    b.append(p("Mọi thiết bị PE và thiết bị phân phối liên quan phải có bảo vệ "
               "quá điện áp với kích thước phù hợp để:"))
    b.append(ul([
        "bảo vệ ngay thiết bị hoặc phần thiết bị ở phía tải của bộ bảo vệ quá "
        "điện áp",
        "phối hợp với thiết bị phía trước, chẳng hạn cột thu lôi của trạm "
        "biến áp",
    ]))

    b.append(h4("21.4.6 Thiết bị", "21.4.6 Equipment"))
    b.append(p("EI phải dùng thiết bị phù hợp với ứng dụng (ví dụ NE Code, "
               "Article 500). Tuy nhiên, thiết bị PE cần thêm các cân nhắc để "
               "đạt được mức an toàn và chức năng mong muốn. Những cân nhắc "
               "đó gồm:"))
    b.append(ul([
        "lắp đặt sao cho loại bỏ rung động và dòng tiếp địa - ví dụ lắp thiết "
        "bị PE vào mặt sau tủ thông qua giá đỡ cách ly rung động không dẫn "
        "điện",
        "lắp ráp đúng theo hướng dẫn của nhà sản xuất để tránh các vấn đề "
        "tương thích điện từ (electromagnetic compatibility - EMC)",
        "đi dây sao cho nhiệt thoát ra đúng cách trong tủ chứa thiết bị PE",
        "tiếp địa một điểm khi có thể",
        "cách ly khỏi các nguồn EMC",
        "tách riêng các mức điện áp để tránh vấn đề EMC (xem hướng dẫn lắp "
        "đặt của nhà sản xuất)",
    ]))

    b.append(h4("21.4.7 Tiếp địa vỏ tủ", "21.4.7 Enclosure Grounding"))
    b.append(p("Việc tiếp địa tủ được minh họa trong sơ đồ dưới đây. Không "
               "cần một thanh tiếp địa cách ly (với tủ) ở đáy tủ, vì tủ được "
               "liên kết vào mặt phẳng đẳng thế và là một phần của mặt phẳng "
               "đó. Các đường về tín hiệu và lớp che chắn được nối như trong "
               "sơ đồ."))
    b.append(fig(4, FA.fig_f214()))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("21.1 Introduction", "21.1 Introduction"))
    b.append(p("This chapter is about electrical installations (EI) in "
               "industrial facilities. It is designed to provide the necessary "
               "information to ensure automation processes do not fail due to "
               "faulty electrical installation practices."))
    b.append(p("Covered in this chapter are the basics of grounding, both for "
               "safety and signal noise reduction, including salient aspects "
               "such as power quality and uninterrupted power supply (UPS) "
               "systems, along with a cursory look at electrical circuit "
               "protection and enclosures."))

    b.append(h4("21.2 Scope", "21.2 Scope"))
    b.append(p("This section addresses key electrical installation criteria "
               "necessary to achieve a reliable electrical installation in an "
               "industrial manufacturing facility utilizing automated "
               "processes. These EI criteria include power quality, "
               "plant-level electrical distribution, grounding, "
               "electromagnetic coupling (EMC), power line conditioning, and "
               "noise characteristics."))
    b.append(p("Please note that this section does not consider EI "
               "requirements for office buildings or large computer "
               "facilities, such as those found in system information "
               "departments."))

    b.append(h4("21.3 Grounding and Bonding", "21.3 Grounding and Bonding"))
    b.append(p("Grounding plays an important role in the ability of EI to "
               "function safely and properly."))
    b.append(p("Properly grounded electrical installations allow protective "
               "devices\u2014for example, fuses, circuit breakers, metering, "
               "ground fault interrupters (GFIs), lightning arrestors, and "
               "surge protectors to function properly. A properly grounded and "
               "designed EI will place the circuit in a safe, open (no power) "
               "condition during:"))
    b.append(ul([
        "overloads,",
        "short circuits (before equipment explodes),",
        "ground faults, and",
        "surges (caused by, for example, a lightning strike).",
    ]))
    b.append(p("Personnel safety is outlined in the National Fire Protection "
               "Association (NFPA) National Electrical Code (NEC) and the "
               "Canadian Electrical Code (CEC) and should be completely "
               "understood and integrated into the EI design."))

    b.append(h4("21.3.1 Grounding", "21.3.1 Grounding"))
    b.append(p("Electrical systems that are grounded shall be connected to "
               "the earth in a manner that will limit the voltage imposed by "
               "lightning, line surges, or unintentional contact with higher "
               "voltage lines and that will stabilize the voltage to earth "
               "during normal operation. (NEC Article 250-4(A)(1))"))

    b.append(h4("21.3.2 Grounded", "21.3.2 Grounded"))
    b.append(p("Grounded means connected to the earth or to some conducting "
               "body that serves in place of the earth. (NEC Article 100)"))

    b.append(h4("21.3.3 Grounding Conductor", "21.3.3 Grounding Conductor"))
    b.append(p("The conductor used to connect non-current-carrying metal "
               "parts of equipment, raceways, and other enclosures to the "
               "system grounded conductor, the grounding electrode conductor, "
               "or both, at the service equipment or at the source of a "
               "separately derived system. (NEC Article 100)"))

    b.append(h4("21.3.4 Bonding", "21.3.4 Bonding"))
    b.append(p("Bonding is the permanent joining of metallic parts to form an "
               "electrically conductive path which will assure electrical "
               "continuity and the capacity to conduct safely any current "
               "likely to be imposed. (NEC Article 100)"))

    b.append(h4("21.4 Grounding Systems", "21.4 Grounding Systems"))
    b.append(p("NEC requires the system ground be established (preferably at "
               "the service entrance), and is concerned primarily with "
               "personnel safety and fire protection. Establishing a signal "
               "zero volt reference must work in conjunction with the NEC. "
               "The zero volt reference is necessary to reduce noise and "
               "ground loops, which are not the goals NEC was designed to "
               "specify. Although the two purposes are generally in harmony, "
               "at times there are issues in satisfying both objectives. "
               "While we will cover some grounding considerations and "
               "practices in this chapter (this is not the definitive "
               "grounding reference) it should be understood that the chapter "
               "is primarily concerned with how the grounding system augments "
               "the performance of automation systems."))
    b.append(p("The main thrust of all signal grounding systems is to develop "
               "a workable ground plane. Due to the high frequency signals "
               "that abound in modern control systems, the aim is to establish "
               "an equipotential point\u2014effectively a large area of the same "
               "impedance\u2014with multiple grounds including the service "
               "entrance point. There are many ways to do this, which will be "
               "addressed at the appropriate point in the chapter."))

    b.append(h4("21.4.1 Grounding Electrode", "21.4.1 Grounding Electrode"))
    b.append(p("The primary grounding element for a small facilities ground "
               "is a single electrode consisting of a rod, pipe, or plate "
               "(made electrodes). Note that if a single ground electrode (at "
               "the service entrance or entry point of a separately derived "
               "ground) has a resistance greater than 25 ohms it should be "
               "augmented by an additional electrode. However, the NEC does "
               "not say what to do if the resistance is still above 25 ohms. "
               "In fact, most EI should have a ground resistance of 10 ohms "
               "(MIL HDBK 419A) and in practice, 5 ohms or less."))

    b.append(h4("21.4.2 Grounding Triads", "21.4.2 Grounding Triads"))
    b.append(p("A single ground rod is scarcely able to establish an "
               "equipotential plane or even an effective ground. In fact, in "
               "most industrial systems a triad is used. A triad consists of "
               "three ground rods (a minimum of 3 meters [10 ft] long\u2014longer "
               "in high resistive soils) driven in the ground in a triangular "
               "configuration a minimum of 3 meters (10 ft) apart. They are "
               "then bonded together and used as a single rod."))
    b.append(fig(1, FA.fig_f211()))

    b.append(h4("21.4.3 The Equipotential Plane",
                "21.4.3 The Equipotential Plane"))
    b.append(p("The equipotential plane is a surface underneath (typically) "
               "the operating area consisting of conducting thin sheets or "
               "copper screen bonded together at multiple points typically by "
               "triads. It includes the service ground. This area has very low "
               "impedance and is effectively one large ground area."))
    b.append(p("The conducting media used for an equipotential plane can be "
               "(a) a copper grid embedded in the concrete floor, (b) a raised "
               "metal floor such as computer floor, (c) a subfloor of "
               "aluminum, copper, phosphor bronze screen, or sheet metal laid "
               "underneath the floor tile or carpet, or (d) a ceiling grid "
               "above tile equipment. The grid openings should not be larger "
               "than 1/20 wavelength at the highest frequency of concern, up "
               "to four inches. As a design objective the grid openings should "
               "not be larger than four inches. (Mil HDBK 419A)"))
    b.append(p("At higher frequencies, this large conducting surface under "
               "the equipment to be grounded will present much lower "
               "characteristic impedance than a single wire. This is due to "
               "characteristic impedance (Z0) being a function of L/C. As the "
               "amount of capacitance to earth increases, Z0 will decrease. "
               "Typically, the capacitance to ground of the conducting plane "
               "to earth is higher than that of a single conductor. If the "
               "size of the conducting plane is increased and allowed to "
               "encompass more area, the capacitance will increase. Also, the "
               "inductance generated by length of the conducting sheet will "
               "decrease with width further decreasing Z0."))
    b.append(p("Significantly increasing the dimensions of a conducting sheet "
               "(as it will be with the conducting plane) causes the "
               "characteristic impedance to approach a very low value. It "
               "will remain quite low throughout a large portion of the "
               "spectrum. This will establish an equipotential reference plane "
               "for all equipment bonded to it. Any \u201cnoisy\u201d conductor "
               "through or along the equipotential ground plane will have its "
               "fields constrained between the conductor and the ground "
               "plane. (The material on the equipotential plane has been "
               "extracted and paraphrased from Mil HDBK 419A.)"))

    b.append(h4("21.4.4 Separately Derived Grounds",
                "21.4.4 Separately Derived Grounds"))
    b.append(p("In a standard service entrance point solid ground, the "
               "neutral and safety ground are tied directly to the grounding "
               "electrode at this point, which is the only point they connect "
               "within the system. This is done so if there is a ground fault "
               "in the system, the circuit interrupter will open (circuit "
               "breaker or fuse), protecting the circuit. In some processes "
               "this could pose a problem, particularly if the ground fault "
               "causes an interruption to equipment controlling a process. "
               "Halting a process immediately is not generally a good idea. "
               "Typically a separately derived ground is used."))
    b.append(fig(2, FA.fig_f212()))
    b.append(p("Note that the input from the delta transformer has no "
               "metallic connection to the grounded system (a generator could "
               "be used in place of a transformer), so the ground is separately "
               "derived. In place of the solid wire to the grounding "
               "conductor, an impedance or resistance could be used that would "
               "then allow a ground fault to exist without interrupting the "
               "system. The only requirement is a ground fault detection "
               "system (and a competent workforce) must be in place."))

    b.append(fig(3, FA.fig_f213()))

    b.append(h4("21.4.5 Other Recommendations",
                "21.4.5 Other Recommendations"))
    b.append(p("Steel framed buildings shall be designed so the steel is "
               "electrically continuous."))
    b.append(p("Single point grounds are recommended for instrument power "
               "panel(s) distribution transformer(s) servicing programmable "
               "electronic (PE) devices."))
    b.append(p("All communication wiring between ground planes, such as "
               "buildings and systems with different grounding approaches, "
               "shall be nonmetallic\u2014for example, fiber optic with "
               "nonmetallic strength members."))
    b.append(p("All PE devices and related distribution equipment shall have "
               "surge protection sized to:"))
    b.append(ul([
        "protect the device or equipment immediately on the load side of the "
        "surge protector",
        "coordinate with the upstream device, such as substation lightning "
        "arrestors",
    ]))

    b.append(h4("21.4.6 Equipment", "21.4.6 Equipment"))
    b.append(p("The EI shall use equipment suitable for the application "
               "(e.g., NE Code, Article 500). However, PE equipment requires "
               "additional considerations to achieve the desired safety and "
               "functionality. These considerations include:"))
    b.append(ul([
        "mounting to eliminate vibration and ground currents\u2014e.g., PE "
        "device mounting on an enclosure backplane via nonconductive vibration "
        "isolation mounts",
        "assembly exactly per manufacturer\u2019s instructions to eliminate "
        "electromagnetic compatibility (EMC) problems",
        "wiring routing to allow proper heat dissipation in the cabinet "
        "housing PE devices",
        "single point grounds where possible",
        "isolation from EMC sources",
        "voltage level separation to eliminate EMC problems (see "
        "manufacturers installation instructions)",
    ]))

    b.append(h4("21.4.7 Enclosure Grounding", "21.4.7 Enclosure Grounding"))
    b.append(p("Cabinet grounding is illustrated in the diagram below. There "
               "is no need for an insulated (from the cabinet) grounding strip "
               "in the bottom of the cabinet, because the cabinet is bonded to "
               "the equipotential plane and is part of that plane. Signal "
               "returns and shields are connected as shown in the diagram."))
    b.append(fig(4, FA.fig_f214()))

    return "".join(b)
