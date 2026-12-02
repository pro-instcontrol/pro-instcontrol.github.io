# -*- coding: utf-8 -*-
"""ABOK Unit 38 — Appendix A, Control Equipment Structure (prose writer A).

Printed pp. 483-486 / PDF pp. 499-502: A.1 Introduction, A.2 Definitions and
A.3 Single-loop Control, with figures A-1 through A-4. Writer B opens A.4.
The shell supplies the h2/h3, topic highlights, author bio, source note and
copyright.
"""
from abok_common import h4, p, ul, fig
import abokfig38a as F


def body_vi():
    b = []

    b.append(h4("A.1 Giới thiệu", "A.1 Introduction"))
    b.append(p("Nói về các bộ điều khiển khác nhau cũng giống như nói về các "
               "phương tiện khác nhau. Không có một loại phương tiện nào là "
               "tốt nhất; tất cả phụ thuộc vào yêu cầu của ứng dụng. Xe thể "
               "thao, xe sedan và xe bán tải đều phục vụ những chức năng khác "
               "nhau. Xe tải kéo moóc có tính linh hoạt, nhưng lại thường "
               "được chở đi xa bằng tàu hỏa. Du thuyền và tàu du lịch có "
               "những mục đích khác nhau, cũng như tàu chở dầu đi biển, tàu "
               "chở hàng ven biển, và các tàu cùng sà lan trên những con "
               "sông lớn. Khi nói đến việc lựa chọn nhà cung cấp, cũng giống "
               "như người mua ô tô—có một nhóm lớn người trung thành với một "
               "nhãn hiệu nhất định, và một nhóm lớn không kém người chửi "
               "chính nhãn hiệu đó. Bộ điều khiển và hệ thống điều khiển cũng "
               "không khác gì. Tất cả đều điều khiển. Có những ứng dụng khác "
               "nhau và những cảm xúc khác nhau—vâng, ngay cả đối với các kỹ "
               "sư “logic”. Vì không có cách nào tốt hơn, tôi sẽ tiếp cận "
               "chủ đề này một cách tùy tiện theo góc nhìn lịch sử đại loại, "
               "điều này có thể giải thích sự tồn tại và mục đích của thiết "
               "bị điều khiển."))

    b.append(h4("A.2 Định nghĩa", "A.2 Definitions"))
    b.append(p("Trước khi bắt đầu, hãy cùng định nghĩa một số thuật ngữ và "
               "từ viết tắt thường dùng cho các bộ điều khiển để giảm sự "
               "nhầm lẫn:"))
    b.append(ul([
        "SLC – bộ điều khiển vòng đơn",
        "DAQ – thu thập dữ liệu",
        "SCADA – giám sát và thu thập dữ liệu (đường ống, phân phối điện, hệ "
        "thống nước, v.v., vượt ra ngoài bản thân nhà máy)",
        "DAC – thu thập và điều khiển dữ liệu (một số người hiện gọi đây là "
        "SCADA, nhưng nó nằm trong nhà máy)",
        "DCS – hệ thống điều khiển phân tán",
        "PLC – bộ điều khiển logic lập trình được",
        "PAC – bộ điều khiển tự động lập trình được (thuật ngữ của ARC cho "
        "chức năng kết hợp của PLC và PC; một số người có thể gọi đây là một "
        "phiên bản của bộ điều khiển hybrid)",
        "PC Controller – bộ điều khiển sử dụng máy tính cá nhân (PC) công "
        "nghiệp, có thể thông qua một SBC",
        "SBC – máy tính một bo mạch (bộ điều khiển); một bo mạch in chứa một "
        "máy tính hoàn chỉnh, bao gồm bộ xử lý, bộ nhớ, I/O và đồng hồ",
        "Hybrid controller – các kiến trúc kết hợp lợi ích của cả PLC và "
        "DCS; nói chung là “các DCS quy mô nhỏ”; thuật ngữ này được định "
        "nghĩa khác nhau bởi những người khác nhau.",
        "CIF – điều khiển tại hiện trường; vòng điều khiển chỉ nằm trên một "
        "fieldbus, chứ không nằm trong một bộ điều khiển",
    ]))

    b.append(h4("A.3 Điều khiển vòng đơn", "A.3 Single-loop Control"))
    b.append(p("Khác với bộ điều khiển lò sưởi trong gia đình chỉ là điều "
               "khiển đóng-ngắt bằng rơ-le, các bộ điều khiển điều tiết này "
               "ban đầu được dùng để vận hành các van. Ban đầu chúng dùng "
               "khí nén/cơ khí, rồi cơ điện, rồi điện, rồi điện tử (đèn chân "
               "không, rồi bóng bán dẫn), và hiện nay dựa trên vi xử lý. "
               "Phiên bản sau này cho phép một số kết nối mạng, cũng như một "
               "số điều khiển tinh vi hơn, tiệm cận với cái đôi khi được gọi "
               "là “điều khiển hybrid.”"))
    b.append(p("Vì cơ chế của các bộ điều khiển ban đầu tạo ra chuyển động "
               "của kim và bút ghi trên bộ chỉ thị và máy ghi, “bảng mặt” là "
               "một phần không thể tách rời của điều khiển, và nhiều công ty "
               "dụng cụ gọi toàn bộ cụm lắp ráp là “bộ điều khiển” (Hình "
               "A-1). Điều này về sau đã ảnh hưởng đến cách các công ty dụng "
               "cụ tiếp cận “hệ thống điều khiển phân tán” của chính mình."))
    b.append(fig(1, F.fig_f3801()))
    b.append(p("Một hoàn cảnh thiết kế khác là ba chế độ điều khiển như được "
               "đề cập trong chương có tựa đề “Continuous Control,” được "
               "xác định bởi sự tương tác của cơ chế (Hình A-2). Không quan "
               "trọng là bạn có một bộ tiết lưu, một dung tích, hay một van "
               "kim, hay về sau là một điện trở, một tụ điện, và một đèn "
               "chân không (van điện áp)—hay bóng bán dẫn (van dòng điện)—"
               "công nghệ về cơ bản là như nhau. Để chuyển từ bộ điều khiển "
               "tỷ lệ (P) sang bộ điều khiển tỷ lệ-tích phân (PI) hoặc tỷ "
               "lệ-tích phân-vi phân (PID), bạn phải thay bộ điều khiển, hoặc "
               "ít nhất là thay khung máy. Nếu bạn muốn thay đổi chiến lược, "
               "hay thậm chí chỉnh định khác đi, bạn phải đi mua thêm đồ. "
               "Các phiên bản điện tử sau này vẫn cần các bo mạch khác nhau. "
               "Không có cách nào chỉ đơn giản tắt một trong các chế độ. Đây "
               "là một trong những lý do khiến nhiều bộ điều khiển tự động "
               "được chạy ở chế độ thủ công (một số người nói là 85–90%)."))
    b.append(fig(2, F.fig_f3802()))
    b.append(fig(3, F.fig_f3803()))
    b.append(fig(4, F.fig_f3804()))
    b.append(p("Cho đến khi có vi xử lý! Khác với đèn chân không hay bóng "
               "bán dẫn, vi xử lý không phải là một “van” mà là một “bộ "
               "đếm.” Điều này cho phép thay đổi cách thuật toán điều khiển "
               "hoạt động, và cho phép cái gọi là thuật toán song song được "
               "trình bày trong “Continuous Control.” Nó cũng cho nhiều lựa "
               "chọn hơn trong việc chỉnh định các vòng điều khiển. Bên "
               "cạnh đó, vi xử lý giúp các chiến lược điều khiển phức tạp hơn "
               "trở nên thực tế. Nó cho phép các nhà máy vận hành gần hơn "
               "với tiềm năng của mình. Vi xử lý dẫn đến tính linh hoạt của "
               "các hệ thống điều khiển phân tán và các bộ điều khiển hybrid."))
    b.append(p("Các bộ điều khiển vòng đơn là cách rất kinh tế để điều khiển "
               "các quá trình đơn vị độc lập đơn giản như máy sấy, lò nhỏ và "
               "nồi hơi nhỏ. Nhờ những tiến bộ trong vi xử lý, chúng có thể "
               "dễ dàng được dùng trong các mạng nhỏ, cũng như kết hợp với "
               "PLC khi cần điều khiển liên tục tinh vi hơn cùng với một "
               "lượng lớn các tác động rời rạc hơn."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("A.1 Introduction", "A.1 Introduction"))
    b.append(p("Talking about various controllers is like talking about "
               "various vehicles. There is no one best type of "
               "transportation; it is all in the application requirements. "
               "Sport cars, sedans, and pickup trucks all serve different "
               "functions. Tractor trailers offer flexibility, yet they are "
               "frequently hauled long distances in railway trains. Yachts "
               "and cruise ships have different purposes, as do ocean-going "
               "oil tankers, coastal freighters, and ships and barges on "
               "large rivers. When it comes to selecting suppliers, it’s "
               "like automobile buyers—there is a large group who swears by "
               "a particular brand, and an equally large group who swears at "
               "that same brand. Controller and control systems are no "
               "different. They all control. There are different applications "
               "and different emotions—yes, even for “logical” engineers. "
               "For lack of a better way, I will arbitrarily approach this "
               "topic from an approximately historical perspective, which "
               "may explain the existence and purpose of control equipment."))

    b.append(h4("A.2 Definitions", "A.2 Definitions"))
    b.append(p("Before we start, let’s define some terms and acronyms often "
               "used for controllers to reduce confusion:"))
    b.append(ul([
        "SLC – single-loop controller",
        "DAQ – data acquisition",
        "SCADA – supervisory control and data acquisition (pipelines, power "
        "distribution, water systems, etc., beyond the plant itself)",
        "DAC – data acquisition and control (some now call this SCADA, but it "
        "is within a plant)",
        "DCS – distributed control system",
        "PLC – programmable logic controller",
        "PAC – programmable automation controller (ARC term for the combined "
        "functionality of PLCs and PCs; some may call this a version of "
        "hybrid controller)",
        "PC Controller – controller uses industrial personal computer (PC), "
        "maybe through an SBC",
        "SBC – single board computer (controller); a printed circuit board "
        "that contains a complete computer, including processor, memory, "
        "I/O, and clock",
        "Hybrid controller – architectures that blend benefits of both PLCs "
        "and DCSs; generally “small-scale DCSs”; the term is defined "
        "differently by different people.",
        "CIF – control in the field; the control loop resides across a "
        "fieldbus only, not within a controller",
    ]))

    b.append(h4("A.3 Single-loop Control", "A.3 Single-loop Control"))
    b.append(p("More than your home furnace control, which is relay on-off "
               "control, these modulating controllers were initially for "
               "operating valves. They were originally pneumatic/mechanical, "
               "then electromechanical, then electric, then electronic "
               "(vacuum tube, then transistor), and are now "
               "microprocessor-based. This later version makes some "
               "networking possible, as well as some more sophisticated "
               "control, approaching what is sometimes called “hybrid "
               "control.”"))
    b.append(p("Because the mechanism of the early controllers provided the "
               "motion of the pointer and pen of the indicator and recorder, "
               "the “faceplate” was integral to the control, and the many "
               "instrument companies called the entire assembly “the "
               "controller” (Figure A-1). This later influenced the "
               "instrument companies’ approach to their respective "
               "“distributed control systems.”"))
    b.append(fig(1, F.fig_f3801()))
    b.append(p("Another design circumstance was the three modes of control "
               "as covered in the chapter entitled “Continuous Control,” "
               "were determined by the interaction of the mechanism (Figure "
               "A-2). It did not matter if you had a restrictor, a capacity, "
               "or a needle valve, or if you later had a resistor, a "
               "capacitor, and a vacuum tube (voltage valve)—or transistor "
               "(current valve)—the technology was essentially the same. To "
               "change from a proportional (P) controller, to a "
               "proportional-integral (PI) or a proportional-integral-"
               "derivative (PID) type controller, you had to change "
               "controllers, or at least change the chassis. If you wanted "
               "to change strategies, or even tune differently, you had to "
               "go out and buy more stuff. Later electronic versions still "
               "required different circuit boards. There was no way to "
               "merely turn off one of the modes. This is one of the reasons "
               "why so many automatic controllers were run in manual mode "
               "(some say 85–90%)."))
    b.append(fig(2, F.fig_f3802()))
    b.append(fig(3, F.fig_f3803()))
    b.append(fig(4, F.fig_f3804()))
    b.append(p("Until the microprocessor! Unlike the vacuum tube or the "
               "transistor, the microprocessor was not a “valve” but a "
               "“counter.” This allowed a change in how the control "
               "algorithm worked, and permitted the so-called parallel "
               "algorithm shown in “Continuous Control.” It also gave more "
               "choices in tuning loops. In addition, the microprocessor "
               "made more involved control strategies practical. It allowed "
               "plants to operate closer to their potential. Microprocessors "
               "led to the flexibilities of the distributed control systems "
               "and the hybrid controllers."))
    b.append(p("Single-loop controllers are a very economical way to control "
               "simple stand-alone unit processes such as dryers, small "
               "furnaces, and small boilers. Because of advances in "
               "microprocessors, they can readily be used in small networks "
               "as well as team with PLCs, where more sophisticated "
               "continuous control is needed along with larger amounts of "
               "discrete actions."))

    return "".join(b)
