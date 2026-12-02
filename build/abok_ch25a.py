# -*- coding: utf-8 -*-
"""ABOK Unit 25 - Manufacturing Execution Systems &amp; Business Integration.

Prose writer A: sections 25.1 through 25.3 in Vietnamese and English.
Figures 25-1 and 25-2 are inserted at their first prose mentions.
The integration shell supplies the title page, the later sections,
the author bio, the source note and the copyright line.
"""
from abok_common import h4, p, ul, fig
import abokfig25 as F


def body_vi():
    b = []

    b.append(h4("25.1 Giới thiệu", "25.1 Introduction"))
    b.append(p("Tự động hóa không chỉ dừng lại ở điều khiển thiết bị; nó còn "
               "gồm các cấp điều khiển cao hơn quản lý nhân sự, thiết bị và "
               "vật liệu trên các khu vực sản xuất. Hiệu quả của một công ty "
               "sản xuất không chỉ dựa vào khả năng điều khiển thiết bị; công "
               "ty còn phải phối hợp và điều khiển hiệu quả nhân sự, vật liệu "
               "và thiết bị qua các hệ thống điều khiển khác nhau để đạt được "
               "tiềm năng tối đa. Điều này thường được thực hiện bằng các "
               "phần mềm và quy trình được ghi chép, gọi chung là lớp hệ "
               "thống thực thi sản xuất (MES). MES định nghĩa một tập hợp "
               "đa dạng các chức năng nằm trên các hệ thống điều khiển tự "
               "động hóa, bên dưới cấp hệ thống kinh doanh của doanh nghiệp "
               "như hoạch định nguồn lực doanh nghiệp (ERP) và hoạch định "
               "yêu cầu vật tư (MRP), và mang tính cục bộ cho một nhà máy "
               "hoặc khu vực. Chương này giải thích các chức năng của lớp "
               "MES và cách chúng tích hợp với các hệ thống kinh doanh khác "
               "của doanh nghiệp."))
    b.append(p("Tiêu chuẩn ANSI/ISA-95.00.03-2005 - Enterprise-Control System "
               "Integration, Part 3: Models of Manufacturing Operations "
               "Management định nghĩa 5 cấp hoạt động trong một tổ chức sản "
               "xuất. Tự động hóa và điều khiển hỗ trợ một cấp, còn MES hỗ "
               "trợ một cấp cao hơn, như được trình bày trong Hình 25-1."))
    b.append(fig(1, F.fig_f251()))
    b.append(p("Các cấp được định nghĩa như sau:"))
    b.append(ul([
        "Level 0 định nghĩa các quá trình vật lý thực tế.",
        "Level 1 định nghĩa các hoạt động cảm nhận và thao tác các quá trình "
        "vật lý. Các phần tử Level 1 là cảm biến và cơ cấu chấp hành được "
        "nối với các chức năng điều khiển trong hệ thống tự động hóa.",
        "Level 2 định nghĩa các hoạt động giám sát và điều khiển các quá "
        "trình vật lý; trong hệ thống tự động hóa, cấp này gồm điều khiển "
        "và giám sát thiết bị. Hệ thống tự động hóa và điều khiển Level 2 "
        "có đáp ứng thời gian thực đo bằng phần giây và thường được hiện "
        "thực trên bộ điều khiển logic lập trình được (PLC), hệ thống điều "
        "khiển phân tán (DCS) và hệ thống điều khiển mở (OCS). Khung thời "
        "gian: Hours, minutes, seconds, subseconds.",
        "Level 3 định nghĩa các hoạt động điều phối tài nguyên sản xuất để "
        "tạo ra sản phẩm cuối mong muốn, gồm điều khiển luồng công việc và "
        "điều khiển thủ tục thông qua thực thi công thức, thường vận hành "
        "trên các khung thời gian days, shifts, hours, minutes, and "
        "seconds. Các chức năng Level 3 cũng gồm bảo trì, bảo đảm chất "
        "lượng và thí nghiệm, và di chuyển hàng tồn kho, được gọi chung là "
        "Quản lý vận hành sản xuất. Các chức năng Level 3 liên quan trực "
        "tiếp đến sản xuất thường được tự động hóa bằng hệ thống thực thi "
        "sản xuất (MES). Khung thời gian: Days, Shifts, hours, minutes, "
        "seconds.",
        "Level 4 định nghĩa các hoạt động liên quan đến kinh doanh quản lý "
        "một tổ chức sản xuất, gồm lập lịch cơ bản cho nhà máy (sử dụng "
        "vật liệu, giao hàng và vận chuyển), xác định mức tồn kho, điều "
        "khiển hậu cần và điều khiển tồn kho vật liệu. Level 4 được gọi là "
        "Hoạch định kinh doanh và hậu cần, thường vận hành trên khung thời "
        "gian months, weeks, and days, và được tự động hóa bằng hệ thống "
        "hậu cần hoạch định nguồn lực doanh nghiệp (ERP). Khung thời gian: "
        "Months, weeks, days.",
    ]))
    b.append(p("Điều quan trọng cần nhớ là mỗi cấp đều có một dạng điều "
               "khiển và mỗi cấp có định nghĩa riêng về thời gian thực. Hệ "
               "thống Level 3 coi thời gian thực là thông tin có sẵn vài "
               "giây sau khi các sự kiện tại sàn nhà máy xảy ra. Hệ thống "
               "Level 4 coi thời gian thực là thông tin hậu cần và vật liệu "
               "có sẵn hằng ngày hoặc trong vài giờ sau khi kết thúc ca làm "
               "việc."))

    b.append(h4("25.2 Tích hợp MES với hoạch định kinh doanh và hậu cần",
                "25.2 MES Integration with Business Planning and Logistics"))
    b.append(p("Tiêu chuẩn ANSI/ISA-95.00.01-2000 - Enterprise-Control System "
               "Integration Part 1: Models and Terminology và "
               "ANSI/ISA-95.00.02-2001 - Enterprise-Control System Integration "
               "Part 2: Object Model Attributes định nghĩa thuật ngữ dùng "
               "cho giao diện giữa các hệ thống Level 3 và Level 4. Thông "
               "tin này được dùng để chỉ đạo các hoạt động sản xuất và báo "
               "cáo về sản xuất."))
    b.append(p("Các mô hình dữ liệu chính thức cho thông tin trao đổi gồm:"))
    b.append(ul([
        "Personnel Class, Person, and Qualification Test Information - định "
        "nghĩa về người và các lớp nhân sự (vai trò) tham gia sản xuất. Thông "
        "tin này có thể dùng để liên kết sản xuất với từng người cụ thể "
        "trong hồ sơ sản xuất, hoặc với các lớp nhân sự để phân bổ chi phí "
        "sản xuất.",
        "Equipment Class, Equipment, and Capability Test Information - định "
        "nghĩa về thiết bị và các lớp thiết bị tham gia sản xuất. Thông tin "
        "này có thể dùng để liên kết sản xuất với thiết bị cụ thể trong hồ "
        "sơ sản xuất, hoặc với các lớp thiết bị để lập lịch sản xuất và "
        "phân bổ chi phí.",
        "Material Class, Material Definition, Material Lot, Material Sublot, "
        "and QA Test Information - định nghĩa về các lô, lô con, định nghĩa "
        "vật liệu và lớp vật liệu tham gia sản xuất. Thông tin này giúp hệ "
        "thống Level 3 và Level 4 nhận diện rõ ràng vật liệu được quy định "
        "trong lịch sản xuất và vật liệu được tiêu thụ hoặc tạo ra trong "
        "sản xuất thực tế.",
        "Process Segment Information - định nghĩa các góc nhìn nghiệp vụ về "
        "sản xuất, dựa trên các quy trình kinh doanh Level 4 phải gửi thông "
        "tin tới sản xuất hoặc nhận thông tin từ sản xuất. Ví dụ gồm đoạn "
        "chuẩn bị, đoạn kiểm tra, đoạn sản xuất và đoạn dọn dẹp.",
        "Product Definition Information - định nghĩa vật liệu, thiết bị, "
        "nhân sự và hướng dẫn cần để tạo ra một sản phẩm. Thông tin này gồm "
        "Manufacturing Bill (một tập con của Bill of Material [BOM], chứa "
        "số lượng và loại vật liệu cần để sản xuất sản phẩm) và các đoạn "
        "sản phẩm xác định lộ trình cùng tài nguyên cụ thể cần ở mỗi đoạn "
        "sản xuất.",
        "Production Capability Information - định nghĩa năng lực và công "
        "suất hiện có từ sản xuất cho các kỳ hiện tại và tương lai. Thông "
        "tin năng lực và công suất cần cho cả lập lịch Level 4 và lập lịch "
        "sản xuất chi tiết Level 3.",
        "Production Schedule Information - quy định sản phẩm cần được tạo "
        "ra. Thông tin này có thể gồm định nghĩa nhân sự hoặc vai trò cụ thể "
        "sẽ dùng, thiết bị hoặc lớp thiết bị sẽ dùng, lô vật liệu hoặc lớp "
        "vật liệu sẽ tạo ra, và lô vật liệu hoặc lớp vật liệu sẽ tiêu thụ "
        "cho mỗi đoạn sản xuất.",
        "Production Performance Information - quy định những gì đã thực sự "
        "được tạo ra. Thông tin này có thể gồm định nghĩa nhân sự hoặc lớp "
        "nhân sự thực tế đã dùng, thiết bị hoặc lớp thiết bị thực tế đã "
        "dùng, lô vật liệu và số lượng thực tế đã tiêu thụ, và lô vật liệu "
        "cùng số lượng thực tế đã tạo ra cho mỗi đoạn sản xuất.",
    ]))

    b.append(h4("25.3 Cấu trúc phân cấp thiết bị Level 3",
                "25.3 Level 3 Equipment Hierarchy"))
    b.append(p("Hình 25-2 cho thấy cấu trúc phân cấp thiết bị và tổ chức "
               "được định nghĩa trong tiêu chuẩn ANSI/ISA-95.00.03-2005 - "
               "Enterprise-Control System Integration, Part 3: Models of "
               "Manufacturing Operations Management. Các hệ thống ERP "
               "Logistics Level 4 thường điều phối và quản lý toàn doanh "
               "nghiệp cùng các nhà máy trong doanh nghiệp đó, nhưng cũng "
               "có thể lập lịch đến cấp khu vực hoặc trung tâm công việc. "
               "Các hệ thống MES Level 3 thường điều phối và lập lịch cho "
               "các khu vực, trung tâm công việc và đơn vị công việc."))
    b.append(fig(2, F.fig_f252()))
    b.append(p("Cấu trúc phân cấp thiết bị là sự mở rộng của cấu trúc phân "
               "cấp thiết bị được định nghĩa trong tiêu chuẩn điều khiển mẻ "
               "ANSI/ISA-88.01-1995, để bao gồm các loại thiết bị dùng "
               "trong sản xuất liên tục, sản xuất rời rạc và lưu trữ và di "
               "chuyển hàng tồn kho. Các tiêu chuẩn cho luồng thông tin từ "
               "Level 3 xuống Level 2 là ANSI/ISA-88.01-1995, OPC và "
               "Fieldbus."))
    b.append(p("Cấu trúc phân cấp thiết bị cung cấp một quy ước đặt tên "
               "chuẩn cho tổ chức thiết bị, điều khiển tự động và điều "
               "khiển thủ công. Các đối tượng của nó là ENTERPRISE, SITE, "
               "AREA, PROCESS CELL, PRODUCTION UNIT, PRODUCTION LINE, WORK "
               "CELL, STORAGE ZONE, UNIT, STORAGE UNIT, WORK CENTERS và "
               "WORK UNITS."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("25.1 Introduction", "25.1 Introduction"))
    b.append(p("Automation does not end with equipment control; it also "
               "includes higher levels of control that manage personnel, "
               "equipment, and materials across production areas. "
               "Effectiveness in manufacturing companies is not based "
               "solely on equipment control capability. Manufacturing "
               "companies must also be efficient at coordinating and "
               "controlling personnel, materials, and equipment across "
               "different control systems in order to reach their maximum "
               "potential. This is usually accomplished using software "
               "systems and documented procedures collectively called the "
               "manufacturing execution system (MES) layer. MES defines a "
               "diverse set of functions that operate above automation "
               "control systems, reside below the level of enterprise "
               "business systems such as enterprise resource planning (ERP) "
               "and material requirements planning (MRP), and are local to "
               "a site or area. This chapter explains the functions of the "
               "MES layer and how these functions integrate with other "
               "corporate business systems."))
    b.append(p("The ANSI/ISA-95.00.03-2005 - Enterprise-Control System "
               "Integration, Part 3: Models of Manufacturing Operations "
               "Management standard defines 5 levels of activities in a "
               "manufacturing organization. Automation and control supports "
               "one level and MES supports a higher level, as shown in "
               "Figure 25-1."))
    b.append(fig(1, F.fig_f251()))
    b.append(p("The levels are defined as follows:"))
    b.append(ul([
        "Level 0 defines the actual physical processes.",
        "Level 1 defines the activities involved in sensing and "
        "manipulating the physical processes; Level 1 elements are the "
        "sensors and actuators attached to the control functions in "
        "automation systems.",
        "Level 2 defines the activities of monitoring and controlling the "
        "physical processes, and in automated systems this includes "
        "equipment control and equipment monitoring. Level 2 automation "
        "and control systems have real-time responses measured in "
        "subseconds and are typically implemented on programmable logic "
        "controllers (PLC), distributed control systems (DCS), and open "
        "control systems (OCS). Time Frame: Hours, minutes, seconds, "
        "subseconds.",
        "Level 3 defines the activities that coordinate production "
        "resources to produce the desired end products, including "
        "work-flow \"control\" and procedural \"control\" through recipe "
        "execution, and typically operates on time frames of days, shifts, "
        "hours, minutes, and seconds. Level 3 functions also include "
        "maintenance functions, quality assurance and laboratory functions, "
        "and inventory movement functions, collectively called "
        "Manufacturing Operations Management; functions directly related "
        "to production are usually automated using manufacturing execution "
        "systems (MES). Time Frame: Days, Shifts, hours, minutes, seconds.",
        "Level 4 defines business-related activities that manage a "
        "manufacturing organization, including establishing the basic "
        "plant schedule (material use, delivery, and shipping), determining "
        "inventory levels, logistics \"control,\" and material inventory "
        "\"control.\" Level 4 is called Business Planning and Logistics, "
        "typically operates on time frames of months, weeks, and days, and "
        "is automated using enterprise resource planning (ERP) logistics "
        "systems. Time Frame: Months, weeks, days.",
    ]))
    b.append(p("It is important to remember that each level has some form "
               "of control and each level has its own definition for "
               "real-time. Level 3 systems consider real-time to mean "
               "information available a few seconds after shop floor events "
               "occur. Level 4 systems consider real-time to mean logistics "
               "and material information is available daily or within a "
               "few hours after the end of a shift."))

    b.append(h4("25.2 MES Integration with Business Planning and Logistics",
                "25.2 MES Integration with Business Planning and Logistics"))
    b.append(p("The ANSI/ISA-95.00.01-2000 - Enterprise-Control System "
               "Integration Part 1: Models and Terminology and "
               "ANSI/ISA-95.00.02-2001 - Enterprise-Control System "
               "Integration Part 2: Object Model Attributes define the "
               "terminology to be used for interfaces between Level 3 "
               "systems and Level 4 systems. This information is used to "
               "direct production activities and to report on production."))
    b.append(p("Formal data models for exchanged information include:"))
    b.append(ul([
        "Personnel Class, Person, and Qualification Test Information - this "
        "defines the persons and personnel classes (roles) involved in "
        "production. This information may be used to associate production "
        "with specific persons as part of a production record, or with "
        "personnel classes to allocate production costs.",
        "Equipment Class, Equipment, and Capability Test Information - this "
        "defines the equipment and equipment classes involved in "
        "production. This information may be used to associate production "
        "with specific equipment as part of a production record, or with "
        "equipment classes to schedule production and allocate costs.",
        "Material Class, Material Definition, Material Lot, Material "
        "Sublot, and QA Test Information - this defines the lots, sublots, "
        "material definitions, and material classes involved in production. "
        "This information allows Level 3 and Level 4 systems to "
        "unambiguously identify material specified in production schedules "
        "and consumed or produced in actual production.",
        "Process Segment Information - this defines the business views of "
        "production, based on Level 4 business processes that must send "
        "information to production or receive information from production. "
        "Examples include setup segments, inspection segments, production "
        "segments, and cleanup segments.",
        "Product Definition Information - this defines the materials, "
        "equipment, personnel, and instructions it takes to make a product. "
        "This includes the Manufacturing Bill, a subset of the Bill of "
        "Material [BOM] that contains the quantity and type of material "
        "required for producing a product. It also includes product "
        "segments, which define the routing and specific resources "
        "required at each segment of production.",
        "Production Capability Information - this defines the capability "
        "and capacities available from production for current and future "
        "periods of time. Capability and capacity information is required "
        "for both Level 4 scheduling and Level 3 detailed production "
        "scheduling.",
        "Production Schedule Information - this specifies what products "
        "are to be made. It may include the definition of the specific "
        "personnel or roles to be used, equipment or equipment classes to "
        "be used, material lots or material classes to be produced, and "
        "material lots or material classes to be consumed for each segment "
        "of production.",
        "Production Performance Information - this specifies what was "
        "actually produced. It may include the definition of the actual "
        "personnel or personnel classes used, the actual equipment or "
        "equipment classes used, the actual material lots and quantities "
        "consumed, and the actual material lots and quantities produced "
        "for each segment of production.",
    ]))

    b.append(h4("25.3 Level 3 Equipment Hierarchy",
                "25.3 Level 3 Equipment Hierarchy"))
    b.append(p("Figure 25-2 shows the equipment and organizational "
               "hierarchy defined in the ANSI/ISA-95.00.03-2005 - "
               "Enterprise-Control System Integration, Part 3: Models of "
               "Manufacturing Operations Management standard. Level 4 ERP "
               "Logistics systems typically coordinate and manage the "
               "entire enterprise and the sites within it, but may also "
               "schedule down to the area or work center level. Level 3 MES "
               "systems typically coordinate and schedule areas, work "
               "centers, and work units."))
    b.append(fig(2, F.fig_f252()))
    b.append(p("The equipment hierarchy is an expansion of the equipment "
               "hierarchy defined in the ANSI/ISA-88.01-1995 batch control "
               "standard to include equipment types used in continuous "
               "production, discrete production, and inventory storage and "
               "movement. The standards for information flows from Level 3 "
               "to Level 2 are ANSI/ISA-88.01-1995, OPC, and Fieldbus."))
    b.append(p("The equipment hierarchy provides a standard naming "
               "convention for the organization of equipment, automation "
               "control, and manual control. Its objects are ENTERPRISE, "
               "SITE, AREA, PROCESS CELL, PRODUCTION UNIT, PRODUCTION LINE, "
               "WORK CELL, STORAGE ZONE, UNIT, STORAGE UNIT, WORK CENTERS, "
               "and WORK UNITS."))

    return "".join(b)
