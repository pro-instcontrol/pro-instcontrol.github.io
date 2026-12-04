# -*- coding: utf-8 -*-
"""FII Unit 21B - Objective Type Questions Q21-Q40, with Figures 7-10."""
from fii_common import p, ul, fig

import fiifig21_a as FA
import fiifig21_b as FB

# fiifig21_b freezes each figure result into the module namespace, so its
# supplier names are five-tuples rather than callables.  Restore the callable
# supplier API expected by the shared fig() call below.
if not callable(FB.fig_f2110):
    _fig10_key = FB.fig_f2110
    FB.fig_f2110 = lambda: _fig10_key
for _n in ("fig_f2111", "fig_f2112"):
    if not callable(getattr(FB, _n)):
        _key = getattr(FB, _n)
        setattr(FB, _n, lambda _k=_key: _k)


def _bar(s):
    """One Boolean literal with the printed overbar."""
    return '<span style="text-decoration:overline">' + s + "</span>"


# Printed Q23 expression and options (rendered page p320): the overbars are
# lost in the text layer, so they are restored here explicitly.
_Q23_EXPR = "A" + _bar("B") + " + " + _bar("A") + "B"
_Q23_A = _bar("A") + _bar("B") + " + AB"
_Q23_B = _bar("A") + "B + " + _bar("B") + "A"
_Q23_C = "A + " + _bar("A") + " + B + " + _bar("B")
_Q23_D = _bar("A") + _bar("B")


def body_vi():
    b = []

    b.append(p("<b>Q21.</b> Hàm truyền của một mạch lọc bậc hai được cho bởi "
               "G(s) = K/(s<sup>2</sup> + √2 s + 1). Bộ lọc đó là"))
    b.append(ul(["<b>(A)</b> Bộ lọc Butterworth",
                 "<b>(B)</b> Bộ lọc Chebyshev",
                 "<b>(C)</b> Bộ lọc Bessel",
                 "<b>(D)</b> Bộ lọc toàn thông"]))

    b.append(p("<b>Q22.</b> Với mạch thể hiện trong Hình 7, hệ số khuếch đại "
               "điện áp là"))
    b.append(ul(["<b>(A)</b> −1",
                 "<b>(B)</b> 0",
                 "<b>(C)</b> +1",
                 "<b>(D)</b> +2"]))
    b.append(fig(7, FA.fig_f217()))

    b.append(p("<b>Q23.</b> Biểu thức Boolean " + _Q23_EXPR +
               " bằng"))
    b.append(ul(["<b>(A)</b> " + _Q23_A,
                 "<b>(B)</b> " + _Q23_B,
                 "<b>(C)</b> " + _Q23_C,
                 "<b>(D)</b> " + _Q23_D]))

    b.append(p("<b>Q24.</b> Một ADC loại xấp xỉ liên tiếp 6 bit đạt đến "
               "trạng thái ổn định sau"))
    b.append(ul(["<b>(A)</b> 2<sup>6</sup> bước",
                 "<b>(B)</b> 2<sup>6</sup> − 1 bước",
                 "<b>(C)</b> 2 bước",
                 "<b>(D)</b> 6 bước"]))

    b.append(p("<b>Q25.</b> Tín hiệu ALE trong bộ vi xử lý 8085 được dùng để"))
    b.append(ul(["<b>(A)</b> Ghép kênh bus dữ liệu và bus địa chỉ",
                 "<b>(B)</b> Khởi động đơn vị số học và logic",
                 "<b>(C)</b> Cho phép luồng dữ liệu",
                 "<b>(D)</b> Cho phép truyền dữ liệu từ bộ nhớ"]))

    b.append(p("<b>Q26.</b> Độ ưu tiên của RST 6.5 là"))
    b.append(ul(["<b>(A)</b> Cao hơn RST 5.5",
                 "<b>(B)</b> Cao hơn RST 7.5",
                 "<b>(C)</b> Bằng RST 5.5 và RST 7.5",
                 "<b>(D)</b> Bằng RST 6"]))

    b.append(p("<b>Q27.</b> Trong các bộ chuyển đổi A sang D sau đây, bộ nào "
               "nhanh nhất?"))
    b.append(ul(["<b>(A)</b> Loại theo dõi",
                 "<b>(B)</b> Loại xấp xỉ liên tiếp",
                 "<b>(C)</b> Loại hai dốc",
                 "<b>(D)</b> Loại flash"]))

    b.append(p("<b>Q28.</b> Mã ASCII truyền"))
    b.append(ul(["<b>(A)</b> Dữ liệu 8 bit",
                 "<b>(B)</b> Dữ liệu 7 bit được đặt trước bởi một bit parity",
                 "<b>(C)</b> Dữ liệu 7 bit được đặt trước bởi một bit dấu",
                 "<b>(D)</b> Dữ liệu 4 bit"]))

    b.append(p("<b>Q29.</b> Đối với bộ chuyển đổi A/D 12 bit với thang đo toàn "
               "phần 10 V, sai số lượng tử hóa là"))
    b.append(ul(["<b>(A)</b> 2.44 mV",
                 "<b>(B)</b> 4.88 mV",
                 "<b>(C)</b> 255 mV",
                 "<b>(D)</b> 512 mV"]))

    b.append(p("<b>Q30.</b> Trong mạch số của Hình 8, nếu A = 0 và B = 1 thì"))
    b.append(ul(["<b>(A)</b> D = 0, C = 0",
                 "<b>(B)</b> D = 1, C = 0",
                 "<b>(C)</b> D = 0, C = 1",
                 "<b>(D)</b> D = 1, C = 1"]))
    b.append(fig(8, FA.fig_f218()))

    b.append(p("<b>Q31.</b> Nếu A, B, C, D là từ đầu vào 4 bit và P là đầu ra "
               "và P′ = 0, mạch số trong Hình 9 là một"))
    b.append(ul(["<b>(A)</b> Bộ cộng",
                 "<b>(B)</b> Bộ trừ",
                 "<b>(C)</b> Bù 2",
                 "<b>(D)</b> Bộ kiểm tra parity lẻ"]))
    b.append(fig(9, FA.fig_f219()))

    b.append(p("<b>Q32.</b> Cấu hình master–slave trong flip-flop J-K được "
               "dùng để"))
    b.append(ul(["<b>(A)</b> Cô lập đầu vào và đầu ra",
                 "<b>(B)</b> Tránh hiện tượng chạy vòng",
                 "<b>(C)</b> Lấy hai đầu ra từ hai đầu vào",
                 "<b>(D)</b> Cung cấp bốn đầu vào và hai đầu ra"]))

    b.append(p("<b>Q33.</b> Tần số cắt của bộ lọc giới hạn băng trước bộ "
               "chuyển đổi A/D có thời gian chuyển đổi 100 μs phải ít nhất là"))
    b.append(ul(["<b>(A)</b> 10 MHz",
                 "<b>(B)</b> 10 kHz",
                 "<b>(C)</b> 5 kHz",
                 "<b>(D)</b> 20 kHz"]))

    b.append(p("<b>Q34.</b> PLL được dùng để"))
    b.append(ul(["<b>(A)</b> Khóa vào một tần số cụ thể",
                 "<b>(B)</b> Duy trì hiệu số pha không đổi",
                 "<b>(C)</b> Bù pha cho bộ khuếch đại",
                 "<b>(D)</b> Chỉnh hệ số khuếch đại"]))

    b.append(p("<b>Q35.</b> Giao thức IEEE-488 được dùng để"))
    b.append(ul(["<b>(A)</b> Truyền thông nối tiếp",
                 "<b>(B)</b> Truyền thông song song với máy in",
                 "<b>(C)</b> Truyền dữ liệu song song và điều khiển nhiều "
                 "thiết bị đo",
                 "<b>(D)</b> Truyền vòng lặp dòng"]))

    b.append(p("<b>Q36.</b> Giao tiếp dữ liệu hai chiều là có thể"))
    b.append(ul(["<b>(A)</b> Cho mọi loại đường truyền thông nối tiếp",
                 "<b>(B)</b> Đường truyền thông nối tiếp loại simplex",
                 "<b>(C)</b> Đường truyền thông nối tiếp loại bán song công",
                 "<b>(D)</b> Đường truyền thông nối tiếp loại song công "
                 "toàn phần"]))

    b.append(p("<b>Q37.</b> Trong truyền thông nối tiếp, bit parity được dùng "
               "để"))
    b.append(ul(["<b>(A)</b> Kiểm tra lỗi",
                 "<b>(B)</b> Tách các bit dữ liệu",
                 "<b>(C)</b> Ghép kênh theo thời gian",
                 "<b>(D)</b> Bắt tay"]))

    b.append(p("<b>Q38.</b> Sơ đồ mạch của bộ khuếch đại điện áp loại đảo "
               "được thể hiện trong Hình 10. Chức năng của điện trở R3 là"))
    b.append(ul(["<b>(A)</b> Thiết lập hệ số khuếch đại",
                 "<b>(B)</b> Giảm độ trôi",
                 "<b>(C)</b> Triệt tiêu ảnh hưởng của dòng lệch đầu vào",
                 "<b>(D)</b> Triệt tiêu ảnh hưởng của điện áp lệch đầu vào"]))
    b.append(fig(10, FB.fig_f2110()))

    b.append(p("<b>Q39.</b> Điện trở đầu vào của mạch thể hiện trong Hình 11 "
               "là"))
    b.append(ul(["<b>(A)</b> +10k",
                 "<b>(B)</b> +20k",
                 "<b>(C)</b> −10k",
                 "<b>(D)</b> Vô cực"]))
    b.append(fig(11, FB.fig_f2111()))

    b.append(p("<b>Q40.</b> Quan hệ điện áp đầu vào–đầu ra của mạch thể hiện "
               "trong Hình 12 là"))
    b.append(ul(["<b>(A)</b> e<sub>i</sub> = e<sub>o</sub>",
                 "<b>(B)</b> e<sub>i</sub> = e<sub>o</sub>, với "
                 "e<sub>i</sub> > 0.0 V",
                 "<b>(C)</b> e<sub>i</sub> = e<sub>o</sub>, với "
                 "e<sub>i</sub> > 0.7 V",
                 "<b>(D)</b> e<sub>i</sub> = −e<sub>o</sub>, với "
                 "e<sub>i</sub> > 0.0 V"]))
    b.append(fig(12, FB.fig_f2112()))

    return "".join(b)


def body_en():
    b = []

    b.append(p("<b>Q21.</b> The transfer function of a second-order filter "
               "circuit is given by G(s) = K/(s<sup>2</sup> + √2 s + 1). "
               "The filter is a"))
    b.append(ul(["<b>(A)</b> Butterworth filter",
                 "<b>(B)</b> Chebyshev filter",
                 "<b>(C)</b> Bessel filter",
                 "<b>(D)</b> All-pass filter"]))

    b.append(p("<b>Q22.</b> For the circuit shown in Fig. 7, the voltage gain "
               "is"))
    b.append(ul(["<b>(A)</b> −1",
                 "<b>(B)</b> 0",
                 "<b>(C)</b> +1",
                 "<b>(D)</b> +2"]))
    b.append(fig(7, FA.fig_f217()))

    b.append(p("<b>Q23.</b> The Boolean expression " + _Q23_EXPR +
               " is equal to"))
    b.append(ul(["<b>(A)</b> " + _Q23_A,
                 "<b>(B)</b> " + _Q23_B,
                 "<b>(C)</b> " + _Q23_C,
                 "<b>(D)</b> " + _Q23_D]))

    b.append(p("<b>Q24.</b> A six-bit successive approximation type ADC "
               "reaches to the stable state in"))
    b.append(ul(["<b>(A)</b> 2<sup>6</sup> steps",
                 "<b>(B)</b> 2<sup>6</sup> − 1 steps",
                 "<b>(C)</b> 2 steps",
                 "<b>(D)</b> 6 steps"]))

    b.append(p("<b>Q25.</b> The ALE signal in 8085 microprocessor is used to"))
    b.append(ul(["<b>(A)</b> Multiplex data bus and address bus",
                 "<b>(B)</b> Start the arithmetic logic unit",
                 "<b>(C)</b> Enable data flow",
                 "<b>(D)</b> Enable data transfer from memory"]))

    b.append(p("<b>Q26.</b> Priority of RST 6.5 is"))
    b.append(ul(["<b>(A)</b> Higher than RST 5.5",
                 "<b>(B)</b> Higher than RST 7.5",
                 "<b>(C)</b> Equal to RST 5.5 and RST 7.5",
                 "<b>(D)</b> Equal to RST 6"]))

    b.append(p("<b>Q27.</b> Which one of the following is the fastest A to D "
               "converter?"))
    b.append(ul(["<b>(A)</b> Tracking type",
                 "<b>(B)</b> Successive approximation type",
                 "<b>(C)</b> Dual slope type",
                 "<b>(D)</b> Flash type"]))

    b.append(p("<b>Q28.</b> ASCII code transmits a"))
    b.append(ul(["<b>(A)</b> 8-bit data",
                 "<b>(B)</b> 7-bit data preceded by a parity bit",
                 "<b>(C)</b> 7-bit data preceded by a sign bit",
                 "<b>(D)</b> 4-bit data"]))

    b.append(p("<b>Q29.</b> For a 12-bit A/D converter with a 10 V full-scale "
               "range, the quantisation error is"))
    b.append(ul(["<b>(A)</b> 2.44 mV",
                 "<b>(B)</b> 4.88 mV",
                 "<b>(C)</b> 255 mV",
                 "<b>(D)</b> 512 mV"]))

    b.append(p("<b>Q30.</b> In the digital circuit of Fig. 8, if A = 0 and "
               "B = 1 then"))
    b.append(ul(["<b>(A)</b> D = 0, C = 0",
                 "<b>(B)</b> D = 1, C = 0",
                 "<b>(C)</b> D = 0, C = 1",
                 "<b>(D)</b> D = 1, C = 1"]))
    b.append(fig(8, FA.fig_f218()))

    b.append(p("<b>Q31.</b> If A, B, C, D are four-bit input word and P is "
               "the output and P′ = 0, the digital circuit in Fig. 9 is a/an"))
    b.append(ul(["<b>(A)</b> Adder",
                 "<b>(B)</b> Subtracter",
                 "<b>(C)</b> 2's complement",
                 "<b>(D)</b> Odd-parity checker"]))
    b.append(fig(9, FA.fig_f219()))

    b.append(p("<b>Q32.</b> Master–slave configuration in J-K flip-flop is "
               "used to"))
    b.append(ul(["<b>(A)</b> Isolate input and output",
                 "<b>(B)</b> Avoid race around condition",
                 "<b>(C)</b> Get two outputs from two inputs",
                 "<b>(D)</b> Provide four inputs and two outputs"]))

    b.append(p("<b>Q33.</b> The cut-off frequency of the band-limiting filter "
               "before a A/D converter of 100 μs conversion time should be at "
               "least"))
    b.append(ul(["<b>(A)</b> 10 MHz",
                 "<b>(B)</b> 10 kHz",
                 "<b>(C)</b> 5 kHz",
                 "<b>(D)</b> 20 kHz"]))

    b.append(p("<b>Q34.</b> PLL is used for"))
    b.append(ul(["<b>(A)</b> Locking into a particular frequency",
                 "<b>(B)</b> Maintaining constant phase difference",
                 "<b>(C)</b> Compensating the phase of an amplifier",
                 "<b>(D)</b> Tuning amplifier gain"]))

    b.append(p("<b>Q35.</b> IEEE-488 protocol is used for"))
    b.append(ul(["<b>(A)</b> Serial communication",
                 "<b>(B)</b> Parallel communication with printers",
                 "<b>(C)</b> Parallel data transmission and controlling "
                 "multiple instruments",
                 "<b>(D)</b> Current loop transmission"]))

    b.append(p("<b>Q36.</b> Both way data communication is possible"))
    b.append(ul(["<b>(A)</b> For all types of serial communication links",
                 "<b>(B)</b> Simplex type serial communication links",
                 "<b>(C)</b> Half-duplex type serial communication links",
                 "<b>(D)</b> Full-duplex type serial communication links"]))

    b.append(p("<b>Q37.</b> In serial communication parity bit is used for"))
    b.append(ul(["<b>(A)</b> Error checking",
                 "<b>(B)</b> Data bit separation",
                 "<b>(C)</b> Time multiplexing",
                 "<b>(D)</b> Handshaking"]))

    b.append(p("<b>Q38.</b> The circuit diagram of an inverting type voltage "
               "amplifier is shown in Fig. 10. The function of the resistance "
               "R3 is to"))
    b.append(ul(["<b>(A)</b> Set the gain",
                 "<b>(B)</b> Reduce the drift",
                 "<b>(C)</b> Eliminate the effect of input offset current",
                 "<b>(D)</b> Eliminate the effect of input offset voltage"]))
    b.append(fig(10, FB.fig_f2110()))

    b.append(p("<b>Q39.</b> The input resistance of the circuit shown in "
               "Fig. 11 is"))
    b.append(ul(["<b>(A)</b> +10k",
                 "<b>(B)</b> +20k",
                 "<b>(C)</b> −10k",
                 "<b>(D)</b> Infinity"]))
    b.append(fig(11, FB.fig_f2111()))

    b.append(p("<b>Q40.</b> The input–output voltage relationship of the "
               "circuit shown in Fig. 12 is"))
    b.append(ul(["<b>(A)</b> e<sub>i</sub> = e<sub>o</sub>",
                 "<b>(B)</b> e<sub>i</sub> = e<sub>o</sub>, for "
                 "e<sub>i</sub> > 0.0 V",
                 "<b>(C)</b> e<sub>i</sub> = e<sub>o</sub>, for "
                 "e<sub>i</sub> > 0.7 V",
                 "<b>(D)</b> e<sub>i</sub> = −e<sub>o</sub>, for "
                 "e<sub>i</sub> > 0.0 V"]))
    b.append(fig(12, FB.fig_f2112()))

    return "".join(b)
