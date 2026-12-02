# -*- coding: utf-8 -*-
"""ABOK Unit 32 - Checkout, System Testing, and Startup.

Prose writer A: sections 32.1 through 32.2.2 in Vietnamese and English.
Figure 32-1 follows the logistics paragraph of 32.1; Table 32-1 follows
the testing-matrix paragraph of 32.2. The integration shell supplies the
later sections, the author bio, the source note and the copyright line.
"""
from abok_common import h4, p, ul, fig
import abokfig32 as F
import abok_tbl321 as T


def body_vi():
    b = []

    b.append(h4("32.1 Giới thiệu", "32.1 Introduction"))
    b.append(p("Nhiều chuyên gia tự động hóa tham gia vào việc lập kế hoạch, "
               "chỉ định, thiết kế, lập trình và tích hợp các dụng cụ và hệ "
               "thống điều khiển cần thiết cho tự động hóa quá trình. Trong "
               "phần này chúng ta sẽ mô tả các phương pháp thử nghiệm việc "
               "lắp đặt, tích hợp và vận hành ở cấp linh kiện và cấp hệ "
               "thống. Mục tiêu cuối cùng là đảm bảo hệ thống tích hợp hoạt "
               "động đúng như ý định ban đầu khi mọi người họp lại và xác "
               "định họ muốn hệ thống phải làm gì."))
    b.append(p("Trong một thế giới lý tưởng, chúng ta có thể đợi đến khi toàn "
               "bộ hệ thống sẵn sàng vận hành rồi thực hiện mọi thử nghiệm "
               "vào cuối cùng. Cách đó cho phép thử nghiệm hiệu quả hơn nhiều, "
               "vì mọi thứ đều đã được kết nối, liên lạc và vận hành. Tuy "
               "nhiên, tất cả chúng ta đều biết rằng sẽ có một số vấn đề được "
               "phát hiện và chúng dẫn đến việc khởi động bị chậm trễ lâu. "
               "Phát hiện phần lớn các vấn đề đó sớm nhất có thể sẽ loại bỏ "
               "nhiều sự chậm trễ và có thể khắc phục chúng với chi phí thấp "
               "hơn nhiều."))
    b.append(p("Có thể xây dựng một phương pháp thử nghiệm hiệu quả cho hệ "
               "thống, giúp hạn chế làm lại nhờ lập kế hoạch đúng đắn, trao "
               "đổi thông tin và dùng cách tiếp cận chuẩn hóa cho việc kiểm "
               "định dụng cụ và hệ thống điều khiển. Kiểm định dụng cụ và hệ "
               "thống điều khiển có thể được định nghĩa là một quá trình được "
               "lập kế hoạch, trong đó các dụng cụ và vòng điều khiển được đưa "
               "vào hoạt động một cách có phương pháp. Có thể coi kiểm định "
               "dụng cụ là việc xây dựng một hồ sơ chứng minh rằng dụng cụ và "
               "điều khiển sẽ hoạt động đúng theo quy định."))
    b.append(p("Chương này không đề cập đến thử nghiệm thực hiện trong quá "
               "trình phát triển phần mềm, vì nội dung đó phải nằm trong quy "
               "trình đảm bảo chất lượng phần mềm của nhà phát triển. Tuy "
               "nhiên, nên thực hiện và ghi chép thử nghiệm chính thức các "
               "khối chức năng hoặc mã chương trình, như sẽ được mô tả sau "
               "trong phần này. Chương này cũng không đề cập đến tài liệu và "
               "thử nghiệm cần thiết cho thiết bị (ví dụ bơm, bình, bộ trao "
               "đổi nhiệt, bộ lọc và thiết bị xử lý không khí). Phạm vi của "
               "phần này bắt đầu tại thời điểm dụng cụ được nhận, tủ được lắp "
               "đặt, đi dây từ điểm đến điểm hoàn tất và hệ thống được bàn "
               "giao từ bộ phận thi công."))
    b.append(p("Kế hoạch thử nghiệm được mô tả ở đây phải xét đến nơi hệ "
               "thống được chế tạo. Có thể có nhiều nhà cung cấp chế tạo hệ "
               "thống dàn (skid) tại cơ sở của họ để giao cho người dùng cuối. "
               "Có thể có một nhà cung cấp chính nhận phần lớn linh kiện, một "
               "số dùng để chế tạo tủ và hệ thống dàn, số khác được lắp đặt "
               "tại cơ sở của người dùng cuối. Với dự án khác, mọi linh kiện "
               "được giao trực tiếp tới cơ sở người dùng cuối. Tùy theo cách "
               "tổ chức hậu cần, một số thử nghiệm có thể được thực hiện tại "
               "địa điểm của nhà cung cấp, thậm chí do chính nhà cung cấp thực "
               "hiện nếu họ được đào tạo phù hợp. Các thử nghiệm khác được "
               "thực hiện tại cơ sở của người dùng cuối. Sơ đồ dưới đây minh "
               "họa các hoạt động kiểm định dụng cụ được đề cập trong các "
               "chủ đề 32-1 và 32-2."))
    b.append(fig(1, F.fig_f321()))

    b.append(h4("32.2 Kiểm định dụng cụ và điều khiển",
                "32.2 Instrumentation Commissioning"))
    b.append(p("Để bắt đầu xây dựng hồ sơ chứng minh, chúng ta cần thu thập "
               "bằng chứng rằng các linh kiện sẽ hoạt động sau khi được lắp "
               "đặt và tích hợp vào hệ thống. Ở cấp linh kiện, cơ hội đầu "
               "tiên để thu thập bằng chứng là khi linh kiện được nhận. Sau "
               "khi kiểm tra tiếp nhận hoàn tất, có thể hiệu chuẩn trên bàn "
               "các thiết bị cần hiệu chuẩn trước khi lắp đặt. Sau khi lắp "
               "đặt, dụng cụ nên được kiểm tra để xác nhận lắp đặt đúng. Khi "
               "mọi dây dẫn và kết nối hệ thống đã hoàn tất và hệ thống đã "
               "được cấp điện, có thể bắt đầu kiểm tra vòng và hiệu chuẩn tại "
               "hiện trường. Tốt nhất là hệ thống điều khiển đã được lắp đặt "
               "và chương trình điều khiển đã được nạp khi kiểm tra vòng. Ví "
               "dụ, nếu mã PLC chưa được nạp, mọi thử nghiệm để xác nhận chỉ "
               "thị đúng tại giao diện người-máy (HMI) sẽ phải làm lại sau."))
    b.append(p("Không phải linh kiện nào cũng cần mọi thử nghiệm. Ví dụ, có "
               "thể hợp lý khi thực hiện tất cả thử nghiệm cho một bộ phát áp "
               "suất, nhưng không thử nghiệm gì cho một đèn báo lắp trên tủ. "
               "Có thể bỏ qua kiểm tra tiếp nhận và chỉ thực hiện kiểm tra "
               "lắp đặt cho một van solenoid, vì đây là mặt hàng thông dụng "
               "sẵn có và dễ thay thế nếu bị lỗi sau này. Nên xây dựng một ma "
               "trận thử nghiệm xác định các hoạt động kiểm định dụng cụ cho "
               "từng phần tử của hệ thống dụng cụ và điều khiển. Mọi dụng cụ "
               "và I/O đều phải được tính đến trong ma trận thử nghiệm (tức "
               "là tất cả hình thoi và bong bóng trên mỗi sơ đồ đường ống và "
               "dụng cụ [P&amp;ID]). Nên dùng danh sách I/O để xác minh mọi "
               "ngõ vào và ngõ ra của hệ thống điều khiển đều được tính đến. "
               "Hãy tổ chức dự án theo cách hợp lý. Ví dụ, với dự án có nhiều "
               "hệ thống, hãy tổ chức theo P&amp;ID. Dùng chương trình cơ sở "
               "dữ liệu, tốt nhất là có giao tiếp với cơ sở dữ liệu tổng thể "
               "của dự án, để nhập thông tin dụng cụ, các hoạt động kiểm định "
               "cần thiết, in biểu mẫu thử nghiệm và tạo báo cáo trạng thái "
               "một cách hiệu quả. Một ví dụ đơn giản về ma trận thử nghiệm "
               "kiểm định dụng cụ được minh họa dưới đây."))
    b.append(T.commissioning_matrix("vi"))

    b.append(h4("32.2.1 Kiểm tra tiếp nhận (RV)",
                "32.2.1 Receipt Verification (RV)"))
    b.append(p("Mục tiêu chính của kiểm tra tiếp nhận (RV) là xác minh thiết "
               "bị nhận được đúng là thiết bị đã đặt hàng, thiết bị đáp ứng "
               "quy định kỹ thuật cho dụng cụ đó và tài liệu hướng dẫn đúng "
               "của nhà sản xuất đã được nhận. Với hầu hết dự án, quy cách "
               "dụng cụ được xây dựng và phê duyệt trước khi mua. Quy cách "
               "dụng cụ được xây dựng theo ISA-TR20.00.01-2001 - Specification "
               "Forms for Process Measurement and Control Instruments, Part 1: "
               "General Considerations – Updated with 20 New Specification "
               "Forms in 2004, hoặc tương đương. Cũng nên tham khảo đơn đặt "
               "hàng trong trường hợp có các yêu cầu bổ sung được liệt kê ở "
               "đó."))
    b.append(p("Kiểm tra tiếp nhận được thực hiện khi nhận dụng cụ tại công "
               "trường của người dùng cuối, tại cơ sở nhà cung cấp hoặc tại "
               "địa điểm lưu kho bên ngoài. RV được thực hiện theo quy trình "
               "RV đã được phê duyệt và ghi trên phiếu dữ liệu đã được phê "
               "duyết, in thành báo cáo từ thông tin cơ sở dữ liệu đã nhập "
               "nếu có. Các yêu cầu tối thiểu sau nên được thực hiện trong RV:"))
    b.append(ul([
        "Dụng cụ khớp với Đơn đặt hàng và Quy cách dụng cụ",
        "Đã xác minh nhà sản xuất và số model",
        "Đã ghi số seri và dữ liệu trên nhãn khác",
        "Đã xác minh thẻ tag vĩnh cửu đúng và gắn đúng cách",
        "Đã nhận đúng số lượng tài liệu hướng dẫn của nhà sản xuất và ghi "
        "nhận",
        "Mọi thiếu sót được ghi trên Phiếu dữ liệu RV. Mọi thiếu sót chưa "
        "được khắc phục được đưa vào danh sách công việc tồn",
    ]))
    b.append(p("Các tài liệu kỹ thuật nên được tổ chức để bàn giao cho người "
               "dùng cuối. Một cách tốt là tổ chức theo nhà sản xuất và số "
               "model. Sau khi RV hoàn tất, hãy phân bổ thiết bị đúng cách "
               "tới hiệu chuẩn trên bàn, vị trí lưu kho được chỉ định hoặc "
               "lắp đặt."))
    b.append(p("Dù vậy, RV là tùy chọn. Rất tiện để thực hiện các hoạt động "
               "nêu trên tại thời điểm nhận hàng. Ngay cả khi RV không được "
               "thực hiện cho hầu hết thiết bị, vẫn nên thực hiện cho các "
               "thiết bị có thời gian giao hàng dài để tránh chậm trễ đáng kể "
               "sau này. Nếu không thực hiện RV, tất cả yêu cầu RV nêu trên "
               "phải được thực hiện cùng với kiểm tra lắp đặt."))

    b.append(h4("32.2.2 Kiểm tra lắp đặt (IV)",
                "32.2.2 Installation Verification (IV)"))
    b.append(p("Kiểm tra lắp đặt (IV) được thực hiện để xác minh dụng cụ hoặc "
               "thiết bị được lắp đặt phù hợp với bản vẽ dự án, quy định "
               "của khách hàng và hướng dẫn của nhà sản xuất. Bản vẽ dự án "
               "có thể gồm chi tiết lắp đặt dụng cụ và P&amp;ID. Ví dụ, rất "
               "quan trọng là xác minh hướng lắp đúng của một số cảm biến, "
               "chẳng hạn dụng cụ đo lưu lượng và áp suất. Van khí nén phải "
               "có khí nén được nối đúng cổng để hoạt động đúng và đúng vị "
               "trí an toàn khi mất điện/mất khí."))
    b.append(p("Để giảm làm lại, IV thường được thực hiện sau khi mọi dụng cụ "
               "trong một hệ thống đã được lắp đặt và đã nhận được sự cho "
               "phép bắt đầu từ quản lý dự án. Khi IV đã bắt đầu, mọi thay đổi "
               "lắp đặt phải được thông báo cho đội kiểm định. Nếu không "
               "thông báo việc bắt đầu IV, các thay đổi không được ghi chép "
               "có thể tiếp tục xảy ra trong thi công ngay cả sau khi IV đã "
               "hoàn tất. Các yêu cầu tối thiểu sau nên được thực hiện trong "
               "IV:"))
    b.append(ul([
        "Dụng cụ được lắp theo bản vẽ dự án (tức là chi tiết lắp đặt, "
        "P&amp;ID) và hướng dẫn của nhà sản xuất.",
        "Dụng cụ được gắn thẻ đúng.",
        "Dây dẫn dụng cụ được đấu đầu đúng cách.",
        "Khí nén dụng cụ được nối đúng, nếu có.",
        "Dụng cụ được lắp đúng vị trí.",
        "Dụng cụ có thể tháo ra để bảo trì và hiệu chuẩn định kỳ (tức là "
        "có độ chùng trong ống mềm, van cô lập, RTD lắp trong ống bảo vệ "
        "thermowell) Ghi chú mọi sai khác và xác định sai khác đó là lệch "
        "so với quy cách hay chỉ là quan sát.",
        "Mọi thiếu sót nên được ghi trên Phiếu dữ liệu IV. Mọi thiếu sót "
        "chưa được khắc phục được đưa vào danh sách công việc tồn.",
    ]))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("32.1 Introduction", "32.1 Introduction"))
    b.append(p("Many automation professionals are involved in planning, "
               "specifying, designing, programming, and integrating "
               "instrumentation and controls required for process automation. "
               "In this section we will describe the various methods of "
               "testing the installation, integration, and operation at the "
               "component and system level. The goal in the end is to ensure "
               "the integrated system functions the way it was intended when "
               "everyone got together in the beginning and specified what "
               "they wanted the systems to do."))
    b.append(p("In an ideal world, we could wait until the entire system is "
               "ready for operation and perform all testing at the end. This "
               "would allow a much more efficient means of testing, with "
               "everything connected, communicating, and operational. However, "
               "we all know several problems would be uncovered that would "
               "lead to long startup delays. Uncovering the majority of these "
               "problems at the earliest opportunity eliminates many of these "
               "delays and can be corrected at a much lower cost."))
    b.append(p("An efficient means of testing the system can be developed, "
               "resulting in limited duplication of effort by properly "
               "planning, communication, and using a standardized approach to "
               "instrumentation and control system commissioning. "
               "Instrumentation and control system commissioning can be "
               "defined as a planned process by which instrumentation and "
               "control loops are methodically placed into service. Instrument "
               "commissioning can be thought of as building a case to prove "
               "the instrumentation and controls will perform as specified."))
    b.append(p("This chapter does not cover testing performed during software "
               "development, as this should be covered in the developer’s "
               "software quality assurance procedures. However, a formal "
               "testing of the function blocks or program code, which will be "
               "described later in this section, should be performed and "
               "documented. This chapter does not cover documentation and "
               "testing required for equipment (for example, pumps, tanks, "
               "heat exchangers, filters, and air handling units). The scope "
               "for this section begins at the point when instruments are "
               "received, panels are installed, point-to-point wiring is "
               "completed, and systems have been turned over from "
               "construction."))
    b.append(p("The plan for testing described in this section must consider "
               "where the system is being built. There may be several "
               "suppliers building skid systems at their facility for "
               "delivery to the end user. There may be one main supplier that "
               "receives a majority of the components, some of which are used "
               "for building panels and skid systems, while others will be "
               "installed at the end user’s facility. For another project, "
               "all components are delivered directly to the end user’s "
               "facility. Depending on the logistics, some testing may be "
               "performed at the supplier’s location, even by the supplier, "
               "if properly trained. Other testing will be performed at the "
               "end user’s facility. The flowchart below illustrates "
               "instrument commissioning activities covered in topics 32-1 "
               "and 32-2."))
    b.append(fig(1, F.fig_f321()))

    b.append(h4("32.2 Instrumentation Commissioning",
                "32.2 Instrumentation Commissioning"))
    b.append(p("To begin to build a case, we need to gather evidence that the "
               "components will work once they are installed and integrated "
               "into the system. At the component level, the first opportunity "
               "to gather this evidence occurs when the component is received. "
               "Once receipt verification is completed, a bench calibration "
               "of calibrated devices can be performed prior to installation. "
               "Once installed, instruments should be verified for proper "
               "installation. Once all wiring and system connections have "
               "been completed and the system has been powered up, loop checks "
               "and field calibrations can begin. Preferably, the control "
               "system is installed and the control programs are loaded when "
               "loop checks are performed. If, for example, the PLC code is "
               "not loaded, all testing to verify the proper indications at "
               "the human-machine interface (HMI) would need to be duplicated "
               "later."))
    b.append(p("Not all components require all testing. For example, it might "
               "make sense to perform all tests for a pressure transmitter, "
               "but none of the testing for an alarm light mounted on a panel. "
               "You might skip receipt verification and only perform "
               "installation verification for a solenoid valve because it is "
               "an off-the-shelf common item that would be simple to replace "
               "later, if defective. A testing matrix to identify the "
               "instrument commissioning activities for each element of the "
               "instrumentation and control system should be developed. All "
               "instruments and I/O should be accounted for in the testing "
               "matrix (i.e., all the diamonds and bubbles for each piping "
               "and instrumentation drawing [P&amp;ID]). The I/O listing "
               "should be used to verify all control system inputs and "
               "outputs are accounted for. Organize the project in a way that "
               "makes sense. For example, organize projects with more than one "
               "system by P&amp;ID. Use a database program, preferably "
               "interfaced with the overall project database, to provide an "
               "efficient means of entering the instrument information, "
               "required commissioning activities, print test forms, and "
               "generate status reports. A simple example of an instrument "
               "commissioning testing matrix is illustrated below."))
    b.append(T.commissioning_matrix("en"))

    b.append(h4("32.2.1 Receipt Verification (RV)",
                "32.2.1 Receipt Verification (RV)"))
    b.append(p("The main objectives of performing receipt verification (RV) "
               "are to verify that the device received is the device that was "
               "ordered, the device meets the specification for that "
               "instrument, and the correct vendor manuals are received for "
               "the device. For most projects, instrument specifications are "
               "developed and approved prior to purchase. Instrument "
               "specifications are developed using ISA-TR20.00.01-2001 - "
               "Specification Forms for Process Measurement and Control "
               "Instruments, Part 1: General Considerations – Updated with 20 "
               "New Specification Forms in 2004, or equivalent. The purchase "
               "order should also be referenced in case any additional "
               "requirements are listed there."))
    b.append(p("Receipt verification is performed upon receipt of the "
               "instrument at the end user’s site, supplier’s site, or "
               "off-site storage location. RV is performed per an approved RV "
               "procedure and documented on an approved data sheet printed "
               "out as a report from the inputted database information, if "
               "applicable. The following minimum requirements should be "
               "performed during RV:"))
    b.append(ul([
        "Instrument matches Purchase Order and Instrument Specification",
        "Manufacturer and model number verified",
        "Serial number and other nameplate data recorded",
        "Permanent tag is verified correct and properly applied",
        "Correct quantity of manufacturers manuals received and logged in",
        "Any deficiencies noted on RV Data Sheet. Any deficiencies not "
        "corrected are added to punchlist",
    ]))
    b.append(p("The technical manuals should be organized for turnover to the "
               "end user. A good way to organize manuals is by manufacturer "
               "and model number. Once the RV is complete, properly "
               "disposition the device to bench calibration, designated "
               "storage location, or installation."))
    b.append(p("That being said, RV is optional. It is very convenient to "
               "perform the activities listed above at receipt. Even if RV is "
               "not performed for most devices, it should be performed for "
               "long-lead-time devices to prevent significant delays later. "
               "If RV is not performed, all the RV requirements listed above "
               "should be performed with the installation verification"))

    b.append(h4("32.2.2 Installation Verification (IV)",
                "32.2.2 Installation Verification (IV)"))
    b.append(p("Installation verification (IV) is performed to verify the "
               "instrument or device is installed in accordance with project "
               "drawings, customer specifications, and manufacturer’s "
               "instructions. Project drawings may include instrument "
               "installation details and P&amp;IDs. For example, it is very "
               "important to verify proper orientation for some sensors, such "
               "as flow and pressure instrumentation. Pneumatic valves must "
               "have air connected to the correct port for proper operation "
               "and fail position."))
    b.append(p("To minimize duplication of effort, IV will typically be "
               "performed once all instruments in a system have been installed "
               "and authorization to begin has been received from the project "
               "manager. Once IV has started, all installation changes must be "
               "communicated to the commissioning team. If the start of IV is "
               "not communicated, undocumented changes may continue to occur "
               "during construction even after the IV has been completed. The "
               "following minimum requirements should be performed during IV:"))
    b.append(ul([
        "Instrument is installed per project drawings (i.e., installation "
        "detail, P&amp;ID) and manufacturer’s instructions.",
        "Instrument is properly tagged.",
        "Instrument wiring is properly terminated.",
        "Instrument air is properly connected, if applicable.",
        "Instrument is installed in proper location.",
        "Instrument can be removed for periodic maintenance and calibration "
        "(i.e., slack in flexible conduit, isolation valves, RTDs installed "
        "in thermowell) Note any discrepancies and whether the discrepancy is "
        "a deviation from specification or an observation.",
        "Any deficiencies should be noted on IV Data Sheet. Any deficiencies "
        "not corrected are added to punch list.",
    ]))
    return "".join(b)
