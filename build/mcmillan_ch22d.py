# -*- coding: utf-8 -*-
"""Chapter 22, module D - bilingual reader (EN/VI).

Alan McMillan, *Electrical Installations in Hazardous Areas*
(Butterworth-Heinemann, 1998), printed pp. 625-627 (PDF pp. 646-648),
raw LF 26123-26192.

Covers the continuation of basic-safety criterion 6, Fig. 22.3 with its
PE/PM and EA/ET definitions, the closing paragraph of 22.3.1, section
22.3.2 Dealing with the hazard with its three italic equipment subheads,
and Fig. 22.4. The module stops immediately before the printed
`References` heading at LF 26193; the chapter shell owns the h2 and the
reference list.

Printed quirks are kept in the English text (the misspellings 'dormation'
and 'sigruficant', the US spelling 'potential equalization', the unpadded
'30MHz', the short 'BS 6656' cross-reference at a page break) with
bilingual notes; the Vietnamese follows the intended meaning while
keeping every number and designation. This is an unofficial study
translation. The source PDF is not republished.
"""
from mcmillan_common import h3, h4, p, note, fig


def body_vi():
    from mcmillanfig22 import FIGS as F

    b = []

    # Printed p.625 (PDF p.646): Fig. 22.3, its two ratio definitions, then
    # the continuation of criterion 6 begun on the previous printed page.
    b.append(fig(3, F["fig_f2203"]))
    b.append(p("P<sub>E</sub>/P<sub>M</sub> = Công suất chiết xuất thực tế / "
               "công suất chiết xuất tại ngưỡng đánh lửa<br>"
               "E<sub>A</sub>/E<sub>T</sub> = Cường độ trường thực tế / "
               "cường độ trường tại ngưỡng đánh lửa"))
    b.append(p("và được cộng dồn. Sau đó lặp lại giả định rằng từng tần số "
               "trong số các tần số đã xét lần lượt là tần số cộng hưởng và "
               "lặp lại phép tính. Kết quả trong từng trường hợp được cộng "
               "lại, và nếu công suất phân số, trong bất kỳ trường hợp nào, "
               "tiến gần tới một thì cần tiến hành điều tra thêm."))
    b.append(p("Những điều trình bày ở trên là các cách tiếp cận sẽ cung cấp "
               "thông tin cơ bản về khả năng gây cháy của các tia hồ quang và "
               "tia lửa điện do các trường tần số vô tuyến chiếu tới. Nếu còn "
               "bất kỳ nghi ngờ nào thì nên tham khảo kỹ BS 6656."))
    b.append(note("<b>Lưu ý về lỗi in 'dormation'.</b> Bản in ghi 'basic "
                  "dormation on the incendivity', trong đó 'dormation' là lỗi "
                  "chính tả của 'information'. Cách ghi của bản in được giữ "
                  "nguyên trong bản tiếng Anh; bản tiếng Việt dịch theo ý "
                  "định là 'thông tin'."))

    # Printed p.626 (PDF p.647): Fig. 22.4 stands above the 22.3.2 heading.
    b.append(fig(4, F["fig_f2204"]))
    b.append(h3("22.3.2 Xử lý nguy cơ", "22.3.2 Dealing with the hazard"))
    b.append(p("Trường hợp máy phát đã tồn tại từ trước khi nhà máy hoặc "
               "xưởng được xây dựng, hoặc cả hai đều đã tồn tại mà chưa ai "
               "xem xét vấn đề tiềm ẩn — có thể vì cả hai đều ra đời trước BS "
               "6656 — thì giải pháp thực sự duy nhất, nếu không thể di dời "
               "máy phát hoặc làm cho nó phát theo hướng định hướng, là che "
               "chắn nhà máy, giảm hiệu suất của các cấu trúc như một ăng-ten, "
               "hoặc ngăn ngừa phát tia lửa."))
    b.append(h4("Ngăn ngừa phát tia lửa", "Prevention of sparking"))
    b.append(p("Tia lửa xuất hiện ở những chỗ có sự không liên tục trong các "
               "cấu trúc liên quan tới ăng-ten vô tình; nếu có thể ngăn ngừa "
               "những chỗ không liên tục đó hoặc cách điện thích hợp để ngăn "
               "sự đánh thủng, thì vấn đề đánh lửa có thể giảm xuống mức chấp "
               "nhận được."))
    b.append(p("Việc dùng các dẫn thể nối có chủ đích giữa bất kỳ hai bộ phận "
               "nào mà kết nối giữa chúng không chắc chắn — chẳng hạn như các "
               "mặt bích cách điện hoặc các mặt bích thông thường khi đang "
               "được mở ra để bảo trì — sẽ ngăn ngừa tia lửa gây đánh lửa, miễn "
               "là đường nối có điện trở điện rất thấp. Dù dòng điện đáng kể "
               "có thể chảy trong dẫn thể nối, trong những trường hợp như vậy "
               "nó vẫn ngăn không cho xuất hiện điện áp đáng kể giữa hai bộ "
               "phận, từ đó ngăn ngừa tia lửa. Các đường nối như vậy nên ngắn "
               "(BS 6656"))
    b.append(note("<b>Lưu ý về lỗi in 'sigruficant'.</b> Bản in ghi 'prevent "
                  "the production of sigruficant voltages', trong đó "
                  "'sigruficant' là lỗi chính tả của 'significant'. Cách ghi "
                  "của bản in được giữ nguyên trong bản tiếng Anh; bản tiếng "
                  "Việt dịch theo ý định là 'đáng kể'."))
    b.append(note("<b>Lưu ý về câu bị ngắt qua trang in.</b> Câu 'Such bonds "
                  "should be short (BS 6656 recommends...' bị ngắt giữa chừng "
                  "ở cuối trang in 626 và chỉ tiếp tục ở đầu trang in 627 "
                  "('...1 per cent of the transmission wavelength) and "
                  "secure'). Cách ngắt này được giữ nguyên theo bản in."))
    b.append(p("khuyến nghị không dài quá 1 per cent bước sóng truyền) và "
               "phải chắc chắn. Không nên nối tiếp đất hoặc hệ thống cân bằng "
               "điện thế, vì cách này không chỉ đưa dòng điện vào hệ thống đó "
               "mà chiều dài thực tế của đường nối giữa hai bộ phận có khả "
               "năng dài hơn so với trường hợp nối trực tiếp và có thể không "
               "xác định được."))
    b.append(note("<b>Lưu ý về lỗi in 'potential equalization'.</b> Bản in dùng "
                  "cách viết theo tiếng Anh-Mỹ 'potential equalization' ở đây, "
                  "trong khi những chỗ khác trong sách dùng 'equipotential' "
                  "hoặc 'equalisation'. Cách viết của bản in được giữ nguyên "
                  "trong bản tiếng Anh."))
    b.append(p("Trường hợp nối không khả thi (nối vẫn là giải pháp được ưu "
               "tiên), thường là khi có các bộ phận chuyển động có thể tiếp "
               "xúc với nhau một cách ngẫu nhiên hoặc theo thiết kế nhưng "
               "việc nối lại hạn chế chuyển động của chúng, thì việc đặt vật "
               "liệu cách điện giữa chúng để ngăn phóng điện là một phương "
               "pháp ngăn đánh lửa khả dĩ. Tuy nhiên, lớp cách điện cần đủ bền "
               "về cơ học để tránh hư hỏng và mòn quá mức, đồng thời phải có "
               "hiệu quả ở tần số vô tuyến."))
    b.append(h4("Giảm hiệu suất của ăng-ten", "Reduction of aerial efficiency"))
    b.append(p("Ở các tần số mà vấn đề nghiêm trọng nhất xảy ra (dưới 30MHz), "
               "ăng-ten dạng vòng nhạy hơn nhiều so với ăng-ten đơn cực hoặc "
               "lưỡng cực và có khả năng là yếu tố hạn chế. Người ta biết rằng "
               "khi chu vi vòng nhỏ hơn một nửa bước sóng truyền, hiệu suất "
               "ăng-ten giảm mạnh (ví dụ, nếu giảm xuống còn một phần tư của "
               "bước sóng thì công suất chiết xuất giảm đi một hệ số 11). Vì "
               "vậy, khi xác định được vấn đề, có thể chia nhỏ các vòng bằng "
               "dẫn thể để cắt vòng thành nhiều phần. Các dẫn thể này cần cứng "
               "và được bố trí sao cho tạo ra một hoặc nhiều vòng nhỏ hơn "
               "trước trường."))
    b.append(h4("Làm lệch tần số cộng hưởng của ăng-ten",
                "De-tuning of an aerial"))
    b.append(p("Khi mọi cách khác đều thất bại, có thể giảm công suất chiết "
               "xuất bằng cách nối các phần tử phản ứng (ví dụ, tụ điện mắc "
               "qua khe hở tia lửa) để làm lệch tần số của ăng-ten. Các kết "
               "nối này phải chắc chắn và các phần tử phản ứng phải có độ tin "
               "cậy cao."))
    return "".join(b)


def body_en():
    from mcmillanfig22 import FIGS as F

    b = []

    # Printed p.625 (PDF p.646): Fig. 22.3, its two ratio definitions, then
    # the continuation of criterion 6 begun on the previous printed page.
    b.append(fig(3, F["fig_f2203"]))
    b.append(p("P<sub>E</sub>/P<sub>M</sub> = Actual extractable power/"
               "extractable power at ignition threshold<br>"
               "E<sub>A</sub>/E<sub>T</sub> = Actual field strength/"
               "field strength at ignition threshold"))
    b.append(p("and added. This is then repeated assuming each of the "
               "frequencies is resonant in turn and repeating the "
               "calculation. The results in each case are added and if the "
               "fractional power, in any case, approaches one then further "
               "investigation will be necessary."))
    b.append(p("The foregoing are approaches which will give basic dormation "
               "on the incendivity of arcs and sparks due to incident radio "
               "frequency fields. If there is any doubt then BS 6656 should "
               "be consulted in detail."))
    b.append(note("<b>Note on the printed 'dormation'.</b> The print reads "
                  "'basic dormation on the incendivity', where 'dormation' is "
                  "a misspelling of 'information'. The printed form is "
                  "retained in English; the Vietnamese follows the intended "
                  "meaning."))

    # Printed p.626 (PDF p.647): Fig. 22.4 stands above the 22.3.2 heading.
    b.append(fig(4, F["fig_f2204"]))
    b.append(h3("22.3.2 Dealing with the hazard",
                "22.3.2 Dealing with the hazard"))
    b.append(p("Where a transmitter is already in existence when a plant or "
               "factory is constructed or where both are in existence already "
               "and no consideration has been given to the potential problem, "
               "possibly because both predate BS 6656, the only real solution "
               "if the transmitter cannot be moved or made directional is to "
               "screen the plant, or reduce the efficiency of structures as "
               "aerials, or the prevention of sparking."))
    b.append(h4("Prevention of sparking", "Prevention of sparking"))
    b.append(p("Sparking occurs where there is a discontinuity in structures "
               "associated with the inadvertent aerial and if such "
               "discontinuities can be prevented or properly insulated to "
               "prevent breakdown, the ignition problem can be reduced to an "
               "acceptable level."))
    b.append(p("The use of deliberate bonding conductors between any two "
               "parts between which the connection is not secure, such as "
               "insulated flanges or normal flanges where they are being "
               "opened for maintenance, will prevent incendive sparking "
               "provided the bond is of sufficiently low electrical "
               "resistance. While significant currents may flow in the "
               "bonding conductor it will, in such cases, prevent the "
               "production of sigruficant voltages between the two parts and "
               "hence prevent sparking. Such bonds should be short (BS 6656"))
    b.append(note("<b>Note on the printed 'sigruficant'.</b> The print reads "
                  "'prevent the production of sigruficant voltages', where "
                  "'sigruficant' is a misspelling of 'significant'. The "
                  "printed form is retained in English; the Vietnamese "
                  "follows the intended meaning."))
    b.append(note("<b>Note on the sentence split across the page break.</b> "
                  "The sentence 'Such bonds should be short (BS 6656 "
                  "recommends...' is broken off at the end of printed p. 626 "
                  "and resumes only at the start of printed p. 627 "
                  "('...1 per cent of the transmission wavelength) and "
                  "secure'). The break is kept as printed."))
    b.append(p("recommends no longer than 1 per cent of the transmission "
               "wavelength) and secure. Bonding to the ground or potential "
               "equalization system is not recommended as not only will this "
               "introduce currents into that system but the actual length of "
               "the bond between the two parts is likely to be longer than "
               "would be the case for direct bonding, and may not be "
               "definable."))
    b.append(note("<b>Note on 'potential equalization'.</b> The print uses the "
                  "US spelling 'potential equalization' here, whereas other "
                  "places in the book use 'equipotential' or 'equalisation'. "
                  "The printed spelling is retained."))
    b.append(p("Where bonding is not practicable (bonding being the preferred "
               "solution), typically in cases where moving parts are involved "
               "and they can come into contact either by chance or by design "
               "but bonding would restrict their movement, insulation placed "
               "between them to prevent discharge is a possible method of "
               "prevention of ignition. The insulation needs, however, to be "
               "sufficiently physically robust to prevent damage and undue "
               "wear, and must be effective at radio frequencies."))
    b.append(h4("Reduction of aerial efficiency",
                "Reduction of aerial efficiency"))
    b.append(p("At the frequencies where the maximum problem occurs (below "
               "30MHz) loop aerials are much more sensitive than mono or "
               "dipole aerials and are likely to be a limiting factor. It is "
               "known that when loop perimeters are less than half the "
               "transmission wavelength, aerial efficiency reduces radically "
               "(e.g., if it is reduced to one quarter of the wavelength then "
               "extractable power is reduced by a factor of 11). Thus where a "
               "problem is identified loops can be reduced in size by "
               "division using conductors to break up the loop. These "
               "conductors should be rigid and positioned so as to present a "
               "smaller loop or loops to the field."))
    b.append(h4("De-tuning of an aerial", "De-tuning of an aerial"))
    b.append(p("When all else fails it may be possible to reduce the "
               "extractable power by the connection of reactive components "
               "(e.g., capacitors across the spark gap) to de-tune the "
               "aerial. Such connections should be secure and the reactive "
               "components of high reliability."))
    return "".join(b)
