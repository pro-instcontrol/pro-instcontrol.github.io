# -*- coding: utf-8 -*-
"""Hydrocarbon Processing handbook, chapter 1, module A.

Handbook requirements preface (PDF p.1) and process index p.1 column 1
(Acrylonitrile recovery -> Cyclohexane).
"""
from hp_common import p, note


def body_vi():
    b = []

    b.append(p("<b>Yêu cầu đối với Sổ tay Advanced Process Control &#38; "
               "Information Systems của Hydrocarbon Processing:</b>"))
    b.append(p("Sổ tay chủ yếu là một danh mục ứng dụng, không phải danh mục "
               "phần mềm/công nghệ. Một số người đóng góp đã gửi mô tả về gói "
               "phần mềm điều khiển của họ và sau đó liệt kê các ứng dụng. "
               "Những nội dung này không được đưa vào vì mỗi ứng dụng cần có "
               "một mục riêng."))
    b.append(p("Một điều kiện quan trọng là mỗi bài nộp phải có ít nhất một "
               "lắp đặt đang vận hành; không phải lắp đặt đang trong giai đoạn "
               "lập kế hoạch hoặc đang triển khai, mà phải đã hoàn thành và "
               "đang hoạt động. Các nhà sản xuất phần cứng không thể được đưa "
               "vào trừ khi họ có các bộ phận điều khiển tiên tiến riêng biệt "
               "thực hiện các dự án độc lập với phần cứng. Lưu ý rằng hiện có "
               "thêm một số nhà cung cấp phần cứng đáp ứng được yêu cầu này."))
    b.append(p("Mọi ý kiến đóng góp hoặc đề xuất cho Sổ tay đều được trân trọng."))

    b.append(note("<b>Ghi chú về nguồn.</b> Trang in kết thúc bằng nhãn 'Premier Sponsor:' "
                  "rồi đến một chuỗi ký tự không đọc được trong phần đồ họa tài trợ; không "
                  "thể khôi phục tên nhà tài trợ nên tên này được bỏ qua thay vì đoán."))
    b.append(note("<b>Thanh điều hướng của trang web.</b> 'home / process index / company "
                  "index' là thanh điều hướng của trang web, không phải nội dung của sổ tay."))

    b.append(p("<b>Thu hồi acrylonitrile</b>"))
    b.append(p("<b>Adiponitrile</b>"))
    b.append(p("<b>Hệ thống quản lý báo động</b>"))
    b.append(p("<b>Ankyl hóa [4]</b>"))
    b.append(p("<b>Xử lý bằng amin</b>"))
    b.append(p("<b>Amonia [6]</b>"))
    b.append(p("<b>Sản xuất bằng lò phản ứng mẻ</b>"))
    b.append(p("<b>Bisphenol A</b>"))
    b.append(p("<b>Quản lý pha trộn</b>"))
    b.append(p("<b>Pha trộn [4]</b>"))
    b.append(p("<b>Reforming xúc tác [5]</b>"))
    b.append(p("<b>Reforming xúc tác (điều khiển quy trình hình học)</b>"))
    b.append(p("<b>Chỉ số octane của reforming xúc tác</b>"))
    b.append(p("<b>Nhà máy đồng phát</b>"))
    b.append(p("<b>Lò cracking [3]</b>"))
    b.append(p("<b>Nhận dạng chất lượng hỗn hợp dầu thô</b>"))
    b.append(p("<b>Thiết bị dầu thô [2]</b>"))
    b.append(p("<b>Thiết bị dầu thô (năng suất điều khiển dự đoán theo mô hình)</b>"))
    b.append(p("<b>Cyclohexan</b>"))

    b.append(note("<b>Lỗi chân trang.</b> Chân trang in ghi 'Process index - page 1 34'; số "
                  "'34' ở cuối là tàn dư đánh số của bản gốc, không phải tham chiếu đến một "
                  "trang khác."))

    return "".join(b)


def body_en():
    b = []

    b.append(p("<b>Hydrocarbon Processing’s Advanced Process Control &#38; "
               "Information Systems Handbook requirements:</b>"))
    b.append(p("The Handbook is primarily an application directory instead of "
               "a software/technology catalog. Some contributors sent a "
               "description of their control software package and then listed "
               "applications. These were not included because a separate entry "
               "is required for each application."))
    b.append(p("A major qualification is that each submission had to have at "
               "least one operating installation; not one in planning or being "
               "implemented, but completed and operating. Hardware "
               "manufacturers cannot be included unless they have separate "
               "advanced control divisions that implement hardware-independent "
               "projects. Note that some additional hardware suppliers now "
               "meet that requirement."))
    b.append(p("Any comments or suggestions for the Handbook are appreciated."))

    b.append(note("<b>Source note.</b> The printed page closes with a 'Premier Sponsor:' "
                  "label followed by an unreadable run of glyphs in the sponsor artwork; the "
                  "sponsor name cannot be recovered, so it is omitted rather than guessed."))
    b.append(note("<b>Site chrome.</b> 'home / process index / company index' is the site "
                  "navigation bar, not part of the handbook text."))

    b.append(p("<b>Acrylonitrile recovery</b>"))
    b.append(p("<b>Adiponitrile</b>"))
    b.append(p("<b>Alarm management system</b>"))
    b.append(p("<b>Alkylation [4]</b>"))
    b.append(p("<b>Amine treating</b>"))
    b.append(p("<b>Ammonia [6]</b>"))
    b.append(p("<b>Batch reactor production</b>"))
    b.append(p("<b>Bisphenol A</b>"))
    b.append(p("<b>Blend management</b>"))
    b.append(p("<b>Blending [4]</b>"))
    b.append(p("<b>Catalytic reformer [5]</b>"))
    b.append(p("<b>Catalytic reformer (geometric process control)</b>"))
    b.append(p("<b>Catalytic reformer octane</b>"))
    b.append(p("<b>Cogeneration plant</b>"))
    b.append(p("<b>Cracking furnace [3]</b>"))
    b.append(p("<b>Crude mix quality identification</b>"))
    b.append(p("<b>Crude unit [2]</b>"))
    b.append(p("<b>Crude Unit (model predictive control productivity)</b>"))
    b.append(p("<b>Cyclohexane</b>"))

    b.append(note("<b>Footer quirk.</b> The printed footer reads 'Process index - page 1 34'; "
                  "the trailing '34' is a stray source numbering artifact, not a second page "
                  "reference."))

    return "".join(b)
