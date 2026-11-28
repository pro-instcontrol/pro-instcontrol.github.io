# -*- coding: utf-8 -*-
"""Chapter 21, module C - bilingual reader (EN/VI).

Alan McMillan, *Electrical Installations in Hazardous Areas*
(Butterworth-Heinemann, 1998), printed pp. 609-612 (PDF pp. 630-633),
raw LF 49809-50116.

Covers the "Second," and "Third," documentation records, 21.3 Testing,
21.3.1 Necessary testing with its four necessary tests, voltage and
current monitoring with the non-hazardous and hazardous area procedures,
insulation resistance and conductivity testing with its four-step
procedure and two actual testing procedures, the BS 5345 superscript-1
pointer, and the opening of 21.4 Maintenance of explosion protected
apparatus with the five repairer-documentation items.  The module ends
mid-sentence at "...demonstrate compliance of the apparatus with its";
module D continues that sentence.
"""
from mcmillan_common import h3, h4, p, note


def body_vi():
    b = []

    # Printed p. 609 (PDF p. 630) - closing documentation records.
    b.append(p("Thứ hai, một hệ thống ghi chép rằng mỗi lần kiểm tra trên "
               "mỗi phần của mỗi lắp đặt phải được lập ra để người kiểm tra "
               "có thể dễ dàng ghi lại việc kiểm tra. Có thể là có lợi nếu "
               "chỉ những lần kiểm tra không phát hiện thấy lỗi mới được "
               "ghi chép như vậy, còn các lỗi thì ghi chép riêng. Khi đó "
               "hồ sơ này không thể hoàn tất cho đến khi tất cả các lỗi đã "
               "được khắc phục và một lần kiểm tra lại thành công tiếp theo "
               "được ghi lại."))
    b.append(p("Thứ ba, sau khi các hồ sơ đã hoàn tất, phải có một quy trình "
               "liên kết tất cả các phiếu kiểm tra với từng lắp đặt cụ thể, "
               "để có thể chứng minh rằng tất cả các lắp đặt đã được kiểm tra "
               "đầy đủ và các lỗi đã được khắc phục."))
    b.append(note("<b>Lưu ý về các từ nối.</b> Bản in viết hoa \"Second,\" "
                  "và \"Third,\" sau dấu phẩy; đây là các mục tiếp nối từ "
                  "danh sách tài liệu ở trang in 608. Bản tiếng Anh giữ chữ "
                  "hoa như in; bản tiếng Việt dịch theo nghĩa thông thường."))

    # 21.3 Testing.
    b.append(h3("21.3 Thử nghiệm", "21.3 Testing"))
    b.append(p("Thử nghiệm điện các lắp đặt là một vấn đề trong các lắp đặt "
               "nằm trong bầu khí quyển nổ, bởi không chỉ các dụng cụ đo được "
               "thiết kế để đo những thứ như điện áp và dòng điện có thể gây "
               "tia lửa khi áp dụng chúng, mà các dụng cụ đo phức tạp hơn "
               "(như mecgơ) còn đưa nguồn cấp của chính chúng vào trong lắp "
               "đặt, từ đó gây thêm nguy hiểm tiềm tàng. Vì lý do này, không "
               "nên tiến hành thử nghiệm điện trên bất kỳ lắp đặt nào nằm "
               "trong hoặc dẫn vào một khu vực nguy hiểm mà ở đó kiểm tra "
               "thực tế có thể xác nhận đáng tin cậy rằng một hạng mục không "
               "có lỗi. Ngay cả thiết bị thử điện có thể chứng minh là không "
               "có khả năng gây cháy (như mecgơ giới hạn dòng) cũng có thể "
               "trở thành có khả năng gây cháy khi được nối vào một lắp đặt, "
               "do những thứ như điện cảm và điện dung của cáp, v.v."))
    b.append(p("Đối với thiết bị thử nghiệm, cách tiếp cận chung phải là cách "
               "áp dụng cho thiết bị di động. Không được đưa bất kỳ hạng mục "
               "thiết bị thử nghiệm nào vào bất kỳ khu vực nguy hiểm nào, trừ "
               "khi nó không tự cấp nguồn, hoặc khi nó tự cấp nguồn thì nó "
               "được cung cấp một khái niệm bảo vệ phù hợp với khu vực nguy "
               "hiểm đang xét, hoặc nguồn cấp của nó đã được tháo ra (tức là, "
               "một đồng hồ vạn năng thử nghiệm thông thường có một viên pin "
               "phải được tháo ra nếu nó được đưa vào một khu vực nguy hiểm, "
               "trừ khi đồng hồ vạn năng đó được cung cấp một khái niệm bảo "
               "vệ phù hợp với khu vực nguy hiểm đang xét)."))

    # 21.3.1 Necessary testing.
    b.append(h4("21.3.1 Thử nghiệm cần thiết", "21.3.1 Necessary testing"))
    b.append(p("Khi cần thiết phải thử nghiệm trong một khu vực nguy hiểm, "
               "hoặc trên các lắp đặt dẫn vào các khu vực như vậy, thì ở mức "
               "tối đa có thể chỉ nên giới hạn ở những việc sau:"))
    b.append(p("1. Giám sát điện áp và dòng điện bằng thiết bị thử nghiệm "
               "không tự cấp nguồn."))
    b.append(p("2. Đo điện trở cách điện."))
    b.append(p("3. Đo trở kháng vòng tiếp đất và điện trở của các mối nối đến "
               "hệ thống đẳng thế (liên kết)." ))
    b.append(p("4. Đo điện trở của Điện cực tiếp đất."))
    b.append(note("<b>Lưu ý về thứ tự đọc và chữ hoa.</b> Lớp văn bản OCR xếp "
                  "dòng tiếp nối của mục 3 (\"...đến hệ thống đẳng thế "
                  "(liên kết).\") sau mục 4; ảnh trang in cho thấy mục 3 "
                  "hoàn chỉnh trước mục 4. Mục 4 in \"Earth Electrode\" với "
                  "chữ E hoa; bản tiếng Anh giữ nguyên chữ hoa đó. Tiêu đề "
                  "tiểu mục in là \"21.3.1\", không phải \"2 1.3.1\" như OCR."))

    # Italic subhead - Voltage and current monitoring.
    b.append(p("<i>Giám sát điện áp và dòng điện</i>"))
    b.append(p("Việc đo các thông số này nên thực hiện tốt nhất trên các mạch "
               "ở khu vực không nguy hiểm. Nếu bắt buộc phải đo trong khu vực "
               "nguy hiểm, các dụng cụ dùng để đo các thông số này không được "
               "có nguồn cấp riêng nếu chúng được dùng trong khu vực nguy "
               "hiểm, điều này thường giới hạn chúng ở các dụng cụ kiểu "
               "galvanômet."))
    b.append(p("Tình huống lý tưởng là một tình huống trong đó tất cả các khu "
               "vực nguy hiểm bị ảnh hưởng bởi một phép thử cụ thể có thể "
               "được chứng minh bằng thử nghiệm là không có bầu khí quyển nổ "
               "trong suốt thời gian thử, và một giấy chứng nhận đã được cấp "
               "xác nhận điều đó bởi nhân viên kiểm soát nhà máy phù hợp, "
               "hoặc nếu có thể tiến hành thử nghiệm cần thiết trước khi đưa "
               "vật liệu dễ cháy vào nhà máy. Trong những trường hợp đó, việc "
               "thử nghiệm có thể được tiến hành như đối với bất kỳ lắp đặt "
               "công nghiệp nào khác, miễn là phép thử không làm hỏng lắp đặt "
               "(trong trường hợp lắp đặt an toàn nội tại hoặc không gây "
               "cháy, thử nghiệm điện áp hoặc dòng điện cao có thể làm hỏng "
               "các linh kiện an toàn mà điều này không thể hiện rõ trong vận "
               "hành). Ngay cả trong những trường hợp đó, vẫn cần thận trọng "
               "nếu bất kỳ dụng cụ thử nào tự cấp nguồn, vì chúng không được "
               "vận chuyển đến địa điểm thử nghiệm đi qua những vị trí khác "
               "mà giấy chứng nhận xác nhận bầu khí quyển không nổ không áp "
               "dụng, trừ khi pin đã được tháo ra hoặc có thể chứng minh là "
               "chúng được bảo vệ phù hợp."))
    b.append(p("Khi không thể xác nhận bầu khí quyển không nổ, các phép thử "
               "phải có thời gian ngắn nhất có thể và được tiến hành như sau:"))

    # Italic subhead - Non-hazardous area tests.
    b.append(p("<i>Các phép thử ở khu vực không nguy hiểm</i>"))
    b.append(p("1. Lắp đặt phải hoàn toàn phù hợp với chứng nhận/phê duyệt "
               "của nó trong khu vực nguy hiểm, ở chỗ tất cả các nắp che phải "
               "được lắp đúng cách và các yếu tố khác của khái niệm bảo vệ "
               "trong lắp đặt thực tế phải đang hoạt động."))
    b.append(p("2. Sau đó phải thực hiện phép đo trên mạch ở khu vực không "
               "nguy hiểm bằng cách đặt đồng hồ thử vào các dây cấp hoặc nối "
               "qua chúng theo yêu cầu. Dụng cụ thử có thể tự cấp nguồn đối "
               "với hoạt động của chính nó, nhưng không được có khả năng cấp "
               "điện áp hoặc dòng điện đáng kể cho mạch đang được thử. Trong "
               "những trường hợp này, việc cô lập chỉ cần thiết để bảo vệ "
               "chống điện giật."))

    # Italic subhead - Hazardous area testing.
    b.append(p("<i>Thử nghiệm trong khu vực nguy hiểm</i>"))
    b.append(p("1. Cần phải mang dụng cụ thử vào một khu vực nguy hiểm và do "
               "đó nó phải không tự cấp nguồn hoặc được bảo vệ phù hợp bằng "
               "một khái niệm bảo vệ thích hợp cho khu vực nguy hiểm mà nó "
               "được mang vào."))
    b.append(p("2. Sau đó phải cô lập lắp đặt đang được thử và kết nối chắc "
               "chắn đồng hồ thử với các điểm thử (không được dùng đầu dò thử "
               "chỉ ép lên điểm thử). Sau đó phải đưa lắp đặt trở lại, ở mức "
               "tối đa có thể, về tình trạng bình thường (thay nắp che nếu có "
               "thể, v.v.) và cấp điện lại để thực hiện phép đo."))
    b.append(p("3. Sau đó phải cắt điện lắp đặt trước khi tháo các dây dẫn "
               "thử."))
    b.append(p("4. Phải cẩn thận đảm bảo rằng mọi điện tích tụ được phóng hết "
               "trước khi nối hoặc tháo thiết bị thử (một số thiết bị thử "
               "chuyên dụng có một tiếp điểm phóng điện đặc biệt bên trong, "
               "nằm trong vỏ chống nổ để cho phép phóng điện tích an toàn)."))
    b.append(note("<b>Lưu ý sửa OCR theo ảnh trang in.</b> Các trang in "
                  "611–612 ghi \"significant\" (OCR: \"sigruficant\"), "
                  "\"611\" (OCR: \"6 1 1\") và \"Electrical installations in "
                  "hazardous areas\" (OCR: \"Electrkal...\"). Bản dịch dùng "
                  "các dạng in đúng."))

    # Italic subhead - Insulation resistance and conductivity testing.
    b.append(p("<i>Thử nghiệm điện trở cách điện và độ dẫn điện</i>"))
    b.append(p("Thử nghiệm điện trở cách điện và độ dẫn điện thường dùng "
               "thiết bị thử điện áp cao hoặc dòng điện cao để phá vỡ bất kỳ "
               "lớp cách điện nào đang hỏng hoặc phá hủy các mối nối dây "
               "mảnh duy trì độ dẫn điện, và từ đó nhận ra các hỏng hóc mà "
               "các thiết bị thử điện áp thấp hoặc dòng điện thấp như ôm kế "
               "thông thường không dễ nhận ra. Tuy nhiên, có khả năng phát "
               "sinh tia lửa gây cháy do việc sử dụng điện áp cao hoặc dòng "
               "điện cao."))
    b.append(p("Dù không thể loại bỏ hoàn toàn vấn đề này, quy trình sau sẽ "
               "giảm thiểu rủi ro, và phải nhớ rằng dụng cụ thử có khả năng "
               "công suất thấp hơn nhiều so với mạch đang được thử, và việc "
               "sử dụng nó có khả năng có lợi khi so với việc để mạch cho "
               "đến khi xảy ra sự cố hỏng hóc thực tế. Quy trình sau được "
               "thiết kế để hạn chế tác động bất lợi của loại thử nghiệm này."))
    b.append(p("Như với phép đo điện áp và dòng điện, cách tiếp cận đầu tiên "
               "là xác nhận bằng một phép thử chính thức và giấy chứng nhận "
               "rằng không có bầu khí quyển nổ trong bất kỳ khu vực nguy "
               "hiểm nào bị ảnh hưởng bởi phép thử tại thời điểm thử nghiệm. "
               "Trên một nhà máy mới, điều này tương đối dễ dàng nếu các "
               "phép thử được tiến hành trước khi đưa bất kỳ vật liệu dễ "
               "cháy nào vào nhà máy hoặc công trường, nhưng khó khăn hơn "
               "sau đó, đặc biệt vì loại thử nghiệm này có thể tương tác với "
               "các lắp đặt khác ngoài lắp đặt đang được thử."))
    b.append(p("Ngoài ra, việc vận chuyển thiết bị thử rất khó khăn nếu nó đi "
               "qua các khu vực không được giấy chứng nhận thử nghiệm bao "
               "phủ và thiết bị cần được cắt điện trong quá trình vận chuyển "
               "đó bằng cách tháo pin, v.v."))
    b.append(p("Các quy trình thử nghiệm nên dựa trên thiết bị thử điện áp "
               "thấp ở mức tối đa có thể, và để đạt được điều đó, cách tiếp "
               "cận thử nghiệm phải như sau:"))
    b.append(p("1. Phép thử ban đầu về điện trở cách điện hoặc độ dẫn điện "
               "phải được thực hiện bằng thiết bị thử điện áp cao hoặc dòng "
               "điện cao, và được ghi lại."))
    b.append(p("2. Đồng thời, điện trở cách điện hoặc độ dẫn điện phải được "
               "đo bằng dụng cụ thử điện áp thấp và được ghi lại cùng với "
               "giá trị điện áp cao hoặc dòng điện cao."))
    b.append(p("3. Việc thử nghiệm điện trở cách điện và độ dẫn điện định kỳ "
               "phải được thực hiện bằng cùng một thiết bị thử điện áp thấp, "
               "và kết quả phải được so sánh với kết quả thử ban đầu bằng "
               "cùng một thiết bị."))
    b.append(p("4. Chỉ khi nào việc so sánh kết quả cho thấy những khác biệt "
               "biểu thị các thay đổi thì mới nên lặp lại phép thử điện áp "
               "cao hoặc dòng điện cao."))
    b.append(p("Việc thử nghiệm nên được thực hiện ở mức tối đa có thể từ một "
               "khu vực không nguy hiểm và quy trình thử nghiệm thực tế phải "
               "như sau:"))
    b.append(p("1. Khi thử nghiệm từ một khu vực không nguy hiểm, các quy "
               "trình áp dụng phải giống như các quy trình đã áp dụng cho "
               "phép đo điện áp và dòng điện, nhưng trong trường hợp này "
               "không được thực hiện các phép thử như vậy trên các lắp đặt "
               "an toàn nội tại, trừ khi một đánh giá riêng lẻ đã chỉ ra "
               "rằng không có hư hại nào cho các linh kiện an toàn."))
    b.append(p("2. Khi thử nghiệm từ một khu vực nguy hiểm, các quy trình "
               "phải là những quy trình đã áp dụng cho phép đo điện áp và "
               "dòng điện, và không được thực hiện các phép thử điện áp cao "
               "hoặc dòng điện cao trên các lắp đặt an toàn nội tại, trừ khi "
               "một đánh giá riêng lẻ đã chỉ ra rằng không có hư hại nào xảy "
               "ra."))
    b.append(p("Bất kỳ thử nghiệm nào cũng chỉ được thực hiện, như đã nêu "
               "trước đó, khi kiểm tra thực tế không đưa được mức tin cậy "
               "yêu cầu, và khi được thực hiện thì phải được sắp xếp phối "
               "hợp với kiểm tra thực tế, sử dụng cùng một quy trình lấy mẫu "
               "để giảm thiểu lượng thử nghiệm được thực hiện."))
    b.append(p("Thông tin chi tiết hơn về các quy trình thử nghiệm được nêu "
               "trong BS 5345¹."))
    b.append(note("<b>Lưu ý về chỉ dẫn tiêu chuẩn.</b> Ảnh trang 612 in "
                  "\"BS 5345¹.\" với số 1 ở dạng chỉ số trên ngay sau 5345, "
                  "rồi đến dấu chấm; lớp OCR đọc là \"BS 5345l.\" (chữ l "
                  "thường). Chỉ số trên 1 được giữ nguyên như bản in."))

    # 21.4 Maintenance of explosion protected apparatus (opening).
    b.append(h3("21.4 Bảo trì thiết bị được bảo vệ chống nổ",
                "21.4 Maintenance of explosion protected apparatus"))
    b.append(p("Có rất nhiều khả năng tạo ra nguy hiểm khi thực hiện bảo trì "
               "thiết bị được bảo vệ chống nổ, vì những thay đổi đơn giản, "
               "chẳng hạn như thay một gioăng hoặc một linh kiện, có thể phá "
               "hủy khái niệm bảo vệ áp dụng cho một hạng mục thiết bị, và "
               "do đó bảo trì phải được thực hiện với sự cẩn trọng cực kỳ."))
    b.append(p("Một phương thức xử lý thiết bị có thể sửa chữa là gửi lại cho "
               "nhà sản xuất, người sẽ có tất cả tài liệu cần thiết và thiết "
               "bị thử cần thiết để thực hiện việc sửa chữa, chứng minh rằng "
               "thiết bị đã sửa chữa phù hợp với yêu cầu của chứng "
               "nhận/phê duyệt của nó và đưa ra bảo đảm về điều đó mà thường "
               "có thể tin cậy được. Tuy nhiên, điều này không phải lúc nào "
               "cũng khả thi hoặc được ưu tiên vì nhiều lý do khác nhau, và "
               "chủ sở hữu thiết bị hoặc người sửa chữa theo hợp đồng phụ "
               "thường được coi là phù hợp hơn. Nếu chọn lựa chọn này thì "
               "người sửa chữa phải có tất cả tài liệu cần thiết để xác định "
               "thiết bị (thường được xác định trong các phụ lục của tài "
               "liệu chứng nhận/phê duyệt), mà thường bao gồm:"))
    b.append(note("<b>Lưu ý về lỗi in.</b> Câu in \"If this option chosen\" "
                  "thiếu chữ \"is\" sau \"option\"; bản tiếng Anh giữ nguyên "
                  "cách in, còn bản tiếng Việt dịch theo nghĩa đúng."))
    b.append(p("1. Bản mô tả kỹ thuật."))
    b.append(p("2. Một bộ bản vẽ chế tạo đầy đủ như đã quy định trong Chứng "
               "nhận/Phê duyệt."))
    b.append(p("3. Mọi hướng dẫn tháo lắp/lắp ráp cần thiết."))
    b.append(p("4. Chi tiết về mọi khuyến nghị của nhà sản xuất về sửa "
               "chữa/đại tu thiết bị"))
    b.append(p("5. Bất kỳ thông tin liên quan khác như xếp hạng IP và mọi "
               "điều kiện sử dụng đặc biệt có thể ảnh hưởng đến cách tiếp "
               "cận bảo trì."))
    b.append(note("<b>Lưu ý về thứ tự và dấu câu.</b> Lớp OCR xếp sai các "
                  "mảnh dòng tiếp nối của mục 2–5; ảnh trang in đặt "
                  "\"cate/Approval.\" vào mục 2, \"haul of the apparatus\" "
                  "vào mục 4 và \"tions of use...\" vào mục 5, theo đúng thứ "
                  "tự in. Mục 4 không có dấu chấm cuối; mục 5 in \"IP "
                  "rating\"."))
    # Sentence continues on PDF p. 634 (module D).
    b.append(p("Người sửa chữa theo hợp đồng phụ cũng phải có tất cả thiết bị "
               "thử cần thiết để chứng minh sự phù hợp của thiết bị với các"))

    return "".join(b)


def body_en():
    b = []

    # Printed p. 609 (PDF p. 630) - closing documentation records.
    b.append(p("Second, A system of recording that each inspection on each "
               "part of each installation should be produced so that the "
               "inspector can easily record the inspection. It is possibly "
               "advantageous if only inspections where no faults are found be "
               "so recorded, and faults separately recorded. This record "
               "cannot then be completed until all faults have been rectified "
               "and a successful subsequent inspection recorded."))
    b.append(p("Third, After the records are complete there should be a "
               "procedure which relates all inspection sheets to individual "
               "installations, so that it can be shown that all installations "
               "have been fully inspected and faults rectified."))
    b.append(note("<b>List-connector note.</b> The print capitalises "
                  "\"Second,\" and \"Third,\" after the comma; these items "
                  "continue the documentation list from printed p. 608. The "
                  "capitalisation is retained in the English text here."))

    # 21.3 Testing.
    b.append(h3("21.3 Testing", "21.3 Testing"))
    b.append(p("Electrical testing of installations is a problem in "
               "installations in explosive atmospheres as not only can "
               "measuring instruments designed to measure such things as "
               "voltage and current cause sparking by their application, but "
               "more sophisticated measuring instruments (such as meggers) "
               "introduce their own power supplies into the installation thus "
               "causing further potential danger. For this reason electrical "
               "testing should not be carried out on any installation which "
               "is within or enters a hazardous area where physical "
               "examination can reliably confirm the freedom from fault of an "
               "item. Even electrical test apparatus which can be shown not "
               "to be ignition capable (such as a current-limited megger) can, "
               "when connected to an installation, become ignition capable "
               "due to such things as cable inductance, capacitance etc."))
    b.append(p("In respect of test equipment, the general approach must be "
               "that applied to portable apparatus. No item of test apparatus "
               "should be taken into any hazardous area unless it is not self "
               "powered or, where it is self powered, it is provided with a "
               "protection concept appropriate to the hazardous area in "
               "question, or its power source is removed (i.e., a normal test "
               "multimeter has a battery which should be removed if it is to "
               "be taken into a hazardous area unless the multimeter is "
               "provided with a protection concept appropriate to the "
               "hazardous area in question)."))

    # 21.3.1 Necessary testing.
    b.append(h4("21.3.1 Necessary testing", "21.3.1 Necessary testing"))
    b.append(p("Where testing is necessary in a hazardous area, or on "
               "installations accessing such areas, it should as far as "
               "possible be limited to the following:"))
    b.append(p("1. Monitoring of voltages and currents using non-powered "
               "test apparatus."))
    b.append(p("2. Measurement of insulation resistance."))
    b.append(p("3. Measurement of earth loop impedance and the resistance of "
               "connections to the potential equalization (bonding) system."))
    b.append(p("4. Earth Electrode resistance measurement."))
    b.append(note("<b>Reading-order and capitalisation note.</b> The OCR text "
                  "layer places the continuation line of item 3 (\"...to the "
                  "potential equalization (bonding) system.\") after item 4; "
                  "the printed image shows item 3 complete before item 4. "
                  "Item 4 prints \"Earth Electrode\" with a capital E, "
                  "retained here as printed. The printed subsection heading "
                  "is \"21.3.1\", not the OCR \"2 1.3.1\"."))

    # Italic subhead - Voltage and current monitoring.
    b.append(p("<i>Voltage and current monitoring</i>"))
    b.append(p("The measurement of these parameters should preferably be "
               "carried out on the circuits in the non-hazardous areas. If "
               "hazardous area measurement is necessary, the instruments used "
               "for measuring these parameters should not have their own "
               "source of power if they are to be used in a hazardous area, "
               "which will often limit them to galvanometer type instruments."))
    b.append(p("The ideal situation is one in which all of the hazardous "
               "areas affected by a particular test can be shown by test to "
               "be free of explosive atmosphere for the duration of the test, "
               "and a certificate has been issued to confirm this by the "
               "appropriate plant control personnel or where the necessary "
               "testing can be carried out before flammable materials are "
               "brought on to the plant. In such circumstances testing may be "
               "as for any other industrial installation, provided the test "
               "will not damage the installation (in the case of intrinsically "
               "safe or non-incendive installations, high voltage or current "
               "testing could damage safety components which would not be "
               "apparent in operation). Even in these circumstances it is "
               "necessary to exercise care if any test instruments are self "
               "powered as they should not be transported to the testing site "
               "via other locations to which the certificate to confirm a "
               "non-explosive atmosphere does not apply, unless their "
               "batteries have been removed or they can be shown to be "
               "suitably protected."))
    b.append(p("Where it is not possible to confirm a non-explosive atmosphere "
               "the tests should be of as short a duration as possible and be "
               "carried out as follows:"))

    # Italic subhead - Non-hazardous area tests.
    b.append(p("<i>Non-hazardous area tests</i>"))
    b.append(p("1. The installation should be fully in accordance with its "
               "certification/approval in the hazardous area, in that all "
               "covers should be properly fitted and other protection concept "
               "elements of the physical installation in operation."))
    b.append(p("2. The measurement should then be made on the circuit in the "
               "non-hazardous area by applying the test meter in the supply "
               "lines or across them as required. The test instrument may be "
               "self powered insofar as its own operation is concerned, but "
               "should not be able to supply significant voltage or current "
               "to the circuit being tested. Isolation is only necessary to "
               "protect against electric shock in these circumstances."))

    # Italic subhead - Hazardous area testing.
    b.append(p("<i>Hazardous area testing</i>"))
    b.append(p("1. It is necessary to take the test instrument into a "
               "hazardous area and it must therefore be non-self powered or "
               "be suitably protected by a protection concept suitable for "
               "the hazardous area into which it is taken."))
    b.append(p("2. The installation being tested should then be isolated and "
               "the test meter firmly connected to the test points (the use "
               "of test probes, which are merely pressed on to the test "
               "point, is not acceptable). The installation should then be "
               "returned, as far as is possible, to its normal condition "
               "(covers replaced if possible, etc.) and re-energized to allow "
               "the measurement."))
    b.append(p("3. The installation should then be de-energized before removal "
               "of the test leads."))
    b.append(p("4. Care should be taken to ensure that any stored charge is "
               "allowed to dissipate before connection or disconnection of "
               "the test apparatus (some specialist test apparatus has a "
               "special discharge contact inside it which is in a flameproof "
               "enclosure to permit safe dissipation of charge)."))
    b.append(note("<b>OCR-over-image note.</b> The printed pages read "
                  "\"significant\" (OCR \"sigruficant\"), \"611\" (OCR \"6 1 "
                  "1\") and \"Electrical installations in hazardous areas\" "
                  "(OCR \"Electrkal...\"). The printed forms are used here."))

    # Italic subhead - Insulation resistance and conductivity testing.
    b.append(p("<i>Insulation resistance and conductivity testing</i>"))
    b.append(p("Insulation resistance and conductivity testing usually uses a "
               "high voltage or high current tester in order to break down "
               "any insulation which is failing or to destroy fine wire "
               "connections maintaining conductivity, and thus recognizes "
               "failures not so readily recognized by low voltage or low "
               "current testers, such as normal ohmmeters. However, there is "
               "the possibility of incendive sparking produced by the use of "
               "high voltage or high current."))
    b.append(p("While this problem cannot be totally removed, the following "
               "procedure will minimize the risk and it has to be remembered "
               "that the test instrument is of much lower power capability "
               "than the circuit being tested, and its use is likely to be "
               "beneficial when set against the leaving of the circuit until "
               "actual breakdown or failure takes place. The following "
               "procedure is designed to limit the adverse effect of such "
               "testing."))
    b.append(p("As with voltage and current measurement, the first approach "
               "is to confirm by formal test and certification that no "
               "explosive atmosphere exists in any hazardous area affected "
               "by the test at the time of testing. On new plant this is "
               "relatively easy if the tests are conducted before any "
               "flammable materials are brought on to the plant or site, but "
               "more difficult thereafter, particularly as this type of test "
               "may interact with installations other than that being tested."))
    b.append(p("Also, the transport of the test apparatus is difficult if it "
               "passes through areas not covered by the testing certification "
               "and the apparatus needs to be de-energized during such "
               "transport by the removal of batteries, etc."))
    b.append(p("Testing procedures should rely on low voltage test apparatus "
               "as far as possible and to this end the approach to testing "
               "should be as follows:"))
    b.append(p("1. Initial test of insulation resistance or conductivity "
               "should be made using a high voltage or high current tester, "
               "and recorded."))
    b.append(p("2. At the same time the insulation resistance or conductivity "
               "should be measured using a low voltage test instrument and "
               "recorded with the high voltage or high current figure."))
    b.append(p("3. Routine insulation resistance and conductivity testing "
               "should be carried out with the same low voltage testing "
               "device and the results compared with the initial test result "
               "using the same device."))
    b.append(p("4. Only where comparison of results shows differences which "
               "indicate changes should the high voltage or high current test "
               "be repeated."))
    b.append(p("Testing should be done as far as is possible from a "
               "non-hazardous area and the actual testing procedure should be "
               "as follows:"))
    b.append(p("1. When testing from a non-hazardous area, the procedures "
               "adopted should be as those adopted for voltage and current "
               "measurement, but in this case such tests should not be "
               "carried out on intrinsically safe installations unless an "
               "individual evaluation has shown that no damage to safety "
               "components would result."))
    b.append(p("2. When testing from a hazardous area, the procedures should "
               "be those adopted for voltage and current measurement, and "
               "high voltage or high current tests should not be carried out "
               "on intrinsically safe installations unless an individual "
               "evaluation has shown that no damage will occur."))
    b.append(p("Any testing should be, as previously stated, only carried out "
               "when physical inspection cannot give the required confidence, "
               "and when carried out should be arranged in conjunction with "
               "physical examination using the same sampling procedures to "
               "minimize the amount of testing carried out."))
    b.append(p("More detail on testing procedures is given in BS 5345¹."))
    b.append(note("<b>Standard-reference note.</b> The printed page gives "
                  "\"BS 5345¹.\" with a superscript 1 immediately after 5345 "
                  "and then a full stop; the OCR layer reads \"BS 5345l.\" "
                  "(lowercase l). The superscript 1 is retained as printed."))

    # 21.4 Maintenance of explosion protected apparatus (opening).
    b.append(h3("21.4 Maintenance of explosion protected apparatus",
                "21.4 Maintenance of explosion protected apparatus"))
    b.append(p("There is considerable scope for the creation of danger in "
               "carrying out maintenance of explosion protected apparatus as "
               "simple changes, such as the change of a gasket or a component, "
               "can destroy the protection concept applied to an item of "
               "apparatus, and maintenance should therefore be undertaken with "
               "extreme care."))
    b.append(p("One method of dealing with apparatus which can be repaired is "
               "to return it to the manufacturer who will have all the "
               "necessary documentation and necessary test equipment to carry "
               "out the repair, demonstrate that the repaired apparatus "
               "conforms to the requirements of its certificate/approval and "
               "give a guarantee to that effect which can usually be relied "
               "upon. This is not always possible or preferable, however, for "
               "a variety of reasons and the owner of the apparatus or a "
               "sub-contract repairer is often considered as more suitable. "
               "If this option chosen the repairer must have all the necessary "
               "documentation to define the apparatus (usually defined in the "
               "schedules to the certificate/approval document) which will "
               "typically include:"))
    b.append(note("<b>Printed-omission note.</b> The print reads \"If this "
                  "option chosen\", omitting \"is\" after \"option\"; the "
                  "English text keeps the printed form while the Vietnamese "
                  "follows the intended meaning."))
    b.append(p("1. The technical specification."))
    b.append(p("2. A full set of construction drawings as specified in the "
               "Certificate/Approval."))
    b.append(p("3. Any necessary dismantling/assembly instructions."))
    b.append(p("4. Details of any recommendations from the manufacturer on "
               "repair/overhaul of the apparatus"))
    b.append(p("5. Any other relevant information such as IP rating and any "
               "special conditions of use which could affect the approach to "
               "maintenance."))
    b.append(note("<b>Order and punctuation note.</b> The OCR layer misplaces "
                  "the wrapped fragments of items 2–5; the printed image "
                  "attaches \"cate/Approval.\" to item 2, \"haul of the "
                  "apparatus\" to item 4 and \"tions of use...\" to item 5, in "
                  "the printed order. Item 4 has no final full stop, unlike "
                  "the other items; item 5 prints \"IP rating\"."))
    # Sentence continues on PDF p. 634 (module D).
    b.append(p("The sub-contract repairer must also have all of the test "
               "equipment necessary to demonstrate compliance of the "
               "apparatus with its"))

    return "".join(b)
