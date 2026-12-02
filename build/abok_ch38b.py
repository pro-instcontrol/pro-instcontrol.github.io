# -*- coding: utf-8 -*-
"""ABOK Unit 38 - Appendix A, Control Equipment Structure.

Prose module B: A.4 Large Systems, A.5 Central Computer Control,
A.6 PLC Control and A.7 SCADA Systems (printed pp.486-489,
PDF pp.502-505), in Vietnamese and English. Each language body
has exactly four h4 headings and four figures (A-5 through A-8).
"""
from abok_common import h4, p, ul, fig
import abokfig38b as F


def body_vi():
    b = []

    b.append(h4("A.4 Hệ thống quy mô lớn",
                "A.4 Large Systems"))
    b.append(p("Khi nhà máy trở nên rất lớn và phức tạp hơn, thách thức đặt "
               "ra cho người vận hành là theo dõi tất cả các hoạt động và "
               "phối hợp nhiều quá trình đơn vị riêng lẻ. Điều này có nghĩa "
               "là nhiều vòng điều khiển đơn riêng lẻ cần có một người, hoặc "
               "một số người, phải “đi tuần quanh nhà máy” và ghi chép tất "
               "cả dữ liệu vào một bảng ghi chép để đưa ra quyết định (Hình "
               "A-5). Sau đó cần thêm một chuyến đi tuần nữa để điều chỉnh "
               "tất cả các van và cơ cấu truyền động. Điều này tốn thời gian "
               "và hạn chế hiệu quả sản xuất của nhà máy."))
    b.append(fig(5, F.fig_f3805()))
    b.append(p("Sau Chiến tranh Thế giới thứ hai, các hệ thống điều khiển "
               "điện tử trở nên bền chắc và thực tiễn hơn cho môi trường "
               "công nghiệp. Có thể thực hiện nhiều phép đo hơn vì chi phí "
               "của cảm biến đang giảm. Điều này cũng cho phép ngành công "
               "nghiệp phát triển các loại cảm biến mới để đo các thông số "
               "mà trước đây không thể đo được. Hơn nữa, việc đo liên tục "
               "nhiều thông số hơn trực tuyến trở nên khả thi, thay vì phải "
               "lấy mẫu trong phòng thí nghiệm một cách tẻ nhạt và chờ kết "
               "quả."))
    b.append(p("Kích thước của các bộ điều khiển điện tử mới này nhỏ hơn, "
               "nên nhiều bộ hơn có thể lắp vừa trên một bảng điều khiển "
               "trong diện tích nhỏ hơn. Tất cả những điều đó dẫn đến một "
               "phòng điều khiển phức tạp hơn, cũng như nhu cầu dẫn thêm "
               "nhiều dây đến vị trí đó. Điều này gây ra các vấn đề quản lý "
               "thông tin cho người vận hành và thách thức về mặt hậu cần "
               "trong quản lý tín hiệu cho kỹ sư thiết bị đo."))
    b.append(p("Khi những thay đổi công nghệ làm giảm giá máy tính, việc "
               "sử dụng chúng trở nên phổ biến hơn tại các cơ sở lớn và "
               "phức tạp. Điều này cũng cho phép phát triển thêm khái niệm "
               "phòng điều khiển tập trung, duy nhất."))

    b.append(h4("A.5 Điều khiển bằng máy tính trung tâm",
                "A.5 Central Computer Control"))
    b.append(p("Máy tính trung tâm lớn đóng vai trò quan trọng đối với các "
               "nhà máy lớn và các công ty tiện ích điện. Mặc dù giờ đây "
               "các máy tính này có thể xử lý dữ liệu mới, hầu hết máy tính "
               "lại được thiết kế cho các nghiệp vụ giao dịch thay vì cho "
               "điều khiển quá trình mang tính dẫn hướng. Trong những năm "
               "1960 và 1970, hai loại máy tính đã xuất hiện cho điều khiển "
               "quá trình:"))
    b.append(ul([
        "Điều khiển số trực tiếp.",
        "Điều khiển tương tự định hướng số, thường được gọi phổ biến là "
        "Điều khiển giám sát.",
    ]))
    b.append(fig(6, F.fig_f3806()))
    b.append(p("Khái niệm phòng điều khiển trung tâm cho cái nhìn tốt hơn "
               "nhiều về toàn bộ hoạt động của nhà máy, nhưng khi tất cả "
               "các khu vực xa của nhà máy được nối vào một phòng duy nhất, "
               "chi phí rất cao vì các yếu tố sau:"))
    b.append(ul([
        "Nhiều đường cáp điều khiển, máng dây và thiết bị xử lý dây dẫn.",
        "Thiết kế kỹ thuật phức tạp hơn.",
        "Nhân công lành nghề để lắp đặt đường dây và thực hiện các đầu nối.",
        "Khó khăn khi thay đổi chiến lược điều khiển.",
    ]))
    b.append(p("Một vấn đề nghiêm trọng cũng xuất hiện—lỗi của máy tính có "
               "thể làm dừng toàn bộ nhà máy! Để khắc phục hạn chế này, "
               "người ta thường dùng bộ điều khiển dự phòng cùng với hệ "
               "thống máy tính. Kết quả là các công ty thường phải nhân đôi "
               "hệ thống điều khiển (nghĩa là mua hai bộ thiết bị điều "
               "khiển cho mọi thứ) để làm hệ thống đáng tin cậy. Sự dự phòng "
               "này thường đòi hỏi thiết bị đo tương tự để duy trì hoạt động "
               "của nhà máy và làm cho việc thay đổi chiến lược điều khiển "
               "trở nên khó khăn hơn."))
    b.append(p("Điều khiển và giám sát bằng máy tính tập trung có một số ưu "
               "điểm và nhược điểm:"))
    b.append(ul([
        "Về mặt tích cực: có cái nhìn trung tâm có tổ chức hơn về các hoạt "
        "động; chiến lược điều khiển trở nên linh hoạt hơn; báo động trở "
        "nên linh hoạt và hiệu quả hơn nhiều; và khả năng lưu giữ lịch sử "
        "sự kiện có ý nghĩa được tăng lên.",
        "Về mặt tiêu cực: có một lượng dây dẫn lớn; nhà máy phải đối mặt "
        "với rủi ro đáng kể; và hệ thống không thực sự “có khả năng mở "
        "rộng”, nghĩa là bạn không thể mở rộng thêm một chút mà không phải "
        "lập trình lại toàn bộ máy tính. Tất cả những mặt tiêu cực này đều "
        "tốn tiền.",
    ]))
    b.append(p("Tuy nhiên, điều khiển dạng máy tính đã trở nên cần thiết "
               "hơn, vì khi mỗi ngành công nghiệp trưởng thành, nó cần "
               "tối ưu hóa phương pháp chế biến của mình. Chi phí nguyên "
               "liệu thô, chi phí chất thải, chi phí ô nhiễm, chi phí tuân "
               "thủ các quy định của chính phủ—tất cả đều là những yếu tố "
               "ngày càng quan trọng trong hiệu quả hoạt động."))

    b.append(h4("A.6 Điều khiển PLC",
                "A.6 PLC Control"))
    b.append(p("Khi sự chấp nhận transistor tăng lên, “hộp rơ-le” đã phát "
               "triển thành các bộ điều khiển logic lập trình được. Chúng "
               "chủ yếu được dùng để điều khiển rời rạc trong tự động hóa "
               "nhà máy, và có thời điểm 70% tổng số PLC được dùng trong "
               "sản xuất ô tô. PLC được thiết kế để hoạt động độc lập, về "
               "cơ bản có giao diện người vận hành dạng khởi động-dừng và "
               "ít cần mạng truyền thông. Mỗi hộp được cấu hình độc lập. "
               "Chúng cung cấp mạch quét rất nhanh cho điều khiển rô-bốt và "
               "các máy điều khiển số dùng để chế tạo chi tiết. Được thiết "
               "kế để hoạt động trong một tế bào công việc (trạm làm việc "
               "của một nhân viên sản xuất), thông thường người ta dùng "
               "một PLC cho mỗi chức năng. Các tế bào công việc trong sản "
               "xuất tương đương với một quá trình đơn vị trong nhà máy "
               "điều khiển liên tục cho các chức năng như quản lý đầu đốt "
               "và điều khiển lò phản ứng."))
    b.append(p("Các chương “Thiết bị vào/ra rời rạc và các phép đo sản xuất "
               "nói chung” và “Điều khiển rời rạc và trình tự” cung cấp thêm "
               "thông tin về PLC. Một lợi thế lớn của PLC là đơn giá thấp, "
               "vì theo truyền thống chúng được bán như hàng hóa thông "
               "thường. PLC thường do các tích hợp hệ thống bên thứ ba địa "
               "phương lắp đặt, và theo thường lệ được cấu hình bằng Ladder "
               "Logic (Bắc Mỹ) hoặc Boolean (Châu Âu). Ngày nay hầu hết đã "
               "chuyển sang “tiêu chuẩn” IEC 61131-3, dùng năm ngôn ngữ "
               "giúp việc cấu hình các chức năng phức tạp hơn dễ dàng hơn. "
               "Có thêm thông tin về chủ đề này trong chương sách."))
    b.append(p("Một lợi thế khác của PLC, ít nhất là trong thế giới tự động "
               "hóa nhà máy, là khả năng của người dùng được chọn trạm "
               "người vận hành (giao diện người-máy [HMI]) từ nhiều nhà "
               "cung cấp khác nhau. Đối với điều khiển quá trình, nhà cung "
               "cấp PLC có khả năng tự cung cấp HMI do chính họ thiết kế "
               "để tương thích tốt hơn với mức độ tinh vi cao hơn cần thiết "
               "cho quản lý báo động hoặc xử lý theo mẻ."))
    b.append(p("PLC trở nên rất linh hoạt cho nhiều ứng dụng như dây "
               "chuyền đóng gói, dẫn đến việc chúng được dùng trong các "
               "ứng dụng thực phẩm và dược phẩm. Điều này lại dẫn đến nhu "
               "cầu điều khiển tinh vi hơn và một số chức năng vòng đơn. "
               "Các công ty yêu cầu nhà cung cấp PLC cung cấp điều khiển "
               "liên tục tinh vi hơn, và họ đã tiến vào thị trường xử lý "
               "theo mẻ. Di sản cấu hình từng bộ điều khiển một cách độc "
               "lập vẫn tiếp tục (Hình A-7). Hầu hết các ứng dụng tự động "
               "hóa nhà máy không cần dự phòng, nên đây từ trước đến nay "
               "không phải là điểm mạnh của PLC. Dự phòng tinh vi thường "
               "là yêu cầu trong hầu hết các ứng dụng điều khiển quá trình, "
               "và các nhà cung cấp PLC đang tiến vào những phân khúc thị "
               "trường đó đã bắt đầu giải quyết thách thức này."))
    b.append(fig(7, F.fig_f3807()))
    b.append(p("Khi các ứng dụng PLC trở nên phức tạp hơn, nhà cung cấp của "
               "chúng đã phát triển các mạng và giao diện người vận hành "
               "đồ họa phù hợp."))

    b.append(h4("A.7 Hệ thống SCADA",
                "A.7 SCADA Systems"))
    b.append(p("Thật không may, khi các nhà cung cấp HMI bắt đầu gọi sự "
               "ghép nối tạm bợ của họ giữa PC với PLC là hệ thống “SCADA”, "
               "sự nhầm lẫn đã phát sinh trong ngành. Một phần là do định "
               "nghĩa đơn giản của từ viết tắt này: giám sát và thu thập dữ "
               "liệu. Cách gọi ban đầu cho các hệ thống PC với PLC trong "
               "một nhà máy là thu thập và điều khiển dữ liệu (DAC)."))
    b.append(p("SCADA truyền thống, đã tồn tại hơn nửa thế kỷ, luôn được "
               "dùng để truyền dữ liệu trên quãng đường dài. Các ứng dụng "
               "phổ biến gồm hệ thống truyền tải điện (truyền tải và phân "
               "phối), đường ống dẫn dầu và khí đốt, và hệ thống phân phối "
               "nước. SCADA có thể dùng trong bất kỳ tình huống nào mà việc "
               "giám sát và điều khiển được thực hiện trên khoảng cách lớn."))
    b.append(p("Một hệ thống gồm một đơn vị kết thúc chính (MTU) và một "
               "hoặc nhiều đơn vị kết thúc từ xa. MTU thường nằm trong "
               "phòng điều khiển, được nối với nhiều chức năng cần thiết "
               "tại đó (Hình A-8). Ngoài các hệ thống điều khiển lớn, có "
               "thể không chỉ có người vận hành, nhân viên bảo trì, kỹ sư "
               "và quản lý, mà còn có cả nhân viên kế toán, việc lưu giữ "
               "hồ sơ quản lý của chính phủ, và nhiều chức năng của việc "
               "chuyển giao quyền sở hữu, tùy theo ứng dụng."))
    b.append(fig(8, F.fig_f3808()))
    b.append(p("Các hệ thống truyền dẫn qua nhiều loại môi trường như "
               "đường dây cố định (landlines), hệ thống điện thoại (có dây "
               "hoặc không dây), vi ba, radio và vệ tinh. Vì khoảng cách "
               "xa, bất kỳ điều khiển quá trình nào thực hiện từ xa cũng "
               "phải cẩn trọng là điều khiển độc lập, do độ trễ thời gian "
               "từ khoảng cách và việc chia sẻ truyền thông (quét nhiều "
               "RTU). Đây là đặc tính thiết yếu, đòi hỏi các kỹ thuật "
               "truyền thông cụ thể để bảo đảm tính toàn vẹn của thông tin "
               "và chỉ dẫn đưa ra cho bất kỳ hành động điều khiển nào."))
    b.append(p("Ngoài ra, nhờ các tiến bộ trong công nghệ vi xử lý, RTU "
               "ngày nay có thể có nhiều chức năng hơn nhiều so với việc "
               "chỉ báo cáo giá trị từ xa và bật tắt công tắc như các thế "
               "hệ đi trước. Có các cấp độ khác nhau của RTU “thông minh”, "
               "cũng như có các khả năng khác nhau và ngày càng mở rộng "
               "của bộ phát “thông minh” và phần tử đầu cuối. Một số bộ "
               "điều khiển độc lập từ xa rất tinh vi có thể được bổ sung "
               "vào các chức năng của RTU."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("A.4 Large Systems",
                "A.4 Large Systems"))
    b.append(p("When plants became very large and more complex, the "
               "challenge was for the operator to keep track of all the "
               "operations and coordinate the many individual unit "
               "processes. This meant the many individual single control "
               "loops required someone, or several people, to “tour the "
               "plant” and record all the data on a clipboard to make a "
               "decision (Figure A-5). Then another tour was needed to "
               "adjust all the valves and drives. This took time and "
               "limited effective plant production."))
    b.append(fig(5, F.fig_f3805()))
    b.append(p("Following World War II, electronic controls became more "
               "rugged and practical for industrial environments. More "
               "measurements were becoming possible because the cost of "
               "sensors was coming down. This also allowed the industry "
               "to develop newer types of sensors for measuring parameters "
               "not previously measurable. Further, it was becoming "
               "possible to continuously measure more parameters online, "
               "rather than tediously take laboratory samples and wait for "
               "results."))
    b.append(p("The size of these new electronic controllers was smaller, "
               "so more of them could fit on a panel, in a smaller area. "
               "All of this led to a more complex control room, as well as "
               "the need to bring more wires to that location. This "
               "presented information management problems to the operators "
               "and the logistics challenge of signal management to the "
               "instrument engineer."))
    b.append(p("As changes in technology decreased the price of computers, "
               "their use became more common in large and complex "
               "facilities. This also allowed the further development of "
               "the single, centralized control room."))

    b.append(h4("A.5 Central Computer Control",
                "A.5 Central Computer Control"))
    b.append(p("Large central computers were important for large plants "
               "and power utilities. While these computers were now able "
               "to cope with the new data, most computers were designed "
               "for transactional businesses rather than navigational "
               "process control. During the 1960s and 1970s, two types of "
               "computers emerged for process control:"))
    b.append(ul([
        "Direct digital control",
        "Digitally directed analog control, more popularly called "
        "Supervisory Control",
    ]))
    b.append(fig(6, F.fig_f3806()))
    b.append(p("The central control room concept gave a much better "
               "picture of the overall plant operation, but when all the "
               "distant portions of the plant were connected to this one "
               "room, the cost was high because of the following factors:"))
    b.append(ul([
        "Many control cable runs, wire trays, and handling devices",
        "More complex engineering design",
        "Craft labor of installing lines and making terminations",
        "Problems making changes in the control strategy",
    ]))
    b.append(p("A serious problem also presented itself—a failure in the "
               "computer could shut down the entire plant! To overcome "
               "this limitation, backup controllers were often used with "
               "the computer system. As a result, companies frequently "
               "had to duplicate control systems (which meant buying two "
               "sets of controls for everything) to make systems reliable. "
               "This redundancy often required analog instruments to keep "
               "the plant running and made changes to control strategy "
               "more difficult."))
    b.append(p("Centralized computer control and monitoring had several "
               "advantages and disadvantages:"))
    b.append(ul([
        "On the plus side: there was a more organized central view of the "
        "operations; control strategies became more flexible; alarms "
        "became much more flexible and effective; and there was increased "
        "ability to have meaningful history of events.",
        "On the negative side: there was a large amount of wiring; there "
        "was considerable risk to the plant; and it was not very "
        "“scalable,” meaning you could not scale up a little bit more "
        "without reprogramming the whole computer. All of these negatives "
        "cost money.",
    ]))
    b.append(p("Computer-like control has become more necessary, however, "
               "because as each industry matures, it needs to optimize its "
               "processing methods. Cost of raw materials, cost of waste, "
               "cost of pollution, cost of compliance to government "
               "regulations—all are growing factors in the efficiencies of "
               "operations."))

    b.append(h4("A.6 PLC Control",
                "A.6 PLC Control"))
    b.append(p("As the acceptance of transistors increased, the “box of "
               "relays” grew to be programmable logic controllers. They "
               "were primarily used for discrete control in factory "
               "automation, and at one time 70% of all PLCs were used in "
               "automobile manufacturing. PLCs were designed to be stand "
               "alone, and essentially had start-and-stop operator "
               "interfaces and little need for communication networks. "
               "Each box was configured independently. They provided very "
               "fast scanning circuitry for robotic control and numeric "
               "control machines for manufacturing parts. Designed to "
               "perform in a work cell (workstation for one manufacturing "
               "employee), common practice was to have one PLC per "
               "function. Work cells in manufacturing are comparable to a "
               "unit process in a continuous control plant for such "
               "functions as burner management and reactor control."))
    b.append(p("The chapters “Discrete Input and Output Devices and "
               "General Manufacturing Measurements” and “Discrete and "
               "Sequence Control” provide more information about PLCs. A "
               "large advantage to PLCs has been their low unit price, "
               "because they have traditionally been sold as commodities. "
               "PLCs are usually installed by local third-party system "
               "integrators, and they have usually been configured in "
               "Ladder Logic (North America) or Boolean (Europe). Today "
               "most have migrated to the IEC 61131-3 “standard,” using "
               "the five languages that make it easier to configure more "
               "sophisticated functions. There is more information on this "
               "topic in the chapter."))
    b.append(p("Another advantage of PLCs, at least in the "
               "factory-automation world, is the user’s ability to choose "
               "an operator station (human-machine interface [HMI]) from a "
               "wide selection of different suppliers. For process "
               "control, the PLC supplier is likely to provide an HMI of "
               "its own design for better compatibility to the greater "
               "sophistication needed for alarm management or batch "
               "processing."))
    b.append(p("PLCs became very versatile for many applications such as "
               "packaging lines, which led them into food and "
               "pharmaceutical applications. This in turn led to the need "
               "for more sophisticated control and some single-loop "
               "functions. Companies demanded more sophisticated "
               "continuous control from PLC suppliers who have headed into "
               "the batch markets. The legacy of configuring each "
               "controller independently persists (Figure A-7). Most "
               "factory-automation applications did not need redundancy, "
               "so this has not been a strength of PLCs of the past. "
               "Sophisticated redundancy is often a requirement in most "
               "process control applications, and those PLC suppliers "
               "moving towards those market spaces have begun meeting the "
               "challenge."))
    b.append(fig(7, F.fig_f3807()))
    b.append(p("As PLC applications became more complex, their suppliers "
               "have been developing appropriate networks and graphic "
               "operator interfaces."))

    b.append(h4("A.7 SCADA Systems",
                "A.7 SCADA Systems"))
    b.append(p("Unfortunately, when suppliers of HMIs began to refer their "
               "lash-up of PCs with PLCs as “SCADA” systems, confusion "
               "arose in the industry. This is in part because of the "
               "simple definition of this acronym for supervisory control "
               "and data acquisition. The original reference for systems "
               "of PCs with PLCs within a plant was data acquisition and "
               "control (DAC)."))
    b.append(p("Traditional SCADA, which has been in existence for more "
               "than a half century, has always been used to transmit data "
               "over long distances. Common uses include power transmission "
               "systems (transmission and distribution), oil and gas "
               "pipelines, and water distribution systems. SCADA can be "
               "used in any situation where monitoring and control is done "
               "over large distances."))
    b.append(p("A system is made up of a master termination unit (MTU) and "
               "one or more remote termination units. The MTU will likely "
               "be in the control room, connected to the many functions "
               "needed there (Figure A-8). Beyond large control systems, "
               "there can be not only operators, maintenance folks, "
               "engineers and managers, but also accountants, government "
               "regulatory record keeping, and the many functions of "
               "custody transfer, depending upon the application."))
    b.append(fig(8, F.fig_f3808()))
    b.append(p("Systems transmit over many kinds of media such as "
               "landlines, phone systems (wire or wireless), microwave, "
               "radio, and satellite. Because of the distances, any process "
               "control done remotely must carefully be stand-alone "
               "control because of the time lag from distances and sharing "
               "of communications (scanning many RTUs). This is an "
               "essential feature, requiring specific communication "
               "techniques to ensure the integrity of information and "
               "direction given for any control action."))
    b.append(p("Also because of developments in microprocessor technology, "
               "RTUs today can come with many more functions than merely "
               "remotely reporting values and turning switches on and off "
               "as their earlier cousins did. There are different levels "
               "of “smart” RTUs, just as there are different and expanding "
               "capabilities with “smart” transmitters and end elements. "
               "Some very sophisticated remote stand-alone controllers can "
               "be added to the RTU functions."))

    return "".join(b)
