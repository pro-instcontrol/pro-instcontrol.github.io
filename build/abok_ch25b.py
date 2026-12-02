# -*- coding: utf-8 -*-
"""ABOK Unit 25 - Manufacturing Execution Systems &amp; Business Integration.

Final prose module B: sections 25.4 through 25.8.1 (PDF pp.330-333, printed
pp.337-340), in Vietnamese and English. It opens with the Figure 25-3
continuation paragraph from the top of printed p.337, owns Figure 25-3,
the three bullet/definition lists (25.6 and 25.7) and the two separate
reference lists (six items in 25.8, two in 25.8.1). The integration shell
supplies the h2/h3, the topic highlights, module A, the About the Author
heading with the single bio, the source note and the copyright. Each
language body has 13 h4 headings and an identical sequence of markup calls.
"""
from abok_common import h4, p, ul, refs, fig
import abokfig25 as F

REFS = [
    "ANSI/ISA-95.00.01-2000. Enterprise/Control System Integration – Part 1: "
    "<i>Models and Terminology</i>.",
    "ANSI/ISA-95.00.02-2000. Enterprise/Control System Integration – Part 2: "
    "<i>Object Model Attributes</i>.",
    "ANSI/ISA-95.00.03-2005. Enterprise/Control System Integration – Part 3: "
    "<i>Models of Manufacturing Operations Management</i>.",
    "Cox III, James F. and John H. Blackstone, Jr. APICS Dictionary. Ninth "
    "Edition. APICS, 1998.",
    "<i>MES Functionalities and MRP to MES Data Flow Possibilities</i>. White "
    "Paper Number 2. MESA International, 1994.",
    "Williams, Theodore J. <i>The Purdue Enterprise Reference Architecture: A "
    "Technical Guide for CIM Planning and Implementation</i>. ISA, 1992.",
]

PRACTICAL_REFS = [
    "Brown, Mark Graham. <i>Baldrige Award Winning Quality: How to Interpret "
    "the Malcolm Baldrige Award Criteria</i>. ASQC Quality Press, 1995 and "
    "1996.",
    "Goldratt, Eliyahu M. and Jeff Cox. <i>The Goal: A Process of Ongoing "
    "Improvement</i>. North River Press, 1992.",
]


def body_vi():
    b = []

    b.append(h4("25.4 MES và Quản lý vận hành sản xuất",
                "25.4 MES and Production Operations Management"))
    b.append(p("Thông tin. Dữ liệu thu thập được và dữ liệu từ hoạt động theo "
               "dõi và truy vết được dùng trong các chức năng phân tích sản "
               "xuất để tạo báo cáo và các KPI (Key Performance Indicators). "
               "Thông tin năng lực sản xuất về khả năng sẵn có hiện tại và "
               "tương lai được cung cấp cho các hệ thống lập lịch kinh doanh "
               "bởi các hoạt động quản lý tài nguyên sản xuất. Thông tin định "
               "nghĩa sản phẩm về công thức, thủ tục, Bill of Material (BOM) "
               "và lộ trình công việc cần cho sản xuất được quản lý bởi các "
               "hoạt động quản lý định nghĩa sản phẩm."))
    b.append(p("Hình 25-3 minh họa các chức năng khác nhau hướng vào sản "
               "xuất ở Level 3 diễn ra tại các nhà máy và khu vực. Mỗi bong "
               "bóng trong hình đại diện cho một tập hợp các hoạt động trong "
               "một cơ sở sản xuất khi lịch sản xuất được chuyển hóa thành "
               "sản xuất thực tế. Hình cho thấy cách các yêu cầu sản xuất từ "
               "bộ phận kinh doanh được dùng để điều phối và điều khiển hoạt "
               "động tại sàn nhà máy. Bốn mũi tên ở phía trên xác định thông "
               "tin đã được định nghĩa từ trước được trao đổi với các hệ "
               "thống hậu cần kinh doanh."))
    b.append(fig(3, F.fig_f253()))
    b.append(p("Mô hình sản xuất được dẫn dắt bởi các lịch sản xuất do bộ phận "
               "kinh doanh lập và gửi xuống sản xuất. Các lịch sản xuất được "
               "dùng bởi các hoạt động lập lịch sản xuất chi tiết để xác định "
               "lịch sản xuất chi tiết chứa các lệnh sản xuất. Các lệnh sản "
               "xuất được điều phối tới các trung tâm công việc và đơn vị "
               "công việc dựa trên thời gian và sự kiện; lệnh sản xuất được "
               "thực thi và dữ liệu được thu thập trong hoạt động thu thập dữ "
               "liệu sản xuất. (Lưu ý: Trong hệ thống sản xuất theo mẻ, công "
               "thức điều khiển tương đương với một lệnh sản xuất.)"))

    b.append(h4("25.5 Lập lịch sản xuất chi tiết",
                "25.5 Detailed Production Scheduling"))
    b.append(p("Đây là các hoạt động trong một cơ sở lấy lịch sản xuất và dùng "
               "thông tin về tài nguyên địa phương để tạo ra lịch sản xuất "
               "chi tiết. Đây có thể là một quá trình tự động, nhưng ở nhiều "
               "nhà máy việc lập lịch vẫn được thực hiện thủ công bởi các "
               "chuyên gia lập lịch sản xuất hoặc nhân viên hoạch định sản "
               "xuất. Các hệ thống tự động đôi khi được gọi là hệ thống lập "
               "lịch và tối ưu hóa tiên tiến cấp nhà máy (plant level advanced "
               "planning and optimization systems). Yếu tố then chốt của hoạt "
               "động này là lập lịch chi tiết các phân công công việc và "
               "luồng vật liệu ở mức độ chi tiết cao hơn lịch sản xuất kinh "
               "doanh. Trong khi Level 4 có thể lập lịch phân công công việc "
               "cho các khu vực và trung tâm công việc, thì lập lịch sản xuất "
               "chi tiết lập lịch phân công cho các trung tâm công việc và "
               "đơn vị công việc."))

    b.append(h4("25.5.1 Điều phối sản xuất",
                "25.5.1 Production Dispatching"))
    b.append(p("Khi có lịch sản xuất chi tiết, lịch đó được điều phối tới các "
               "dây chuyền sản xuất, cell quá trình, đơn vị sản xuất và vùng "
               "lưu trữ. Điều này có thể diễn ra dưới dạng giám sát viên nhận "
               "lịch hằng ngày và điều phối công việc cho kỹ thuật viên, hoặc "
               "các hệ thống tự động thực hiện quản lý chiến dịch (campaign "
               "management) cho các mẻ và lượt sản xuất. Điều phối sản xuất "
               "còn gồm việc xử lý các điều kiện không được dự liệu trong lịch "
               "sản xuất chi tiết. Điều này có thể đòi hỏi sự phán đoán trong "
               "quản lý luồng công việc và các vùng đệm. Các điều kiện không "
               "dự liệu có thể phải được thông báo cho quản lý vận hành bảo "
               "trì, quản lý vận hành chất lượng và/hoặc quản lý vận hành hàng "
               "tồn kho. Đây là một trong các chức năng cốt lõi của MES."))

    b.append(h4("25.5.2 Quản lý thực thi sản xuất",
                "25.5.2 Production Execution Management"))
    b.append(p("Các hoạt động quản lý thực thi sản xuất nhận các yêu cầu công "
               "việc đã được điều phối và, dùng hệ thống giấy tờ, hệ thống "
               "MES hoặc hệ thống thực thi công thức, điều phối và điều khiển "
               "việc thực thi công việc thực tế. Điều này có thể gồm thực thi "
               "logic thủ tục trong công thức và hiển thị hướng dẫn luồng "
               "công việc cho người vận hành. Các hoạt động này gồm chọn, "
               "khởi động và chuyển các đơn vị công việc (như một mẻ hoặc "
               "một lượt sản xuất) qua trình tự thao tác thích hợp để tạo ra "
               "sản phẩm một cách vật lý. Việc điều khiển thiết bị thực tế "
               "thuộc về các chức năng Level 2. Quản lý thực thi sản xuất là "
               "một trong các chức năng cốt lõi của hệ thống MES, nhưng cũng "
               "có thể được thực hiện bởi các hệ thống hướng dẫn công thức "
               "hoặc luồng công việc thủ công trong hệ thống DCS hoặc hệ "
               "thống thực thi theo mẻ. Các chuẩn cho luồng thông tin từ Level "
               "3 xuống Level 2 được định nghĩa trong ANSI/ISA-88.01-1995, "
               "OPC và Fieldbus."))

    b.append(h4("25.5.3 Thu thập dữ liệu sản xuất",
                "25.5.3 Production Data Collection"))
    b.append(p("Thu thập dữ liệu sản xuất là các hoạt động thu gom, biên soạn "
               "và quản lý dữ liệu sản xuất cho các đơn vị công việc cụ thể "
               "(các mẻ hoặc lượt sản xuất). Các hệ thống điều khiển sản xuất "
               "nói chung xử lý thông tin quá trình như số lượng (trọng lượng, "
               "đơn vị, v.v.), thuộc tính (tốc độ, nhiệt độ, v.v.) và thông tin "
               "thiết bị như trạng thái bộ điều khiển, cảm biến và cơ cấu chấp "
               "hành. Dữ liệu sản xuất thu thập được gồm số đọc cảm biến, trạng "
               "thái thiết bị, dữ liệu sự kiện, dữ liệu do người vận hành nhập, "
               "dữ liệu giao dịch, hành động của người vận hành, thông điệp, "
               "kết quả tính toán từ mô hình và các dữ liệu khác quan trọng "
               "trong việc tạo ra sản phẩm. Dữ liệu thu thập về bản chất dựa "
               "trên thời gian hoặc sự kiện, với dữ liệu thời gian/sự kiện "
               "được thêm vào để cung cấp ngữ cảnh cho thông tin thu thập. "
               "Thông tin này thường được cung cấp cho các hoạt động phân tích "
               "khác nhau, gồm phân tích sản phẩm, phân tích sản xuất và phân "
               "tích quá trình. Các bộ lưu trữ dữ liệu thời gian thực "
               "(real-time data historians) và hệ thống ghi nhật ký hồ sơ mẻ "
               "tự động hỗ trợ hoạt động này."))

    b.append(h4("25.5.4 Theo dõi sản xuất",
                "25.5.4 Production Tracking"))
    b.append(p("Các hoạt động theo dõi sản xuất chuyển dữ liệu cảm biến và "
               "thiết bị thành thông tin liên quan đến công việc được phân "
               "công (các mẻ và lượt sản xuất), và thành thông tin theo dõi về "
               "thiết bị, vật liệu và nhân sự đã dùng trong sản xuất (nguồn "
               "gốc truy vết, hay genealogy, của sản phẩm). Theo dõi sản xuất "
               "còn hợp nhất và tóm tắt thông tin được báo cáo trở lại các "
               "hoạt động kinh doanh. Đây là một trong các chức năng cốt lõi "
               "của MES. Khi dùng hệ thống tự động, các hệ thống này thường "
               "liên kết với bộ lưu trữ dữ liệu thời gian thực và hệ thống ghi "
               "nhật ký hồ sơ mẻ."))

    b.append(h4("25.5.5 Quản lý tài nguyên sản xuất",
                "25.5.5 Production Resource Management"))
    b.append(p("Các hoạt động quản lý tài nguyên giám sát sự sẵn có của nhân "
               "sự, vật liệu và thiết bị là các tài nguyên sản xuất. Thông tin "
               "này được dùng cho lập lịch sản xuất chi tiết và hoạch định "
               "hậu cần kinh doanh. Các hoạt động này tính đến khả năng sẵn có "
               "hiện tại và được dự báo trong tương lai, dùng các thông tin "
               "như lịch bảo trì và nghỉ phép dự kiến, cũng như trạng thái "
               "đơn hàng vật liệu và ngày giao hàng. Hoạt động này cũng có thể "
               "gồm các chức năng đặt hàng lại vật liệu, như Kanban. Kanban "
               "là một hệ thống quản lý vật liệu được dùng như một phần của "
               "hoạt động sản xuất đúng lúc (just-in-time, JIT), trong đó các "
               "linh kiện và cụm lắp ráp con được tạo ra dựa trên thông báo "
               "yêu cầu từ công đoạn sau. Kanban là một từ tiếng Nhật có nghĩa "
               "là “biển báo”; Kanbans thường là thẻ đặt hàng lại hoặc một "
               "phương thức khác kích hoạt sản xuất mới vật liệu dựa trên "
               "mức tiêu thụ thực tế. Quản lý tài nguyên thường là hoạt động "
               "pha trộn giữa công việc thủ công, tự động hóa và quản lý cơ sở "
               "dữ liệu. Việc quản lý tài nguyên có thể gồm các hệ thống đặt "
               "chỗ tài nguyên cục bộ, và có thể có hệ thống đặt chỗ riêng cho "
               "từng loại tài nguyên được quản lý (nhân sự, thiết bị và vật "
               "liệu). Đây là một trong các chức năng cốt lõi của MES."))

    b.append(h4("25.5.6 Quản lý định nghĩa sản phẩm",
                "25.5.6 Product Definition Management"))
    b.append(p("Quản lý định nghĩa sản phẩm gồm các hoạt động liên quan đến "
               "việc quản lý các định nghĩa sản phẩm. Đó có thể là công thức "
               "và công thức chuẩn (master recipes), hướng dẫn công việc, "
               "hướng dẫn lắp ráp, quy trình vận hành chuẩn và các thông tin "
               "khác được sản xuất dùng để chế tạo hoặc lắp ráp sản phẩm. Đây "
               "là một trong các chức năng cốt lõi của MES."))

    b.append(h4("25.5.7 Phân tích hiệu suất sản xuất",
                "25.5.7 Production Performance Analysis"))
    b.append(p("Các hoạt động liên quan đến phân tích sản xuất, quá trình và "
               "sản phẩm được định nghĩa là phân tích hiệu suất sản xuất. Đây "
               "thường là các hoạt động ngoại tuyến tìm cách cải tiến quá "
               "trình thông qua mô phỏng hóa học hoặc vật lý, phân tích các "
               "lượt sản xuất tốt và xấu, và phân tích sự chậm trễ cùng các "
               "điểm nghẽn trong sản xuất. Phân tích hiệu suất sản xuất cũng "
               "gồm tính toán các chỉ số hiệu suất và các yếu tố dự báo dẫn "
               "dắt và theo dõi hành vi. Các hoạt động này nhìn chung là "
               "người dùng chính của thông tin thu thập trong bộ lưu trữ dữ "
               "liệu của nhà máy. Thường có các công cụ riêng cho phân tích "
               "sản xuất, quá trình và sản phẩm, và tập công cụ thay đổi theo "
               "loại sản xuất (liên tục, rời rạc hoặc theo mẻ)."))

    b.append(h4("25.6 Các hoạt động sản xuất khác",
                "25.6 Other Manufacturing Activities"))
    b.append(p("Danh sách nêu trên không định nghĩa tất cả các hoạt động của "
               "một cơ sở sản xuất. Còn có các hoạt động quản lý vận hành bảo "
               "trì, quản lý vận hành chất lượng và quản lý vận hành hàng tồn "
               "kho."))
    b.append(ul([
        "<b>Quản lý vận hành bảo trì (Maintenance Operations Management)</b> – "
        "Các hoạt động điều phối, chỉ đạo và theo dõi các chức năng bảo trì "
        "thiết bị, công cụ và tài sản liên quan nhằm bảo đảm khả năng sẵn có "
        "của chúng cho sản xuất.",
        "<b>Quản lý vận hành chất lượng (Quality Operations Management)</b> – "
        "Các hoạt động điều phối, chỉ đạo và theo dõi các chức năng đo lường "
        "và báo cáo chất lượng. Phạm vi rộng của quản lý vận hành chất lượng "
        "gồm cả hoạt động chất lượng lẫn việc quản lý các hoạt động đó để bảo "
        "đảm chất lượng của sản phẩm trung gian và sản phẩm cuối.",
        "<b>Quản lý vận hành hàng tồn kho (Inventory Operations Management)</b> "
        "– Các hoạt động điều phối, chỉ đạo và theo dõi các chức năng chuyển "
        "vật liệu giữa các trung tâm công việc và trong nội bộ từng trung tâm, "
        "đồng thời quản lý thông tin về vị trí và trạng thái vật liệu.",
    ]))
    b.append(p("Vận hành sản xuất cũng cần các hoạt động hạ tầng có thể riêng "
               "cho sản xuất, nhưng thường cũng là các yếu tố được các bộ phận "
               "khác của một công ty sản xuất yêu cầu. Các hoạt động hạ tầng "
               "gồm:"))
    b.append(ul([
        "a) Quản lý an ninh trong vận hành sản xuất",
        "b) Quản lý thông tin trong vận hành sản xuất",
        "c) Quản lý cấu hình trong vận hành sản xuất",
        "d) Quản lý tài liệu trong vận hành sản xuất",
        "e) Quản lý tuân thủ quy định trong vận hành sản xuất",
        "f) Quản lý sự cố và sai lệch",
    ]))

    b.append(h4("25.7 Ran giới Level 3-4",
                "25.7 Level 3-4 Boundary"))
    b.append(p("Có bốn quy tắc có thể áp dụng để xác định một hoạt động nên "
               "được quản lý như một phần của Level 4 hay như một phần của "
               "Level 3, 2 hoặc 1. Một hoạt động nên được quản lý ở Level 3 "
               "trở xuống nếu hoạt động đó liên quan trực tiếp đến sản xuất, "
               "chứa thông tin về nhân sự, thiết bị hoặc vật liệu, và thỏa "
               "một trong các điều kiện sau:"))
    b.append(ul([
        "a) Hoạt động đó then chốt đối với an toàn của nhà máy.",
        "b) Hoạt động đó then chốt đối với độ tin cậy của nhà máy.",
        "c) Hoạt động đó then chốt đối với hiệu suất của nhà máy.",
        "d) Hoạt động đó then chốt đối với chất lượng sản phẩm.",
        "e) Hoạt động đó then chốt đối với việc duy trì tuân thủ quy định về "
        "sản phẩm hoặc môi trường.",
    ]))
    b.append(p("Lưu ý: Điều này bao gồm các yếu tố như tuân thủ an toàn, môi "
               "trường và cGMP (current good manufacturing practices – thực "
               "hành sản xuất tốt hiện hành)."))
    b.append(p("Điều này có nghĩa là, trong một số trường hợp, các hoạt động "
               "Level 3 nêu trên có thể được thực hiện như một phần của hậu "
               "cần thay vì của vận hành, cụ thể dưới các hệ thống hoạch định "
               "kinh doanh và hậu cần Level 4 (ERP) thay vì dưới vận hành sản "
               "xuất. Thường thì điều này liên quan đến lập lịch sản xuất "
               "chi tiết và điều phối sản xuất. Phạm vi của một hệ thống MES "
               "được xác định bằng cách áp dụng các quy tắc nêu trên cho từng "
               "nhà máy hoặc từng khu vực trong một nhà máy."))

    b.append(h4("25.8 Tài liệu tham khảo", "25.8 References"))
    b.append(refs(REFS))

    b.append(h4("25.8.1 Tài liệu tham khảo thực hành",
                "25.8.1 Practical References"))
    b.append(refs(PRACTICAL_REFS))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("25.4 MES and Production Operations Management",
                "25.4 MES and Production Operations Management"))
    b.append(p("information. The collected data and the data from tracing and "
               "tracking is used in production analysis functions to generate "
               "reports and KPIs (Key Performance Indicators). Production "
               "capability information about the current and future "
               "availability is provided to business scheduling systems by "
               "production resource management activities. Product definition "
               "information about the recipe, procedures, Bill of Material "
               "(BOM), and work routing needed for production is managed by "
               "product definition management activities."))
    b.append(p("Figure 25-3 illustrates the different Level 3 "
               "production-oriented functions that take place in sites and "
               "areas. Each bubble in the figure represents a collection of "
               "activities that occur in a production facility as a production "
               "schedule is converted into actual production. It illustrates "
               "how production requirements from the business are used to "
               "coordinate and control plant floor activity. The top four "
               "arrows identify previously defined information that is "
               "exchanged with business logistics systems."))
    b.append(fig(3, F.fig_f253()))
    b.append(p("The production model is driven by production schedules "
               "developed by the business and sent to production. The "
               "production schedules are used by detailed production "
               "scheduling activities that define detailed production "
               "schedules containing production work orders. The production "
               "work orders are dispatched to work centers and work units "
               "based on time and events, the production work order is "
               "executed and data is collected in a production data collection "
               "activity. (Note: In batch systems a control recipe is the "
               "equivalent of a production work order.)"))

    b.append(h4("25.5 Detailed Production Scheduling",
                "25.5 Detailed Production Scheduling"))
    b.append(p("These are the activities in a facility that take a production "
               "schedule and use information about local resources to generate "
               "a detailed production schedule. This can be an automated "
               "process, but in many plants scheduling is done manually by "
               "expert production planners or production planning staff. "
               "Automated systems are sometime referred to as plant level "
               "advanced planning and optimization systems. The key element of "
               "this activity is detailed scheduling of work assignments and "
               "material flows to a finer level of granularity than the "
               "business schedule. While Level 4 schedules may schedule work "
               "assignments to areas and work centers, detailed production "
               "scheduling will schedule work assignments to work centers and "
               "work units."))

    b.append(h4("25.5.1 Production Dispatching",
                "25.5.1 Production Dispatching"))
    b.append(p("Once a detailed production schedule is available, that "
               "schedule is dispatched to production lines, process cells, "
               "production units, and storage zones. This can take the form of "
               "supervisors receiving daily schedules and dispatching work to "
               "technicians, or automated systems performing campaign "
               "management of batches and production runs. Production "
               "dispatching includes handling conditions not anticipated in "
               "the detailed production schedule. This may involve judgment in "
               "managing workflow and buffers. Unanticipated conditions may "
               "have to be communicated to maintenance operations management, "
               "quality operations management, and/or inventory operations "
               "management. This is one of the core functions of an MES."))

    b.append(h4("25.5.2 Production Execution Management",
                "25.5.2 Production Execution Management"))
    b.append(p("Production execution management activities receive the "
               "dispatched work requests and, using paper based systems, MES "
               "systems, or recipe execution systems, coordinate and control "
               "the actual work execution. This may include the execution of "
               "procedural logic in recipes and display of work flow "
               "instructions to operators. The activities include selecting, "
               "starting, and moving units of work (such as a batch or "
               "production run) through the appropriate sequence of operations "
               "to physically produce the product. The actual equipment "
               "control is part of the Level 2 functions. Production execution "
               "management is one of the core functions of an MES system, but "
               "it may also be performed by recipe or manual work flow "
               "instruction systems in DCS systems or batch execution systems. "
               "The standards for information flows from Level 3 to Level 2 "
               "are defined in the ANSI/ISA-88.01-1995, OPC, and Fieldbus "
               "standards."))

    b.append(h4("25.5.3 Production Data Collection",
                "25.5.3 Production Data Collection"))
    b.append(p("Production data collection comprises the activities that "
               "gather, compile, and manage production data for specific units "
               "of work (batches or production runs). Manufacturing control "
               "systems generally deal with process information such as "
               "quantities (weight, units, etc.), properties (rates, "
               "temperatures, etc.), and equipment information such as "
               "controller, sensor, and actuator statuses. Collected production "
               "data includes sensor readings, equipment states, event data, "
               "operator-entered data, transaction data, operator actions, "
               "messages, calculation results from models, and other data of "
               "importance in the making of a product. The collected data is "
               "inherently time or event based, with time or event data added "
               "to give context to the collected information. This information "
               "is usually made available to various analysis activities, "
               "including product analysis, production analysis, and process "
               "analysis. Real-time data historians and automated batch record "
               "logging systems support this activity."))

    b.append(h4("25.5.4 Production Tracking",
                "25.5.4 Production Tracking"))
    b.append(p("The production tracking activities convert sensor and "
               "equipment data into information related to assigned work "
               "(batches and production runs), and into tracking information "
               "about equipment, material, and personnel used in production "
               "(the genealogy of the product). Production tracking also "
               "merges and summarizes information that is reported back to the "
               "business activities. This is one of the core functions of an "
               "MES. When automated systems are used they usually link to data "
               "historians and batch record logging systems."))

    b.append(h4("25.5.5 Production Resource Management",
                "25.5.5 Production Resource Management"))
    b.append(p("The resource management activities monitor the availability "
               "of personnel, material, and equipment production resources. "
               "This information is used by detailed production scheduling and "
               "business logistics planning. These activities take into "
               "account the current and future predicted availability, using "
               "information such as planned maintenance and vacation schedules, "
               "in addition to material order status and delivery dates. This "
               "activity may also include material reordering functions, such "
               "as Kanban. Kanban is a material management system used as part "
               "of just-in-time (JIT) production operations where components "
               "and sub-assemblies are produced based on notification of demand "
               "from a subsequent operation. A Japanese word for “sign,” "
               "Kanbans are typically a re-order card or other method of "
               "triggering new production of material based on actual usage. "
               "Resource management is usually a mixed operation, with manual "
               "work, automation, and database management. Management of the "
               "resources may include local resource reservation systems, and "
               "there may be separate reservation systems for each type of "
               "managed resource (personnel, equipment, and material). This is "
               "one of the core functions of an MES."))

    b.append(h4("25.5.6 Product Definition Management",
                "25.5.6 Product Definition Management"))
    b.append(p("Product definition management includes activities associated "
               "with the management of product definitions. These may be "
               "recipes and master recipes, work instructions, assembly "
               "instructions, standard operating procedures, and other "
               "information used by production to make or assemble products. "
               "This is one of the core functions of an MES."))

    b.append(h4("25.5.7 Production Performance Analysis",
                "25.5.7 Production Performance Analysis"))
    b.append(p("The activities associated with the analysis of production, "
               "process, and product are defined as production performance "
               "analysis. These are usually off-line activities that look for "
               "ways to improve processes through chemical or physical "
               "simulation, analysis of good and bad production runs, and "
               "analysis of delays and bottlenecks in production. Production "
               "performance analysis also includes calculating performance "
               "indicators, leading, and trailing predictors of behavior. These "
               "activities generally are major users of information collected "
               "in plant data historians. There are often separate tools for "
               "production, process, and product analysis, and the tool sets "
               "vary based on the type of production (continuous, discrete, or "
               "batch)."))

    b.append(h4("25.6 Other Manufacturing Activities",
                "25.6 Other Manufacturing Activities"))
    b.append(p("The above list does not define all of the activities of a "
               "production facility. There are also maintenance operations "
               "management activities, quality operations management "
               "activities, and inventory operations management activities."))
    b.append(ul([
        "<b>Maintenance Operations Management</b> – The activities that "
        "coordinate, direct, and track the functions that maintain the "
        "equipment, tools, and related assets to ensure their availability for "
        "manufacturing.",
        "<b>Quality Operations Management</b> – The activities that "
        "coordinate, direct, and track the functions that measure and report "
        "on quality. The broad scope of quality operations management includes "
        "both quality operations and the management of those operations to "
        "ensure the quality of intermediate and final products.",
        "<b>Inventory Operations Management</b> – The activities that "
        "coordinate, direct, and track the functions that transfer materials "
        "between and within work centers and manage information about material "
        "locations and statuses.",
    ]))
    b.append(p("Manufacturing operations also require infrastructure "
               "activities that may be specific to manufacturing, but which "
               "are often elements also required by other parts of a "
               "manufacturing company. The infrastructure activities include:"))
    b.append(ul([
        "a) Managing security within manufacturing operations",
        "b) Managing information within manufacturing operations",
        "c) Managing configurations within manufacturing operations",
        "d) Managing documents within manufacturing operations",
        "e) Managing regulatory compliance within manufacturing operations",
        "f) Managing incidents and deviations",
    ]))

    b.append(h4("25.7 Level 3-4 Boundary", "25.7 Level 3-4 Boundary"))
    b.append(p("There are four rules which can be applied to determine if an "
               "activity should be managed as part of Level 4 or as part of "
               "Levels 3, 2, or 1. An activity should be managed at a Level 3 "
               "or below if the activity is directly involved in "
               "manufacturing, includes information about personnel, "
               "equipment, or material, and meets any of the following "
               "conditions:"))
    b.append(ul([
        "a) The activity is critical to plant safety.",
        "b) The activity is critical to plant reliability.",
        "c) The activity is critical to plant efficiency.",
        "d) The activity is critical to product quality.",
        "e) The activity is critical to maintaining product or environmental "
        "regulatory compliance.",
    ]))
    b.append(p("Note: This includes such factors as safety, environmental, and "
               "cGMP (current good manufacturing practices) compliance."))
    b.append(p("This means, in some cases, the Level 3 activities defined above "
               "may be performed as part of logistics instead of operations, "
               "under the Level 4 business planning and logistics (ERP) systems "
               "rather than under manufacturing operations. Typically, this "
               "involves detailed production scheduling and production "
               "dispatching. The scope of an MES system is determined by "
               "applying the above rules to each site or area within a site."))

    b.append(h4("25.8 References", "25.8 References"))
    b.append(refs(REFS))

    b.append(h4("25.8.1 Practical References",
                "25.8.1 Practical References"))
    b.append(refs(PRACTICAL_REFS))

    return "".join(b)
