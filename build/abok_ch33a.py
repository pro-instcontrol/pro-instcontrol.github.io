# -*- coding: utf-8 -*-
"""ABOK Unit 33 - Troubleshooting.

Prose writer A: sections 33.1 through 33.3.2 in Vietnamese and English.
Figure 33-1 follows the transmitter paragraph of 33.2.1; Figure 33-2
follows the seven-step overview paragraph of 33.3. The integration shell
supplies the later sections, the references, the author bio, the source
note and the copyright line.
"""
from abok_common import h4, p, ul, fig
import abokfig33a as F


def body_vi():
    b = []

    b.append(h4("33.1 Giới thiệu", "33.1 Introduction"))
    b.append(p("Khắc phục sự cố có thể được định nghĩa là phương pháp được "
               "dùng để xác định lý do tại sao một thứ gì đó không hoạt động "
               "đúng cách hoặc không mang lại kết quả như mong đợi. Các "
               "phương pháp khắc phục sự cố có thể áp dụng cho cả vấn đề vật "
               "lý lẫn phi vật lý. Cũng như nhiều kỹ năng thực hành, đây là "
               "một nghệ thuật nhưng cũng có cơ sở phân tích hoặc khoa học. "
               "Do đó, khắc phục sự cố cơ bản là một kỹ năng có thể đào tạo "
               "được, trong khi khắc phục sự cố nâng cao dựa trên kinh "
               "nghiệm, kỹ năng đã được rèn luyện, thông tin và một chút "
               "nghệ thuật. Dù cuộc thảo luận ở đây tập trung vào khắc phục "
               "sự cố của các hệ thống dụng cụ và điều khiển, các nguyên "
               "tắc cơ bản vẫn áp dụng cho các lớp vấn đề rộng hơn."))
    b.append(p("Khắc phục sự cố thường bắt đầu bằng việc xác định rằng có "
               "một vấn đề tồn tại và cần được giải quyết. Các bước đầu tiên "
               "thường liên quan đến việc áp dụng một khung logic/phân tích."))

    b.append(h4("33.2 Khung khắc phục sự cố logic/phân tích",
                "33.2 Logical/Analytical Troubleshooting Framework"))
    b.append(p("Một khung là nền tảng của một cấu trúc. Các khung logic cung "
               "cấp cơ sở cho các phương pháp có cấu trúc để khắc phục sự cố. "
               "Tuy nhiên, việc tuân theo một phương pháp từng bước mà không "
               "suy nghĩ thấu đáo về vấn đề trước thường mang lại hiệu quả "
               "thấp. Chúng ta cũng cần kết hợp các quy trình logic với tư "
               "duy phân tích. Để phân tích thông tin và quyết định cách tiến "
               "hành, chúng ta phải kết hợp suy luận logic diễn dịch và quy "
               "nạp với kiến thức về hệ thống, sau đó sàng lọc thông tin đã "
               "thu thập được liên quan đến vấn đề. Thường thì một khung "
               "logic/phân tích không đưa ra lời giải cho một vấn đề khắc "
               "phục sự cố chỉ sau một lần đi qua. Chúng ta thường có nhiều "
               "lần lặp lại, khiến ta quay lại một bước trước đó trong khung "
               "và tiếp tục đi tiếp. Nhờ đó, chúng ta có thể loại trừ có hệ "
               "thống các giải pháp khả dĩ cho vấn đề của mình cho đến khi "
               "tìm ra lời giải đúng."))

    b.append(h4("33.2.1 Các khung khắc phục sự cố cụ thể",
                "33.2.1 Specific Troubleshooting Frameworks"))
    b.append(p("Các khung khắc phục sự cố cụ thể đã được xây dựng để áp dụng "
               "cho một dụng cụ, một lớp dụng cụ, một hệ thống hoặc một miền "
               "vấn đề nhất định. Ví dụ, các khung có thể được xây dựng cho "
               "một nhãn hiệu máy phân tích cụ thể, cho tất cả các loại bộ "
               "phát, cho hệ thống điều khiển áp suất, hoặc cho các vấn đề "
               "về nối đất. Khi các khung này khớp với hệ thống của bạn, bạn "
               "có một điểm khởi đầu rõ ràng cho việc khắc phục sự cố."))
    b.append(p("Ví dụ, Hình 33-1 minh họa một lưu đồ khắc phục sự cố, hay "
               "cây quyết định, cho một miền vấn đề cụ thể đối với các bộ "
               "phát."))
    b.append(fig(1, F.fig_f3301()))

    b.append(h4("33.2.2 Các khung logic/phân tích chung",
                "33.2.2 Generic Logical/Analytical Frameworks"))
    b.append(p("Vì chúng ta không phải lúc nào cũng có sẵn một khung có cấu "
               "trúc cụ thể, nên cần một khung tổng quát hơn, hay mang tính "
               "chung, áp dụng được cho một lớp vấn đề rộng. Hình 33-2 mô tả "
               "loại khung này dưới dạng một lưu đồ."))
    b.append(p("Khung thể hiện trong Hình 33-2, dù hiệu quả, vẫn bỏ sót một "
               "số nhiệm vụ quan trọng liên quan đến an toàn và các yêu cầu "
               "về quy trình của công ty có liên quan hoặc liên đới đến quá "
               "trình khắc phục sự cố. Cần lưu ý một số điểm quan trọng sau "
               "đây:"))
    b.append(ul([
        "Khắc phục sự cố làm tăng rủi ro an toàn cho người khắc phục do các "
        "hành động khắc phục sự cố liên quan đến hệ thống trực tuyến, hệ "
        "thống có điện và các bộ phận chuyển động.",
        "Luôn đảm bảo rằng những gì bạn đang làm là an toàn cho chính bạn, "
        "cho đồng nghiệp và cho cơ sở của bạn.",
        "Tuân thủ các quy trình của công ty.",
        "Xin các giấy phép cần thiết và tuân thủ các yêu cầu của chúng.",
        "Luôn thông báo hành động của bạn cho người vận hành phụ trách và "
        "những người liên quan khác.",
        "Không bao giờ đưa bất kỳ bộ phận nào của cơ thể vào nơi mà bạn "
        "không biết chính xác có gì ở đó.",
        "Không bao giờ chấp nhận rủi ro không cần thiết. Mạng sống bạn cứu "
        "có thể chính là mạng sống của bạn!",
    ]))

    b.append(h4("33.3 Quy trình khắc phục sự cố bảy bước",
                "33.3 The Seven-Step Troubleshooting Procedure"))
    b.append(p("Quy trình bảy bước sau đây như minh họa trong Hình 33-2 cung "
               "cấp một cách tiếp cận chung, có cấu trúc để khắc phục sự cố."))
    b.append(fig(2, F.fig_f3302()))

    b.append(h4("33.3.1 Bước 1: Xác định vấn đề",
                "33.3.1 Step 1: Define the Problem"))
    b.append(p("Bạn không thể giải quyết một vấn đề nếu không biết vấn đề đó "
               "là gì. Việc xác định vấn đề là điểm khởi đầu. Nếu xác định "
               "sai, bạn sẽ đi lệch khỏi con đường dẫn đến lời giải cho vấn "
               "đề."))
    b.append(p("<b>Giao tiếp</b> Khi xác định vấn đề, hãy lắng nghe cẩn thận "
               "và để người (hoặc những người) báo cáo vấn đề cho bạn trình "
               "bày đầy đủ vấn đề theo cách họ nhìn nhận. Nghệ thuật lắng "
               "nghe là một yếu tố then chốt của khắc phục sự cố. Sau khi "
               "lắng nghe cẩn thận, hãy đặt những câu hỏi rõ ràng và ngắn "
               "gọn. Mọi thông tin đều có khía cạnh chủ quan. Khi cố xác định "
               "một vấn đề, bạn phải gạt bỏ các yếu tố chủ quan và đi vào "
               "bản chất của tình huống."))
    b.append(p("Tránh dùng các thuật ngữ kỹ thuật cao cấp hay “technobabble”. "
               "Người khắc phục sự cố phải có khả năng nói được “ngôn ngữ” "
               "của người báo cáo vấn đề. Điều này có nghĩa là hiểu quy "
               "trình; bố trí thực tế của nhà máy; vị trí của các dụng cụ; "
               "chức năng của quy trình như được biết đến trong nhà máy; và "
               "“phương ngữ” của các từ viết tắt, tiếng lóng và thuật ngữ "
               "kỹ thuật thường được dùng trong nhà máy. Một số trong đó là "
               "phổ biến đối với các nhà máy quy trình nói chung, trong khi "
               "một số khác lại đặc thù cho nhà máy đang xét."))

    b.append(h4("33.3.2 Bước 2: Thu thập thêm thông tin về vấn đề",
                "33.3.2 Step 2: Collect Additional Information Regarding "
                "the Problem"))
    b.append(p("Sau khi một vấn đề đã được xác định, bạn nên thu thập thêm "
               "thông tin. Bước này có thể chồng lấp với Bước 1 và, đối với "
               "các vấn đề đơn giản, hai bước này thậm chí có thể giống "
               "nhau. Tuy nhiên, đối với các vấn đề phức tạp hoặc tinh vi, "
               "việc thu thập thông tin là một giai đoạn riêng biệt hơn."))
    b.append(p("Hãy xây dựng một chiến lược hoặc kế hoạch hành động để thu "
               "thập thông tin. Kế hoạch này nên bao gồm việc xác định bạn "
               "sẽ bắt đầu thu thập thông tin ở đâu trong hệ thống, sẽ dùng "
               "những nguồn nào và thông tin sẽ được tổ chức như thế nào. "
               "Việc thu thập thông tin thường đi từ tổng quát đến cụ thể, "
               "dù có thể có nhiều lần lặp lại. Nói cách khác, bạn liên tục "
               "nỗ lực thu hẹp miền vấn đề."))
    b.append(p("<b>Triệu chứng</b> Thông tin bạn thu thập thường gồm các "
               "triệu chứng (có gì sai với hệ thống) cũng như những gì đang "
               "hoạt động đúng. Các triệu chứng chính liên quan trực tiếp "
               "đến nguyên nhân của vấn đề hiện tại. Các triệu chứng thứ cấp "
               "là hệ quả phía sau—tức là không trực tiếp do nguyên nhân gây "
               "ra vấn đề. Việc phân biệt giữa triệu chứng chính và triệu "
               "chứng thứ cấp có thể là chìa khóa để xác định vị trí nguyên "
               "nhân của vấn đề."))
    b.append(p("<b>Phỏng vấn và thu thập thông tin</b> Thường thì một phần "
               "lớn việc thu thập thông tin của bạn sẽ ở dạng phỏng vấn "
               "người (hoặc những người) đã báo cáo vấn đề và bất kỳ ai "
               "khác có thể có thông tin liên quan. Kỹ năng giao tiếp với "
               "con người rất quan trọng ở đây; kỹ năng giao tiếp tốt, sự "
               "khéo léo và cách tiếp cận không phán xét, khách quan có thể "
               "là chìa khóa để có được thông tin hữu ích."))
    b.append(p("Sau đó, bạn xem xét hiệu năng của dụng cụ hoặc hệ thống từ "
               "các faceplate của hệ thống điều khiển, máy ghi xu hướng "
               "(trend recorder), bảng tóm tắt (summaries), nhật ký vận hành "
               "(operating logs), nhật ký báo động (alarm logs), máy ghi "
               "(recorders) và tính năng tự chẩn đoán (self-diagnostics) của "
               "hệ thống. Sơ đồ hệ thống và tài liệu kỹ thuật cũng có thể "
               "cung cấp thông tin bổ sung."))
    b.append(p("<b>Kiểm tra</b> Tiếp theo, bạn có thể kiểm tra các dụng cụ bị "
               "nghi ngờ là có lỗi, hoặc các dụng cụ khác tại chỗ (chẳng "
               "hạn như đồng hồ áp suất, đồng hồ nhiệt độ, kính nhìn mức và "
               "các chỉ báo tại chỗ), để xem có dấu hiệu nào khác có thể "
               "làm sáng tỏ vấn đề hay không."))
    b.append(p("<b>Lịch sử</b> Hồ sơ lịch sử cũng có thể cung cấp thông tin "
               "hữu ích. Hệ thống quản lý bảo trì (MMS) của cơ sở bạn có thể "
               "chứa thông tin về hệ thống bị hỏng hoặc các hệ thống tương "
               "tự. Ngoài ra, hãy hỏi những người khác từng làm việc với "
               "dụng cụ hoặc hệ thống đó."))
    b.append(p("<b>Vượt ra ngoài điều hiển nhiên</b> Nếu không có câu trả lời "
               "rõ ràng, có thể cần thực hiện thử nghiệm. Hãy lập kế hoạch "
               "thử nghiệm để đảm bảo nó được thực hiện an toàn và mang lại "
               "thông tin bạn cần với mức độ can thiệp tối thiểu. Khi thử "
               "nghiệm bằng cách tác động vào hệ thống, hãy dự định chỉ thử "
               "hoặc chỉ tác động vào một biến số tại một thời điểm. Nếu "
               "bạn thay đổi nhiều hơn một biến, bạn có thể giải quyết được "
               "vấn đề nhưng lại không xác định được cái gì đã khắc phục "
               "được nó. Luôn thực hiện mức tác động tối thiểu cần thiết để "
               "có được thông tin mong muốn. Điều này giúp giảm thiểu khả "
               "năng gây xáo trộn cho quy trình."))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("33.1 Introduction", "33.1 Introduction"))
    b.append(p("Troubleshooting can be defined as the method used to "
               "determine why something is not working properly or is not "
               "providing an expected result. Troubleshooting methods can be "
               "applied to physical as well as non-physical problems. As with "
               "many practical skills, it is an art but also has an "
               "analytical or scientific basis. As such, basic "
               "troubleshooting is a trainable skill, while advanced "
               "troubleshooting is based on experience, developed skills, "
               "information, and a bit of art. While the discussion here "
               "centers on troubleshooting of instrumentation and control "
               "systems, the basic principles apply to broader classes of "
               "problems."))
    b.append(p("Troubleshooting normally begins with identifying that a "
               "problem exists and needs to be solved. The first steps "
               "typically involve applying a logical/analytical framework."))

    b.append(h4("33.2 Logical/Analytical Troubleshooting Framework",
                "33.2 Logical/Analytical Troubleshooting Framework"))
    b.append(p("A framework underlies a structure. Logical frameworks provide "
               "the basis for structured methods to troubleshoot problems. "
               "However, following a step-by-step method without first "
               "thinking through the problem is often ineffective. We also "
               "need to couple logical procedures with analytical thinking. "
               "To analyze information and determine how to proceed, we must "
               "combine logical deduction and induction with knowledge of "
               "the system, then sort through the information we have "
               "gathered regarding the problem. Often a logical/analytical "
               "framework does not produce the solution to a troubleshooting "
               "problem in just one pass. We usually have several "
               "iterations, which cause us to return to a previous step in "
               "the framework and go forward again. We can thus "
               "systematically eliminate possible solutions to our problem "
               "until we find the true solution."))

    b.append(h4("33.2.1 Specific Troubleshooting Frameworks",
                "33.2.1 Specific Troubleshooting Frameworks"))
    b.append(p("Specific troubleshooting frameworks have been developed which "
               "apply to a particular instrument, class of instruments, "
               "system, or problem domain. For example, frameworks might be "
               "developed for a particular brand of analyzer, for all types "
               "of transmitters, for pressure control systems, or for "
               "grounding problems. When these match up with your system, "
               "you have a distinct starting point for troubleshooting."))
    b.append(p("Figure 33-1, for example, illustrates a specific problem "
               "domain troubleshooting flowchart, or tree, for transmitters."))
    b.append(fig(1, F.fig_f3301()))

    b.append(h4("33.2.2 Generic Logical/Analytical Frameworks",
                "33.2.2 Generic Logical/Analytical Frameworks"))
    b.append(p("Since we do not always have a specific structured framework "
               "available, we need a more general or generic framework that "
               "will apply to a broad class of problems. Figure 33-2 depicts "
               "this type of framework as a flowchart."))
    b.append(p("The framework shown in Figure 33-2, while efficient, does "
               "leave out some important safety-related tasks and company "
               "procedural requirements associated with or related to the "
               "troubleshooting process. A few important points should be "
               "made here:"))
    b.append(ul([
        "Troubleshooting increases the safety risk to the troubleshooter due "
        "to troubleshooting actions that involved on-line systems, energized "
        "systems, and moving parts.",
        "Always make sure what you are doing is safe for you, your fellow "
        "workers, and your facility.",
        "Follow company procedures.",
        "Get the proper permits, and follow their requirements.",
        "Always communicate your actions with the operator in charge and "
        "other involved people.",
        "Never put any part of your body anywhere that you do not know "
        "exactly what is there.",
        "Never take unnecessary risks. The life you save may be your own!",
    ]))

    b.append(h4("33.3 The Seven-Step Troubleshooting Procedure",
                "33.3 The Seven-Step Troubleshooting Procedure"))
    b.append(p("The following seven-step procedure as illustrated in Figure "
               "33-2 provides a generic, structured approach to "
               "troubleshooting."))
    b.append(fig(2, F.fig_f3302()))

    b.append(h4("33.3.1 Step 1: Define the Problem",
                "33.3.1 Step 1: Define the Problem"))
    b.append(p("You cannot solve a problem if you do not know what the "
               "problem is. The problem definition is the starting point. Get "
               "it wrong, and you will stray off of the path to the solution "
               "to the problem."))
    b.append(p("<b>Communication</b> When defining the problem, listen "
               "carefully and allow the person(s) reporting the problem to "
               "you to provide a complete report of the problem as he or she "
               "sees it. The art of listening is a key element of "
               "troubleshooting. After listening carefully, ask clear and "
               "concise questions. All information has a subjective aspect "
               "to it. When trying to identify a problem, you have to strip "
               "away subjective elements and get to the meat of the "
               "situation."))
    b.append(p("Avoid high-level technical terms or “technobabble.” A "
               "troubleshooter must be able speak the “language” of the "
               "person reporting the problem. This means understanding the "
               "process; the plant physical layout; instrument locations; "
               "process functions as they are known in the plant; and the "
               "“dialect” of abbreviations, slang, and technical words "
               "commonly used in the plant. Some of this is generic to "
               "process plants in general, while some is specific to the "
               "plant in question."))

    b.append(h4("33.3.2 Step 2: Collect Additional Information Regarding "
                "the Problem",
                "33.3.2 Step 2: Collect Additional Information Regarding "
                "the Problem"))
    b.append(p("Once a problem has been defined, you should then collect "
               "additional information. This step may overlap with Step 1, "
               "and, for simple problems, these two steps may even be the "
               "same. For complex or sophisticated problems, however, "
               "collecting information is a more distinct stage."))
    b.append(p("Develop a strategy or plan of action for collecting "
               "information. This plan should include determining where in "
               "the system you will begin to collect information, what "
               "sources will be used, and how the information will be "
               "organized. Information gathering typically moves from general "
               "to specific, though there may be several iterations of this. "
               "In other words, you are continually working to narrow down "
               "the problem domain."))
    b.append(p("<b>Symptoms</b> The information you gather typically consists "
               "of symptoms (what is wrong with the system) as well as what "
               "is working properly. Primary symptoms are directly related "
               "to the cause of the problem at hand. Secondary symptoms are "
               "downstream effects—that is, not directly resulting from what "
               "is causing the problem. Differentiation between primary and "
               "secondary symptoms can be the key to localizing the cause of "
               "the problem."))
    b.append(p("<b>Interviews and Collecting Information</b> Typically, a "
               "large part of your information gathering will be in the form "
               "of interviews with the person(s) who reported the problem and "
               "with any other people who may have relevant information. "
               "People skills are important here; good communication skills, "
               "the use of tact, and non-judgmental and objective approaches "
               "can be key to getting useful information."))
    b.append(p("Then, you review the instrument or system’s performance from "
               "the control system’s faceplates, trend recorders, summaries, "
               "operating logs, alarm logs, recorders, and system "
               "self-diagnostics. System drawings and documentation can also "
               "provide additional information."))
    b.append(p("<b>Inspection</b> Next, you may inspect the instrument(s) that "
               "are suspected of being faulty, or other local instruments "
               "(such as pressure gauges, temperature gauges, sight glasses, "
               "and local indicators), to see if there are any other "
               "indications that might shed light on the matter."))
    b.append(p("<b>History</b> Historical records can also provide useful "
               "information. Your facility’s maintenance management system "
               "(MMS) may contain information regarding the failed system or "
               "ones like it. Also, check with others who have worked on the "
               "instrument or system."))
    b.append(p("<b>Beyond the Obvious</b> If there are no obvious answers, "
               "testing may be in order. Plan your testing to ensure it is "
               "done safely and gets you the information you need with a "
               "minimum of intrusion. When you test by manipulating the "
               "system, plan to test or manipulate only one variable at a "
               "time. If you alter more than one, you might solve the "
               "problem, but be unable to identify what fixed the problem. "
               "Always make the minimum manipulation necessary to obtain the "
               "desired information. This minimizes the potential upset to "
               "the process."))
    return "".join(b)
