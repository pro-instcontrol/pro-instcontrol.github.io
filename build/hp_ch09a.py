# -*- coding: utf-8 -*-
"""Prose for Hydrocarbon Processing Handbook, Unit 9 (PDF p. 83).

Printed entry: "Gasoline pool management".  The small printed NIR pool map is
figure 9.1, a simplified vector redrawing rather than a facsimile.
"""
from hp_common import fig, note, p

import hpfig09 as F


def body_vi():
    b = []

    # -------------------------------------------- Gasoline pool management (PDF p. 83)
    b.append(p("<b>Quản lý kho xăng</b>"))
    b.append(p("Ứng dụng. Sử dụng quang phổ hồng ngoại gần (NIR) như một phòng thí nghiệm nội "
               "tuyến để cung cấp thông tin chất lượng theo thời gian thực cho các hệ thống lập "
               "kế hoạch/điều độ/điều khiển và tối ưu hóa của kho xăng tại các nhà máy lọc dầu "
               "phức tạp."))
    b.append(p("Chiến lược. • Phân tích các dòng trung gian, thành phần pha trộn và xăng thương "
               "phẩm • Xác định chất lượng với tần số cao: RON, MON, Rvp, VLI, % distillate ở "
               "70°C, 100°C, 125°C, 150°C, 180°C, 210°C, % benzene, % MTBE, % aromatics, % "
               "oxygenates, % olefins, % potential gums và trọng số riêng • Tính toán các chỉ số "
               "pha trộn cho các tính chất phi tuyến của thành phần pha trộn."))
    b.append(p("Kinh tế. • Chứng nhận nội tuyến bằng phân tích tần số cao các thành phần pha trộn "
               "để điều khiển đưa trước các thiết bị pha trộn • Mức vượt quy cách chất lượng thấp "
               "nhất trên xăng thương phẩm • Tối ưu hóa kho xăng theo thời gian thực."))
    b.append(p("Các lắp đặt thương mại. TOPNIR được dùng để giám sát/điều khiển pha trộn xăng tại "
               "20 nhà máy lọc dầu trên toàn thế giới."))
    b.append(p("Đơn vị cấp phép. Technip France thay mặt Topnir Systems."))

    b.append(fig(1, F.fig_f091()))
    return "".join(b)


def body_en():
    b = []

    # -------------------------------------------- Gasoline pool management (PDF p. 83)
    b.append(p("<b>Gasoline pool management</b>"))
    b.append(p("Application. Use of near infrared spectroscopy (NIR) as an inline laboratory to "
               "deliver real-time quality information to the planning/scheduling/control and "
               "optimization systems of the gasoline pool in complex refineries."))
    b.append(p("Strategy. • Analysis of intermediate streams, blend components and commercial "
               "gasolines • High-frequency quality determinations: RON, MON, Rvp, VLI, % "
               "distillate at 70°C, 100°C, 125°C, 150°C, 180°C, 210°C, % benzene, % MTBE, % "
               "aromatics, % oxygenates, % olefins, % potential gums and specific gravity • "
               "Computation of blend indices for nonlinear properties of blend components."))
    b.append(p("Economics. • Inline certification by high-frequency analysis of blend components "
               "for feed-forward control of the blenders • Minimal quality giveaway on commercial "
               "gasoline • Real-time optimization of gasoline pools."))
    b.append(p("Commercial installations. TOPNIR is used to monitor/control gasoline blending in "
               "20 refineries worldwide."))
    b.append(p("Licensor. Technip France on behalf of Topnir Systems."))

    b.append(fig(1, F.fig_f091()))
    return "".join(b)
