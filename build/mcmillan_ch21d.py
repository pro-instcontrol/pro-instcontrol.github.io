# -*- coding: utf-8 -*-
"""Chapter 21, module D - bilingual reader (EN/VI).

Alan McMillan, *Electrical Installations in Hazardous Areas*
(Butterworth-Heinemann, 1998), printed pp. 613-615 (PDF pp. 634-636),
raw LF 50117-50280 prose only.

Completes the repairer sentence carried from module C, gives the final 21.3
competence paragraph, and translates all of 21.4.1 General maintenance:
the direct-replacement rule, the four "provided" conditions, the limiting
paragraph, the eight numbered repair methods, and the temporary-repair,
modification and responsibility-transfer rules. Stops before the printed
References heading (LF 50281), which the chapter shell owns.

Printed quirks are kept in English (OCR-over-image corrections included) with
concise bilingual notes; the Vietnamese follows the intended meaning while
retaining every number, designation and source order. There are no figures,
tables or displayed equations in this span.

This is an unofficial study translation. The source PDF is not republished.
"""
from mcmillan_common import h4, p, note


def body_vi():
    b = []

    # Printed p.613: completion of the sentence carried from module C.
    b.append(p("các tài liệu chứng nhận/phê duyệt của thiết bị sau khi sửa "
               "chữa. Điều này đặc biệt áp dụng khi chứng nhận/phê duyệt yêu "
               "cầu các phép thử sản xuất định kỳ, vì những phép thử này sẽ "
               "phải được áp dụng sau bất kỳ lần sửa chữa nào."))

    # Final paragraph of 21.3, printed p.613.
    b.append(p("Cuối cùng, người sửa chữa phải có đội ngũ nhân sự với năng lực "
               "và kiến thức cần thiết để thực hiện công việc sửa chữa, thường "
               "thì điều này bao gồm kiến thức về khái niệm bảo vệ đang được "
               "xem xét."))

    # Section 21.4.1, printed p.613.
    b.append(h4("21.4.1 Bảo trì chung", "21.4.1 General maintenance"))
    b.append(note("<b>Ghi chú về bản in và OCR.</b> Bản in đề mục in nghiêng "
                  "là '21.4.1 General maintenance'; lớp OCR đọc là '21.4. I "
                  "General maintenance' (nhầm chữ số 1 thành chữ I). Bản Anh "
                  "ngữ dùng dạng in."))

    # Opening paragraph of 21.4.1.
    b.append(p("Nhìn chung, các chức năng bảo trì sẽ được giới hạn ở việc thay "
               "thế linh kiện bằng các linh kiện thay thế trực tiếp do nhà sản "
               "xuất thiết bị cung cấp, hoặc được bảo đảm là giống hệt những "
               "linh kiện bị hỏng. Điển hình trong số này là nắp của vỏ bọc "
               "chống cháy nổ, máy biến áp trong thiết bị an toàn nội tại hoặc "
               "thiết bị liên kết, v.v. Trong một số trường hợp, linh kiện sẽ "
               "là một linh kiện điện tiêu chuẩn, không phải là linh kiện riêng "
               "của thiết bị đang xem xét, chẳng hạn như điện trở hoặc cọc đấu "
               "dây. Trong những trường hợp này, nhiều nhà sản xuất có thể chế "
               "tạo các linh kiện tương tự và các linh kiện đó có thể được sử "
               "dụng với điều kiện:"))

    # Four "provided" conditions.
    b.append(p("1. Các thông số điện của chúng về cơ bản là như nhau."))
    b.append(p("2. Kích thước vật lý của chúng về cơ bản là như nhau."))
    b.append(p("3. Vật liệu và phương thức cấu tạo của chúng về cơ bản là như "
               "nhau."))
    b.append(p("4. Độ bền cơ học của chúng về cơ bản là như nhau."))

    # Limiting paragraph.
    b.append(p("Điều này không nhằm cho phép chế tạo các nắp bọc hoặc giá đỡ "
               "lắp đặt thay thế, v.v., mà chỉ nhằm cho phép lựa chọn thay thế "
               "các sản phẩm tương đương sản xuất hàng loạt khi thích hợp và "
               "khi có sẵn. Những thứ như rơ le, vòng bi, cụm được bọc kín, các "
               "lớp đệm (khác với 'o'-rings), thủy tinh, nhựa, các vật liệu "
               "khác có đặc tính kích thước không ổn định về mặt kích thước, và "
               "các thiết bị tương tự thường chỉ có thể sửa chữa bằng cách thay "
               "thế trực tiếp các linh kiện cùng loại."))
    b.append(note("<b>Ghi chú về bản in và OCR.</b> Bản in viết 'gaskets (other "
                  "than 'o'-rings)' với chữ o thường trong dấu nháy đơn; OCR "
                  "ghi nhầm thành '0'-rings (chữ số không). Bản Anh ngữ giữ "
                  "dạng in. Cụm 'dimensional faculties are not dimensionally "
                  "stable' cũng được giữ nguyên dù có vẻ lặp ý."))

    # Lead-in to the repairable facets.
    b.append(p("Tuy nhiên, còn có những khía cạnh khác của thiết bị có thể "
               "được sửa chữa, và quan trọng nhất trong số đó là những điều sau "
               "đây:"))
    b.append(note("<b>Ghi chú về cách diễn đạt trong bản in.</b> Bản in viết "
                  "'principle among these' (đáng lẽ là 'principal among "
                  "these'). Bản Anh ngữ giữ nguyên dạng in; bản Việt ngữ theo "
                  "ý định là 'quan trọng nhất'."))

    # Eight numbered repair methods.
    b.append(p("1. Người sửa chữa có thể xác định các cuộn dây bị hỏng hoặc các "
               "phần của chúng và thay thế bằng các cuộn dây có dây dẫn và cấu "
               "tạo tương đồng hợp lý. Điều này không thể áp dụng cho các cuộn "
               "dây của thiết bị an toàn tăng cường và các cuộn dây tương tự "
               "trong khái niệm Type 'N', vì những cuộn dây này là nền tảng cơ "
               "bản của khái niệm bảo vệ đến mức chúng chỉ có thể được thay thế "
               "bằng các cuộn dây giống hệt được lắp đặt giống hệt, và điều này "
               "thường dẫn đến việc chúng chỉ có thể do nhà sản xuất hoặc đại "
               "lý được nhà sản xuất ủy quyền chính thức sửa chữa."))
    b.append(note("<b>Ghi chú về OCR.</b> Lớp OCR tách từ 'construction' ở dấu "
                  "ngắt dòng và ghi 'Type 'N concept' (thiếu dấu nháy đơn đóng "
                  "sau N), trong khi bản in là 'construction' và 'Type 'N' "
                  "concept'. Bản Anh ngữ dùng dạng in và nối lại các từ bị tách "
                  "do OCR."))

    b.append(p("2. Có thể phun kim loại lên các trục quay khi mức mòn trên trục, "
               "cùng với việc gia công trục đã phun kim loại để đạt đường kính "
               "ban đầu, không đủ làm suy yếu đáng kể trục. Kỹ thuật này không "
               "được chấp nhận đối với các trục có đường kính lớn (những trục "
               "vượt quá khoảng 2.5 cm) và vật liệu được phun phải tương thích "
               "về mặt hóa học với trục ban đầu."))
    b.append(note("<b>Ghi chú về bản in.</b> Bản in viết hoa 'Metal Spraying' "
                  "giữa câu; bản Anh ngữ giữ nguyên, bản Việt ngữ dùng dạng "
                  "thường. Cụm '2.5 cm approximately' cũng được giữ nguyên "
                  "trong bản Anh ngữ."))

    b.append(p("3. Khi hao mòn là một vấn đề, mạ điện cũng là một phương pháp "
               "khả thi để thay thế phần vật liệu bị mất do hao mòn, nhưng một "
               "lần nữa cần bảo đảm rằng hao mòn không ảnh hưởng xấu đáng kể "
               "đến độ bền. (BS 4641³ nêu chi tiết các quy trình mạ crom và BS "
               "4758³ cho mạ niken.)"))
    b.append(note("<b>Ghi chú về OCR và bản in.</b> Bản in in BS 4641 và BS 4758 "
                  "với số 3 nhỏ lên trên (BS 4641³, BS 4758³) làm dấu chú "
                  "thích; OCR san phẳng thành 'BS 46413' và 'BS 47583', dễ bị "
                  "hiểu nhầm là số hiệu tiêu chuẩn. Không có nội dung chú thích "
                  "được in trên trang này; bản Anh ngữ giữ dấu số lên trên."))

    b.append(p("4. Các trục bị mòn cũng có thể được bọc ống lót, với điều kiện "
               "ống lót được lắp theo kiểu khít chặt và việc giảm đường kính "
               "của trục được bọc ống lót cần thiết để lắp ống lót không làm "
               "giảm đáng kể độ bền của trục, hoặc nếu có giảm thì độ bền vẫn "
               "đủ cho công việc mà trục đang đảm nhiệm."))

    b.append(p("5. Vỏ bọc và các bộ phận khác của thiết bị được bảo vệ chống nổ "
               "có thể được sửa chữa bằng hàn hoặc hàn đồng, với điều kiện "
               "phương pháp được chọn tương thích với vật liệu của vỏ bọc (ví "
               "dụ, hàn đồng thường chỉ tương thích với vật liệu không chứa "
               "sắt), và cách thực hiện bảo đảm chuẩn bị đầy đủ để độ bền "
               "không bị giảm đáng kể và không xuất hiện lỗ rỗ khí. Cũng cần "
               "lưu ý rằng cả hai kỹ thuật này đều sinh ra lượng nhiệt đáng kể, "
               "và nhiệt này không được làm hỏng các đặc tính hoặc linh kiện "
               "khác liên quan đến khái niệm bảo vệ cũng như không được tạo ra "
               "các hiện tượng như vết nứt ứng suất trong bộ phận được hàn hoặc "
               "hàn đồng."))
    b.append(note("<b>Ghi chú về cách diễn đạt trong bản in.</b> Bản in viết "
                  "'both of these techniques generates considerable heat' (chủ "
                  "ngữ số nhiều nhưng động từ ở số ít). Bản Anh ngữ giữ nguyên "
                  "dạng in; bản Việt ngữ dùng 'đều sinh ra' theo ý định."))

    b.append(p("6. Kỹ thuật khâu kim loại (niken hoặc hợp kim) cho các vỏ bọc "
               "hoặc nắp đúc bị gãy hoặc nứt được chấp nhận, với điều kiện vật "
               "đúc có độ dày sao cho độ bền của vỏ bọc hoặc nắp sau khi khâu "
               "không bị giảm đáng kể (giảm xuống dưới mức cần thiết để bảo "
               "đảm tiếp tục bảo vệ)."))

    b.append(p("7. Việc gia công lại các bề mặt bị mòn là có thể, với điều kiện "
               "bộ phận được gia công lại không bị suy yếu đến mức khái niệm "
               "bảo vệ hoặc hoạt động bị ảnh hưởng, và trong những trường hợp "
               "như vỏ bọc chống cháy nổ, bề mặt thu được phải đáp ứng các yêu "
               "cầu của khái niệm bảo vệ."))
    b.append(note("<b>Ghi chú về cách diễn đạt trong bản in.</b> Bản in viết "
                  "'and, is cases such as flameproof enclosure' (đáng lẽ là "
                  "'in cases'). Bản Anh ngữ giữ nguyên dạng in; bản Việt ngữ "
                  "dịch theo ý định là 'trong những trường hợp'."))

    b.append(p("8. Các lỗ ren có thể được sửa chữa, nếu ren bị hỏng, bằng cách "
               "khoan lớn hơn và cắt ren lại hoặc lắp một đoạn ren chèn có "
               "nhãn hiệu thương mại, với điều kiện trong trường hợp vỏ bọc "
               "chống cháy nổ, chiều rộng bích hoặc độ dày kim loại ở bên trong "
               "các lỗ vẫn tiếp tục đáp ứng các yêu cầu của khái niệm bảo vệ. "
               "Đối với các khái niệm bảo vệ khác, việc bịt lỗ và khoan lại tại "
               "cùng vị trí hoặc nơi khác cũng được chấp nhận, với điều kiện "
               "độ bền không bị giảm đến mức ảnh hưởng đến khái niệm bảo vệ "
               "hoặc hoạt động."))

    # Temporary repairs, modifications and transfer of responsibility.
    b.append(p("Tránh thực hiện các sửa chữa tạm thời và nếu xét thấy cần thiết "
               "thì chỉ được thực hiện khi chúng không ảnh hưởng bất lợi đến "
               "khái niệm bảo vệ trong khoảng thời gian mà chúng dự định bao "
               "phủ. Không được phép để các sửa chữa tạm thời tại chỗ trong "
               "thời gian quá 24 giờ."))
    b.append(p("Không được thực hiện bất kỳ sửa đổi nào trừ khi lý do biện "
               "minh cho sự sửa đổi đó cho thấy rằng nó không ảnh hưởng bất lợi "
               "đến khái niệm bảo vệ."))
    b.append(p("Cần nhấn mạnh rằng ngay sau khi một thiết bị được sửa chữa hoặc "
               "sửa đổi, trách nhiệm về an toàn của thiết bị đó chuyển từ nhà "
               "sản xuất ban đầu sang cá nhân và tổ chức thực hiện việc sửa đổi "
               "hoặc sửa chữa."))

    return "".join(b)


def body_en():
    b = []

    # Printed p.613: completion of the sentence carried from module C.
    b.append(p("certification/approval documents after the repair. This "
               "particularly applies where the certificate/approval requires "
               "routine manufacturing tests as these will have to be applied "
               "after any repair."))

    # Final paragraph of 21.3, printed p.613.
    b.append(p("Finally, the repairer should have staff with the necessary "
               "competence and knowledge to carry out the repair which will "
               "normally include knowledge of the protection concept in "
               "question."))

    # Section 21.4.1, printed p.613.
    b.append(h4("21.4.1 General maintenance", "21.4.1 General maintenance"))
    b.append(note("<b>Note on print and OCR.</b> The printed italic heading is "
                  "'21.4.1 General maintenance'; the OCR layer reads '21.4. I "
                  "General maintenance' (digit 1 misread as a capital I). The "
                  "English uses the printed form."))

    # Opening paragraph of 21.4.1.
    b.append(p("In general maintenance functions will be limited to replacing "
               "components with direct replacements supplied by the apparatus "
               "manufacturer, or guaranteed to be identical to those damaged. "
               "Typical of these are covers of flameproof enclosures, "
               "transformers in intrinsically safe or associated apparatus, "
               "etc. In some cases the component will be a standard electrical "
               "component not unique to the apparatus in question, such as a "
               "resistor or a terminal. In these cases several manufacturers "
               "may make similar components and these may be used provided:"))

    # Four "provided" conditions.
    b.append(p("1. Their electrical parameters are essentially the same."))
    b.append(p("2. Their physical size is essentially the same."))
    b.append(p("3. Their materials and mode of construction is essentially the "
               "same."))
    b.append(p("4. Their physical strength is essentially the same."))

    # Limiting paragraph.
    b.append(p("This is not intended to allow the manufacture of alternative "
               "covers or mounting brackets, etc., but merely to allow an "
               "alternative selection of series manufactured equivalents where "
               "appropriate and where they exist. Such things as relays, "
               "bearings, encapsulated assemblies, gaskets (other than "
               "'o'-rings), glass, plastics, other materials whose dimensional "
               "faculties are not dimensionally stable, and similar devices are "
               "only usually repairable by direct replacement of like "
               "components."))
    b.append(note("<b>Note on print and OCR.</b> The print reads 'gaskets (other "
                  "than 'o'-rings)' with a lowercase o in single quotes; the "
                  "OCR misreads it as '0'-rings (digit zero). The English keeps "
                  "the printed form. The phrase 'dimensional faculties are not "
                  "dimensionally stable' is likewise retained despite its "
                  "apparent redundancy."))

    # Lead-in to the repairable facets.
    b.append(p("There are, however, other facets of apparatus which may be "
               "repaired and principle among these are the following:"))
    b.append(note("<b>Note on printed wording.</b> The print reads 'principle "
                  "among these' (where 'principal among these' would be "
                  "expected). The English keeps the printed form; the "
                  "Vietnamese follows the intended meaning."))

    # Eight numbered repair methods.
    b.append(p("1. It is possible for repairers to identify failed windings or "
               "parts thereof and replace them with windings of sensibly "
               "similar wires and construction. This is not possible with "
               "windings of increased safety apparatus and similar windings in "
               "the Type 'N' concept as these are so fundamental to the "
               "protection concept that they can only be replaced by "
               "identically installed identical windings, and this usually "
               "results in their being only repairable by the manufacturer or "
               "the manufacturer's duly authorized agent."))
    b.append(note("<b>Note on OCR.</b> The OCR layer splits 'construction' at a "
                  "line-break marker and reads 'Type 'N concept' (missing the "
                  "closing quote after N), while the print has 'construction' "
                  "and 'Type 'N' concept'. The English follows the print and "
                  "rejoins the OCR-hyphenated words."))

    b.append(p("2. Metal Spraying of rotating shafts is possible where the wear "
               "on the shaft, together with the machining of the metal sprayed "
               "shaft to produce the original diameter, is not sufficient to "
               "significantly weaken the shaft. This technique is not "
               "acceptable for large diameter shafts (those in excess of "
               "2.5 cm approximately) and the material sprayed must be "
               "chemically compatible with the original shaft."))
    b.append(note("<b>Note on the print.</b> The print capitalises 'Metal "
                  "Spraying' in mid-sentence; the English retains it, while "
                  "the Vietnamese uses the ordinary form. The phrase "
                  "'2.5 cm approximately' is likewise retained verbatim in "
                  "English."))

    b.append(p("3. Where wear is a problem electroplating is also a possible "
               "method of replacing the loss due to wear but once again it is "
               "necessary to ensure that the wear has not significantly "
               "adversely affected strength. (BS 4641³ gives details of "
               "plating procedures for chromium plating and BS 4758³ for "
               "nickel plating.)"))
    b.append(note("<b>Note on OCR and print.</b> The print shows BS 4641 and BS "
                  "4758 with a raised 3 (BS 4641³, BS 4758³) as a footnote "
                  "marker; the OCR flattens these to 'BS 46413' and 'BS 47583', "
                  "which could be misread as standard numbers. No footnote "
                  "text is printed on the page; the English retains the raised "
                  "marker."))

    b.append(p("4. Worn shafts may also be sleeved provided the sleeve is an "
               "interference fit and the reduction in diameter of the sleeved "
               "shaft necessary to accept the sleeve does not significantly "
               "reduce the strength of the shaft or, if it does, the strength "
               "is still adequate for the duty for which it is present."))

    b.append(p("5. Enclosures and other parts of explosion protected apparatus "
               "may be repaired by welding or brazing provided the choice used "
               "is compatible with the material of the enclosure (e.g., "
               "brazing is normally only compatible with non-ferrous "
               "materials), and the execution ensures adequate preparation to "
               "ensure that strength is not significantly reduced and "
               "blowholes do not occur. It should also be noted that both of "
               "these techniques generates considerable heat and this must not "
               "damage other features or components relevant to the protection "
               "concept nor produce such things as stress cracks in the welded "
               "or brazed component."))
    b.append(note("<b>Note on printed wording.</b> The print reads 'both of "
                  "these techniques generates considerable heat' (a plural "
                  "subject with a singular verb). The English keeps the "
                  "printed form; the Vietnamese uses the intended plural "
                  "sense."))

    b.append(p("6. The technique of metal (nickel or alloy) stitching for "
               "fractured or cracked cast enclosures or covers is acceptable "
               "provided the casting has a thickness such that the strength of "
               "the enclosure or lid after stitching is not significantly "
               "reduced (reduced to below the level necessary to ensure "
               "continued protection)."))

    b.append(p("7. The re-machining of worn surfaces is possible provided that "
               "the re-machined part is not weakened to such an extent that "
               "the protection concept or operation is compromised and, is "
               "cases such as flameproof enclosure, the resultant surface "
               "satisfies the requirements of the protection concept."))
    b.append(note("<b>Note on printed wording.</b> The print reads 'and, is "
                  "cases such as flameproof enclosure' (where 'in cases' would "
                  "be expected). The English keeps the printed form; the "
                  "Vietnamese follows the intended meaning."))

    b.append(p("8. Threaded holes may be repaired, if the threads are damaged, "
               "by oversize drilling and retapping or the insertion of a "
               "proprietary thread insert provided that, in the case of "
               "flameproof enclosure, the flange widths or thickness of metal "
               "on the inside of the holes continues to satisfy the "
               "requirements of the protection concept. For other protection "
               "concepts plugging and redrilling at the same place or elsewhere "
               "are also acceptable provided the strength is not so reduced as "
               "to affect the protection concept or operation."))

    # Temporary repairs, modifications and transfer of responsibility.
    b.append(p("Temporary repairs should be avoided and if they are considered "
               "to be necessary should only be carried out if they do not "
               "adversely influence the protection concept in the time frame "
               "for which they are intended to cover. There is no question of "
               "leaving temporary repairs in place for more than 24 hours."))
    b.append(p("No modifications should be carried out unless the justification "
               "for the modification shows that it does not adversely affect "
               "the protection concept."))
    b.append(p("It must be stressed that as soon as an apparatus is repaired or "
               "modified the responsibility for the safety of that apparatus "
               "passes from the original manufacturer to the person and "
               "organization carrying out the modification or repair."))

    return "".join(b)
