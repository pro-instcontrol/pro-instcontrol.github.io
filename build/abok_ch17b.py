# -*- coding: utf-8 -*-
"""ABOK Unit 17, part B — Topic 17, Building Automation.

Source: A Guide to the Automation Body of Knowledge, 2nd ed., PDF pp. 223-227
(printed pp. 222-226). Sections 17.5 through 17.8 in EN and VI, including the
four Web-services trends, the Web-Based Facilities Operations excerpt, the
chapter summary and all eight resources. The h2/h3 shell and the singular
author bio belong to the integration shell and are not emitted here.
"""
from abok_common import h4, p, ul, ol


def body_vi():
    b = []

    b.append(h4("17.5 Tương lai của Web services trong tự động hóa tòa nhà",
                "17.5 Future of Web Services in Building Automation"))
    b.append(p("Đoạn sau đây là trích dẫn từ một bài viết đăng trên Web site "
               "của AutomatedBuildings.com vào tháng 1 năm 2002. Bài viết, có "
               "tựa đề Information Model: The Key to Integration tại "
               "http://www.automatedbuildings.com/news/jan02/art/alc/alc.htm, "
               "đã được đọc rộng rãi và là nền tảng cho sự phát triển dựa trên "
               "Web. Tác giả của bài là Eric Craton, trưởng bộ phận phát triển "
               "sản phẩm, và Dave Robin, trưởng bộ phận phát triển phần mềm, "
               "tại Automated Logic Corp., Atlanta, Ga."))
    b.append(p("Hãy xem xét bốn xu hướng sau theo các thuật ngữ Web services:"))
    b.append(ol([
        "Content is becoming dynamic - Nội dung đang trở nên động. Một Web "
        "service phải có khả năng kết hợp nội dung từ nhiều nguồn khác nhau. "
        "Điều đó có thể bao gồm danh mục nội thất, lịch bảo trì và lệnh công "
        "việc, mức tiêu thụ và dự báo năng lượng, cũng như thông tin tự động "
        "hóa tòa nhà truyền thống.",
        "Bandwidth is getting cheaper - Băng thông đang trở nên rẻ hơn. Giờ "
        "đây một Web service có thể cung cấp các loại nội dung (ví dụ video "
        "hoặc âm thanh truyền phát trực tuyến) mà cách đây vài năm còn không "
        "thể tưởng tượng được. Khi băng thông tiếp tục tăng, các Web service "
        "phải thích ứng với các loại nội dung mới.",
        "Storage is getting cheaper - Bộ nhớ lưu trữ đang trở nên rẻ hơn. Một "
        "Web service phải có khả năng xử lý một cách thông minh lượng dữ liệu "
        "khổng lồ. Điều đó có nghĩa là dùng các công nghệ như sao chép cơ sở "
        "dữ liệu, thư mục LDAP, bộ nhớ đệm và phần mềm cân bằng tải để đảm "
        "bảo khả năng mở rộng không trở thành vấn đề.",
        "Enterprise computing is becoming more important - Điện toán doanh "
        "nghiệp đang trở nên quan trọng hơn. Một Web service không thể yêu "
        "cầu người dùng chạy một trình duyệt truyền thống trên một phiên bản "
        "Windows nào đó. Các Web service phải phục vụ mọi loại thiết bị, nền "
        "tảng và kiểu trình duyệt, cung cấp nội dung qua nhiều loại kết nối "
        "cho nhiều mục đích khác nhau.",
    ], start=1))

    b.append(h4("17.6 Hướng dẫn vận hành cơ sở vật chất dựa trên Web",
                "17.6 Web-Based Facilities Operations Guide"))
    b.append(p("Tháng 8 năm 2002, tôi đã chuẩn bị một phụ bản cho Engineered "
               "Systems Magazine, có tựa đề A Guide to Web-Based Facilities "
               "Operations. Xem: http://www.automatedbuildings.com/news/aug02/"
               "articles/ksin/ksin.htm. Dưới đây là một đoạn trích:"))
    b.append(p("“Làm được nhiều hơn với ít hơn bằng cách dùng thông tin "
               "Web-based ở mọi nơi để khuếch đại các nguồn lực vận hành tòa "
               "nhà hiện có của bạn."))
    b.append(p("“Thực tế của nền kinh tế hiện tại và tương lai là chúng ta "
               "sẽ làm được nhiều hơn với ít hơn để quản lý tòa nhà một cách "
               "hiệu quả. Đấng cứu rỗi (saviour) của chúng ta là công nghệ, "
               "dưới dạng mọi thứ dựa trên Web, hiện đang mở ra cho chúng ta "
               "một con đường cải thiện liên lạc, đồng thời đơn giản hóa việc "
               "chuyển thông tin tòa nhà phức tạp tới Building Operations "
               "Specialist đang phát triển."))
    b.append(p("“Sự chuyển dịch nhanh chóng của ngành tự động hóa tòa nhà "
               "hướng tới Web-based cho phép chúng ta dệt các thông tin động "
               "quan trọng của tòa nhà vào một bản trình bày dựa trên trình "
               "duyệt ở mọi nơi. Điều này cho phép chúng ta tập trung và "
               "khuếch đại các nguồn lực vận hành tòa nhà cùng các người vận "
               "hành hiện có thành các trung tâm vận hành ảo, nơi mọi thông "
               "tin quan trọng đều được phơi bày cho tất cả các bên liên "
               "quan."))
    b.append(p("“Thông tin hiển thị được từ mọi nơi này cho phép người dùng "
               "được ủy quyền cung cấp đầu vào, quản lý đúng đắn và các kỹ "
               "năng chịu trách nhiệm về chi phí, mang lại hiệu suất thoải "
               "mái/năng lượng xuất sắc với trách nhiệm giải trình trọn "
               "vẹn."))
    b.append(p("“Bản trình bày dựa trên Web của thông tin động về tòa nhà "
               "không chỉ cho phép người vận hành điều hành từ mọi nơi với "
               "đầy đủ chức năng, mà còn cho phép sự tương tác của các nhà "
               "thầu, nhà cung cấp thiết bị và tư vấn viên nhằm cung cấp "
               "phản hồi và thông tin phản hồi trước (feed-forward) có giá "
               "trị cho phương trình vận hành tòa nhà. Ban quản lý cấp cao "
               "cũng có thể tham gia nhờ các màn hình 'bottom line' dựa trên "
               "trình duyệt, cung cấp bằng chứng động về thành công hay thất "
               "bại của hiệu suất tòa nhà."))
    b.append(p("“Sự tập trung và khuếch đại mới này của các nguồn lực và "
               "nhân sự vận hành tòa nhà hiện có sẽ tạo ra sự tái tập trung "
               "(re-focus) mạnh mẽ vào các giá trị của nguyên tắc vận hành "
               "tốt."))
    b.append(p("“Sự tập trung này sẽ khiến ban quản lý và bộ phận vận hành "
               "thiết lập lại liên lạc về những gì quan trọng và những gì "
               "cần thiết để đạt được vận hành tòa nhà xuất sắc, cost "
               "effective (hiệu quả về chi phí).”"))

    b.append(h4("17.7 Tóm tắt", "17.7 Summary"))
    b.append(p("Chúng ta đang chứng kiến một ngành tự động hóa tòa nhà quy "
               "mô lớn hội tụ với các doanh nghiệp. Khi các công nghệ hội tụ, "
               "kỳ vọng của khách hàng được thúc đẩy bởi sự dễ dàng truy cập "
               "và tự do thông tin trên Internet. Phạm vi đã tăng lên để bao "
               "gồm kiểm soát môi trường, hệ thống đo đếm/kế toán năng lượng, "
               "điều khiển chiếu sáng, an toàn tính mạng/chữa cháy, an ninh, "
               "truyền thông, các công cụ công nghệ cao, tài nguyên Web và "
               "các hệ thống thông tin tương tác. Với xu hướng hướng tới các "
               "giải pháp dạng IT, video, đầu đọc thẻ và các giải pháp dựa "
               "trên doanh nghiệp đều đang trở thành một phần tích cực của "
               "cái hiện được gọi là tự động hóa tòa nhà."))

    b.append(h4("17.8 Tài liệu để tìm hiểu thêm",
                "17.8 Resources to Learn More"))
    b.append(p("Dưới đây là một số tài nguyên miễn phí đi kèm với tạp chí "
               "trực tuyến AutomatedBuildings.com "
               "(http://www.automatedbuildings.com), giúp bạn tìm hiểu thêm "
               "về ngành. Tạp chí được cập nhật hằng tháng và cung cấp kết "
               "nối tới hầu hết các công ty dot com trong ngành tự động hóa "
               "tòa nhà đang phát triển."))

    b.append(p("Automated Building Systems Education"))
    b.append(p("http://www.automatedbuildings.com/frame_education.htm"))
    b.append(p("Ngành Automated Building thay đổi nhanh chóng luôn đòi hỏi "
               "tất cả các bên phải liên tục tự giáo dục để theo kịp, nhưng "
               "chưa bao giờ điều đó lại quan trọng đến thế."))

    b.append(p("Technology Roadmap for Intelligent Buildings"))
    b.append(p("http://www.automatedbuildings.com/news/jan03/review/roadmap.htm"))
    b.append(p("Lộ trình bóng bẩy 60-page này cũng có sẵn dưới dạng tệp Adobe "
               "Acrobat PDF (66 trang), 2.3 MB; đây là điểm khởi đầu xuất "
               "sắc để ngành tự động hóa tòa nhà quy mô lớn của chúng ta "
               "bắt đầu tái tạo và đóng gói lại, đồng thời tiếp tục nhiệm vụ "
               "giúp tạo ra một lộ trình còn tốt hơn."))

    b.append(p("Intelligent Building Ranking System"))
    b.append(p("Lực lượng Đặc nhiệm này đang phát triển một công cụ trực "
               "tuyến nhằm hỗ trợ chủ sở hữu/người quản lý tòa nhà, ngành bất "
               "động sản thương mại và các bên liên quan khác trong ngành "
               "đánh giá mức độ tích hợp của các hệ thống trong một tòa nhà "
               "(a Building Intelligence Quotient - BIQ). Một danh sách đầy "
               "đủ các tiêu chí tòa nhà thông minh đã được xây dựng, cùng "
               "với một “ma trận xếp hạng.” Giai đoạn tiếp theo của dự án là "
               "phát triển nội dung chi tiết cho từng dòng mục trong ma trận "
               "để đưa vào công cụ trực tuyến, thuận tiện cho mọi bên liên "
               "quan trong ngành sử dụng."))

    b.append(p("Middleware White Paper"))
    b.append(p("Bài viết định nghĩa middleware và mô tả một số nghiên cứu "
               "trường hợp trong đó middleware đã cung cấp giải pháp tích "
               "hợp các triển khai công nghệ tòa nhà thông minh mới với các "
               "hệ thống cũ."))

    b.append(p("Building Control Network Protocols White Paper"))
    b.append(p("Các giao thức truyền thông đơn giản là phương tiện để các hệ "
               "thống khác nhau trao đổi với nhau. Chúng là định dạng thông "
               "điệp và thủ tục dùng để chuyển thông tin, dưới dạng dễ hiểu, "
               "từ một thiết bị hoặc một nhóm thiết bị này sang thiết bị "
               "khác. Chúng cho phép sản phẩm của các nhà cung cấp khác nhau "
               "liên lạc và tương tác với nhau để tạo ra các hệ thống tòa "
               "nhà tích hợp thông minh, đồng thời quản lý và giao tiếp với "
               "các sản phẩm đó như thể cùng một nhà cung cấp đã cung cấp "
               "tất cả. Bài viết này, do Continental Automated Building "
               "Association (CABA) Intelligent &amp; Integrated Buildings "
               "Council Building Protocol Task Group chuẩn bị, khám phá bốn "
               "trong số các giao thức phổ biến nhất hiện nay và so sánh một "
               "số thông số “giúp ngành xây dựng quy mô lớn hiểu được điểm "
               "mạnh và đặc tính tổng thể của các giao thức truyền thông "
               "điều khiển tòa nhà sẵn có để sử dụng trong thiết kế và triển "
               "khai một “Tòa nhà thông minh.” Có thể tìm thấy tài nguyên "
               "CABA tại: http://www.caba.org/councils/council-pubs.html"))

    b.append(p("Best-Practices Guide for Evaluating IBT"))
    b.append(p("Hướng dẫn này, do Kenneth P. Wacks, Ph.D. biên soạn, dựa trên "
               "Technology Roadmap for Intelligent Building Technology. Bài "
               "viết gồm các tiêu chí để đánh giá công nghệ tòa nhà thông "
               "minh. Các chủ đề trong hướng dẫn quan trọng với nhiều đối "
               "tượng, chẳng hạn như chủ sở hữu và người quản lý tòa nhà, "
               "nhà thiết kế tòa nhà thông minh và đơn vị lắp đặt."))

    b.append(p("The Builconn Story"))
    b.append(p("http://www.automatedbuildings.com/news/mar03/articles/builconn/bcon.htm"))
    b.append(p("BuilConn muốn giúp các đơn vị tích hợp đưa ra cách tiếp cận "
               "thực tế với tích hợp — không dựa trên sản phẩm hay công "
               "nghệ, mà định hướng giải pháp."))

    b.append(p("Bring the Power of the Internet"))
    b.append(p("http://www.automatedbuildings.com/news/jul00/articles/tridium/trid.htm"))
    b.append(p("Có lẽ không công nghệ nào khác có tác động sâu sắc đến gần "
               "như mọi việc chúng ta làm như Internet. Nó đang thay đổi cách "
               "chúng ta mua hàng, cách các giao dịch được tiến hành giữa "
               "các doanh nghiệp, cách chúng ta thu thập thông tin và cách "
               "chúng ta trao đổi với nhau. Bài viết trên thảo luận cách sức "
               "mạnh của Internet đang được điều chỉnh để áp dụng cho các "
               "hệ thống điều khiển và tự động hóa thời gian thực."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("17.5 Future of Web Services in Building Automation",
                "17.5 Future of Web Services in Building Automation"))
    b.append(p("The following is an excerpt from an article published January "
               "2002 on AutomatedBuildings.com’s Web site. The article, titled "
               "Information Model: The Key to Integration at "
               "http://www.automatedbuildings.com/news/jan02/art/alc/alc.htm, "
               "has been widely read and is a cornerstone for Web-based "
               "evolution. Its authors are Eric Craton, head of product "
               "development, and Dave Robin, head of software development, at "
               "Automated Logic Corp., Atlanta, Ga."))
    b.append(p("Let's look at the four trends in terms of Web services:"))
    b.append(ol([
        "Content is becoming dynamic - A Web service has to be able to "
        "combine content from many different sources. That may include "
        "furniture inventories, maintenance schedules and work orders, energy "
        "consumption and forecasts, as well as traditional building automation "
        "information.",
        "Bandwidth is getting cheaper - A Web service can now deliver types "
        "of content (streaming video or audio, for example) unthinkable a few "
        "years ago. As bandwidth continues to grow, Web services must adapt to "
        "new content types.",
        "Storage is getting cheaper - A Web service must be able to deal with "
        "massive amounts of data intelligently. That means using technologies "
        "such as database replication, LDAP directories, caches, and load "
        "balancing software to make sure that scalability isn't an issue.",
        "Enterprise computing is becoming more important - A Web service "
        "can't require that users run a traditional browser on some version "
        "of Windows. Web services have to serve all sorts of devices, "
        "platforms, and browser types, delivering content over a wide variety "
        "of connection types for a wide variety of purposes.",
    ], start=1))

    b.append(h4("17.6 Web-Based Facilities Operations Guide",
                "17.6 Web-Based Facilities Operations Guide"))
    b.append(p("In August of 2002, I prepared a supplement for Engineered "
               "Systems Magazine, called A Guide to Web-Based Facilities "
               "Operations. See: http://www.automatedbuildings.com/news/aug02/"
               "articles/ksin/ksin.htm. Here’s an excerpt:"))
    b.append(p("“Doing more with less by using Web-based anywhere information "
               "to amplify your existing building operational resources."))
    b.append(p("“The reality of today and tomorrow's economy is that we will "
               "be doing more with less to effectively manage our buildings. "
               "Our saviour is that technology in the form of Web-based "
               "everything is now providing us a path to improved "
               "communications, while simplifying the movement of complex "
               "building information to the evolving Building Operations "
               "Specialist."))
    b.append(p("“The rapid movement of the building automation industry "
               "towards Web-based allows us to interweave critical dynamic "
               "building information into a browser-based anywhere "
               "presentation. This allows us to concentrate and amplify our "
               "existing building operation resources and operators into "
               "virtual operational centres, in which all critical information "
               "is exposed to all stakeholders."))
    b.append(p("“This visible-from-anywhere information allows authorized "
               "users to provide the correct input, management and dollar "
               "accountability skills that will provide excellent "
               "comfort/energy performance with total accountability."))
    b.append(p("“A Web-based presentation of dynamic building information "
               "allows not only operators to operate from anywhere with full "
               "functionality, it allows interaction of contractors, equipment "
               "suppliers, and consultants to provide valuable feedback and "
               "feed-forward information to the building operating equation. "
               "Upper management can also participate by having browser-based "
               "bottom line screens that provide the dynamic proof of the "
               "success or failure of building performance."))
    b.append(p("“This new concentration and amplification of existing "
               "building operational resources and personnel will provide a "
               "strong re-focus on the values of good operating principles."))
    b.append(p("“This focus will cause management and operations to "
               "re-establish communications on what is important and what is "
               "required to achieve cost effective excellent building "
               "operations.”"))

    b.append(h4("17.7 Summary", "17.7 Summary"))
    b.append(p("We are witnessing a large building automation industry "
               "converging with corporate enterprises. As technologies "
               "converge, clients' expectations are fueled by the ease of "
               "access and freedom of information on the Internet. The scope "
               "has increased to encompass environmental control, energy "
               "metering/accounting systems, lighting control, life "
               "safety/fire, security, communications, high tech tools, Web "
               "resources, and interactive information systems. With the "
               "trend towards IT-type solutions, video, card readers, and "
               "enterprise-based solutions are all becoming an active part of "
               "what is now called building automation."))

    b.append(h4("17.8 Resources to Learn More",
                "17.8 Resources to Learn More"))
    b.append(p("Below are some of the resources available free with the "
               "online magazine, AutomatedBuildings.com "
               "(http://www.automatedbuildings.com), that will help you learn "
               "more about the industry. The magazine is updated monthly and "
               "provides connection to almost all the dot coms in the evolving "
               "automated building industry."))

    b.append(p("Automated Building Systems Education"))
    b.append(p("http://www.automatedbuildings.com/frame_education.htm"))
    b.append(p("The rapid changing Automated Building industry has always "
               "required that all players be constantly re-educating "
               "themselves to keep current, but never has there been a time "
               "when this is so important."))

    b.append(p("Technology Roadmap for Intelligent Buildings"))
    b.append(p("http://www.automatedbuildings.com/news/jan03/review/roadmap.htm"))
    b.append(p("This 60-page glossy roadmap also available in a (66 pages) "
               "Adobe Acrobat PDF, 2.3 MB file is an excellent starting point "
               "for our large building automation industry to begin its "
               "reinvention and repackaging and to get on with the task of "
               "helping create an even better roadmap."))

    b.append(p("Intelligent Building Ranking System"))
    b.append(p("This Task Force is developing an online tool intended to "
               "assist building owners/managers, the commercial real estate "
               "industry, and other industry stakeholders to assess the level "
               "of integrated systems within a building (a Building "
               "Intelligence Quotient - BIQ). A comprehensive list of "
               "intelligent building criteria has been developed as well as a "
               "“ranking matrix.” The next phase of this project is to develop "
               "content detail on each line item in the matrix to be available "
               "as part of the online tool for ease of use by all industry "
               "stakeholders."))

    b.append(p("Middleware White Paper"))
    b.append(p("The paper defines middleware and describes a number of case "
               "studies where middleware has provided a solution to integrate "
               "new intelligent building technology implementations with "
               "legacy systems."))

    b.append(p("Building Control Network Protocols White Paper"))
    b.append(p("Communications protocols are simply a means by which "
               "different systems may communicate. They are the message "
               "formats and procedures used to transfer information, in an "
               "understandable form, from one device, or array of devices, to "
               "another. They permit products from different vendors to "
               "communicate with each other and interact to produce "
               "intelligent integrated building systems and manage and "
               "interface with these products as if the same vendor supplied "
               "them all. This paper, prepared by the Continental Automated "
               "Building Association (CABA) Intelligent &amp; Integrated "
               "Buildings Council Building Protocol Task Group explores four "
               "of the most common protocols used today and compares a number "
               "of the parameters that “assist the large building industry to "
               "understand the strengths and overall features of the building "
               "control communication protocols that are available for use in "
               "designing and implementing an “Intelligent Building.” CABA "
               "Resources can be found at: "
               "http://www.caba.org/councils/council-pubs.html"))

    b.append(p("Best-Practices Guide for Evaluating IBT"))
    b.append(p("This guide, authored by Kenneth P. Wacks, Ph.D., builds upon "
               "the Technology Roadmap for Intelligent Building Technology. "
               "This paper consists of criteria by which intelligent building "
               "technologies can be evaluated. The topics in this guide are "
               "important for various audiences, such as building owners and "
               "managers, intelligent building designers, and installers."))

    b.append(p("The Builconn Story"))
    b.append(p("http://www.automatedbuildings.com/news/mar03/articles/builconn/bcon.htm"))
    b.append(p("BuilConn intends to help integrators deliver a pragmatic "
               "approach to integration, not product or technology based, but "
               "solutions oriented."))

    b.append(p("Bring the Power of the Internet"))
    b.append(p("http://www.automatedbuildings.com/news/jul00/articles/tridium/trid.htm"))
    b.append(p("Perhaps no other technology has had the profound impact on "
               "virtually everything we do than the Internet. It is changing "
               "the way we make purchases, the way transactions are conducted "
               "between businesses, the way in which we obtain information, "
               "and the way we communicate with one another. The above article "
               "discusses how the power of the Internet is being adapted to "
               "real-time control and automation systems."))

    return "".join(b)
