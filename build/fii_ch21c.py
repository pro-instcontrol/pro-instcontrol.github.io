# -*- coding: utf-8 -*-
"""FII Unit 21C - Objective Type Questions Q41-Q60.

Printed wording and numeric specifics are retained verbatim.  Figures 11 and
12 belong to Q39 and Q40 in module B, so this module calls no fig().
"""
from fii_common import p, ul


def body_vi():
    b = []

    b.append(p("<b>Q41.</b> Một tín hiệu có thành phần tần số cực đại là "
               "500 Hz. Băng kênh sóng mang nhỏ nhất cần thiết là"))
    b.append(ul(["<b>(A)</b> 250 Hz",
                 "<b>(B)</b> 1 kHz",
                 "<b>(C)</b> 5 kHz",
                 "<b>(D)</b> 2.5 kHz"]))

    b.append(p("<b>Q42.</b> Bộ lọc chắn (notch) ở 50 Hz được dùng để"))
    b.append(ul(["<b>(A)</b> Loại bỏ nhiễu tần số nguồn khỏi tín hiệu",
                 "<b>(B)</b> Trích xuất tần số nguồn",
                 "<b>(C)</b> Về cơ bản là bộ lọc thông dải",
                 "<b>(D)</b> Bộ lọc thông cao"]))

    b.append(p("<b>Q43.</b> Nếu biến đổi Fourier của h(t) là H(jw), biến đổi "
               "Fourier của h(t − 2) là"))
    b.append(ul(["<b>(A)</b> 2 H(jw)",
                 "<b>(B)</b> e−2jwH(jw)",
                 "<b>(C)</b> e+j2wH(jw)",
                 "<b>(D)</b> e+j2H(jw)"]))

    b.append(p("<b>Q44.</b> Độ dài của hai dãy thời gian rời rạc x1[n] và "
               "x2[n] lần lượt là 5 và 7. Độ dài cực đại của dãy tích chập "
               "tuyến tính y[n] là"))
    b.append(ul(["<b>(A)</b> 5",
                 "<b>(B)</b> 6",
                 "<b>(C)</b> 7",
                 "<b>(D)</b> 11"]))

    b.append(p("<b>Q45.</b> Một lưu lượng kế không phụ thuộc vào mật độ chất "
               "lỏng là"))
    b.append(ul(["<b>(A)</b> Rotameter",
                 "<b>(B)</b> Lưu lượng kế điện từ",
                 "<b>(C)</b> Venturimeter",
                 "<b>(D)</b> Orificemeter"]))

    b.append(p("<b>Q46.</b> Trong các lưu lượng kế sau đây, loại nào hoạt "
               "động theo nguyên lý chênh áp không đổi?"))
    b.append(ul(["<b>(A)</b> Ống Pitot",
                 "<b>(B)</b> Venturimeter",
                 "<b>(C)</b> Rotameter",
                 "<b>(D)</b> Orificemeter"]))

    b.append(p("<b>Q47.</b> Đối với một cặp nhiệt điện (A, B), các dây nối "
               "dài (C, D)"))
    b.append(ul(["<b>(A)</b> Phải là các phần tử cùng loại trong cặp",
                 "<b>(B)</b> Phải có cùng quan hệ nhiệt độ–suất điện động",
                 "<b>(C)</b> Có thể là bất kỳ hai vật liệu khác nhau nào",
                 "<b>(D)</b> Phải có độ nhạy nhiệt độ–suất điện động rất nhỏ"]))

    b.append(p("<b>Q48.</b> Một cảm biến biến dạng kim loại có hệ số cảm biến "
               "2.0 và điện trở danh định 120 Ω bị thay đổi điện trở với giá "
               "trị 2.4 mΩ. Biến dạng được cảm nhận là"))
    b.append(ul(["<b>(A)</b> 10−6",
                 "<b>(B)</b> 10−5",
                 "<b>(C)</b> 10−4",
                 "<b>(D)</b> 10−3"]))

    b.append(p("<b>Q49.</b> Bộ mã hóa quang được dùng để đo"))
    b.append(ul(["<b>(A)</b> Ứng suất",
                 "<b>(B)</b> Áp suất thấp",
                 "<b>(C)</b> Độ dịch chuyển góc",
                 "<b>(D)</b> Nhiệt độ"]))

    b.append(p("<b>Q50.</b> Một đầu dò Hall có độ dày 2 mm mang dòng điện "
               "200 mA khi cắt ngang một từ trường có cường độ 0.5 T tạo ra "
               "điện áp 400 mV. Khi đó hệ số Hall là"))
    b.append(ul(["<b>(A)</b> 10−3",
                 "<b>(B)</b> 8 × 10−3",
                 "<b>(C)</b> 0.5 × 10−2",
                 "<b>(D)</b> 4 × 10−2"]))

    b.append(p("<b>Q51.</b> Áp suất có trị số cỡ 10−8 cm Hg có thể được đo "
               "bằng"))
    b.append(ul(["<b>(A)</b> Ống bellow",
                 "<b>(B)</b> Đồng hồ ion hóa",
                 "<b>(C)</b> Đồng hồ Pirani",
                 "<b>(D)</b> Đồng hồ Bourdon"]))

    b.append(p("<b>Q52.</b> Một đồng hồ đo áp suất cho biết áp suất tương đối "
               "là 5 kPa. Nếu áp suất khí quyển là 100 kPa, áp suất tuyệt đối "
               "đo được là"))
    b.append(ul(["<b>(A)</b> 95 kPa",
                 "<b>(B)</b> 100 kPa",
                 "<b>(C)</b> 105 kPa",
                 "<b>(D)</b> 20 kPa"]))

    b.append(p("<b>Q53.</b> Độ nhạy của cảm biến biến dạng bán dẫn được cho "
               "bởi S = K1ε + K2ε², trong đó K1 và K2 là các hằng số và ε là "
               "biến dạng. Nếu phạm vi hoạt động là ±εmax, độ phi tuyến tính "
               "theo phần trăm là"))
    b.append(ul(["<b>(A)</b> K2/K1 ±εmax × 100%",
                 "<b>(B)</b> K2/(2K1) ±εmax × 100%",
                 "<b>(C)</b> K2ε² × 100%",
                 "<b>(D)</b> K1/K2 × 100%"]))

    b.append(p("<b>Q54.</b> Trong các cặp nhiệt điện sau đây, cặp nào có thể "
               "hoạt động trong dải nhiệt độ 1500°C–1700°C?"))
    b.append(ul(["<b>(A)</b> Sắt–constantan",
                 "<b>(B)</b> Đồng–constantan",
                 "<b>(C)</b> Chromel–constantan",
                 "<b>(D)</b> Platinum–platinum rhodium"]))

    b.append(p("<b>Q55.</b> Mục đích của bộ bẫy sóng trong truyền thông sóng "
               "mang trên đường dây tải điện là"))
    b.append(ul(["<b>(A)</b> Chặn thành phần tần số công nghiệp tới đầu thanh cái",
                 "<b>(B)</b> Cho tần số sóng mang đi tới đầu thanh cái",
                 "<b>(C)</b> Cho tần số công nghiệp đi tới đầu thanh cái để chặn "
                 "tần số sóng mang",
                 "<b>(D)</b> Bẫy các quá độ đóng cắt"]))

    b.append(p("<b>Q56.</b> Một hệ động lực có hai nghiệm là +j và −j. Hệ "
               "thống đó là"))
    b.append(ul(["<b>(A)</b> Quá tắt",
                 "<b>(B)</b> Tắt tới hạn",
                 "<b>(C)</b> Dưới tắt",
                 "<b>(D)</b> Không tắt"]))

    b.append(p("<b>Q57.</b> Trong bất kỳ sự phân rã phóng xạ nào, tốc độ phân "
               "hủy của các hạt nhân là"))
    b.append(ul(["<b>(A)</b> Không đổi ở mọi thời điểm",
                 "<b>(B)</b> Tỷ lệ nghịch với số hạt nhân tại bất kỳ thời điểm nào",
                 "<b>(C)</b> Tỷ lệ thuận với số hạt nhân tại bất kỳ thời điểm nào",
                 "<b>(D)</b> Tỷ lệ nghịch với chu kỳ bán rã của nó"]))

    b.append(p("<b>Q58.</b> Sự suy giảm của chùm tia X đơn sắc hẹp trong một "
               "bản kim loại có độ dày d được cho bởi phương trình"))
    b.append(ul(["<b>(A)</b> I = I0eμd",
                 "<b>(B)</b> I = I0e−μd",
                 "<b>(C)</b> I = I0e−μ/d",
                 "<b>(D)</b> I = I0e−μ/2d"]))

    b.append(p("<b>Q59.</b> Trong các lưu lượng kế sau đây, loại nào thuộc "
               "kiểu tích phân?"))
    b.append(ul(["<b>(A)</b> Orificemeter",
                 "<b>(B)</b> Rotameter",
                 "<b>(C)</b> Nhiệt kế dây nóng",
                 "<b>(D)</b> Lưu lượng kế thể tích dương"]))

    b.append(p("<b>Q60.</b> Trong các lưu lượng kế sau đây, loại nào là loại "
               "không cản trở dòng chảy?"))
    b.append(ul(["<b>(A)</b> Venturimeter",
                 "<b>(B)</b> Lưu lượng kế kiểu tuabin",
                 "<b>(C)</b> Lưu lượng kế dịch chuyển Doppler",
                 "<b>(D)</b> Nhiệt kế dây nóng"]))

    return "".join(b)


def body_en():
    b = []

    b.append(p("<b>Q41.</b> A signal has a maximum frequency component of "
               "500 Hz. The minimum carrier channel band required is"))
    b.append(ul(["<b>(A)</b> 250 Hz",
                 "<b>(B)</b> 1 kHz",
                 "<b>(C)</b> 5 kHz",
                 "<b>(D)</b> 2.5 kHz"]))

    b.append(p("<b>Q42.</b> Notch filter at 50 Hz is"))
    b.append(ul(["<b>(A)</b> Used to remove power frequency interference "
                 "from signal",
                 "<b>(B)</b> Used to extract power frequency",
                 "<b>(C)</b> Basically band-pass filter",
                 "<b>(D)</b> High-pass filter"]))

    b.append(p("<b>Q43.</b> If the Fourier transform of h(t) is H(jw), the "
               "Fourier transform of h(t − 2) is"))
    b.append(ul(["<b>(A)</b> 2 H(jw)",
                 "<b>(B)</b> e−2jwH(jw)",
                 "<b>(C)</b> e+j2wH(jw)",
                 "<b>(D)</b> e+j2H(jw)"]))

    b.append(p("<b>Q44.</b> The length of two discrete time sequences x1[n] "
               "and x2[n] are 5 and 7, respectively. The maximum length of "
               "the linear convoluted sequence y[n] is"))
    b.append(ul(["<b>(A)</b> 5",
                 "<b>(B)</b> 6",
                 "<b>(C)</b> 7",
                 "<b>(D)</b> 11"]))

    b.append(p("<b>Q45.</b> A flowmeter that is independent of fluid density "
               "is"))
    b.append(ul(["<b>(A)</b> Rotameter",
                 "<b>(B)</b> Electromagnetic flowmeter",
                 "<b>(C)</b> Venturimeter",
                 "<b>(D)</b> Orificemeter"]))

    b.append(p("<b>Q46.</b> Which one of the following flowmeters works on "
               "the constant pressure drop principle?"))
    b.append(ul(["<b>(A)</b> Pitot tube",
                 "<b>(B)</b> Venturimeter",
                 "<b>(C)</b> Rotameter",
                 "<b>(D)</b> Orificemeter"]))

    b.append(p("<b>Q47.</b> For a thermocouple pair (A, B), the extension "
               "wires (C, D)"))
    b.append(ul(["<b>(A)</b> Should be identical pair elements",
                 "<b>(B)</b> Should have identical temperature-emf relationship",
                 "<b>(C)</b> Can be any two dissimilar materials",
                 "<b>(D)</b> Should have very small temperature-emf sensitivity"]))

    b.append(p("<b>Q48.</b> A metal strain gauge with gauge factor of 2.0 and "
               "nominal resistance 120 Ω undergoes a change in resistance of "
               "value 2.4 mΩ. The strain sensed is"))
    b.append(ul(["<b>(A)</b> 10−6",
                 "<b>(B)</b> 10−5",
                 "<b>(C)</b> 10−4",
                 "<b>(D)</b> 10−3"]))

    b.append(p("<b>Q49.</b> Optical encoder is used for measurement of"))
    b.append(ul(["<b>(A)</b> Stress",
                 "<b>(B)</b> Low pressure",
                 "<b>(C)</b> Angular displacement",
                 "<b>(D)</b> Temperature"]))

    b.append(p("<b>Q50.</b> A Hall probe of thickness 2 mm carrying a current "
               "of 200 mA when intercepts a field of strength 0.5 T produces "
               "a voltage of 400 mV. The Hall co-efficient is then"))
    b.append(ul(["<b>(A)</b> 10−3",
                 "<b>(B)</b> 8 × 10−3",
                 "<b>(C)</b> 0.5 × 10−2",
                 "<b>(D)</b> 4 × 10−2"]))

    b.append(p("<b>Q51.</b> A pressure of the order of 10−8 cm of Hg can be "
               "measured by"))
    b.append(ul(["<b>(A)</b> Bellow",
                 "<b>(B)</b> Ionisation gauge",
                 "<b>(C)</b> Pirani gauge",
                 "<b>(D)</b> Bourdon gauge"]))

    b.append(p("<b>Q52.</b> A pressure gauge measures a pressure as a gauge "
               "pressure of 5 kPa. If the atmospheric pressure is 100 kPa, "
               "the absolute measured pressure is"))
    b.append(ul(["<b>(A)</b> 95 kPa",
                 "<b>(B)</b> 100 kPa",
                 "<b>(C)</b> 105 kPa",
                 "<b>(D)</b> 20 kPa"]))

    b.append(p("<b>Q53.</b> The sensitivity of a semiconductor strain gauge "
               "is given as S = K1ε + K2ε², where K1 and K2 are constants and "
               "ε is strain. If operation range is ±εmax, the % non-linearity "
               "is"))
    b.append(ul(["<b>(A)</b> K2/K1 ±εmax × 100%",
                 "<b>(B)</b> K2/(2K1) ±εmax × 100%",
                 "<b>(C)</b> K2ε² × 100%",
                 "<b>(D)</b> K1/K2 × 100%"]))

    b.append(p("<b>Q54.</b> Which one among the following thermocouples can "
               "operate in the temperature range of 1500°C–1700°C?"))
    b.append(ul(["<b>(A)</b> Iron–constantan",
                 "<b>(B)</b> Copper–constantan",
                 "<b>(C)</b> Chromel–constantan",
                 "<b>(D)</b> Platinum–platinum rhodium"]))

    b.append(p("<b>Q55.</b> The purpose of wave trap in power line carrier "
               "communication is to"))
    b.append(ul(["<b>(A)</b> Block power frequency component to the bus bar end",
                 "<b>(B)</b> Pass carrier frequency to the busbar end",
                 "<b>(C)</b> Pass power frequency to the busbar end to block "
                 "carrier frequency",
                 "<b>(D)</b> Trap the switching transients"]))

    b.append(p("<b>Q56.</b> A dynamic system has two roots as +j and −j. The "
               "system is"))
    b.append(ul(["<b>(A)</b> Overdamped",
                 "<b>(B)</b> Critically damped",
                 "<b>(C)</b> Underdamped",
                 "<b>(D)</b> Undamped"]))

    b.append(p("<b>Q57.</b> In any radioactive decay, the disintegration rate "
               "of the nuclei is"))
    b.append(ul(["<b>(A)</b> Constant at all times",
                 "<b>(B)</b> Inversely proportional to the number of nuclei "
                 "at any time",
                 "<b>(C)</b> Directly proportional to the number of nuclei "
                 "at any time",
                 "<b>(D)</b> Inversely proportional to its half life"]))

    b.append(p("<b>Q58.</b> Attenuation of a narrow monochromatic X-ray beam "
               "in a metal plate of thickness d is given by the equation"))
    b.append(ul(["<b>(A)</b> I = I0eμd",
                 "<b>(B)</b> I = I0e−μd",
                 "<b>(C)</b> I = I0e−μ/d",
                 "<b>(D)</b> I = I0e−μ/2d"]))

    b.append(p("<b>Q59.</b> Which one among the following flowmeters is an "
               "integrating type?"))
    b.append(ul(["<b>(A)</b> Orificemeter",
                 "<b>(B)</b> Rotameter",
                 "<b>(C)</b> Hot-wire anemometer",
                 "<b>(D)</b> Positive displacement flowmeter"]))

    b.append(p("<b>Q60.</b> Which one of the following flowmeters is a "
               "non-obstructing type?"))
    b.append(ul(["<b>(A)</b> Venturimeter",
                 "<b>(B)</b> Turbine type flowmeter",
                 "<b>(C)</b> Doppler shift flowmeter",
                 "<b>(D)</b> Hot-wire anemometer"]))

    return "".join(b)
