# -*- coding: utf-8 -*-
"""McMillan Ch.21, module B: printed pp. 604-608 (PDF pp. 625-629).

Continuation of the 21.2.1 oil-immersed / powder-filled initial-inspection
list through 21.2.6 Inspection procedures. No figures, tables or equations.
"""
from mcmillan_common import h3, h4, p, note


def body_vi():
    b = []

    # --- continuation of 21.2.1 initial inspection: oil / powder -----------
    b.append(p("<i>Thiết bị ngâm dầu và nhồi bột</i>"))
    b.append(p("1. Các gioăng dầu và nắp giữ bột còn trong tình trạng tốt. "
               "Đây là một kiểm tra thực tế về các sắp xếp làm kín giữ bột hoặc "
               "dầu, có thể cần hoặc không cần tháo nắp, nhưng nếu có tháo và các "
               "dẫn điện bị hở ra, thì cần cô lập trước."))
    b.append(p("2. Không có sự rò rỉ dầu hoặc bột. Trường hợp dầu, có thể xác "
               "nhận bằng quan sát kính nhìn mức, nhưng trường hợp nhồi bột, phải "
               "tìm dấu vết của vật liệu nhồi bột, ở bên ngoài thiết bị hoặc ở "
               "bên trong các phần của thiết bị nằm ngoài vùng chứa bột. Nếu, "
               "trong trường hợp sau, các dẫn điện bị hở ra thì cần cô lập."))
    b.append(p("Kiểm tra ban đầu cũng nên được thực hiện bất cứ khi nào các lắp "
               "đặt được cải tạo hoặc sửa chữa, hoặc khi phân loại các vùng nguy "
               "hiểm hoặc các nhóm con của khí, hơi hoặc sương thay đổi, hoặc "
               "nhiệt độ bắt cháy của khí, hơi, sương hoặc bụi thay đổi. Việc "
               "kiểm tra ban đầu trong trường hợp đó chỉ giới hạn ở mức cần "
               "thiết để đảm bảo rằng sự thay đổi hoặc sửa chữa không ảnh hưởng "
               "bất lợi đến an toàn."))
    b.append(note("<b>Ghi chú về ngữ pháp trong bản in.</b> Nguyên bản viết "
                  "'in such circumstance' (số ít), dù trước đó liệt kê nhiều "
                  "trường hợp; giữ nguyên theo bản in."))

    # --- 21.2.2 ------------------------------------------------------------
    b.append(h4("21.2.2 Kiểm tra sau khi sửa chữa thiết bị",
                "21.2.2 Inspection after apparatus repair"))
    b.append(p("Thiết bị đã sửa chữa và việc lắp đặt của nó nên được kiểm tra "
               "đầy đủ đối với các bản vẽ chế tạo hoặc lắp đặt thích hợp để "
               "đảm bảo rằng việc sửa chữa không làm thay đổi thiết bị theo cách "
               "vi phạm chứng nhận/phê duyệt của thiết bị, và việc lắp đặt lại "
               "không làm thay đổi hệ thống lắp đặt theo cách vi phạm các yêu "
               "cầu lắp đặt của hệ thống đó."))

    # --- 21.2.3 ------------------------------------------------------------
    b.append(h4("21.2.3 Kiểm tra sau thay đổi phân loại vùng, nhóm con hoặc "
                "phân loại nhiệt độ bề mặt",
                "21.2.3 Inspection after change in area classification, "
                "sub-group or surface temperature classification"))
    b.append(p("Kiểm tra nên đảm bảo rằng các lắp đặt vẫn còn phù hợp. Khái "
               "niệm bảo vệ của thiết bị, nhóm con của nó (nếu có), và phân "
               "loại nhiệt độ bề mặt hoặc nhiệt độ bề mặt tối đa công bố của nó "
               "nên được kiểm tra để xem chúng có còn phù hợp hay không."))

    # --- 21.2.4 ------------------------------------------------------------
    b.append(h4("21.2.4 Kiểm tra định kỳ", "21.2.4 Routine inspection"))
    b.append(p("Kiểm tra định kỳ nhằm xác định sự suy giảm của các lắp đặt do "
               "điều kiện môi trường và vận hành cũng như các cải tạo trái phép "
               "(các cải tạo được phép tự động kích hoạt kiểm tra ban đầu các "
               "phần bị ảnh hưởng của toàn bộ hệ thống lắp đặt). Tần suất kiểm "
               "tra sẽ thay đổi từ công trường này đến công trường khác tùy theo "
               "tần suất thay đổi tại công trường đó, mức độ kiểm soát bảo trì "
               "và cải tạo được áp dụng và mức độ nghiêm trọng của môi trường."))
    b.append(p("Các loại suy giảm cần tìm trong khi kiểm tra định kỳ bao gồm "
               "những điều sau:"))
    b.append(note("<b>Ghi chú về ngữ pháp trong bản in.</b> Nguyên bản viết "
                  "'inspection includes' (ngôi số ít) với chủ ngữ số nhiều; "
                  "giữ nguyên theo bản in."))

    # deterioration list 1-11
    b.append(p("1. Suy giảm của vỏ bọc, các chi tiết bắt giữ và đầu vào cáp do "
               "ăn mòn."))
    b.append(p("2. Sự tích tụ quá mức bụi và bẩn, đặc biệt ở bên ngoài vỏ bọc "
               "và trên máng cáp, v.v. vì những nơi này có thể chứa chất lỏng "
               "ăn mòn và dung môi."))
    b.append(p("3. Hư hỏng vật lý của vỏ bọc và của cáp hoặc ống dẫn."))
    b.append(p("4. Các chi tiết bắt giữ vỏ bọc, đầu nối cáp, nút bịt, v.v. bị "
               "lỏng, và các gioăng bị hư hỏng hoặc suy giảm có thể làm giảm "
               "khả năng bảo vệ chống lại môi trường của hệ thống lắp đặt."))
    b.append(p("5. Rung động quá mức tại điểm lắp đặt có thể gây suy giảm các "
               "mối nối, v.v."))
    b.append(p("6. Tình trạng của vòng bi có thể gây cọ xát và quá nhiệt."))
    b.append(p("7. Rò rỉ dầu hoặc bột từ thiết bị được bảo vệ bằng cách này, "
               "cho thấy sự bảo vệ đang suy giảm."))
    b.append(p("8. Rò rỉ dầu từ thiết bị có các bộ phận chuyển động."))
    b.append(p("9. Hoạt động sai của rơ le và các thiết bị bảo vệ được dùng để "
               "bảo đảm an toàn."))
    b.append(p("10. Các mối nối điện bị lỏng, đặc biệt là các mối nối với hệ "
               "thống liên kết equipotential."))
    b.append(p("11. Các thay đổi trái phép, chẳng hạn như thay đổi giá trị cầu "
               "chì hoặc bóng đèn."))
    b.append(note("<b>Ghi chú về chính tả trong bản in.</b> Hạng mục 10 in "
                  "'eqipotential bonding system' (thiếu chữ 'u'); bản dịch dùng "
                  "'equipotential' theo nghĩa đúng, còn bản tiếng Anh giữ nguyên "
                  "chính tả in."))
    b.append(note("<b>Ghi chú về thứ tự của lớp văn bản.</b> Trong văn bản trích "
                  "xuất, phần cuối của các hạng mục 7, 9 và 10 bị đẩy xuống sau "
                  "hạng mục 11; ảnh trang in đặt mỗi phần cuối về đúng hạng "
                  "mục của nó."))

    b.append(p("Nên kiểm tra lần đầu tiên đối với một hệ thống lắp đặt mới "
               "trong vòng sáu tháng sau khi đưa vào vận hành, và sau đó giảm "
               "tần suất dựa trên bản chất và số lượng lỗi được phát hiện. Dưới "
               "đây được đề xuất làm tiêu chí:"))
    b.append(p("1. Nếu các lỗi phát hiện được trong khi kiểm tra các lắp đặt ở "
               "Vùng 1, 21, 2 và 22 vượt quá 0.1 phần trăm số hạng mục được "
               "kiểm tra riêng lẻ thì tần suất kiểm tra là quá thấp và nên "
               "tăng lên."))
    b.append(p("2. Nếu hơn 0.01 phần trăm tổng số lỗi phát hiện được trong các "
               "cuộc kiểm tra ở Vùng 1, 21, 2 và 22 làm cho thiết bị có khả năng "
               "gây cháy ngay lập tức và cho phép khí quyển nổ tiếp cận dễ dàng "
               "(ví dụ, vỡ thay vì nứt một cửa sổ trên vỏ bọc mà trong đó thiết "
               "bị thường phát tia lửa hoặc nóng, hoặc các đầu nối lỏng và phát "
               "tia lửa) thì tần suất kiểm tra là quá thấp và nên tăng lên."))
    b.append(p("3. Nếu mức lỗi ở Vùng 1, 21, 2 và 22 vẫn cao hơn 0.1 phần trăm "
               "tổng số lỗi và 0.01 phần trăm số lỗi làm cho hệ thống lắp đặt có "
               "khả năng gây cháy ngay lập tức, ngay cả khi kiểm tra định kỳ được "
               "thực hiện sáu tháng một lần, thì cần cải tạo hệ thống lắp đặt để "
               "khắc phục vấn đề này."))
    b.append(p("4. Việc kiểm tra các lắp đặt ở Vùng 0 và 20 hoặc các hệ thống "
               "an toàn nội tại cuối cùng đi vào Vùng 0 hoặc 20 được yêu cầu "
               "phải cho thấy mức độ toàn vẹn cao hơn nhiều vì khí quyển nổ được "
               "giả định là luôn hiện diện. Mức lỗi có thể chấp nhận trong "
               "những trường hợp này nên cao hơn ít nhất hai bậc độ lớn đối với "
               "các lỗi chung (thấp hơn 0.001 phần trăm) và các lỗi làm cho hệ "
               "thống lắp đặt có khả năng gây cháy ngay lập tức là không được "
               "chấp nhận ở bất kỳ tần suất nào. Kiểm tra định kỳ nên được thực "
               "hiện sao cho xác định được các vấn đề trước khi chúng đạt đến "
               "giai đoạn đó."))
    b.append(p("5. Nếu tần suất kiểm tra định kỳ cuối cùng vượt quá sáu tháng, "
               "nên thực hiện kiểm tra trực quan (xem Mục 21.2.3) sáu tháng một "
               "lần."))
    b.append(p("6. Thời gian tối đa giữa các lần kiểm tra, ngay cả khi không "
               "phát hiện lỗi lặp đi lặp lại, không được vượt quá bốn năm."))
    b.append(note("<b>Ghi chú về cách diễn đạt trong bản in.</b> Tiêu chí 4 in "
                  "'at least two orders of magnitude higher ... (less than "
                  "0.001 per cent)'; cụm từ và giá trị được giữ nguyên dù có vẻ "
                  "mâu thuẫn."))
    b.append(note("<b>Ghi chú về tham chiếu chéo.</b> Tiêu chí 5 in "
                  "'(see Section 21.2.3)' trong khi kiểm tra trực quan thực chất "
                  "là 21.2.5; giữ nguyên số in."))

    b.append(p("Khi thực hiện kiểm tra định kỳ, hệ thống lắp đặt nên bị xáo "
               "trộn ít nhất có thể và kiểm tra nên, trong phạm vi có thể, được "
               "thực hiện từ bên ngoài. Điều này có khả năng thực hiện được "
               "nhiều hơn khi kinh nghiệm về các lắp đặt tăng lên so với giai "
               "đoạn ban đầu, và do đó có khả năng cần xáo trộn nhiều hơn trong "
               "thời gian đầu của một hệ thống lắp đặt so với sau khi đã có "
               "kinh nghiệm vận hành hệ thống đó, hoặc kinh nghiệm vận hành các "
               "hệ thống tương tự trong những môi trường tương tự. Nếu không thể "
               "chứng minh được điều đó, có thể hệ thống lắp đặt nên được thay "
               "đổi để tạo ra kết quả đó. Tình huống cần hướng tới là phần chính "
               "của tất cả các lần kiểm tra nên là bên ngoài, với chỉ kiểm tra "
               "bên trong theo mẫu, trong đó mẫu cần thiết để bảo đảm độ tin cậy "
               "không quá 10 phần trăm tổng số lắp đặt tại một công trường cụ "
               "thể."))
    b.append(p("Mẫu nên, đương nhiên, được chọn để bảo đảm rằng các vấn đề cụ "
               "thể đã xác định trước đó được bao phủ thỏa đáng và rằng các mẫu "
               "được dùng bao phủ tất cả các điều kiện địa phương và các loại "
               "lắp đặt trong phạm vi có thể."))
    b.append(p("Các cuộc kiểm tra định kỳ nói chung nên dựa trên các hạng mục "
               "đã xác định cho kiểm tra ban đầu như trong danh sách sau. Một "
               "mục tiêu nữa trong thiết kế kiểm tra nên là cố gắng, trong phạm "
               "vi có thể, bảo đảm rằng tất cả các lần kiểm tra bên trong được "
               "thực hiện trên cùng một mẫu thiết bị, giảm thiểu số hạng mục "
               "thiết bị phải bị xáo trộn. Danh sách kiểm tra định kỳ nên được "
               "chọn từ danh sách sau, tùy theo kinh nghiệm về hệ thống này "
               "hoặc các hệ thống tương tự:"))
    b.append(p("1. Tất cả các lắp đặt nên được kiểm tra bằng cách nhìn nhãn."))
    b.append(p("2. Chỉ cần kiểm tra trên một mẫu các lắp đặt và kiểm tra bằng "
               "nhãn."))
    b.append(p("3. Chỉ cần kiểm tra trên một mẫu các lắp đặt và kiểm tra bằng "
               "nhãn."))
    b.append(p("4. Chỉ cần kiểm tra trên một mẫu các lắp đặt và kiểm tra bằng "
               "nhãn."))
    b.append(p("5. Tất cả các phần của hệ thống lắp đặt nên được kiểm tra từ "
               "bên ngoài."))
    b.append(p("6. Chỉ cần kiểm tra theo mẫu."))
    b.append(p("7. Tất cả các phần của hệ thống lắp đặt nên được kiểm tra từ "
               "bên ngoài nhưng chỉ cần kiểm tra một mẫu từ bên trong."))
    b.append(p("8. Chỉ cần kiểm tra cả bên ngoài và bên trong trên một mẫu."))
    b.append(p("9. Chỉ cần kiểm tra theo mẫu."))
    b.append(p("10. Chỉ cần kiểm tra theo mẫu."))
    b.append(p("11. Tất cả các phần của hệ thống lắp đặt nên được kiểm tra từ "
               "bên ngoài."))
    b.append(p("12. Chỉ cần kiểm tra theo mẫu."))
    b.append(p("13. Tất cả các phần của hệ thống lắp đặt nên được kiểm tra từ "
               "bên ngoài."))
    b.append(p("14. Chỉ cần kiểm tra theo mẫu."))
    b.append(p("15. Tất cả các phần của hệ thống lắp đặt nên được kiểm tra từ "
               "bên ngoài."))
    b.append(p("16. Tất cả các phần của hệ thống lắp đặt nên được kiểm tra từ "
               "bên ngoài."))
    b.append(note("<b>Ghi chú về ngắt dòng.</b> Trong lớp văn bản, chữ 'sample.' "
                  "của hạng mục 8 nằm sau hạng mục 16; ảnh trang in đặt ngay "
                  "sau dòng đầu của hạng mục 8."))

    b.append(p("<i>Vỏ bọc chống cháy nổ</i>"))
    b.append(p("1. Tất cả các phần của hệ thống lắp đặt nên được kiểm tra từ "
               "bên ngoài."))
    b.append(p("2. Tất cả các phần của hệ thống lắp đặt nên được kiểm tra từ "
               "bên ngoài."))
    b.append(p("3. Chỉ cần kiểm tra theo mẫu."))
    b.append(p("4. Chỉ cần kiểm tra theo mẫu"))
    b.append(p("5. Chỉ cần kiểm tra theo mẫu."))
    b.append(p("<i>Các lắp đặt an toàn nội tại</i>"))
    b.append(p("1. Chỉ cần kiểm tra theo mẫu."))
    b.append(p("2. Chỉ cần kiểm tra theo mẫu."))
    b.append(p("3. Chỉ cần kiểm tra theo mẫu."))
    b.append(p("4. Chỉ cần kiểm tra theo mẫu."))
    b.append(p("<i>Vỏ bọc được cấp áp</i>"))
    b.append(p("1. Tất cả các phần của hệ thống lắp đặt nên được kiểm tra từ "
               "bên ngoài."))
    b.append(p("2. Tất cả các phần của hệ thống lắp đặt nên được kiểm tra từ "
               "bên ngoài."))
    b.append(p("3. Chỉ cần kiểm tra theo mẫu."))
    b.append(p("4. Tất cả các phần của hệ thống lắp đặt nên được kiểm tra từ "
               "bên ngoài"))
    b.append(p("<i>Thiết bị ngâm dầu và nhồi bột</i>"))
    b.append(p("1. Tất cả các phần của hệ thống lắp đặt nên được kiểm tra từ "
               "bên ngoài."))
    b.append(p("2. Tất cả các phần của hệ thống lắp đặt nên được kiểm tra từ "
               "bên ngoài. Chỉ cần kiểm tra bên trong theo mẫu."))
    b.append(note("<b>Ghi chú về dấu chấm câu trong bản in.</b> Hạng mục 4 của "
                  "mục 'Vỏ bọc chống cháy nổ' và hạng mục 4 của mục 'Vỏ bọc được "
                  "cấp áp' không có dấu chấm cuối; giữ nguyên theo bản in."))

    # --- 21.2.5 ------------------------------------------------------------
    b.append(h4("21.2.5 Kiểm tra trực quan", "21.2.5 Visual inspection"))
    b.append(p("Loại kiểm tra này chỉ cần thiết khi các cuộc kiểm tra định kỳ "
               "được thực hiện với khoảng cách trên sáu tháng và không liên "
               "quan đến việc mở vỏ bọc hoặc sử dụng bất kỳ dụng cụ nào. Chúng "
               "nên bao gồm tất cả những hạng mục của kiểm tra ban đầu có thể "
               "thực hiện mà không mở thiết bị và với việc sử dụng dụng cụ ở "
               "mức tối thiểu. Một lần nữa lấy danh sách các hạng mục dùng cho "
               "kiểm tra ban đầu, những điều sau đây là mức tối thiểu cho kiểm "
               "tra trực quan:"))
    b.append(p("1. Tất cả các lắp đặt được kiểm tra bằng nhãn."))
    b.append(p("10. Chỉ kiểm tra bên ngoài theo mẫu."))
    b.append(p("11. Tất cả các lắp đặt được kiểm tra."))
    b.append(p("12. Chỉ kiểm tra bên ngoài theo mẫu."))
    b.append(p("13. Tất cả các lắp đặt được kiểm tra."))
    b.append(p("15. Tất cả các lắp đặt được kiểm tra."))
    b.append(p("16. Tất cả các lắp đặt được kiểm tra."))
    b.append(note("<b>Ghi chú về số hạng mục trong bản in.</b> Danh sách kiểm tra "
                  "trực quan chỉ in các số 1, 10, 11, 12, 13, 15 và 16; các số "
                  "2 đến 9 và 14 không có trong bản in. Không đánh số lại."))
    b.append(p("<i>Vỏ bọc chống cháy nổ</i>"))
    b.append(p("1. Tất cả các lắp đặt được kiểm tra."))
    b.append(p("2. Tất cả các lắp đặt được kiểm tra."))
    b.append(p("<i>Các lắp đặt an toàn nội tại</i>"))
    b.append(p("4. Chỉ kiểm tra bên ngoài theo mẫu."))
    b.append(p("<i>Vỏ bọc được cấp áp</i>"))
    b.append(p("2. Tất cả các lắp đặt được kiểm tra."))
    b.append(p("<i>Thiết bị ngâm dầu và nhồi bột</i>"))
    b.append(p("1. Tất cả các lắp đặt được kiểm tra."))
    b.append(p("2. Tất cả các lắp đặt được kiểm tra từ bên ngoài."))

    # --- 21.2.6 ------------------------------------------------------------
    b.append(h4("21.2.6 Quy trình kiểm tra", "21.2.6 Inspection procedures"))
    b.append(p("Rõ ràng là kiểm tra từng hệ thống lắp đặt một thường không "
               "kinh tế vì các lắp đặt, đặc biệt là các lắp đặt an toàn nội tại, "
               "đi qua nhiều hơn một vị trí vật lý. Cách thích hợp là xác định "
               "tất cả các phần của tất cả các lắp đặt trong một vị trí cụ thể và "
               "kiểm tra chúng cùng nhau. Điều này đòi hỏi thông tin lắp đặt phải "
               "được chia lại theo vị trí, thay vì theo từng hệ thống lắp đặt "
               "điện riêng lẻ, và cần có một sắp xếp nào đó để bảo đảm rằng tất "
               "cả các phần của mỗi lắp đặt được xác định là đã được kiểm tra. "
               "Ngoài ra, báo cáo tích cực là cần thiết vì phải có khả năng "
               "chứng minh rằng tất cả các phần của một hệ thống lắp đặt đã được "
               "kiểm tra và được thấy là có lỗi hoặc đúng tình trạng. Báo cáo "
               "tiêu cực sẽ không xác định được việc kiểm tra các phần mà không "
               "phát hiện lỗi. Cơ sở của một hệ thống kiểm tra tốt là như sau."))
    b.append(note("<b>Ghi chú về sửa lỗi OCR.</b> Lớp văn bản đọc 'identdy all "
                  "parts'; ảnh trang in đọc 'identify all parts'. Bản dịch theo "
                  "ảnh trang in."))
    b.append(p("Thứ nhất, mỗi khu vực của một công trường cụ thể nên có các "
               "bảng chi tiết tất cả các phần của tất cả các lắp đặt điện trong "
               "khu vực cùng với các lần kiểm tra cần thiết trên chúng."))
    return "".join(b)


def body_en():
    b = []

    # --- continuation of 21.2.1 initial inspection: oil / powder -----------
    b.append(p("<i>Oil-immersed and powder-filled apparatus</i>"))
    b.append(p("1. The oil seals and powder retention covers are in good "
               "condition. This is a physical examination of the sealing "
               "arrangements which retain the powder or oil and may or may not "
               "involve removal of covers, but if it does and electrical "
               "conductors are exposed, then prior isolation is necessary."))
    b.append(p("2. There is no leakage of oil or powder. In the case of oil this "
               "can be ascertained by observation of the sight glass, but in the "
               "case of powder filling it is achieved by looking for signs of "
               "powder-filling material, either outside the apparatus or inside "
               "the parts of the apparatus outside the powder containment. If, "
               "in the latter case, electrical conductors are exposed then "
               "isolation is necessary."))
    b.append(p("Initial inspections should also be carried out whenever "
               "installations are modified or repaired, or when the "
               "classification of hazardous areas or the sub-groups of gases, "
               "vapours or mists changes, or the ignition temperature of gases, "
               "vapours, mists or dusts changes. The initial inspection in such "
               "circumstance is limited to that necessary to ensure that the "
               "change or repair does not adversely affect safety."))
    b.append(note("<b>Note on printed grammar.</b> The source reads 'in such "
                  "circumstance' (singular) although several circumstances are "
                  "listed; kept as printed."))

    # --- 21.2.2 ------------------------------------------------------------
    b.append(h4("21.2.2 Inspection after apparatus repair",
                "21.2.2 Inspection after apparatus repair"))
    b.append(p("The repaired apparatus and its installation should be fully "
               "inspected against the appropriate construction or installation "
               "drawings to ensure that the repair has not changed the apparatus "
               "in a way which contravenes its certification/approval, and its "
               "re-installation has not changed the installation in a way which "
               "contravenes its installation requirements."))

    # --- 21.2.3 ------------------------------------------------------------
    b.append(h4("21.2.3 Inspection after change in area classification, "
                "sub-group or surface temperature classification",
                "21.2.3 Inspection after change in area classification, "
                "sub-group or surface temperature classification"))
    b.append(p("Inspection should ensure that the installations are still "
               "appropriate. The protection concept of the apparatus, its "
               "sub-grouping (if any), and its surface temperature classification "
               "or declared maximum surface temperature should be checked to see "
               "they are still appropriate."))

    # --- 21.2.4 ------------------------------------------------------------
    b.append(h4("21.2.4 Routine inspection", "21.2.4 Routine inspection"))
    b.append(p("Routine inspections are intended to identify deterioration of "
               "installations due to environmental and operating conditions and "
               "unauthorized modifications (authorized modifications should "
               "automatically trigger an initial inspection of the affected "
               "parts of the overall installation). Their frequency will vary "
               "from site to site depending upon the frequency of changes at "
               "that site, the degree of maintenance and modification control "
               "exercised and the severity of the environment."))
    b.append(p("The types of deterioration which should be looked for during a "
               "routine inspection includes the following:"))
    b.append(note("<b>Note on printed grammar.</b> The lead-in prints "
                  "'inspection includes' with a plural subject; kept as printed."))

    # deterioration list 1-11
    b.append(p("1. Deterioration of enclosures, fixings and cable entries due "
               "to corrosion."))
    b.append(p("2. Undue accumulations of dust and dirt particularly on the "
               "outside of the enclosure and on cable trays, etc. as these could "
               "harbour corrosive liquids and solvents."))
    b.append(p("3. Physical damage to enclosures and cables or conduits."))
    b.append(p("4. Loose enclosure fixings, glands, stoppers, etc., and damaged "
               "or deteriorating gaskets which could reduce the protection "
               "against the environment by the installation."))
    b.append(p("5. Excessive vibration at the point of installation which could "
               "cause deterioration of connections, etc."))
    b.append(p("6. Condition of bearings which could cause rubbing and "
               "overheating."))
    b.append(p("7. Leakage of oil or powder from apparatus protected in this way "
               "which would indicate that the protection was deteriorating."))
    b.append(p("8. Leakage of oil from apparatus with moving parts."))
    b.append(p("9. Malfunction of relays and protective devices which are used "
               "to ensure safety."))
    b.append(p("10. Loose electrical connections particularly connections to the "
               "eqipotential bonding system."))
    b.append(p("11. Unauthorized changes, such as changes in fuse values or "
               "lamps."))
    b.append(note("<b>Note on printed spelling.</b> Item 10 prints 'eqipotential "
                  "bonding system' (missing 'u'); the printed form is kept here, "
                  "while the Vietnamese rendering uses the intended term "
                  "'equipotential'."))
    b.append(note("<b>Note on text-layer order.</b> In the extracted text the "
                  "tails of items 7, 9 and 10 appear after item 11; the page "
                  "image places each tail with its own item."))

    b.append(p("It is recommended that for a new installation the first routine "
               "inspection should be within six months of commissioning, and "
               "thereafter the frequency reduced on the basis of the nature and "
               "number of the faults found. The following is suggested as the "
               "criterion:"))
    b.append(p("1. If the faults found during inspection of installations in "
               "Zone 1, 21, 2 and 22 are in excess of 0.1 per cent of the total "
               "individual inspected items the inspection frequency is too low "
               "and should be increased."))
    b.append(p("2. If more than 0.01 per cent of the total faults found during "
               "inspections in Zone 1, 21, 2 and 22 render the apparatus "
               "immediately ignition capable and allow the explosive atmosphere "
               "ready access (e.g., breakage rather than cracking of a window in "
               "an enclosure in which normally sparking or hot apparatus is "
               "fitted, or loose and sparking terminations) then the inspection "
               "frequency is too low and should be increased."))
    b.append(p("3. If the fault level in Zone 1, 21, 2 and 22 remains above 0.1 "
               "per cent of all faults and 0.01 per cent of faults rendering the "
               "installation immediately ignition capable, even when a routine "
               "inspection is carried out every six months, then modification of "
               "the installation is necessary to overcome the problem."))
    b.append(p("4. Inspection of installations in Zone 0 and 20 or of "
               "intrinsically safe systems which ultimately enter Zone 0 or 20 "
               "are required to reveal a much higher level of integrity as the "
               "explosive atmosphere is assumed always to be present. The "
               "acceptable fault level in such cases should be at least two "
               "orders of magnitude higher for general faults (less than 0.001 "
               "per cent) and faults making the installation immediately "
               "ignition capable are not acceptable at any frequency. Routine "
               "inspection should be such as to identify problems before they "
               "reach this stage."))
    b.append(p("5. If the ultimate routine inspection frequency is in excess of "
               "six months, a visual inspection (see Section 21.2.3) should be "
               "undertaken every six months."))
    b.append(p("6. The maximum period between inspections, even when no faults "
               "are repeatedly found, must not exceed four years."))
    b.append(note("<b>Note on printed wording.</b> Criterion 4 prints 'at least "
                  "two orders of magnitude higher for general faults (less than "
                  "0.001 per cent)'; the wording and value are kept as printed."))
    b.append(note("<b>Note on cross-reference.</b> Criterion 5 prints '(see "
                  "Section 21.2.3)' although visual inspection is 21.2.5; the "
                  "printed number is retained."))

    b.append(p("In carrying out routine inspections the installation should be "
               "disturbed as little as possible, and the inspection should, as "
               "far as possible, be carried out externally. This is likely to "
               "be more possible as experience of the installations increases "
               "than in the initial stages, and so it is likely that more "
               "disturbance will be necessary in the earlier life of an "
               "installation than after experience of its operation, or "
               "experience of the operation of similar installations in similar "
               "environments has been gained. If this cannot be shown it may be "
               "that the installation should be changed to produce that result. "
               "The situation to be aimed for is that the principal parts of all "
               "inspections should be external, with only sample internal "
               "inspections where the sample needed to ensure confidence is not "
               "more than 10 per cent of all installations at a given site."))
    b.append(p("The sample should, of course, be chosen to ensure that particular "
               "problems previously identified are adequately covered and that "
               "the samples used cover all of the local conditions and types of "
               "installation as far as possible."))
    b.append(p("The routine inspections should generally be based upon the items "
               "identified for initial inspection as shown in the following "
               "list. A further objective in designing inspections should be to "
               "seek, as far as possible, to ensure that internal inspections "
               "are all done on the same samples of apparatus, minimizing the "
               "number of items of apparatus which have to be disturbed. The "
               "list of routine inspections should be chosen from the following, "
               "depending upon experience of this or similar installations:"))
    b.append(p("1. All installations should be inspected by viewing the label."))
    b.append(p("2. Inspection is only necessary on a sample of installations and "
               "is by label."))
    b.append(p("3. Inspection is only necessary on a sample of installations and "
               "is by label."))
    b.append(p("4. Inspection is only necessary on a sample of installations and "
               "is by label."))
    b.append(p("5. All parts of the installation should be inspected externally."))
    b.append(p("6. Only sample inspection is necessary."))
    b.append(p("7. All parts of the installation should be inspected externally "
               "but it is only necessary to inspect a sample internally."))
    b.append(p("8. Both external and internal inspection need only be carried "
               "out on a sample."))
    b.append(p("9. Only a sample inspection is necessary."))
    b.append(p("10. Only a sample inspection is necessary."))
    b.append(p("11. All parts of the installation should be externally inspected."))
    b.append(p("12. Only a sample inspection is necessary."))
    b.append(p("13. All parts of the installation should be inspected externally."))
    b.append(p("14. Only a sample inspection is necessary."))
    b.append(p("15. All parts of the installation should be inspected externally."))
    b.append(p("16. All parts of the installation should be inspected externally."))
    b.append(note("<b>Note on line wrap.</b> In the text layer 'sample.' for "
                  "item 8 appears after item 16; the page image places it "
                  "immediately after item 8's first line."))

    b.append(p("<i>Flameproof enclosure</i>"))
    b.append(p("1. All parts of the installation should be inspected externally."))
    b.append(p("2. All parts of the installation should be inspected externally."))
    b.append(p("3. Only a sample inspection is necessary."))
    b.append(p("4. Only a sample inspection is necessary"))
    b.append(p("5. Only a sample inspection is necessary."))
    b.append(p("<i>Intrinsically safe installations</i>"))
    b.append(p("1. Only a sample inspection is necessary."))
    b.append(p("2. Only a sample inspection is necessary."))
    b.append(p("3. Only a sample inspection is necessary."))
    b.append(p("4. Only a sample inspection is necessary."))
    b.append(p("<i>Pressurized enclosures</i>"))
    b.append(p("1. All parts of the installation should be inspected externally."))
    b.append(p("2. All parts of the installation should be inspected externally."))
    b.append(p("3. Only a sample inspection is necessary."))
    b.append(p("4. All parts of the installation should be inspected externally"))
    b.append(p("<i>Oil-immersed and powder-filled apparatus</i>"))
    b.append(p("1. All parts of the installation should be inspected externally."))
    b.append(p("2. All parts of the installation should be inspected externally. "
               "Only a sample internal inspection is necessary."))
    b.append(note("<b>Note on punctuation.</b> In the print, Flameproof "
                  "enclosure item 4 and Pressurized enclosures item 4 have no "
                  "terminal full stop; the rendering follows the print."))

    # --- 21.2.5 ------------------------------------------------------------
    b.append(h4("21.2.5 Visual inspection", "21.2.5 Visual inspection"))
    b.append(p("This type of inspection is only necessary when routine "
               "inspections are at intervals exceeding six months and do not "
               "involve the opening of the enclosure or the use of any tools. "
               "They should include all those items of the initial inspection "
               "which can be executed without opening the apparatus and with a "
               "minimum use of tools. Again taking the list of items used for "
               "initial inspection, the following represent the minimum for "
               "visual inspection:"))
    b.append(p("1. All installations inspected by label."))
    b.append(p("10. Sample external inspection only."))
    b.append(p("11. All installations inspected."))
    b.append(p("12. Sample external inspection only."))
    b.append(p("13. All installations inspected."))
    b.append(p("15. All installations inspected."))
    b.append(p("16. All installations inspected."))
    b.append(note("<b>Note on printed numbering.</b> The visual-inspection list "
                  "prints only 1, 10, 11, 12, 13, 15 and 16; numbers 2 to 9 and "
                  "14 are absent from the print. Items are not renumbered."))
    b.append(p("<i>Flameproof enclosure</i>"))
    b.append(p("1. All installations inspected."))
    b.append(p("2. All installations inspected."))
    b.append(p("<i>Intrinsically safe installations</i>"))
    b.append(p("4. Sample external inspection only."))
    b.append(p("<i>Pressurized enclosures</i>"))
    b.append(p("2. All installations inspected."))
    b.append(p("<i>Oil-immersed and powder-filled apparatus</i>"))
    b.append(p("1. All installations inspected."))
    b.append(p("2. All installations inspected externally."))

    # --- 21.2.6 ------------------------------------------------------------
    b.append(h4("21.2.6 Inspection procedures", "21.2.6 Inspection procedures"))
    b.append(p("It is clear that inspection installation by installation is not "
               "usually economic as installations, particularly intrinsically "
               "safe installations, traverse more than one physical location. "
               "The appropriate way forward is to identify all parts of all "
               "installations in a particular location and inspect them "
               "together. This requires that installation information be "
               "re-divided by location, rather than individual electrical "
               "installation, and some arrangement is necessary to ensure that "
               "all parts of each installation be identified as having been "
               "inspected. In addition, positive reporting is necessary as it "
               "must be possible to prove that all parts of an installation have "
               "been inspected and found either faulty or in order. Negative "
               "reporting would not identify inspection of parts where no faults "
               "were found. The basis of a good inspection system is as follows."))
    b.append(note("<b>Note on OCR correction.</b> The text layer reads 'identdy "
                  "all parts'; the page image reads 'identify all parts'. The "
                  "translation follows the page image."))
    b.append(p("First, each area of a particular site should have sheets "
               "detailing all parts of all electrical installations in the area "
               "with the inspections necessary on them."))
    return "".join(b)
