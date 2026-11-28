# -*- coding: utf-8 -*-
"""Chapter 22, module C - bilingual reader (EN/VI).

Alan McMillan, *Electrical Installations in Hazardous Areas*
(Butterworth-Heinemann, 1998), printed pp. 623-624 (PDF pp. 644-645),
raw LF 26054-26122. Covers Fig. 22.2, Tables 22.2 and 22.3, criterion 3
and the opening of criteria 4-6 within 22.3.1. The chapter shell owns the
h2 and the references; the figure and table suppliers own the artwork and
the printed table captions/notes. This is an unofficial study translation;
the source PDF is not republished.

Printed quirks are kept in English (the OCR unit substitutions ps/PJ are
restored to the printed micro-symbols, the 'second criterion' numbered 3,
the uneven 'either ... or' of criterion 3, the stray comma in
'threshold, field strength', the parenthetical '(6)', and the sentence
cut at this module boundary) with bilingual notes; Vietnamese follows the
intended meaning while keeping every number and designation.
"""
from mcmillan_common import p, note, fig


def body_vi():
    b = []
    from mcmillanfig22 import FIGS as F
    import mcmillan_tbl22 as T

    # Printed p. 623 (PDF p. 644): threshold field-strength graph, then Table 22.2.
    b.append(fig(2, F["fig_f2202"]))
    b.append(note("<b>Lưu ý về Hình 22.2.</b> Lớp văn bản OCR chỉ giữ lại "
                  "một vài nhãn rời rạc của đồ thị ('10 000', '1000', '1 .o', "
                  "'0.1', 'Frequency'); bản in cho thấy trục tung là 'Safe "
                  "field strength (V/m)' từ 10 000 đến 0,1 và trục hoành là "
                  "'Frequency' từ 10 kHz đến 10 GHz, với các đường cong theo "
                  "khoảng cách P, chú giải 'Gas group I and IIA e.g. Methane' "
                  "và 'Gas group IIC e.g. Hydrogen' cùng hai vùng 'Potential "
                  "ignition hazard' và 'No ignition hazard'. Các nhãn được "
                  "đọc lại từ bản in, không thêm nội dung mới."))
    b.append(T.html(2, "vi"))
    b.append(note("<b>Lưu ý về đơn vị và các chú thích của Bảng 22.2.</b> Lớp "
                  "văn bản OCR ghi '100 ps', '800pJ', '20 ps', '40 PJ' và "
                  "'3.5 ,W', nhưng bản in ghi '100 µs', '800 µJ', '20 µs', "
                  "'40 µJ' và '3.5 W'. Chú thích 1 nêu rằng đối với cần cẩu "
                  "công suất đánh lửa giảm còn 6 W (600 µJ) với nhóm phụ IIA "
                  "và 3.5 W (350 µJ) với nhóm IIB; chú thích 2 nêu rằng các "
                  "thời gian đã nêu là thời gian đánh lửa và năng lượng phải "
                  "được truyền trong thời gian đó."))

    # Printed p. 624 (PDF p. 645): Table 22.3, then the six criteria.
    b.append(T.html(3, "vi"))
    b.append(note("<b>Lưu ý về chú thích của Bảng 22.3.</b> Lớp OCR ghi "
                  "'(typically <lops)' trong khi bản in ghi '(typically "
                  "<10 µs)'. Các ngưỡng 7000 µJ, 1000 µJ và 200 µJ được giữ "
                  "nguyên theo bản in; bản tiếng Việt dùng đơn vị đúng theo "
                  "ý định."))
    b.append(p("Điều này đưa ra một tiêu chí thứ hai như sau:"))
    b.append(note("<b>Lưu ý về tiêu chí 'thứ hai' được đánh số 3.</b> Bản in "
                  "mở đầu bằng 'This gives a second criterion as follows:' "
                  "nhưng lại đánh số mục ngay sau đó là '3.'; hai tiêu chí "
                  "đầu đã nêu ở phần trước. Cách ghi này được giữ nguyên "
                  "trong bản tiếng Anh."))
    b.append(p("3. Khi các máy phát được sử dụng tại khu vực, dù nằm trong "
               "hoặc gần khu vực nguy hiểm, hoặc khi các máy phát được xác "
               "định nằm trong các Vùng Dễ Tổn thương (Vulnerable Zones) quy "
               "định tại Bảng 22.1, thì với điều kiện công suất phát (nếu là "
               "máy phát sóng liên tục) hoặc năng lượng (nếu là máy phát xung) "
               "của chúng nhỏ hơn các giá trị giới hạn tại Bảng 22.2 hoặc "
               "22.3, chúng không tạo thành mối nguy hiểm."))
    b.append(note("<b>Lưu ý về cụm 'in or close to the hazardous area'.</b> "
                  "Bản in viết 'either in or close to the hazardous area or "
                  "where transmitters are identified within the Vulnerable "
                  "Zones specified in Table 22.1', dùng 'either ... or' với "
                  "cấu trúc không cân xứng. Bản tiếng Anh giữ nguyên cách "
                  "viết này; bản tiếng Việt dịch theo ý định."))
    b.append(p("Nếu có nhiều tín hiệu phát cùng hiện diện, vấn đề trở nên "
               "khó khăn hơn vì anten có thể hấp thụ năng lượng từ tất cả "
               "các tín hiệu phát hiện diện. Hình 22.3 cho thấy mối quan hệ "
               "tổng quát xấp xỉ giữa công suất có thể chiết xuất được từ "
               "một anten vô tình ở bất kỳ cường độ trường nào (Extractable "
               "Power) và công suất có thể chiết xuất được khi cường độ "
               "trường ở ngưỡng đánh lửa, đối với tỷ số giữa cường độ trường "
               "thực tế và cường độ trường ngưỡng. Ngoài ra, Hình 22.4 (trích "
               "từ BS 6656) cho thấy hệ số nhân của công suất ngưỡng được "
               "dùng để cộng các công suất chiết xuất được khi một trong các "
               "tín hiệu phát sẵn có khớp với chỉnh anten. Vì vậy, nếu một "
               "địa điểm cụ thể có nhiều hơn một trường tần số vô tuyến tới, "
               "có thể rút ra cơ sở cho phép ước tính ban đầu về mức độ nguy "
               "hiểm tổng hợp như sau:"))
    b.append(note("<b>Lưu ý về dấu phẩy và mạo từ bị thiếu.</b> Bản in có dấu "
                  "phẩy lẻ trong cụm 'the threshold, field strength' và bỏ "
                  "mạo từ trong 'a basis for first approximation'. Bản tiếng "
                  "Anh giữ nguyên; bản tiếng Việt dịch theo ý định."))
    b.append(p("4. Nếu không có trường tới nào lớn hơn 1 phần trăm giá trị "
               "trường ngưỡng suy ra từ Hình 22.2 thì có thể bỏ qua tín hiệu "
               "phát đó."))
    b.append(p("5. Khi có nhiều trường hiện diện, phần công suất chiết xuất "
               "được so với công suất chiết xuất được ngưỡng của một anten "
               "cộng hưởng có thể được suy ra từ Hình 22.3 cho từng trường, "
               "sau đó áp dụng (6)."))
    b.append(note("<b>Lưu ý về '(6)' trong tiêu chí 5.</b> Bản in viết "
                  "'after which (6) can be applied', dùng số trong ngoặc "
                  "thay vì ghi rõ 'tiêu chí 6'; cách ghi này được giữ nguyên "
                  "trong bản tiếng Anh."))
    b.append(p("6. Công suất chiết xuất được cho mỗi trường có thể được điều "
               "chỉnh cho trường hợp không cộng hưởng bằng cách giả định "
               "rằng anten cộng hưởng tại một trong các tần số liên quan"))
    b.append(note("<b>Lưu ý về ranh giới trích đoạn.</b> Tiêu chí 6 trong "
                  "phạm vi này kết thúc tại cụm '...at one of the frequencies "
                  "involved'; phần tiếp theo ('and added. This is then "
                  "repeated...') nằm trên trang in 625 và thuộc mô-đun sau."))
    return "".join(b)


def body_en():
    b = []
    from mcmillanfig22 import FIGS as F
    import mcmillan_tbl22 as T

    # Printed p. 623 (PDF p. 644): threshold field-strength graph, then Table 22.2.
    b.append(fig(2, F["fig_f2202"]))
    b.append(note("<b>Note on Fig. 22.2.</b> The OCR text layer keeps only "
                  "scattered graph labels ('10 000', '1000', '1 .o', '0.1', "
                  "'Frequency'); the print shows the vertical axis as 'Safe "
                  "field strength (V/m)' from 10 000 down to 0.1 and the "
                  "horizontal axis as 'Frequency' from 10 kHz to 10 GHz, with "
                  "distance-labelled P curves, the legend 'Gas group I and "
                  "IIA e.g. Methane' and 'Gas group IIC e.g. Hydrogen', and "
                  "the regions 'Potential ignition hazard' and 'No ignition "
                  "hazard'. The labels are read back from the printed image."))
    b.append(T.html(2, "en"))
    b.append(note("<b>Note on the units and notes of Table 22.2.</b> The OCR "
                  "text layer reads '100 ps', '800pJ', '20 ps', '40 PJ' and "
                  "'3.5 ,W' where the print shows '100 µs', '800 µJ', "
                  "'20 µs', '40 µJ' and '3.5 W'. Note 1 states that for "
                  "cranes the ignition power is reduced to 6 W (600 µJ) for "
                  "sub-group IIA and 3.5 W (350 µJ) for IIB; Note 2 states "
                  "that the times quoted are ignition times and the energy "
                  "must be imparted in that time or ignition will not result."))

    # Printed p. 624 (PDF p. 645): Table 22.3, then the six criteria.
    b.append(T.html(3, "en"))
    b.append(note("<b>Note on the note to Table 22.3.</b> The OCR layer reads "
                  "'(typically <lops)' where the print has '(typically "
                  "<10 µs)'. The thresholds of 7000 µJ, 1000 µJ and 200 µJ "
                  "are kept as printed."))
    b.append(p("This gives a second criterion as follows:"))
    b.append(note("<b>Note on the 'second criterion' numbered 3.</b> The "
                  "print opens with 'This gives a second criterion as "
                  "follows:' but numbers the item that follows '3.'; the "
                  "first two criteria were given earlier. The printed "
                  "wording is kept."))
    b.append(p("3. Where transmitters are used on the site, either in or "
               "close to the hazardous area or where transmitters are "
               "identified within the Vulnerable Zones specified in Table "
               "22.1, then, provided their transmit power (if they are a "
               "continuous wave transmitter) or energy (if they are a pulse "
               "transmitter) is less than the limiting values in Table 22.2 "
               "or 22.3 they do not constitute a hazard."))
    b.append(note("<b>Note on 'in or close to the hazardous area'.</b> The "
                  "print reads 'either in or close to the hazardous area or "
                  "where transmitters are identified within the Vulnerable "
                  "Zones specified in Table 22.1', an uneven 'either ... or' "
                  "construction. It is retained as printed; the Vietnamese "
                  "follows the intended meaning."))
    b.append(p("If multiple transmissions are present the problem becomes "
               "more difficult in that the aerial can extract energy from "
               "all transmissions present. Figure 22.3 shows an approximate "
               "general relationship between the power which can be "
               "extracted from an accidental aerial at any field strength "
               "(Extractable Power) and that which can be extracted when "
               "the field strength is at the ignition threshold against the "
               "ratio of the actual field strength to the threshold, field "
               "strength. In addition, Fig. 22.4 (which is extracted from "
               "BS 6656) shows the multiple of the threshold power used to "
               "add extractable powers when one of the available "
               "transmissions matches the aerial tuning. Thus if a "
               "particular site has more than one incident radio frequency "
               "field, a basis for first approximation of any resultant "
               "danger can be derived as follows:"))
    b.append(note("<b>Note on the stray comma and missing article.</b> The "
                  "print has a stray comma in 'the threshold, field "
                  "strength' and omits the article in 'a basis for first "
                  "approximation'. Both are kept as printed; the Vietnamese "
                  "follows the intended meaning."))
    b.append(p("4. If no incident field is greater than 1 per cent of the "
               "threshold field derived from Fig. 22.2 the transmission can "
               "be ignored."))
    b.append(p("5. Where multiple fields are present then the extractable "
               "power as a fraction of the threshold extractable power for "
               "a resonant aerial can be derived from Fig. 22.3 for each "
               "field after which (6) can be applied."))
    b.append(note("<b>Note on '(6)' in criterion 5.</b> The print writes "
                  "'after which (6) can be applied', using a numeral in "
                  "brackets instead of naming criterion 6; it is kept as "
                  "printed."))
    b.append(p("6. The extractable powers for each field can be adjusted for "
               "non-resonance by assuming that the aerial is resonant at "
               "one of the frequencies involved"))
    b.append(note("<b>Note on the span boundary.</b> Criterion 6 ends in "
                  "this span at '...at one of the frequencies involved'; the "
                  "remainder ('and added. This is then repeated...') is on "
                  "printed p. 625 and belongs to the next module."))
    return "".join(b)
