# -*- coding: utf-8 -*-
"""FII Unit 21E - Objective Type Questions Q81-Q100, Figures 16-17, Answer key."""
from fii_common import p, ul, fig, h4

import fiifig21_b as FB

# fiifig21_b freezes each supplier result into the module namespace, so the
# names below are five-tuples rather than callables.  Restore the callable API
# expected by the shared fig() calls in both bodies.
for _name in ("fig_f2116", "fig_f2117"):
    _key = getattr(FB, _name)
    if not callable(_key):
        setattr(FB, _name, lambda _k=_key: _k)


def body_vi():
    b = []

    b.append(p("<b>Q81.</b> Hàm truyền của bộ điều khiển PD được cho bởi "
               "(K là các hằng số thực)"))
    b.append(ul(["<b>(A)</b> K<sub>0</sub> + K<sub>1</sub>/s + K<sub>2</sub>s",
                 "<b>(B)</b> K<sub>0</sub> + K<sub>2</sub>s",
                 "<b>(C)</b> K<sub>1</sub>s + K<sub>2</sub>/s",
                 "<b>(D)</b> K<sub>0</sub> + K<sub>1</sub>/s"]))

    b.append(p("<b>Q82.</b> Một hệ thống có phương trình đặc trưng "
               "s<sup>3</sup> + s<sup>2</sup> + 4s + 4 = 0"))
    b.append(ul(["<b>(A)</b> Có một cực ở nửa mặt phẳng bên phải",
                 "<b>(B)</b> Có hai cực ở nửa mặt phẳng bên phải",
                 "<b>(C)</b> Dao động",
                 "<b>(D)</b> Ổn định tiệm cận"]))

    b.append(p("<b>Q83.</b> Giá trị trung bình của điện áp v<sub>o</sub> trong "
               "mạch ở Hình 16 với diode lý tưởng là"))
    b.append(ul(["<b>(A)</b> 50 V",
                 "<b>(B)</b> 40 V",
                 "<b>(C)</b> 20 V",
                 "<b>(D)</b> 10 V"]))
    b.append(fig(16, FB.fig_f2116()))

    b.append(p("<b>Q84.</b> Ẩm kế khô-ướt được dùng để đo"))
    b.append(ul(["<b>(A)</b> Độ ẩm tương đối",
                 "<b>(B)</b> Mật độ",
                 "<b>(C)</b> Áp suất động",
                 "<b>(D)</b> Lưu lượng"]))

    b.append(p("<b>Q85.</b> Giới hạn tần số lớn nhất thu được từ DFT của một "
               "tín hiệu lấy mẫu phụ thuộc vào"))
    b.append(ul(["<b>(A)</b> Tổng thời gian lấy mẫu",
                 "<b>(B)</b> Khoảng cách lấy mẫu",
                 "<b>(C)</b> Thống kê tín hiệu",
                 "<b>(D)</b> Số mẫu"]))

    b.append(p("<b>Q86.</b> Trong các cầu đo sau đây, cầu nào phù hợp để đo hỗ cảm?"))
    b.append(ul(["<b>(A)</b> Cầu kép Kelvin",
                 "<b>(B)</b> Cầu Owen",
                 "<b>(C)</b> Cầu Anderson",
                 "<b>(D)</b> Cầu Campbell"]))

    b.append(p("<b>Q87.</b> Trong các thiết bị sau đây, thiết bị nào chỉ đo được "
               "dòng xoay chiều?"))
    b.append(ul(["<b>(A)</b> Loại PMMC",
                 "<b>(B)</b> Loại sắt di động",
                 "<b>(C)</b> Loại động lực kế",
                 "<b>(D)</b> Loại cảm ứng"]))

    b.append(p("<b>Q88.</b> Trong máy hiện sóng tia âm cực, điện áp vào dạng dốc "
               "được đưa tới"))
    b.append(ul(["<b>(A)</b> Các điện cực hội tụ",
                 "<b>(B)</b> Catốt",
                 "<b>(C)</b> Các bản lệch ngang",
                 "<b>(D)</b> Các bản lệch dọc"]))

    b.append(p("<b>Q89.</b> Trong các thiết bị sau đây, thiết bị nào có thể đo sự "
               "thay đổi độ dẫn nhiệt của một chất khí?"))
    b.append(ul(["<b>(A)</b> Katherometer",
                 "<b>(B)</b> Ống Pitot",
                 "<b>(C)</b> Máy dò Golay",
                 "<b>(D)</b> Cảm biến tải trọng"]))

    b.append(p("<b>Q90.</b> Khi các cọc đầu vào của máy đo pH bị nối tắt, máy sẽ "
               "đọc giá trị pH là"))
    b.append(ul(["<b>(A)</b> 0",
                 "<b>(B)</b> 14",
                 "<b>(C)</b> 7",
                 "<b>(0)</b> 5"]))

    b.append(p("<b>Q91.</b> Hàm truyền của một hệ thống có p cực và z zeros. Hệ "
               "thống được gọi là thuần đúng (strictly proper) nếu"))
    b.append(ul(["<b>(A)</b> p &lt; z",
                 "<b>(B)</b> p = z",
                 "<b>(C)</b> p &gt; z",
                 "<b>(D)</b> p ≥ z"]))

    b.append(p("<b>Q92.</b> Trong các hàm truyền sau đây, hàm tương ứng với một hệ "
               "thống không ổn định là"))
    b.append(ul(["<b>(A)</b> z/(z − 0.5)",
                 "<b>(B)</b> z/(z + 0.5)",
                 "<b>(C)</b> z/(z + 2)",
                 "<b>(D)</b> z/(z − 1)"]))

    b.append(p("<b>Q93.</b> Trong các cơ cấu chấp hành sau đây, cơ cấu nào có tỷ số "
               "công suất đầu ra trên trọng lượng cao nhất?"))
    b.append(ul(["<b>(A)</b> Động cơ servo một chiều",
                 "<b>(B)</b> Động cơ servo xoay chiều",
                 "<b>(C)</b> Cơ cấu chấp hành khí nén",
                 "<b>(D)</b> Cơ cấu chấp hành thủy lực"]))

    b.append(p("<b>Q94.</b> Hàm truyền của một hệ trễ thời gian bậc nhất được cho "
               "bởi G(s) = 1/(1 + τs) e<sup>−τ<sub>d</sub>s</sup>. "
               "Đáp ứng của nó với đầu vào bước đơn vị u(t) là"))
    b.append(ul(["<b>(A)</b> (1 − e<sup>−t/T</sup>) u(t)",
                 "<b>(B)</b> (1 − e<sup>−t/T</sup>) u(t − τ<sub>d</sub>)",
                 "<b>(C)</b> (1 − e<sup>−t/τ<sub>d</sub></sup>) u(t − T)",
                 "<b>(D)</b> e<sup>−t/τ<sub>d</sub></sup> u(t − τ<sub>d</sub>)"]))

    b.append(p("<b>Q95.</b> Bộ điều khiển tầng được dùng khi quá trình"))
    b.append(ul(["<b>(A)</b> Hệ số khuếch đại quá nhỏ",
                 "<b>(B)</b> Hệ số khuếch đại quá lớn",
                 "<b>(C)</b> Có hai hằng số thời gian khác biệt rất lớn",
                 "<b>(D)</b> Không cho phép đầu ra dao động"]))

    b.append(p("<b>Q96.</b> Chức năng của tác dụng reset trong điều khiển quá trình "
               "là"))
    b.append(ul(["<b>(A)</b> Giảm sai số trạng thái ổn định",
                 "<b>(B)</b> Giảm thời gian đáp ứng",
                 "<b>(C)</b> Giảm dao động trong đáp ứng",
                 "<b>(D)</b> Tăng hệ số khuếch đại tổng"]))

    b.append(p("<b>Q97.</b> Ký hiệu trong Hình 17 biểu diễn một"))
    b.append(ul(["<b>(A)</b> p-MOS",
                 "<b>(B)</b> n-MOS",
                 "<b>(C)</b> CMOS",
                 "<b>(D)</b> JFET"]))
    b.append(fig(17, FB.fig_f2117()))

    b.append(p("<b>Q98.</b> Phương trình của một hệ thống được cho bởi "
               "dx<sub>1</sub>/dt = x<sub>2</sub>, "
               "dx<sub>2</sub>/dt = x<sub>1</sub>x<sub>2</sub> + x<sub>2</sub> + u. "
               "Hệ thống là hệ phi tuyến vì nó không tuân theo"))
    b.append(ul(["<b>(A)</b> Định lý chồng chất",
                 "<b>(B)</b> Định lý Thevenin",
                 "<b>(C)</b> Định lý Norton",
                 "<b>(D)</b> Định lý giá trị trung bình"]))

    b.append(p("<b>Q99.</b> Một động cơ cảm ứng ba pha 4 cực đang chạy với tốc độ "
               "1350 rpm. Độ trượt của nó là"))
    b.append(ul(["<b>(A)</b> 0.9",
                 "<b>(B)</b> 1.1",
                 "<b>(C)</b> 0.3",
                 "<b>(D)</b> 0.1"]))

    b.append(p("<b>Q100.</b> Trong sợi quang"))
    b.append(ul(["<b>(A)</b> Ánh sáng truyền theo đường thẳng",
                 "<b>(B)</b> Chiết suất của lõi cao hơn chiết suất của lớp vỏ",
                 "<b>(C)</b> Chiết suất của lõi và lớp vỏ bằng nhau",
                 "<b>(D)</b> Tín hiệu quang không chịu bất kỳ tổn hao nào"]))

    b.append(h4("Answer", "Đáp án"))
    b.append(p("Q1. (C) Q2. (C) Q3. (A) Q4. (C) Q5. (B)"))
    b.append(p("Q6. (C) Q7. (C) Q8. (B) Q9. (C) Q10. (B)"))
    b.append(p("Q11. (C) Q12. (B) Q13. (C) Q14. (B) Q15. (C)"))
    b.append(p("Q16. (B) Q17. (C) Q18. (A) Q19. (C) Q20. (A)"))
    b.append(p("Q21. (A) Q22. (C) Q23. (A) Q24. (D) Q25. (A)"))
    b.append(p("Q26. (A) Q27. (D) Q28. (B) Q29. (A) Q30. (B)"))
    b.append(p("Q31. (D) Q32. (B) Q33. (C) Q34. (A) Q35. (C)"))
    b.append(p("Q36. (D) Q37. (A) Q38. (C) Q39. (C) Q40. (B)"))
    b.append(p("Q41. (B) Q42. (A) Q43. (B) Q44. (D) Q45. (B)"))
    b.append(p("Q46. (C) Q47. (B) Q48. (B) Q49. (C) Q50. (B)"))
    b.append(p("Q51. (B) Q52. (C) Q53. (B) Q54. (D) Q55. (C)"))
    b.append(p("Q56. (D) Q57. (C) Q58. (B) Q59. (D) Q60. (C)"))
    b.append(p("Q61. (B) Q62. (D) Q63. (C) Q64. (C) Q65. (B)"))
    b.append(p("Q66. (D) Q67. (C) Q68. (D) Q69. (B) Q70. (D)"))
    b.append(p("Q71. (D) Q72. (A) Q73. (D) Q74. (B) Q75. (B)"))
    b.append(p("Q76. (A) Q77. (A) Q78. (D) Q79. (D) Q80. (C)"))
    b.append(p("Q81. (B) Q82. (C) Q83. (B) Q84. (A) Q85. (B)"))
    b.append(p("Q86. (D) Q87. (D) Q88. (C) Q89. (A) Q90. (C)"))
    b.append(p("Q91. (C) Q92. (C) Q93. (D) Q94. (B) Q95. (C)"))
    b.append(p("Q96. (A) Q97. (C) Q98. (A) Q99. (D) Q100. (B)"))

    return "".join(b)


def body_en():
    b = []

    b.append(p("<b>Q81.</b> The transfer function of a PD controller is given by "
               "(K's are real constants)"))
    b.append(ul(["<b>(A)</b> K<sub>0</sub> + K<sub>1</sub>/s + K<sub>2</sub>s",
                 "<b>(B)</b> K<sub>0</sub> + K<sub>2</sub>s",
                 "<b>(C)</b> K<sub>1</sub>s + K<sub>2</sub>/s",
                 "<b>(D)</b> K<sub>0</sub> + K<sub>1</sub>/s"]))

    b.append(p("<b>Q82.</b> A system with characteristic equation "
               "s<sup>3</sup> + s<sup>2</sup> + 4s + 4 = 0"))
    b.append(ul(["<b>(A)</b> Has one pole in the right half plane",
                 "<b>(B)</b> Has two poles in the right half plane",
                 "<b>(C)</b> Is oscillatory",
                 "<b>(D)</b> Is asymptotically stable"]))

    b.append(p("<b>Q83.</b> The average value of the voltage v<sub>o</sub> in the "
               "circuit in Fig. 16 with the ideal diode is"))
    b.append(ul(["<b>(A)</b> 50 V",
                 "<b>(B)</b> 40 V",
                 "<b>(C)</b> 20 V",
                 "<b>(D)</b> 10 V"]))
    b.append(fig(16, FB.fig_f2116()))

    b.append(p("<b>Q84.</b> Psychrometer is used for the measurement of"))
    b.append(ul(["<b>(A)</b> Relative humidity",
                 "<b>(B)</b> Density",
                 "<b>(C)</b> Dynamic pressure",
                 "<b>(D)</b> Flow rate"]))

    b.append(p("<b>Q85.</b> The limit of maximum frequency obtained from the DFT "
               "of a sampled signal depends on"))
    b.append(ul(["<b>(A)</b> Total sampling duration",
                 "<b>(B)</b> Sampling interval",
                 "<b>(C)</b> Signal statistics",
                 "<b>(D)</b> Number of samples"]))

    b.append(p("<b>Q86.</b> Which one of the following bridges is suitable for "
               "measurement of mutual inductance?"))
    b.append(ul(["<b>(A)</b> Kelvin's double bridge",
                 "<b>(B)</b> Owen bridge",
                 "<b>(C)</b> Anderson bridge",
                 "<b>(D)</b> Campbell bridge"]))

    b.append(p("<b>Q87.</b> Which one of the following instruments can measure "
               "ac current only?"))
    b.append(ul(["<b>(A)</b> PMMC type",
                 "<b>(B)</b> Moving iron type",
                 "<b>(C)</b> Dynamometer type",
                 "<b>(D)</b> Induction type"]))

    b.append(p("<b>Q88.</b> In a cathode ray oscilloscope, the ramp input voltage "
               "is applied to the"))
    b.append(ul(["<b>(A)</b> Focusing electrodes",
                 "<b>(B)</b> Cathode",
                 "<b>(C)</b> Horizontal deflection plates",
                 "<b>(D)</b> Vertical deflection plates"]))

    b.append(p("<b>Q89.</b> Which one of the following instruments can measure "
               "change in thermal conductivity of a gas?"))
    b.append(ul(["<b>(A)</b> Katherometer",
                 "<b>(B)</b> Pitot tube",
                 "<b>(C)</b> Golay detector",
                 "<b>(D)</b> Load cell"]))

    b.append(p("<b>Q90.</b> When the input terminals of a pH meter are shorted, "
               "it will read pH value of"))
    b.append(ul(["<b>(A)</b> 0",
                 "<b>(B)</b> 14",
                 "<b>(C)</b> 7",
                 "<b>(0)</b> 5"]))

    b.append(p("<b>Q91.</b> The transfer function of a system has 'p' number of "
               "poles and 'z' number of zeros. The system will be called "
               "'strictly proper' if"))
    b.append(ul(["<b>(A)</b> p &lt; z",
                 "<b>(B)</b> p = z",
                 "<b>(C)</b> p &gt; z",
                 "<b>(D)</b> p ≥ z"]))

    b.append(p("<b>Q92.</b> Of the following transfer functions the one that "
               "refers to an unstable system is"))
    b.append(ul(["<b>(A)</b> z/(z − 0.5)",
                 "<b>(B)</b> z/(z + 0.5)",
                 "<b>(C)</b> z/(z + 2)",
                 "<b>(D)</b> z/(z − 1)"]))

    b.append(p("<b>Q93.</b> Which one of the following actuators has highest "
               "output power/weight ratio?"))
    b.append(ul(["<b>(A)</b> dc servomotor",
                 "<b>(B)</b> ac servomotor",
                 "<b>(C)</b> Pneumatic actuator",
                 "<b>(D)</b> Hydraulic actuator"]))

    b.append(p("<b>Q94.</b> The transfer function of a first-order time delay "
               "system is given by G(s) = 1/(1 + τs) e<sup>−τ<sub>d</sub>s</sup>. "
               "Its response for a unit step input u(t) is given by"))
    b.append(ul(["<b>(A)</b> (1 − e<sup>−t/T</sup>) u(t)",
                 "<b>(B)</b> (1 − e<sup>−t/T</sup>) u(t − τ<sub>d</sub>)",
                 "<b>(C)</b> (1 − e<sup>−t/τ<sub>d</sub></sup>) u(t − T)",
                 "<b>(D)</b> e<sup>−t/τ<sub>d</sub></sup> u(t − τ<sub>d</sub>)"]))

    b.append(p("<b>Q95.</b> A cascade controller is used when the process"))
    b.append(ul(["<b>(A)</b> Gain is too small",
                 "<b>(B)</b> Gain is too large",
                 "<b>(C)</b> Has widely different two time constants",
                 "<b>(D)</b> Oscillation of output is not permitted"]))

    b.append(p("<b>Q96.</b> The function of reset action in process control is to"))
    b.append(ul(["<b>(A)</b> Reduce the steady state error",
                 "<b>(B)</b> Reduce the response time",
                 "<b>(C)</b> Reduce the oscillation in response",
                 "<b>(D)</b> Increase the overall gain"]))

    b.append(p("<b>Q97.</b> The symbol in Fig. 17 represents a"))
    b.append(ul(["<b>(A)</b> p-MOS",
                 "<b>(B)</b> n-MOS",
                 "<b>(C)</b> CMOS",
                 "<b>(D)</b> JFET"]))
    b.append(fig(17, FB.fig_f2117()))

    b.append(p("<b>Q98.</b> The equation of a system is given by "
               "dx<sub>1</sub>/dt = x<sub>2</sub>, "
               "dx<sub>2</sub>/dt = x<sub>1</sub>x<sub>2</sub> + x<sub>2</sub> + u. "
               "The system is a non-linear system since it does not obey"))
    b.append(ul(["<b>(A)</b> Superposition theorem",
                 "<b>(B)</b> Thevenin's theorem",
                 "<b>(C)</b> Norton's theorem",
                 "<b>(D)</b> Mean value theorem"]))

    b.append(p("<b>Q99.</b> A three phase 4-pole induction motor is running at a "
               "speed of 1350 rpm. Its slip is"))
    b.append(ul(["<b>(A)</b> 0.9",
                 "<b>(B)</b> 1.1",
                 "<b>(C)</b> 0.3",
                 "<b>(D)</b> 0.1"]))

    b.append(p("<b>Q100.</b> In an optical fiber"))
    b.append(ul(["<b>(A)</b> Light travels in straight line",
                 "<b>(B)</b> The core refractive index is higher than the "
                 "cladding refractive index",
                 "<b>(C)</b> Core and cladding refractive indices are equal",
                 "<b>(D)</b> Optical signal does not incur any loss"]))

    b.append(h4("Answer", "Answer"))
    b.append(p("Q1. (C) Q2. (C) Q3. (A) Q4. (C) Q5. (B)"))
    b.append(p("Q6. (C) Q7. (C) Q8. (B) Q9. (C) Q10. (B)"))
    b.append(p("Q11. (C) Q12. (B) Q13. (C) Q14. (B) Q15. (C)"))
    b.append(p("Q16. (B) Q17. (C) Q18. (A) Q19. (C) Q20. (A)"))
    b.append(p("Q21. (A) Q22. (C) Q23. (A) Q24. (D) Q25. (A)"))
    b.append(p("Q26. (A) Q27. (D) Q28. (B) Q29. (A) Q30. (B)"))
    b.append(p("Q31. (D) Q32. (B) Q33. (C) Q34. (A) Q35. (C)"))
    b.append(p("Q36. (D) Q37. (A) Q38. (C) Q39. (C) Q40. (B)"))
    b.append(p("Q41. (B) Q42. (A) Q43. (B) Q44. (D) Q45. (B)"))
    b.append(p("Q46. (C) Q47. (B) Q48. (B) Q49. (C) Q50. (B)"))
    b.append(p("Q51. (B) Q52. (C) Q53. (B) Q54. (D) Q55. (C)"))
    b.append(p("Q56. (D) Q57. (C) Q58. (B) Q59. (D) Q60. (C)"))
    b.append(p("Q61. (B) Q62. (D) Q63. (C) Q64. (C) Q65. (B)"))
    b.append(p("Q66. (D) Q67. (C) Q68. (D) Q69. (B) Q70. (D)"))
    b.append(p("Q71. (D) Q72. (A) Q73. (D) Q74. (B) Q75. (B)"))
    b.append(p("Q76. (A) Q77. (A) Q78. (D) Q79. (D) Q80. (C)"))
    b.append(p("Q81. (B) Q82. (C) Q83. (B) Q84. (A) Q85. (B)"))
    b.append(p("Q86. (D) Q87. (D) Q88. (C) Q89. (A) Q90. (C)"))
    b.append(p("Q91. (C) Q92. (C) Q93. (D) Q94. (B) Q95. (C)"))
    b.append(p("Q96. (A) Q97. (C) Q98. (A) Q99. (D) Q100. (B)"))

    return "".join(b)
