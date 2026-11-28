# -*- coding: utf-8 -*-
"""Chapter 22, module B - bilingual reader (EN/VI).

Alan McMillan, *Electrical Installations in Hazardous Areas*
(Butterworth-Heinemann, 1998), printed pp. 620-622 (PDF pp. 641-643),
raw LF 25948-26053, with the 22.2.2 heading and its bonding paragraph on
printed p. 620 included so that the whole of 22.2.2 is translated here.
Covers 22.2.2 Dealing with lightning, 22.3 Ignition by radio frequency
radiation, 22.3.1 Basic safety assessment, printed criteria 1 and 2,
Table 22.1 and Fig. 22.1. The chapter shell owns the h2 and references;
the figure and table suppliers own the artwork and the table captions.
This is an unofficial study translation; the source PDF is not republished.

Printed quirks are kept in English (the superscript reference numerals,
the US spelling 'potential equalization', the missing 'no' before
'hazard exists' in criterion 2, 'The first criteria are thus') with
bilingual notes. The OCR artefact 'identdy' is restored to the printed
'identify'. Vietnamese follows the intended meaning while keeping every
number and designation.
"""
from mcmillan_common import h3, h4, p, note, fig


def body_vi():
    b = []
    from mcmillanfig22 import FIGS as F
    import mcmillan_tbl22 as T

    # ---- printed p. 620 (PDF p. 641): 22.2.2 Dealing with lightning.
    b.append(h4("22.2.2 Xử lý sét", "22.2.2 Dealing with lightning"))
    b.append(p("Sét là một dạng của điện tĩnh và thường phát sinh từ những "
               "năng lượng rất lớn được tích tụ trong mây trên bầu khí quyển, "
               "sau đó phóng điện qua các vòng cung xuống đất hoặc xuống các "
               "bộ phận dẫn điện nối đất. Năng lượng giải phóng luôn đủ để gây "
               "đánh lửa một bầu khí quyển nổ nếu vòng cung nằm trong khu vực "
               "nguy hiểm. BS 6651³ nêu chi tiết các phương pháp bảo vệ công "
               "trình chống sét và cần được tham khảo cho mọi công trình liên "
               "quan đến khu vực nguy hiểm."))
    b.append(p("Cách tiếp cận lý tưởng là tạo ra một tình huống sử dụng các "
               "dây dẫn sét chủ đích khi cần thiết, nhằm giảm thiểu ảnh hưởng "
               "của một cú sét đánh vào chính công trình, để các dòng điện "
               "đáng kể không chạy vòng qua các bộ phận của công trình nằm "
               "trong khu vực nguy hiểm; vì trong những trường hợp đó, các tia "
               "lửa bên (side flashes) tại những chỗ như các mối nối kết cấu "
               "thép không được liên kết tiếp địa đúng cách có thể gây đánh "
               "lửa. Tuy nhiên, điều này không thể là một sự bảo vệ trọn vẹn "
               "và hệ thống liên kết thế (potential equalization, liên kết "
               "bonding) có tầm quan trọng rất lớn từ quan điểm này. Hệ thống "
               "này phải liên kết hiệu quả tất cả các bộ phận dẫn điện của "
               "công trình, vỏ thiết bị và các phần của mạch điện được nối "
               "vào hệ thống, nhằm giảm thiểu nguy cơ xuất hiện điện áp "
               "chênh lệch đáng kể giữa các bộ phận khác nhau."))
    b.append(p("Khi sử dụng các dây dẫn sét riêng biệt, chúng phải được nối "
               "đất bên ngoài khu vực nguy hiểm và phải được liên kết vào hệ "
               "thống liên kết thế theo cách sao cho điện áp chênh lệch trên "
               "hệ thống đó được giảm thiểu. Điều này thường có nghĩa là các "
               "cột trụ kết cấu sẽ cần được liên kết và nối đất đúng cách "
               "bằng cọc tiếp địa."))
    b.append(note("<b>Lưu ý về 'potential equalization'.</b> Bản in dùng "
                  "cách viết theo tiếng Anh-Mỹ 'potential equalization' trong "
                  "đoạn này (nơi khác trong sách dùng 'equalisation'); bản "
                  "tiếng Anh giữ nguyên cách viết in, bản tiếng Việt dịch theo "
                  "ý định."))
    b.append(p("Các lỗ thông hơi mức cao (high level vents) thải bầu khí "
               "quyển nổ hoặc các vật liệu dễ cháy tạo ra bầu khí quyển nổ gần "
               "lỗ thông cần được xem xét cẩn thận, vì nếu bị sét đánh trúng "
               "thì sẽ xảy ra đánh lửa ngay lập tức. Một phương pháp là phun "
               "khí trơ hoặc hơi nước vào lỗ thông để vật liệu dễ cháy không "
               "thể tạo thành bầu khí quyển nổ tại hoặc gần lỗ thông, nhưng "
               "cách này có thể tốn kém và giải pháp thay thế là dùng hệ "
               "thống lọc rửa (scrubbing system) có thể được ưu tiên hơn."))

    # ---- printed p. 620 (PDF p. 641): 22.3 and the opening of 22.3.1.
    b.append(h3("22.3 Đánh lửa do bức xạ tần số vô tuyến",
                "22.3 Ignition by radio frequency radiation"))
    b.append(p("Bên cạnh các lắp đặt điện trong một khu vực nhất định, còn có "
               "một nguy hiểm khác là các bộ phận dẫn điện trong kết cấu của "
               "khu vực đó (ví dụ, kết cấu thép của nhà máy hoặc khung thép "
               "của các tòa nhà) có thể đóng vai trò như anten và thu năng "
               "lượng từ bất kỳ trường bức xạ tần số vô tuyến nào hiện diện "
               "tại đó. Năng lượng này sau đó có thể được giải phóng dưới dạng "
               "tia lửa hoặc vòng cung điện do hở một khe hở cách điện (ví dụ, "
               "một mối nối mặt bích được cách điện), hoặc do các hoạt động "
               "như tách các mặt bích và ngắt kết nối các dây dẫn mà cáp bọc "
               "ngoài chúng tạo thành một phần của anten vô tình. Việc nhận "
               "ra vấn đề này nổi bật lên vào đầu những năm 1980 sau các sự cố "
               "ở châu Âu và dẫn đến việc ban hành Tiêu chuẩn Anh BS 6656⁴ "
               "(ban đầu được công bố năm 1986 và được sửa đổi rộng rãi năm "
               "1991). Chủ đề này rất phức tạp, do đó cần luôn tham khảo "
               "BS 6656 khi xem xét vấn đề tiềm ẩn này. Tuy nhiên, có một số "
               "sự thật cơ bản có thể hỗ trợ việc xem xét loại nguy hiểm này."))
    b.append(note("<b>Lưu ý về các số tham chiếu dạng chỉ số trên.</b> Bản in "
                  "viết BS 6651³ và BS 6656⁴; các chữ số được nâng lên là ký "
                  "hiệu tham chiếu (do phần vỏ chương quản lý), được giữ nguyên "
                  "trong cả hai bản dịch."))
    b.append(h3("22.3.1 Đánh giá an toàn cơ bản",
                "22.3.1 Basic safety assessment"))
    b.append(p("Bước đầu tiên trong đánh giá an toàn là xác định một ngưỡng "
               "cơ bản mà trên đó sẽ có nguy cơ đánh lửa. Miễn là công suất "
               "phát của bất kỳ máy phát nào được xác định nằm gần khu vực "
               "nguy hiểm nhỏ hơn ngưỡng đó thì không thể có nguy cơ. Một cuộc "
               "khảo sát tất cả các máy phát đã biết ở Vương quốc Anh được "
               "công bố trong BS 6656⁴ cho thấy vùng dễ tổn thương lớn nhất "
               "mà trong đó có thể xảy ra nguy cơ đánh lửa do các tín hiệu phát "
               "được thể hiện tại Bảng 22.1. Vì khó có khả năng các máy phát "
               "có công suất lớn hơn hoặc cấu hình nguy hiểm hơn được chế tạo, "
               "điều này đưa ra thước đo ban đầu. (Nếu còn nghi ngờ về bất kỳ "
               "máy phát nào được tìm thấy trong cuộc khảo sát khu vực địa "
               "phương nhưng nằm ngoài các khoảng cách tại Bảng 22.1, thì có "
               "thể đối chiếu máy đó với danh sách trong BS 6656; và nếu không "
               "thể đối chiếu với máy phát nào trong danh sách thì phải đánh "
               "giá riêng lẻ máy đó). Các tiêu chí đầu tiên vì thế như sau:"))

    # ---- printed p. 621 (PDF p. 642): Table 22.1, then criteria 1 and 2.
    b.append(T.html(1, "vi"))
    b.append(p("1. Nếu không có máy phát nào hiện diện trong một bán kính "
               "quanh khu vực nguy hiểm bằng khoảng cách quy định tại "
               "Bảng 22.1 thì không tồn tại nguy hiểm nào — tuân theo mục 2 "
               "dưới đây."))
    b.append(p("2. Nếu không có máy phát nào tồn tại trong khu vực lân cận "
               "(ví dụ trong bán kính 60km) thì không tồn tại nguy hiểm nào. "
               "(Nếu thực sự có một máy phát trong bán kính 60 km và cấu hình "
               "của nó khác biệt đáng kể so với những máy được ghi nhận trong "
               "BS 6656, đến mức dự kiến nó có vùng dễ tổn thương lớn hơn, thì "
               "tất nhiên máy đó phải được đánh giá riêng lẻ để xác định khả "
               "năng gây ra một tình huống nguy hiểm)."))
    b.append(note("<b>Lưu ý về tiêu chí 2 và lỗi lớp văn bản OCR.</b> Bản in "
                  "viết 'If no transmitters exist in the locality (say within "
                  "a radius of 60km) hazard exists' — thiếu chữ 'no' trước "
                  "'hazard exists'; bản tiếng Anh giữ nguyên, bản tiếng Việt "
                  "dịch theo ý định là 'không tồn tại nguy hiểm nào'. Lớp văn "
                  "bản OCR đọc 'identdy' ở cuối đoạn, trong khi bản in ghi "
                  "'identify'; bản tiếng Anh dùng 'identify' theo bản in."))
    b.append(p("Con số 60 km được dùng vì đó là khoảng cách dễ tổn thương về "
               "phía biển của máy phát Orford Ness hoạt động ở 648 và "
               "1296 kHz (vùng nhạy cảm nhất về nguy cơ đánh lửa — xem "
               "Hình 22.2 được trích từ BS 6656). Máy phát này có cả công "
               "suất cao lẫn anten định hướng, cộng với đường truyền qua mặt "
               "nước làm cho vùng dễ tổn thương lớn hơn. Người ta cho rằng "
               "khả năng tồn tại một tình huống rủi ro cao hơn vì thế là rất "
               "thấp."))

    # ---- printed p. 622 (PDF p. 643): Fig. 22.1, then the closing paragraph.
    b.append(fig(1, F["fig_f2201"]))
    b.append(p("Khi các máy phát được tìm thấy nằm trong các vùng dễ tổn "
               "thương hoặc được sử dụng ngay tại chính khu vực đó (ví dụ, "
               "các bộ đàm cầm tay và di động hoặc điện thoại di động), công "
               "suất hoặc năng lượng phát của chúng có thể được xác định, và "
               "người ta biết rằng đối với các máy phát sóng liên tục thì "
               "công suất phát phải vượt quá giá trị quy định tại Bảng 22.2 "
               "nếu chúng có tạo ra bất kỳ nguy cơ nào. Bảng 22.2 cũng xác "
               "định năng lượng tương đương của tín hiệu phát, tức năng lượng "
               "cần được truyền đến hạt nhân ngọn lửa trong thời gian tới "
               "hạn, giá trị này cũng được quy định tại Bảng 22.2. Khi máy "
               "phát là máy phát xung, chẳng hạn như máy phát radar, thì áp "
               "dụng các điều kiện khác vì năng lượng được truyền đến hạt "
               "nhân ngọn lửa dưới dạng các xung thay vì liên tục. Cách này "
               "kém hiệu quả hơn và cần nhiều năng lượng hơn, và ngưỡng cho "
               "tình huống này được thể hiện tại Bảng 22.3 (cũng trích từ "
               "BS 6656)."))
    return "".join(b)


def body_en():
    b = []
    from mcmillanfig22 import FIGS as F
    import mcmillan_tbl22 as T

    # ---- printed p. 620 (PDF p. 641): 22.2.2 Dealing with lightning.
    b.append(h4("22.2.2 Dealing with lightning",
                "22.2.2 Dealing with lightning"))
    b.append(p("Lightning is a form of static electricity and normally results "
               "from very significant energies stored normally in clouds in "
               "the atmosphere being discharged by arcs to ground or "
               "conducting parts connected to ground. The energy released is "
               "always sufficient to cause an ignition of an explosive "
               "atmosphere if the arc is in a hazardous area. BS 6651³ details "
               "the methods of protection of structures against lightning and "
               "should be consulted for all structures associated with "
               "hazardous areas."))
    b.append(p("The ideal approach is to create a situation using deliberate "
               "lightning conductors where necessary which minimizes the "
               "effect of a lightning strike on the structure itself so that "
               "significant currents do not flow around the parts of the "
               "structure in hazardous areas as, in such cases, side flashes "
               "at such things as steel structural joints, which are not "
               "properly bonded together, could cause ignition. This cannot, "
               "however, be a complete protection and the potential "
               "equalization (bonding) system is of great importance from "
               "this point of view. It must effectively bond together all "
               "conducting parts of the structure, the apparatus cases and "
               "the parts of the electrical circuits which are connected to "
               "the system to minimize the risk of significantly different "
               "voltages appearing between different parts."))
    b.append(p("Where dedicated lightning conductors are used these should be "
               "connected to earth outside a hazardous area and should be "
               "bonded to the potential equalization system in such a way "
               "that differential voltages on that system are minimized. This "
               "will usually mean that structural stanchions will need to be "
               "properly bonded and earthed with rods."))
    b.append(note("<b>Note on 'potential equalization'.</b> The print uses the "
                  "US spelling 'potential equalization' in this passage "
                  "(elsewhere the book has 'equalisation'); it is kept as "
                  "printed in the English, while the Vietnamese follows the "
                  "intended meaning."))
    b.append(p("High level vents which vent explosive atmospheres or flammable "
               "materials which create explosive atmospheres close to the "
               "vent need careful consideration in that if they are struck by "
               "lightning then immediate ignition will occur. One method is "
               "to inject inert gas or steam into the vent so that the "
               "flammable material cannot form an explosive atmosphere at or "
               "near the vent, but this may be expensive and the alternative "
               "of using a scrubbing system may be preferable."))

    # ---- printed p. 620 (PDF p. 641): 22.3 and the opening of 22.3.1.
    b.append(h3("22.3 Ignition by radio frequency radiation",
                "22.3 Ignition by radio frequency radiation"))
    b.append(p("In addition to the electrical installations in a given area "
               "there is a further danger that conducting parts of its "
               "construction (e.g., plant steelwork or steel frames of "
               "buildings) may act as aerials and collect energy from any "
               "radio frequency radiation field in which they exist. This "
               "energy can then be released as a spark or arc by failure of "
               "an insulated gap (e.g., an insulated flange joint), or by "
               "activities such as separating of flanges and disconnecting of "
               "conductors whose containing cables form part of an "
               "inadvertent aerial. The recognition of this problem came to "
               "the fore in the early 1980s after incidents in Europe and "
               "results in the production of a British Standard BS 6656⁴ "
               "(first issued in 1986 and extensively revised in 1991). The "
               "subject is very complex and thus BS 6656 should always be "
               "consulted in consideration of this potential problem. There "
               "are, however, certain basic facts which can assist in "
               "considering this type of danger."))
    b.append(note("<b>Note on the superscript reference numerals.</b> The "
                  "print writes BS 6651³ and BS 6656⁴; the raised numerals "
                  "are reference markers (owned by the chapter shell) and "
                  "are kept as printed in both languages."))
    b.append(h3("22.3.1 Basic safety assessment",
                "22.3.1 Basic safety assessment"))
    b.append(p("The first step in the safety assessment is to identify a basic "
               "threshold above which there will be an ignition risk. Provided "
               "the transmit power of any transmitter which can be identified "
               "close to the hazardous area, is less than the threshold there "
               "can be no risk. A survey of all known transmitters in the UK "
               "produced in BS 6656⁴ shows that the maximum vulnerable zone "
               "within which an ignition risk could occur due to transmissions "
               "is as shown in Table 22.1. As it is unlikely that transmitters "
               "of greater power or more dangerous configuration are likely "
               "to be constructed this gives the first yardstick. (If there "
               "is doubt in respect of any transmitter found in a survey of "
               "the local area, but outside the distances in Table 22.1, then "
               "the transmitter can be compared with the list in BS 6656 and "
               "if it cannot be compared with any transmitter in the list "
               "then it must be individually assessed). The first criteria "
               "are thus:"))

    # ---- printed p. 621 (PDF p. 642): Table 22.1, then criteria 1 and 2.
    b.append(T.html(1, "en"))
    b.append(p("1. If no transmitters are present in a radius around the "
               "hazardous area of the distance specified in Table 22.1 then "
               "no hazard exists - subject to 2. below."))
    b.append(p("2. If no transmitters exist in the locality (say within a "
               "radius of 60km) hazard exists. (If a transmitter does exist "
               "within 60 km and is of a configuration so significantly "
               "different to those recorded in BS 6656, such that it is "
               "expected to have a greater vulnerable distance, then it must "
               "of course be individually evaluated to identify its "
               "possibility of producing a dangerous situation)."))
    b.append(note("<b>Note on criterion 2 and the OCR artefact.</b> The print "
                  "reads 'If no transmitters exist in the locality (say within "
                  "a radius of 60km) hazard exists', with 'no' omitted before "
                  "'hazard exists'; the English keeps this as printed, while "
                  "the Vietnamese follows the intended meaning ('no hazard "
                  "exists'). The OCR text layer reads 'identdy' at the end of "
                  "the paragraph where the print has 'identify'; the English "
                  "follows the print, as does the Vietnamese in meaning."))
    b.append(p("The figure of 60 km is used because it is the seaward "
               "vulnerable distance of the Orford Ness transmitter operating "
               "at 648 and 1296 kHz (the most sensitive area for ignition "
               "risk - see Fig. 22.2 which is extracted from BS 6656). This "
               "has both high power and a directional aerial, together with "
               "passage over water which gives a higher vulnerable zone. It "
               "is felt that the likelihood of a higher risk situation "
               "existing is thus very low."))

    # ---- printed p. 622 (PDF p. 643): Fig. 22.1, then the closing paragraph.
    b.append(fig(1, F["fig_f2201"]))
    b.append(p("Where transmitters are found within the vulnerable zones or "
               "are used in the site itself (e.g., portable and transportable "
               "transceivers or mobile telephones) their transmitted power or "
               "energy can be identified, and it is known that for continuous "
               "wave transmitters the transmit power must be in excess of "
               "that specified in Table 22.2 if they are to constitute any "
               "risk. Table 22.2 also identifies the equivalent energy of the "
               "transmission which is that required to be delivered to the "
               "flame kernel in the critical time, which is also specified in "
               "Table 22.2. Where the transmitter is a pulse transmitter, "
               "such as a radar transmitter, then different conditions apply "
               "as the energy is supplied to the flame kernel in pulses "
               "rather than continuously. This is less efficient and more "
               "energy is required and the threshold for this situation is "
               "shown in Table 22.3 (also extracted from BS 6656)."))
    return "".join(b)
