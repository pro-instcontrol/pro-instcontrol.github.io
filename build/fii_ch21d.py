# -*- coding: utf-8 -*-
"""FII Unit 21D - Objective Type Questions Q61-Q80, with Figures 13-15.

Printed wording and numeric specifics are retained verbatim; the OCR digit/letter
confusion in Q80 is resolved to the printed 1/(1 + τs).
"""
from fii_common import p, ul, fig

import fiifig21_b as FB

# fiifig21_b freezes each supplier result into the module namespace, so the
# names below are five-tuples rather than callables.  Restore the callable API
# expected by the shared fig() calls in both bodies.
for _name in ("fig_f2113", "fig_f2114", "fig_f2115"):
    _key = getattr(FB, _name)
    if not callable(_key):
        setattr(FB, _name, lambda _k=_key: _k)


def body_vi():
    b = []

    b.append(p("<b>Q61.</b> Mạch xử lý tín hiệu liên quan với một LVDT là"))
    b.append(ul(["<b>(A)</b> Bộ khuếch đại điện tích",
                 "<b>(B)</b> Bộ phát hiện nhạy pha",
                 "<b>(C)</b> Bộ bù điểm nối lạnh",
                 "<b>(D)</b> Bộ khuếch đại logarit"]))

    b.append(p("<b>Q62.</b> Sụt áp qua một tấm lỗ orifice ở một lưu lượng nhất "
               "định là 5 kg/m<sup>2</sup>. Nếu lưu lượng được tăng gấp đôi thì "
               "sụt áp tương ứng sẽ là"))
    b.append(ul(["<b>(A)</b> 2.5 kg/m<sup>2</sup>",
                 "<b>(B)</b> 5 kg/m<sup>2</sup>",
                 "<b>(C)</b> 10 kg/m<sup>2</sup>",
                 "<b>(D)</b> 20 kg/m<sup>2</sup>"]))

    b.append(p("<b>Q63.</b> Trong các cảm biến sau đây, cảm biến nào thuộc loại "
               "tự sinh tín hiệu?"))
    b.append(ul(["<b>(A)</b> LVDT",
                 "<b>(B)</b> Thermistor",
                 "<b>(C)</b> Cảm biến áp điện",
                 "<b>(D)</b> Cảm biến biến dạng"]))

    b.append(p("<b>Q64.</b> Khí nào trong các khí sau đây có tính thuận từ?"))
    b.append(ul(["<b>(A)</b> H<sub>2</sub>",
                 "<b>(B)</b> N<sub>2</sub>",
                 "<b>(C)</b> O<sub>2</sub>",
                 "<b>(D)</b> SO<sub>2</sub>"]))

    b.append(p("<b>Q65.</b> Khí nào trong các khí sau đây có thể dùng làm khí "
               "mang trong sắc ký khí?"))
    b.append(ul(["<b>(A)</b> Oxy",
                 "<b>(B)</b> Nitơ",
                 "<b>(C)</b> Carbon dioxide",
                 "<b>(D)</b> Methane"]))

    b.append(p("<b>Q66.</b> Máy dò quang nào trong các máy dò sau đây có độ nhạy "
               "cao nhất?"))
    b.append(ul(["<b>(A)</b> LDR",
                 "<b>(B)</b> Photodiode p-n",
                 "<b>(C)</b> Photodiode PIN",
                 "<b>(D)</b> Photodiode thác lũ"]))

    b.append(p("<b>Q67.</b> Trong các chất sau đây, chất nào là vật liệu áp điện "
               "thường được dùng?"))
    b.append(ul(["<b>(A)</b> Iron–constantan",
                 "<b>(B)</b> Lithium niobate",
                 "<b>(C)</b> Chì zirconium titanate",
                 "<b>(D)</b> Gallium arsenide"]))

    b.append(p("<b>Q68.</b> Cuộn sơ cấp và cuộn thứ cấp của một LVDT được quấn "
               "trên một hình trụ làm bằng"))
    b.append(ul(["<b>(A)</b> Thép có độ thấm từ cao",
                 "<b>(B)</b> Thép có độ thấm từ trung bình",
                 "<b>(C)</b> Đồng thau",
                 "<b>(D)</b> Bảng giấy cứng"]))

    b.append(p("<b>Q69.</b> Để đo mô-men xoắn của trục, người ta có thể dùng hai "
               "cảm biến biến dạng được bố trí"))
    b.append(ul(["<b>(A)</b> Cả hai cảm biến đều song song với trục",
                 "<b>(B)</b> Cảm biến bố trí ở góc 45° so với trục",
                 "<b>(C)</b> Cảm biến bố trí ở góc 60° so với trục",
                 "<b>(D)</b> Cảm biến bố trí ở góc 90° so với trục"]))

    b.append(p("<b>Q70.</b> Kỹ thuật thường được dùng để đo nồng độ CO<sub>2</sub> "
               "trong khí là"))
    b.append(ul(["<b>(A)</b> Phân tích tia X",
                 "<b>(B)</b> Phương pháp đầu dò zirconia",
                 "<b>(C)</b> Quang phổ UV",
                 "<b>(D)</b> Quang phổ IR"]))

    b.append(p("<b>Q71.</b> Trong sắc ký khí, thời gian lưu của các thành phần khí "
               "phụ thuộc vào"))
    b.append(ul(["<b>(A)</b> Chỉ riêng chiều dài cột tách",
                 "<b>(B)</b> Chỉ riêng áp suất khí mang",
                 "<b>(C)</b> Chỉ riêng tác nhân tách",
                 "<b>(D)</b> Tất cả các yếu tố trên"]))

    b.append(p("<b>Q72.</b> Cách bố trí vi sai trong cảm biến điện dung được ưu "
               "tiên dùng vì nó"))
    b.append(ul(["<b>(A)</b> Giảm tính phi tuyến",
                 "<b>(B)</b> Tăng tỉ số tín hiệu trên nhiễu",
                 "<b>(C)</b> Loại bỏ ảnh hưởng của điện dung cáp",
                 "<b>(D)</b> Tăng băng thông"]))

    b.append(p("<b>Q73.</b> Hệ số cảm biến của cảm biến biến dạng loại bán dẫn có "
               "cấp độ lớn là"))
    b.append(ul(["<b>(A)</b> 0.1",
                 "<b>(B)</b> 2.0",
                 "<b>(C)</b> 4.0",
                 "<b>(D)</b> 100"]))

    b.append(p("<b>Q74.</b> Hệ số khuếch đại vòng G và tổng dịch pha ϕ cần thiết "
               "của bộ dao động dịch pha phải là"))
    b.append(ul(["<b>(A)</b> G = 0.5, ϕ = 180°",
                 "<b>(B)</b> G = 1.0, ϕ = 360°",
                 "<b>(C)</b> G = 2.0, ϕ = 360°",
                 "<b>(D)</b> G = 1.0, ϕ = 90°"]))

    b.append(p("<b>Q75.</b> Dải tín hiệu điện tiêu chuẩn dùng để truyền tải trong "
               "công nghiệp là"))
    b.append(ul(["<b>(A)</b> 0–20 mV",
                 "<b>(B)</b> 4–20 mA",
                 "<b>(C)</b> 0–5 V",
                 "<b>(D)</b> 1–5 V"]))

    b.append(p("<b>Q76.</b> Đặc tính của một van điều khiển được thể hiện trong "
               "Hình 13. Van đó là"))
    b.append(ul(["<b>(A)</b> Van mở nhanh",
                 "<b>(B)</b> Loại tuyến tính",
                 "<b>(C)</b> Loại phần trăm bằng nhau",
                 "<b>(D)</b> Loại BẬT–TẮT"]))
    b.append(fig(13, FB.fig_f2113()))

    b.append(p("<b>Q77.</b> Sai số trạng thái ổn định của hệ thống vòng kín "
               "(thể hiện trong Hình 14) đối với đầu vào bước đơn vị là"))
    b.append(ul(["<b>(A)</b> 0",
                 "<b>(B)</b> 1/2",
                 "<b>(C)</b> 2/3",
                 "<b>(D)</b> 2"]))
    b.append(fig(14, FB.fig_f2114()))

    b.append(p("<b>Q78.</b> Hãy xác định hàm truyền có đặc tính bộ lọc thông tất "
               "(all-pass)."))
    b.append(ul(["<b>(A)</b> k/(s+1)",
                 "<b>(B)</b> k(s+1)/(s+2)",
                 "<b>(C)</b> (s−1)/(s+2)",
                 "<b>(D)</b> (s−1)/(s+1)"]))

    b.append(p("<b>Q79.</b> Tham khảo hệ thống vòng kín thể hiện trong Hình 15. "
               "Đối với đầu vào bước đơn vị, giá trị trạng thái ổn định của đầu "
               "ra c(t) là"))
    b.append(ul(["<b>(A)</b> 2",
                 "<b>(B)</b> 1/2",
                 "<b>(C)</b> 1",
                 "<b>(D)</b> 2/3"]))
    b.append(fig(15, FB.fig_f2115()))

    b.append(p("<b>Q80.</b> Một hệ thống có hàm truyền 1/(1 + τs) khi chịu đầu vào "
               "bước mất 10 giây để đạt 50% chiều cao của bước. Giá trị của τ là"))
    b.append(ul(["<b>(A)</b> 6.9 giây",
                 "<b>(B)</b> 10 giây",
                 "<b>(C)</b> 14.4 giây",
                 "<b>(D)</b> 20 giây"]))

    return "".join(b)


def body_en():
    b = []

    b.append(p("<b>Q61.</b> The processing circuit associated with an LVDT is a"))
    b.append(ul(["<b>(A)</b> Charge amplifier",
                 "<b>(B)</b> Phase sensitive detector",
                 "<b>(C)</b> Cold junction compensator",
                 "<b>(D)</b> Logarithmic amplifier"]))

    b.append(p("<b>Q62.</b> The pressure drop across an orifice plate for a "
               "particular flow rate is 5 kg/m<sup>2</sup>. If the flow rate is "
               "doubled the corresponding pressure drop will be"))
    b.append(ul(["<b>(A)</b> 2.5 kg/m<sup>2</sup>",
                 "<b>(B)</b> 5 kg/m<sup>2</sup>",
                 "<b>(C)</b> 10 kg/m<sup>2</sup>",
                 "<b>(D)</b> 20 kg/m<sup>2</sup>"]))

    b.append(p("<b>Q63.</b> Which one of the following transducers is a "
               "self-generating type?"))
    b.append(ul(["<b>(A)</b> LVDT",
                 "<b>(B)</b> Thermistor",
                 "<b>(C)</b> Piezoelectric transducer",
                 "<b>(D)</b> Strain gage"]))

    b.append(p("<b>Q64.</b> Which one of the following gases has paramagnetic "
               "properties?"))
    b.append(ul(["<b>(A)</b> H<sub>2</sub>",
                 "<b>(B)</b> N<sub>2</sub>",
                 "<b>(C)</b> O<sub>2</sub>",
                 "<b>(D)</b> SO<sub>2</sub>"]))

    b.append(p("<b>Q65.</b> Which one of the following gases can be used as a "
               "carrier gas in gas chromatography?"))
    b.append(ul(["<b>(A)</b> Oxygen",
                 "<b>(B)</b> Nitrogen",
                 "<b>(C)</b> Carbon dioxide",
                 "<b>(D)</b> Methane"]))

    b.append(p("<b>Q66.</b> Which one of the following photo detectors has the "
               "highest sensitivity?"))
    b.append(ul(["<b>(A)</b> LDR",
                 "<b>(B)</b> p-n photodiode",
                 "<b>(C)</b> PIN photodiode",
                 "<b>(D)</b> Avalanche photodiode"]))

    b.append(p("<b>Q67.</b> Which one of the followings is a commonly used "
               "piezoelectric material?"))
    b.append(ul(["<b>(A)</b> Iron–constantan",
                 "<b>(B)</b> Lithium niobate",
                 "<b>(C)</b> Lead zirconium titanate",
                 "<b>(D)</b> Gallium arsenide"]))

    b.append(p("<b>Q68.</b> The primary and secondary windings of an LVDT are "
               "wound on a cylinder made of"))
    b.append(ul(["<b>(A)</b> High permeability steel",
                 "<b>(B)</b> Medium permeability steel",
                 "<b>(C)</b> Brass",
                 "<b>(D)</b> Strong paper board"]))

    b.append(p("<b>Q69.</b> For measurement of shaft torque, one can use two gages "
               "oriented as"))
    b.append(ul(["<b>(A)</b> Both gages parallel to the axis of the shaft",
                 "<b>(B)</b> Gages oriented at 45° with respect to the shaft axis",
                 "<b>(C)</b> Gages oriented at 60° with respect to the shaft axis",
                 "<b>(D)</b> Gages oriented at 90° with respect to the shaft axis"]))

    b.append(p("<b>Q70.</b> The technique normally used for CO<sub>2</sub> "
               "concentration measurement in the gas is"))
    b.append(ul(["<b>(A)</b> X-ray analysis",
                 "<b>(B)</b> Zirconia probe method",
                 "<b>(C)</b> UV spectroscopy",
                 "<b>(D)</b> IR spectroscopy"]))

    b.append(p("<b>Q71.</b> In gas chromatography the retention time of constituent "
               "gases depend on"))
    b.append(ul(["<b>(A)</b> Fractionating column length only",
                 "<b>(B)</b> Carrier gas pressure only",
                 "<b>(C)</b> Fractionating agent only",
                 "<b>(D)</b> All the above"]))

    b.append(p("<b>Q72.</b> Differential arrangement in a capacitance transducer "
               "is preferred, because it"))
    b.append(ul(["<b>(A)</b> Reduces nonlinearity",
                 "<b>(B)</b> Increase signal-to-noise ratio",
                 "<b>(C)</b> Eliminate the effect of cable capacitance",
                 "<b>(D)</b> Increase bandwidth"]))

    b.append(p("<b>Q73.</b> The gage factor for a semiconductor type strain gage "
               "is of the order of"))
    b.append(ul(["<b>(A)</b> 0.1",
                 "<b>(B)</b> 2.0",
                 "<b>(C)</b> 4.0",
                 "<b>(D)</b> 100"]))

    b.append(p("<b>Q74.</b> The required loop gain G and the total phase shift ϕ "
               "of a phase shift oscillator should be"))
    b.append(ul(["<b>(A)</b> G = 0.5, ϕ = 180°",
                 "<b>(B)</b> G = 1.0, ϕ = 360°",
                 "<b>(C)</b> G = 2.0, ϕ = 360°",
                 "<b>(D)</b> G = 1.0, ϕ = 90°"]))

    b.append(p("<b>Q75.</b> The standard range for electrical signal transmission "
               "in industry is"))
    b.append(ul(["<b>(A)</b> 0–20 mV",
                 "<b>(B)</b> 4–20 mA",
                 "<b>(C)</b> 0–5 V",
                 "<b>(D)</b> 1–5 V"]))

    b.append(p("<b>Q76.</b> The characteristic of a control valve is shown in "
               "Fig. 13. The valve is a"))
    b.append(ul(["<b>(A)</b> Quick opening valve",
                 "<b>(B)</b> Linear type",
                 "<b>(C)</b> Equal percentage type",
                 "<b>(D)</b> ON–OFF type"]))
    b.append(fig(13, FB.fig_f2113()))

    b.append(p("<b>Q77.</b> The steady-state error of the closed-loop system "
               "(shown in Fig. 14) for a unit step input is"))
    b.append(ul(["<b>(A)</b> 0",
                 "<b>(B)</b> 1/2",
                 "<b>(C)</b> 2/3",
                 "<b>(D)</b> 2"]))
    b.append(fig(14, FB.fig_f2114()))

    b.append(p("<b>Q78.</b> Identify the transfer function which has all-pass "
               "filter characteristics."))
    b.append(ul(["<b>(A)</b> k/(s+1)",
                 "<b>(B)</b> k(s+1)/(s+2)",
                 "<b>(C)</b> (s−1)/(s+2)",
                 "<b>(D)</b> (s−1)/(s+1)"]))

    b.append(p("<b>Q79.</b> Refer to the closed-loop system shown in Fig. 15. For "
               "an unit step input, the steady-state value of the output c(t) "
               "should be"))
    b.append(ul(["<b>(A)</b> 2",
                 "<b>(B)</b> 1/2",
                 "<b>(C)</b> 1",
                 "<b>(D)</b> 2/3"]))
    b.append(fig(15, FB.fig_f2115()))

    b.append(p("<b>Q80.</b> A system with transfer function 1/(1 + τs) subjected "
               "to a step input takes 10 sec to reach 50% of the step height. "
               "The value of τ is"))
    b.append(ul(["<b>(A)</b> 6.9 sec",
                 "<b>(B)</b> 10 sec",
                 "<b>(C)</b> 14.4 sec",
                 "<b>(D)</b> 20 sec"]))

    return "".join(b)
