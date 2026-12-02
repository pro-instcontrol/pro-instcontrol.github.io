# -*- coding: utf-8 -*-
"""ABOK Unit 34 - Maintenance, Long-Term Support and System Management.

Prose writer A: sections 34.1 through 34.3.2 in Vietnamese and English.
Figure 34-1 and Figure 34-2 follow their paragraphs in 34.3; Figure 34-3
closes 34.3.2. The integration shell supplies the later sections, the
references, the author bio, the source note and the copyright line.
"""
from abok_common import h4, p, ul, fig
import abokfig34a as FA
import abokfig34b as FB


def body_vi():
    b = []

    b.append(h4("34.1 Bảo trì là một ngành kinh doanh lớn",
                "34.1 Maintenance Is Big Business"))
    b.append(p("Bảo trì là sự kết hợp đầy thách thức giữa nghệ thuật và "
               "khoa học, trong đó cả kinh tế lẫn cảm xúc đều có vai trò. "
               "Xin lưu ý rằng khả năng bảo trì (serviceability) và khả năng "
               "hỗ trợ (supportability) song song với khả năng duy tu "
               "(maintainability), và bảo trì với dịch vụ là tương tự nhau "
               "trong khuôn khổ của chúng ta. Khả năng duy tu (tức là khả "
               "năng bảo trì hoặc khả năng hỗ trợ) là ngành thiết kế và chế "
               "tạo thiết bị sao cho có thể duy tu được. Bảo trì và dịch vụ "
               "là thực hiện mọi hành động cần thiết để đưa thiết bị bền bỉ "
               "trở về, hoặc giữ nó ở, tình trạng hoạt động quy định."))
    b.append(p("Chính từ “bền bỉ” cũng có nghĩa là thiết bị được thiết kế "
               "cho tuổi thọ dài và vì thế phải được duy tu. Đối với quân "
               "đội, ngân sách ngày càng thắt chặt cộng với chi phí vận hành "
               "và hỗ trợ tăng lên, cùng với xu hướng hướng tới thiết bị "
               "công nghệ cao, có nghĩa là phải đầu tư nhiều công sức hơn "
               "vào việc duy trì thiết bị sẵn sàng. Tình hình tương tự cũng "
               "đang diễn ra trong thương mại và công nghiệp. Thật đáng "
               "khích lệ khi thấy giới kinh doanh trong cả doanh nghiệp dân "
               "sự lẫn chính phủ đang quan tâm nhiều hơn đến chi phí vòng "
               "đời và ít nhất là đang bàn đến việc đầu tư cần thiết vào độ "
               "tin cậy và khả năng duy tu ngay từ giai đoạn đầu, nhằm cải "
               "thiện tính sẵn sàng của hệ thống và giảm chi phí bảo trì, "
               "sửa chữa, vận hành (MRO) cũng như chi phí tổng thể."))
    b.append(p("Các tổ chức tự thiết kế, chế tạo và hỗ trợ thiết bị của "
               "mình, thường là theo hình thức cho thuê, có lợi ích trực "
               "tiếp trong việc có khả năng duy tu tốt. Mặt khác, nhiều "
               "công ty, đặc biệt là những công ty có sản phẩm công nghệ cao "
               "tinh vi, đã phá sản hoặc phải bán lại cho một tập đoàn lớn "
               "hơn khi không còn khả năng duy tu những sản phẩm do chính "
               "mình tạo ra. Rồi còn có nhiều tổ chức như trung tâm dịch vụ "
               "ô tô, cửa hàng sửa chữa tivi và hầu hết các bộ phận bảo trì "
               "nhà máy, vốn có rất ít, nếu có, tiếng nói trong thiết kế của "
               "thiết bị mà sau này họ được gọi đến để hỗ trợ. Dù quyền lực "
               "của các đại lý này bị hạn chế ở mức họ không thể làm gì "
               "khác ngoài việc từ chối kinh doanh dòng sản phẩm đó, nhưng "
               "những phàn nàn của họ nói chung vẫn dẫn đến ít nhất là các "
               "sửa đổi và cải tiến cho thế hệ sản phẩm tiếp theo."))
    b.append(p("Bảo trì là một ngành kinh doanh lớn. Gartner ước tính bảo "
               "trì và hỗ trợ phần cứng đạt $120B mỗi năm và tăng 5.36% hàng "
               "năm. Mười nhà sản xuất hóa dầu lớn nhất cùng chi hơn $15 "
               "billion mỗi năm cho bảo trì, trung bình bằng 4.3% chi phí "
               "thay thế dự kiến của họ. US Bancorp ước tính chi tiêu cho "
               "phụ tùng là $700B riêng tại U.S.A., tức 8% tổng sản phẩm "
               "quốc nội."))

    b.append(h4("34.2 Kỹ thuật viên dịch vụ",
                "34.2 Service Technicians"))
    b.append(p("Thông thường, trước đây những người làm bảo trì có kinh "
               "nghiệm dày dặn trong sửa chữa đồ vật và thiên về sửa chữa "
               "hơn là bảo trì phòng ngừa. Trong quá khứ, nhiều kỹ thuật "
               "viên không quen dùng thông tin bên ngoài để định hướng công "
               "việc của mình. Thợ cơ khí bảo trì hay kỹ thuật viên thường "
               "tập trung vào thiết bị cụ thể, thường là tại một cơ sở duy "
               "nhất, điều này hạn chế tầm nhìn rộng hơn vốn có được khi "
               "làm việc với những tình huống tương tự tại nhiều lắp đặt "
               "khác."))
    b.append(p("Ngày nay, kỹ thuật viên dịch vụ còn được gọi là kỹ sư hiện "
               "trường (FEs), kỹ sư khách hàng (CEs), kỹ sư dịch vụ khách "
               "hàng (CSEs), đại diện dịch vụ khách hàng (CSRs) và các chức "
               "danh tương tự. Tài liệu này sẽ dùng các thuật ngữ "
               "“technicians” (kỹ thuật viên) hoặc “techs”. Theo một nghĩa "
               "nào đó, kỹ thuật viên dịch vụ phải “sửa” cả thiết bị lẫn "
               "nhân viên của khách hàng. Hiện nay có nhiều tình huống kỹ "
               "thuật viên có thể giải quyết sự cố qua điện thoại bằng cách "
               "để khách hàng hợp tác tải về bản vá lỗi phần mềm hoặc thực "
               "hiện một điều chỉnh. Tuy nhiên, khoảng một nửa số cuộc gọi "
               "yêu cầu dịch vụ của khách hàng dẫn đến việc kỹ thuật viên "
               "phải đi đến hiện trường, và khoảng một nửa trong số những "
               "chuyến đi đó liên quan đến ít nhất một lần thay thế linh "
               "kiện."))
    b.append(p("Dịch vụ có thể được dùng vừa để bảo vệ vừa để quảng bá. Dịch "
               "vụ bảo vệ đảm bảo rằng thiết bị và mọi tài sản của công ty "
               "được duy tu tốt và phát huy hiệu năng tốt nhất mà chúng có "
               "thể đạt được. Các mục tiêu bảo trì bảo vệ cho một kỹ thuật "
               "viên có thể bao gồm những điều sau:"))
    b.append(ul([
        "Lắp đặt thiết bị đúng cách.",
        "Hướng dẫn khách hàng cách sử dụng hiệu năng của thiết bị một cách "
        "hiệu quả.",
        "Cung cấp các chức năng mà khách hàng không tự đáp ứng được.",
        "Duy trì chất lượng trên thiết bị đã lắp đặt.",
        "Tích lũy kinh nghiệm về nhu cầu dịch vụ.",
        "Điều tra các vấn đề của khách hàng và nhanh chóng giải quyết "
        "chúng sao cho khách hàng hài lòng.",
        "Bảo toàn giá trị cuối của sản phẩm và kéo dài tuổi thọ hữu ích "
        "của nó.",
        "Quan sát hoạt động của đối thủ cạnh tranh.",
        "Thu nhận phản hồi kỹ thuật để khắc phục sự cố.",
    ]))
    b.append(p("Các kỹ thuật viên dịch vụ đang trở thành đại diện của công "
               "ty, nhấn mạnh kỹ năng tiếp xúc với khách hàng thay vì chỉ là "
               "chuyên gia kỹ thuật. Bên cạnh đó, hoạt động kinh doanh dịch "
               "vụ bảo trì ngày càng phụ thuộc vào việc có đúng linh kiện. "
               "Một xu hướng song song là nhu cầu của khách hàng và các "
               "thỏa thuận mức dịch vụ (SLAs) đòi hỏi khôi phục thiết bị "
               "nhanh chóng về tình trạng vận hành tốt. Điều này đặc biệt "
               "đúng với máy chủ máy tính, thiết bị truyền thông, máy quét "
               "y tế, thiết bị sản xuất tinh vi và các thiết bị tương tự có "
               "ảnh hưởng đến nhiều người hoặc thậm chí đe dọa tính mạng "
               "khi chúng hỏng."))
    b.append(p("Khi tập trung vào việc hoàn thành một công việc cụ thể, hầu "
               "hết kỹ thuật viên thích lấy linh kiện ngay lập tức, đưa "
               "thiết bị vào chạy trở lại và nhập dữ liệu liên quan sau. "
               "Việc trả lại linh kiện bị lỗi hoặc dư thừa có thể là ưu "
               "tiên thấp hơn, và kỹ thuật viên có thể tích trữ riêng một "
               "số linh kiện nếu nguồn cung của công ty không đáng tin cậy. "
               "Tuy nhiên, có nhiều tình huống mà việc nhập và xác thực dữ "
               "liệu ngay tại chỗ, theo thời gian thực, là rất quan trọng "
               "để có được thông tin chính xác phục vụ cải tiến trong "
               "tương lai. Kết quả là, một thách thức của quản lý bảo trì "
               "là phát triển công nghệ khuyến khích và hỗ trợ các thực tế "
               "của bảo trì."))

    b.append(h4("34.3 Nhìn nhận bức tranh tổng thể",
                "34.3 Big Picture View"))
    b.append(p("Quản lý tài sản doanh nghiệp (EAM) là một từ thông dụng "
               "hiện nay để chỉ bức tranh tổng thể. Có những ứng dụng phần "
               "mềm tốt giúp quản lý các hoạt động MRO. Tuy nhiên, hầu hết "
               "dữ liệu lại tập trung vào một cơ sở duy nhất, thậm chí vào "
               "những thời điểm riêng lẻ, thay vì bao phủ vòng đời của "
               "thiết bị và cơ sở hạ tầng. Như Hình 34-1 minh họa, chi phí "
               "ban đầu của thiết bị có lẽ bị vượt xa bởi chi phí giữ cho "
               "nó vận hành và năng suất trong suốt vòng đời. Nhiều sự kiện "
               "bảo trì xảy ra quá hiếm tại một cơ sở đến mức phải trôi "
               "qua nhiều năm mới có đủ dữ liệu để xác định xu hướng, và "
               "khi đó thiết bị có lẽ đã lỗi thời hoặc ít nhất là đã thay "
               "đổi. Nhìn vào một nhóm lớn hơn gồm nhiều cơ sở và thiết bị "
               "sẽ cho nhiều điểm dữ liệu hơn và phát hiện xu hướng cùng "
               "hình thành giải pháp nhanh hơn."))
    b.append(fig(1, FA.fig_f3401()))
    b.append(p("Việc liên kết thông tin tin học hóa về tỷ lệ hỏng và lịch "
               "sử sửa chữa với thông tin nhân sự (HR) về trình độ kỹ năng "
               "và tính sẵn có của kỹ thuật viên, các thay đổi kỹ thuật đang "
               "chờ xử lý, tính sẵn có của linh kiện mua sắm, lịch sản xuất "
               "và các tác động tài chính có thể cải thiện đáng kể sự định "
               "hướng cho các hoạt động bảo trì. Sau đó, nếu chúng ta có thể "
               "lôi kéo tất cả các nhà máy trong một công ty, hay thậm chí "
               "tất cả sản phẩm tương tự được các công ty khác sử dụng, thì "
               "quy mô tổng thể sẽ đủ lớn để cung cấp thông tin hiệu quả và "
               "kịp thời."))
    b.append(p("Tối ưu hóa ba thành phần chính của bảo trì là con người, "
               "linh kiện và thông tin, như thể hiện trong Hình 34-2, đều "
               "quan trọng để đạt được mục tiêu đó."))
    b.append(fig(2, FA.fig_f3402()))
    b.append(p("Theo truyền thống, hai chi phí bảo trì chính là nhân công "
               "và vật liệu (con người và linh kiện). Chi phí nhân công "
               "đang tăng. Điều này có nghĩa là các tổ chức phải ưu tiên nỗ "
               "lực giảm tần suất, thời gian và trình độ kỹ năng, từ đó "
               "giảm chi phí nhân công. Chi phí linh kiện cũng đang tăng. "
               "Một khả năng cụ thể có thể có giá thấp hơn, nhưng việc tích "
               "hợp nhiều khả năng của linh kiện vào một linh kiện duy nhất "
               "lại đem đến chi phí cao và nhu cầu cấp thiết hơn đối với "
               "các linh kiện có thể thay thế. Một chân thứ ba đang trở "
               "nên quan trọng đối với phát triển sản phẩm và hỗ trợ: đó "
               "là thông tin, thường do phần mềm trên hệ thống máy tính và "
               "truyền thông cung cấp. Công nghệ điện tử số và quang học "
               "đang gia tăng đáng kể năng lực của thiết bị đồng thời giảm "
               "cả chi phí lẫn tỷ lệ hỏng. Việc đạt được sự giảm đó là rất "
               "quan trọng. Kết quả được thể hiện qua thực tế là một kỹ "
               "thuật viên dịch vụ, người mà cách đây vài năm có thể hỗ trợ "
               "khoảng 100 máy tính cá nhân, nay có thể hỗ trợ vài nghìn "
               "máy. Có thể đạt được những lợi ích lớn khi liên hệ các cải "
               "tiến kinh tế với nỗ lực duy tu. Đã có dữ liệu thu thập được "
               "cho thấy tỷ suất hoàn vốn 50:1; tức là lợi ích phòng ngừa "
               "trị giá $50 cho mỗi $1 đầu tư vào khả năng duy tu."))

    b.append(h4("34.3.1 Không cần sửa chữa là tốt nhất",
                "34.3.1 No Need Is Best"))
    b.append(p("Mọi thứ rồi cũng sẽ hỏng — điện, điện tử, thủy lực, cơ "
               "khí, hạt nhân, quang học, và đặc biệt là các hệ thống sinh "
               "học. Con người dành nhiều công sức, tiền bạc và thời gian "
               "để cố sửa chữa cho nhanh hơn."))
    b.append(p("Tuy nhiên, câu trả lời tốt nhất là tránh phải sửa chữa ngay "
               "từ đầu. Như Ben Franklin đã nói, “An ounce of prevention "
               "is worth a pound of cure.” (Một ounce phòng ngừa đáng giá "
               "một pound chữa bệnh.) Sản phẩm nào không bao giờ hỏng và "
               "không bao giờ mòn vẫn chưa được chế tạo ra. Có thể một ngày "
               "nào đó sẽ làm được, nhưng hiện tại chúng ta vẫn phải thay "
               "bóng đèn cháy, sửa lốp ô tô bị thủng, đại tu động cơ phản "
               "lực và hiệu chỉnh những sai lệch điện tử khó nắm bắt trong "
               "máy tính."))
    b.append(p("Một mục tiêu dài hạn đáng mong muốn cho vòng đời là đạt "
               "được tỷ lệ hỏng thiết bị rất thấp và chỉ cần thay thế vật "
               "tư tiêu hao cùng những linh kiện bị mòn trong quá trình sử "
               "dụng kéo dài, những thứ có thể được thay thế theo phương "
               "pháp dự báo giám sát tình trạng. Độ tin cậy (R) và khả năng "
               "duy tu (M) tương tác với nhau tạo thành tính sẵn sàng (A), "
               "có thể được định nghĩa là xác suất thiết bị ở tình trạng "
               "vận hành tại bất kỳ thời điểm nào. Ba loại chính của tính "
               "sẵn sàng là tính sẵn sàng nội tại, tính sẵn sàng đạt được "
               "và tính sẵn sàng vận hành. Quản lý dịch vụ không mấy quan "
               "tâm đến tính sẵn sàng nội tại, vốn giả định một môi trường "
               "hỗ trợ lý tưởng không có bảo trì phòng ngừa, hậu cần hay "
               "thời gian ngừng do công tác hành chính. Nói cách khác, tính "
               "sẵn sàng nội tại là tính sẵn sàng thuần túy trong phòng thí "
               "nghiệm như được nhìn nhận bởi bộ phận thiết kế. Tính sẵn "
               "sàng đạt được cũng giả định một môi trường hỗ trợ lý tưởng "
               "với mọi thứ đều sẵn có. Tính sẵn sàng vận hành mới là điều "
               "quan trọng trong suy nghĩ của kỹ thuật viên bảo trì, vì nó "
               "xem xét môi trường vận hành “thực tế”."))
    b.append(p("Thông số quan trọng nhất là tỷ lệ hỏng, vì một sản phẩm chỉ "
               "cần hành động khắc phục khi nó hỏng. Mục tiêu dịch vụ "
               "chính cho độ tin cậy là thời gian trung bình giữa các lần "
               "hỏng (MTBF), với “thời gian” được tính bằng đơn vị có ý "
               "nghĩa nhất đối với sản phẩm. Các đơn vị đó có thể bao "
               "gồm:"))
    b.append(ul([
        "Thời gian: giờ, ngày, tuần, v.v.",
        "Quãng đường: dặm, kilômét, hải lý, v.v.",
        "Sự kiện: chu kỳ, galông, lần in, lần hạ cánh, v.v.",
    ]))
    b.append(p("Điều quan trọng là phải nhận ra rằng các lỗi thiết bị do "
               "cách khách hàng sử dụng cần được dự liệu ngay trong thiết "
               "kế. Nước cà phê đổ vào bàn phím, một chiếc vòng cổ rơi vào "
               "máy in và việc người dùng bức xúc ấn loạn các nút đều làm "
               "tăng số cuộc gọi yêu cầu hỗ trợ. Các mối bận tâm về vận "
               "hành của người dùng thiếu kinh nghiệm thường dẫn đến hơn "
               "một nửa số cuộc gọi đến một tổ chức dịch vụ. Điều khách "
               "hàng cảm nhận là một lỗi có thể khác với định nghĩa kỹ "
               "thuật, nhưng doanh nghiệp vẫn phải giải quyết các mối bận "
               "tâm của khách hàng."))
    b.append(p("Đối với các hoạt động mà thời gian ngừng máy không quan "
               "trọng, nhu cầu về một tổ chức bảo trì phản ứng nhanh cũng "
               "không quan trọng. Tuy nhiên, đối với các hoạt động sản "
               "xuất mà hiệu năng quy trình liên quan trực tiếp đến hiệu "
               "năng của các hệ thống tự động hóa, hoặc của bất kỳ bộ phận "
               "nào khác trong quy trình, thì thời gian ngừng máy có thể "
               "liên quan trực tiếp đến tiềm năng tạo doanh thu của nhà "
               "máy. Trong những điều kiện đó, thời gian phản ứng chính là "
               "doanh thu đối với bản thân nhà máy. Vì vậy, những nhà máy "
               "có khả năng tạo doanh thu tương đương $10,000 giá trị sản "
               "phẩm mỗi giờ, vận hành trong môi trường 24 giờ mỗi ngày, "
               "bảy ngày mỗi tuần, sẽ mất khoảng $240,000 doanh thu cho "
               "mỗi ngày nhà máy phải đóng cửa. Thời gian phản ứng 24 giờ "
               "đối với loại nhà máy này hoàn toàn không thể chấp nhận "
               "được. Mặt khác, nếu một nhà máy sản xuất theo lô không có "
               "nhu cầu cấp thiết phải hoàn thành lô hàng do lịch trình "
               "của các sản phẩm khác, thì thời gian phản ứng 24 giờ có "
               "thể là chấp nhận được."))
    b.append(p("Chẳng hạn, một chiếc ô tô điển hình mang lại nhiều tiện ích "
               "hơn với chi phí tương đối thấp hơn so với xe chỉ cách đây "
               "vài năm; tuy nhiên, nó vẫn phải được bảo trì. Trước đây ô "
               "tô cần thay bugi thường xuyên và chỉnh bộ chế hòa khí, "
               "nhưng phun nhiên liệu điện tử đã thay thế bộ chế hòa khí. "
               "Chỉ cần vệ sinh kim phun đơn giản là loại bỏ được nhiều "
               "phao, van và gioăng của bộ chế hòa khí cũ — với ít lỗi hơn "
               "và hiệu năng vượt trội. Những lỗi liên quan đến máy tính "
               "từng xảy ra hàng tuần giờ đã giảm xuống chỉ còn tính bằng "
               "đơn vị năm."))
    b.append(p("Các thỏa thuận mức dịch vụ (SLAs) ngày càng yêu cầu thiết "
               "bị được khôi phục về tình trạng vận hành tốt trong cùng "
               "ngày có yêu cầu dịch vụ, và thường quy định sửa trong bốn "
               "giờ, hai giờ, thậm chí nhanh hơn. Thiết bị thiết yếu có thể "
               "gây khó khăn lớn về thể chất lẫn tài chính nếu ngừng hoạt "
               "động trong thời gian dài. Ví dụ, một dây chuyền sản xuất "
               "tại nhà máy chế tạo mạch tích hợp có thể mất $100,000 mỗi "
               "giờ ngừng máy. Máy quét cộng hưởng từ hạt nhân (MRI) không "
               "hoạt động gây mất $4,000 mỗi giờ doanh thu, và còn nhiều "
               "hơn nếu tính mạng con người đang bị đe dọa. Sự cố của máy "
               "tính trung tâm trong hệ thống điện thoại của một đô thị có "
               "thể khiến cả thành phố ngưng trệ cho đến khi được sửa "
               "chữa. May mắn là độ tin cậy và tính sẵn sàng (uptime) của "
               "thiết bị đang được cải thiện, nghĩa là có ít lỗi hơn. Tuy "
               "nhiên, khi lỗi thực sự xảy ra, các giải pháp hỗ trợ thường "
               "rất phức tạp."))

    b.append(h4("34.3.2 Sự tiến hóa của bảo trì",
                "34.3.2 Evolution of Maintenance"))
    b.append(p("Công nghệ bảo trì cũng đang thay đổi nhanh chóng trong "
               "những năm gần đây. Ý nghĩ bảo trì phòng ngừa theo chu kỳ "
               "cố định là phù hợp với mọi thiết bị đã nhường chỗ cho các "
               "phương pháp dựa trên độ tin cậy là bảo trì theo tình trạng "
               "và giám sát tình trạng. Quá trình bảo trì được minh họa "
               "trong Hình 34-3."))
    b.append(p("Nhiều linh kiện hiện nay được bỏ đi thay vì được duy tu ở "
               "cấp tổ chức hay thậm chí cấp trung gian. Hệ thống bảo trì "
               "đa cấp đang tiến hóa thành một hệ thống đơn giản hơn với "
               "sự tham gia nhiều hơn của người dùng, bảo trì cấp một và "
               "cấp hai tại chỗ, và sự hỗ trợ dự phòng trực tiếp từ bên "
               "thứ ba hoặc từ tổ chức dịch vụ của nhà sản xuất thiết bị "
               "gốc (OEM). Các hệ thống chuyên gia và trí tuệ nhân tạo đang "
               "được phát triển để hỗ trợ chẩn đoán và dự báo nhu cầu bảo "
               "trì phòng ngừa. Linh kiện thường được nhà cung cấp giao "
               "trực tiếp tại thời điểm cần, nhờ đó các tổ chức bảo trì "
               "không cần đầu tư tiền mặt vào kho dự trữ linh kiện lớn."))
    b.append(fig(3, FB.fig_f3403()))
    return "".join(b)


def body_en():
    b = []

    b.append(h4("34.1 Maintenance Is Big Business",
                "34.1 Maintenance Is Big Business"))
    b.append(p("Maintenance is a challenging mix of art and science, where "
               "both economics and emotions have roles. Please note that "
               "serviceability and supportability parallel maintainability, "
               "and maintenance and service are similar for our purposes. "
               "Maintainability (i.e., serviceability or supportability) is "
               "the discipline of designing and producing equipment so it "
               "can be maintained. Maintenance and service are performing "
               "all actions necessary to restore durable equipment to, or "
               "keep it in, specified operation condition."))
    b.append(p("The very word “durable” means the equipment is intended for "
               "long life and must therefore be maintained. For the "
               "military, a tightening budget coupled with increasing "
               "operating and support costs and a drive toward "
               "high-technology equipment, means more effort must be "
               "invested in maintaining available equipment. A similar "
               "situation is occurring in commerce and industry. It is "
               "encouraging to note business people in both civilian and "
               "government enterprises are paying more attention to "
               "life-cycle costs and are at least talking about making the "
               "investment required for front-end reliability and "
               "maintainability in order to improve system availability "
               "and reduce maintenance, repair, operating (MRO) and overall "
               "costs."))
    b.append(p("Organizations that design, produce, and support their own "
               "equipment, often on lease, have a vested interest in good "
               "maintainability. On the other hand, many companies, "
               "especially those with sophisticated high-technology "
               "products, have either gone bankrupt or sold out to a larger "
               "corporation when they became unable to maintain their "
               "creations. Then, of course, there are many organizations "
               "such as automobile service centers, TV repair shops, and "
               "most factory maintenance departments that have little, if "
               "any, say in the design of equipment they will later be "
               "called on to support. While the power of these dealers is "
               "somewhat limited by their inability to do more than refuse "
               "to carry the product line, their complaints generally "
               "result in at least modifications and improvements to the "
               "next generation of products."))
    b.append(p("Maintenance is big business. Gartner estimates hardware "
               "maintenance and support is $120B per year and growing "
               "5.36% annually. The 10 largest petrochemical producers "
               "together spend over $15 billion annually on maintenance, "
               "which averages 4.3% of their expected replacement costs. US "
               "Bancorp estimates that spending on spare parts is $700B in "
               "the U.S.A. alone, which is 8% of gross domestic product."))

    b.append(h4("34.2 Service Technicians",
                "34.2 Service Technicians"))
    b.append(p("Typically, maintenance people once had extensive experience "
               "with fixing things and were oriented toward repair instead "
               "of preventive maintenance. In the past many technicians "
               "were not accustomed to using external information to guide "
               "their work. Maintenance mechanics or technicians often "
               "focused on specific equipment, usually at a single "
               "facility, which limited the broader perspective developed "
               "from working with similar situations at many other "
               "installations."))
    b.append(p("Today, service technicians are also called field engineers "
               "(FEs), customer engineers (CEs), customer service engineers "
               "(CSEs), customer service representatives (CSRs), and similar "
               "titles. This document will use the terms “technicians” or "
               "“techs.” In a sense, service technicians must “fix” both "
               "equipment and customer employees. There are many situations "
               "today where technicians can solve problems over the "
               "telephone by having a cooperative customer download a "
               "software patch or perform an adjustment. However, about "
               "half of customer calls for service result in a technician "
               "traveling to the site, and roughly half of those visits "
               "will involve at least one part replacement."))
    b.append(p("Service can be used both to protect and to promote. "
               "Protective service ensures that equipment and all company "
               "assets are well maintained and give the best performance "
               "of which they are capable. Protective maintenance goals for "
               "a technician may include the following:"))
    b.append(ul([
        "Install equipment properly",
        "Teach the customer how to use the equipment capability effectively",
        "Provide functions that customers are unable to supply themselves",
        "Maintain quality on installed equipment",
        "Gain experience on servicing needs",
        "Investigate customer problems and rapidly solve them to the "
        "customer’s satisfaction",
        "Preserve the end value of the product and extend its useful life",
        "Observe competitive activity",
        "Gain technical feedback to correct problems",
    ]))
    b.append(p("Service techs are becoming company representatives who "
               "emphasize customer contact skills, instead of being solely "
               "technical experts. In addition, the business of maintenance "
               "service is becoming much more dependent on having the "
               "correct part. A concurrent trend is customer demand and "
               "service level agreements (SLAs) that require fast "
               "restoration of equipment to good operating condition. This "
               "is especially true with computer servers, communications "
               "equipment, medical scanners, sophisticated manufacturing "
               "devices, and similar equipment that affects many people or "
               "even threatens lives when it fails."))
    b.append(p("In focusing on completing a given job, most technicians "
               "prefer to take a part right away, get equipment up and "
               "running, and enter the related data later. Returning "
               "defective or excess parts may be a lower priority, and "
               "techs may cache personal supplies of parts if company "
               "supply is unreliable. However, there are many situations "
               "where on-the-site, real-time data entry and validation are "
               "vital to gaining accurate information for future "
               "improvement. As a result, a challenge of maintenance "
               "management is to develop technology that stimulates and "
               "supports maintenance realities."))

    b.append(h4("34.3 Big Picture View", "34.3 Big Picture View"))
    b.append(p("Enterprise asset management (EAM) is a current buzzword for "
               "the big picture. There are good software applications "
               "available to help manage MRO activities. However, most data "
               "is concentrated on a single facility and even to single "
               "points in time, rather than covering the life cycle of "
               "equipment and facilities. As Figure 34-1 illustrates, the "
               "initial cost of equipment is probably far exceeded by the "
               "cost to keep it operating and productive over its life "
               "cycle. Many maintenance events occur so infrequently in a "
               "facility that years must pass before enough data is "
               "available to determine trends and, by then, the equipment "
               "is probably obsolete or at least changed. Looking at a "
               "larger group of facilities and equipment leads to more data "
               "points and more rapid detection of trends and formation of "
               "solutions."))
    b.append(fig(1, FA.fig_f3401()))
    b.append(p("Interfacing computerized information on failure rates and "
               "repair histories with human resources (HR) information on "
               "technician skill levels and availability, pending "
               "engineering changes, procurement parts availability, "
               "production schedules, and financial impacts can greatly "
               "improve guidance to maintenance operations. Then, if we can "
               "involve all plants of a corporation, or even all similar "
               "products used by other companies, the populations become "
               "large enough to provide effective, timely information."))
    b.append(p("Optimizing the three major maintenance components of people, "
               "parts, and information, shown in Figure 34-2, are all "
               "important to achieving that end."))
    b.append(fig(2, FA.fig_f3402()))
    b.append(p("Historically, the two main maintenance costs have been "
               "labor and materials (people and parts). Labor costs are "
               "increasing. This means organizations must give priority "
               "efforts to reducing frequency, time, and skill level and "
               "thereby the cost of labor. The costs of parts are also "
               "increasing. A specific capability probably costs less, but "
               "integrating multiple part capabilities into a single part "
               "brings high costs and more critical need for the "
               "replaceable costs. A third leg is becoming important to "
               "product development and support: information as generally "
               "provided by software on computer and communications "
               "systems. Digital electronic and optical technologies are "
               "measurably increasing equipment capabilities while reducing "
               "both costs and failure rates. Achieving that reduction is "
               "vital. Results are seen in the fact that a service "
               "technician, who a few years ago could support about 100 "
               "personal computers, can now support several thousand. Major "
               "gains can be made in relating economic improvements to "
               "maintainability efforts. Data has been gathered showing a "
               "payoff of 50:1; that is a benefit of $50 prevention value "
               "for each $1 invested in maintainability."))

    b.append(h4("34.3.1 No Need Is Best", "34.3.1 No Need Is Best"))
    b.append(p("Everything will fail sometime—electrical, electronic, "
               "hydraulic, mechanical, nuclear, optical, and especially "
               "biological systems. People spend considerable effort, "
               "money, and time trying to fix things faster."))
    b.append(p("However, the best answer is to avoid having to make a repair "
               "at all. To quote Ben Franklin, “An ounce of prevention is "
               "worth a pound of cure.” The failure-free item that never "
               "wears out has yet to be produced. Perhaps some day it will "
               "be, but meanwhile we must replace burned-out light bulbs, "
               "repair punctured car tires, overhaul jet engines, and "
               "correct elusive electronic discrepancies in computers."))
    b.append(p("A desirable long-range life-cycle objective is to achieve "
               "very low equipment failure rates and require replacement of "
               "only consumables and the parts that wear during extended "
               "use, which can be replaced on a condition-monitored "
               "predictive basis. Reliability (R) and maintainability (M) "
               "interact to form availability (A), which may be defined as "
               "the probability that equipment will be in operating "
               "condition at any point in time. Three main types of "
               "availability are inherent availability, achieved "
               "availability, and operational availability. Service "
               "management is not particularly interested in inherent "
               "availability, which assumes an ideal support environment "
               "without any preventive maintenance, logistics, or "
               "administrative downtime. In other words, inherent "
               "availability is the pure laboratory availability as viewed "
               "by design engineering. Achieved availability also assumes "
               "an ideal support environment with everything available. "
               "Operational availability is what counts in the maintenance "
               "tech’s mind, since it considers a “real world” operating "
               "environment."))
    b.append(p("The most important parameter is failure rate, as a product "
               "needs corrective action only if it fails. The main service "
               "objective for reliability is mean time between failure "
               "(MTBF), with “time” stated in the units most meaningful for "
               "the product. Those units could include:"))
    b.append(ul([
        "Time: hours, days, weeks, etc.",
        "Distance: miles, kilometers, knots, etc.",
        "Events: cycles, gallons, impressions, landings, etc.",
    ]))
    b.append(p("It is important to realize equipment failures caused by "
               "customer use should be anticipated in the design. Coffee "
               "spilling in a keyboard, a necklace dropping into a printer, "
               "and panicked pushing of buttons by frustrated users add "
               "more calls for help. Operating concerns by inexperienced "
               "users often result in more than half the calls to a service "
               "organization. What the customer perceives as a failure may "
               "vary from technical definitions, but customer concerns must "
               "still be addressed by the business."))
    b.append(p("For operations where downtime is not critical, the need for "
               "a highly responsive maintenance organization is not "
               "critical. However, for manufacturing operations where the "
               "process performance is directly related to the performance "
               "of the automation systems, or any other part of the "
               "process, downtime can be directly related to the "
               "revenue-generation potential of the plant. Under these "
               "conditions, response time represents revenue to the plant "
               "itself. Thus, plants that would have revenue generation "
               "capacity of $10,000 worth of product per hour, operating in "
               "a 24-hour day, seven-day week environment, would be losing "
               "approximately $240,000 of revenue for every day that the "
               "plant is shut down. A 24-hour response time for plants of "
               "this type would be completely unsatisfactory. On the other "
               "hand, if a manufacturing plant that operates on a batch "
               "basis has no immediate need to complete the batch because "
               "of the scheduling of other products, then a 24-hour "
               "response time may be acceptable."))
    b.append(p("A typical automobile, for example, gives more utility at "
               "lower relative cost than did cars of even a few years ago; "
               "however, it must still be maintained. Cars once required "
               "frequent spark plug changes and carburetor adjustments, but "
               "fuel injection has replaced carburetion. A simple injector "
               "cleaning eliminates the several floats, valves, and gaskets "
               "of older carburetors—with fewer failures and superior "
               "performance. Computer-related failures that used to occur "
               "weekly are now reduced to units of years."))
    b.append(p("Service level agreements (SLAs) increasingly require that "
               "equipment be restored to good operation the same day "
               "service is requested, and often specify four hours, two "
               "hours, or even faster repair. Essential equipment may cause "
               "great hardship physically and financially if it is down for "
               "long periods of time. For example, a production line of an "
               "integrated circuit fabrication facility can lose $100,000 "
               "per hour of shutdown. A magnetic resonance induction (MRI) "
               "scanner that cannot operate costs $4,000 per hour in "
               "revenue lost and even more if human life is at risk. "
               "Failure of the central computer of a metropolitan telephone "
               "system can cause an entire city to grind to a stop until it "
               "is fixed. Fortunately, reliability and the availability "
               "(uptime) of equipment are improving, which means there are "
               "fewer failures. However, when failures do occur, the "
               "support solutions are often complex."))

    b.append(h4("34.3.2 Evolution of Maintenance",
                "34.3.2 Evolution of Maintenance"))
    b.append(p("Maintenance technology has also been rapidly changing "
               "during recent years. The idea that fixed-interval "
               "preventive maintenance is right for all equipment has given "
               "way to the reliability-based methods of on-condition and "
               "condition monitoring. The process of maintenance is "
               "illustrated in Figure 34-3."))
    b.append(p("Many parts are now discarded rather than being maintained "
               "at organizational or even intermediate levels. The "
               "multilevel system of maintenance is evolving into a "
               "simplified system of more user participation, local "
               "first- and second-level maintenance, and backup direct from "
               "a third party or original equipment manufacturer (OEM) "
               "service organization. Expert systems and artificial "
               "intelligence are being developed to help diagnostics and "
               "to predict the need for preventive maintenance. Parts are "
               "often supplied directly from vendors at the time of need, "
               "so maintenance organizations need not invest hard money in "
               "large stocks of parts."))
    b.append(fig(3, FB.fig_f3403()))
    return "".join(b)
