# -*- coding: utf-8 -*-
"""ABOK Unit 28 - Data Management.

Final prose module C: sections 28.11 through 28.15 (PDF pp.363-364,
printed pp.371-372), in Vietnamese and English. It owns the seven-item
reference list of 28.15. The integration shell supplies the title page,
modules A and B, the About the Author heading and bio, the source note
and the copyright line. Each language body has exactly five h4 headings
and the same ordered sequence of markup calls.
"""
from abok_common import h4, p, ul, refs

REFS = [
    "Date, C. J. <i>An Introduction to Database Systems</i>. Seventh "
    "Edition. Addison Wesley Longman, 1999.",
    "Gray, J. <i>“Evolution of Data Management.”</i> <i>IEEE Computer</i>, "
    "October 1999. pp. 38-46.",
    "Harrington, J. L. <i>Relational Database Design Clearly Explained</i>. "
    "Second Edition. Morgan Kaufmann, 2002.",
    "Litwin, P. <i>Fundamentals of Relational Database Design</i>. 2003. "
    "http://r937.com/relational.html.",
    "Stankovic, J.A., S. H. Son, J. Hansson. <i>“Misconceptions About "
    "Real-Time Data Bases.”</i> <i>IEEE Computer</i>, June 1999. "
    "pp. 29-36.",
    "Strong, D. M., Y. W. Lee, R. Y. Wang. <i>“Data Quality in Context.”</i> "
    "<i>Communications of the ACM</i>. Vol. 40, no. 5 (May 1997). "
    "pp. 103-110.",
    "Wang, R. Y., V. C. Storey, C. P. Firth. <i>“A Framework for Analysis "
    "of Data Quality Research.”</i> <i>IEEE Transactions on Knowledge and "
    "Data Engineering</i>. Vol. 7 (1995), no. 4. pp. 623-640.",
]


def body_vi():
    b = []

    b.append(h4("28.11 Phần mềm cơ sở dữ liệu",
                "28.11 Database Software"))
    b.append(p("Nhiều cơ sở dữ liệu hữu ích được xây dựng bằng phần mềm có "
               "sẵn trên thị trường như MS Excel và MS Access. Miễn là yêu "
               "cầu truy vấn và báo cáo ở mức khiêm tốn và không cần tương "
               "tác thời gian thực với các máy tính hoặc thiết bị khác, "
               "đây có thể là một cách tiếp cận khả thi và chi phí thấp."))
    b.append(p("Bước tiếp theo về mức độ tinh vi là các cơ sở dữ liệu thương "
               "mại đa dụng như Oracle. Nếu bạn chọn một cơ sở dữ liệu là "
               "tiêu chuẩn của công ty, cơ sở dữ liệu của bạn có thể hoạt "
               "động liền mạch với phần còn lại của môi trường dữ liệu "
               "doanh nghiệp và khai thác toàn bộ sức mạnh của các tính "
               "năng truy vấn và lập báo cáo. Tuy nhiên, cơ sở dữ liệu "
               "thương mại vẫn chưa cung cấp nhiều tính năng cần thiết "
               "trong môi trường quá trình thời gian thực. Có một số gói "
               "phần mềm hệ thống thông tin quá trình thời gian thực, hoặc "
               "có phạm vi chung, hoặc được thiết kế cho các ngành công "
               "nghiệp cụ thể. Chúng có thể chạy ngoại tuyến hoặc được "
               "tích hợp hoàn toàn với hệ thống điều khiển và lập báo cáo "
               "trên toàn nhà máy. Tất nhiên, mỗi cấp độ tinh vi hơn thường "
               "kéo theo chi phí và độ phức tạp tương ứng tăng lên."))

    b.append(h4("28.12 Tài liệu hóa dữ liệu", "28.12 Data Documentation"))
    b.append(p("Tài liệu hóa dữ liệu đầy đủ là một phần thường bị bỏ quên "
               "trong thiết kế cơ sở dữ liệu. Một cơ sở dữ liệu chỉ là một "
               "khối số vô nghĩa nếu nội dung của nó không thể liên kết "
               "với các quá trình và sản phẩm trong nhà máy hoặc văn phòng "
               "của bạn. Tài liệu tốt đặc biệt quan trọng đối với các "
               "trường số như giá trị biến quá trình. Tối thiểu, cần có các "
               "thông tin sau: vị trí và tần suất của phép đo; số thẻ nếu "
               "có; cách giá trị được thu nhận (cảm biến, phép thử trong "
               "phòng thí nghiệm, chỉ số trên bảng điều khiển, …); giá trị "
               "vận hành điển hình và phạm vi bình thường; độ chính xác và "
               "độ tin cậy của phép đo; và bất kỳ bộ điều khiển nào mà "
               "hoạt động của chúng có thể ảnh hưởng đến phép đo. Thời gian "
               "trễ của quá trình là thông tin hữu ích, vì nó cho phép bạn "
               "trễ các giá trị và phát hiện các tương quan bao gồm cả độ "
               "lệch thời gian. Một sơ đồ quá trình với các vị trí đo được "
               "đánh dấu cũng là một phần bổ trợ hữu ích cho cơ sở dữ liệu."))

    b.append(h4("28.13 Bảo trì cơ sở dữ liệu",
                "28.13 Database Maintenance"))
    b.append(p("Việc bảo trì định kỳ cơ bản bao gồm kiểm tra dữ liệu thường "
               "xuyên để phát hiện dữ liệu ngoài phạm vi và các bất thường "
               "khác có thể xuất hiện. Thường thì dấu hiệu cảnh báo đầu "
               "tiên về sự cố hoặc mất tín hiệu của cảm biến là sự thay đổi "
               "trong đặc tính của dữ liệu nó tạo ra. Bên cạnh đó, nhu cầu "
               "thay đổi của người dùng chắc chắn sẽ dẫn đến một chuỗi yêu "
               "cầu chỉnh sửa chính bản thân cơ sở dữ liệu hoặc các báo cáo "
               "và chế độ xem mà nó tạo ra. Cần có sự hiểu biết tốt về cấu "
               "trúc và hoạt động của cơ sở dữ liệu để thực hiện những "
               "thay đổi này mà vẫn duy trì được tính toàn vẹn của cơ sở "
               "dữ liệu và khả năng truy cập dữ liệu nhanh chóng, trơn tru."))
    b.append(p("Việc nâng cấp phiên bản phần mềm cơ sở dữ liệu đặt ra một "
               "thách thức bảo trì liên tục. Tất cả các truy vấn và báo cáo "
               "phải được thử nghiệm với phiên bản mới để bảo đảm chúng "
               "vẫn hoạt động, và mọi vấn đề với cấu hình phần cứng hoặc "
               "phần mềm của người dùng cũng như các tương tác với phần "
               "cứng và phần mềm khác trong nhà máy phải được phát hiện và "
               "khắc phục. Có thể cần đào tạo thêm để giúp người dùng tận "
               "dụng các tính năng mới của phần mềm hoặc hiểu sự thay đổi "
               "trong cách tiếp cận một số công việc quen thuộc của họ."))

    b.append(h4("28.14 Bảo mật dữ liệu", "28.14 Data Security"))
    b.append(p("Dữ liệu đã trở thành một nguồn tài nguyên không thể thiếu "
               "đối với các doanh nghiệp và nhà máy sản xuất ngày nay. "
               "Giống như bất kỳ tài sản nào khác của công ty, dữ liệu dễ "
               "bị trộm cắp, hư hỏng hoặc phá hủy. Tuyến phòng thủ đầu "
               "tiên là giáo dục người dùng nhìn nhận dữ liệu xứng đáng "
               "được quan tâm và tôn trọng như các tài sản hữu hình khác "
               "của công ty. Các biện pháp bảo vệ như mật khẩu, tường lửa "
               "và cô lập vật lý các máy chủ cơ sở dữ liệu cùng các thiết "
               "bị lưu trữ chỉ đơn giản là thực hành tốt. Các quy trình "
               "phần mềm có thể thay đổi quyền truy cập, thực hiện các sửa "
               "đổi lớn đối với cơ sở dữ liệu, hoặc trích xuất nội dung cơ "
               "sở dữ liệu sang một môi trường khác chỉ được phép truy cập "
               "bởi những cá nhân được ủy quyền. Việc sao lưu cơ sở dữ liệu "
               "định kỳ, với ít nhất một bản sao được lưu giữ tại địa điểm "
               "khác, sẽ giảm thiểu tối đa mất mát thông tin và khả năng "
               "vận hành trong trường hợp xảy ra sự cố."))

    b.append(h4("28.15 Tài liệu tham khảo", "28.15 References"))
    b.append(refs(REFS))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("28.11 Database Software", "28.11 Database Software"))
    b.append(p("Many useful databases are built using off-the-shelf software "
               "such as MS Excel and MS Access. As long as query and report "
               "requirements are modest and real-time interaction with other "
               "computers or devices is not needed, this can be a viable and "
               "low-cost approach."))
    b.append(p("The next step up in sophistication is general-purpose "
               "business databases such are Oracle. If you choose a database "
               "that is a corporate standard, your database can work "
               "seamlessly with the rest of the enterprise data environment "
               "and use the full power of its query and reporting features. "
               "However, business databases still do not provide many of the "
               "features required in a real-time process environment. A "
               "number of real-time process information system software "
               "packages exist, either general in scope or designed for "
               "particular industries. They may operate offline or else be "
               "fully integrated with the millwide process control and "
               "reporting system. Of course each level of sophistication "
               "tends to entail a corresponding increase in cost and "
               "complexity."))

    b.append(h4("28.12 Data Documentation", "28.12 Data Documentation"))
    b.append(p("Adequate data documentation is a frequently neglected part "
               "of database design. A database is a meaningless mass of "
               "numbers if its contents cannot be linked to the processes "
               "and products in your plant or office. Good documentation is "
               "especially important for numerical fields such as process "
               "variable values. At a minimum, the following information "
               "should be available: location and frequency of the "
               "measurement; tag number if available; how the value is "
               "obtained (sensor, lab test, panel readout, …); typical "
               "operating value and normal range; accuracy and reliability "
               "of the measurement; and any controllers whose operation may "
               "affect the measurement. Process time delays are useful "
               "information, since they allow you to lag values and detect "
               "correlations which include a time offset. A process diagram "
               "with measurement locations marked is also a helpful adjunct "
               "to the database."))

    b.append(h4("28.13 Database Maintenance", "28.13 Database Maintenance"))
    b.append(p("Basic ongoing maintenance involves regular checks of the "
               "data for out-of-range data and other anomalies which may "
               "have crept in. Often the first warning of a sensor "
               "malfunction or dropout is a change in the characteristics "
               "of the data it generates. In addition, changing user needs "
               "are certain to result in a stream of requests for "
               "modifications to the database itself or to the reports and "
               "views it generates. A good understanding of database "
               "structure and functioning are needed to implement these "
               "changes while maintaining database integrity and fast, "
               "smooth data access."))
    b.append(p("Version upgrades in the database software pose an ongoing "
               "maintenance challenge. All queries and reports must be "
               "tested with the new version to make sure they still work, "
               "and any problems with users' hardware or software "
               "configurations or the interactions with other plant "
               "hardware and software must be detected and corrected. "
               "Additional training may be needed to enable users to "
               "benefit from new software features or understand a change "
               "in approach to some of their accustomed tasks."))

    b.append(h4("28.14 Data Security", "28.14 Data Security"))
    b.append(p("Data have become an indispensable resource for today's "
               "businesses and production plants. Like any other corporate "
               "asset, they are vulnerable to theft, corruption or "
               "destruction. The first line of defense is to educate users "
               "to view data as worthy of the same care and respect as "
               "other, more visible corporate assets. Protective measures "
               "such as passwords, firewalls, and physical isolation of the "
               "database servers and storage units are simply good practice. "
               "Software routines that could change access privileges, make "
               "major modifications to the database, or extract database "
               "contents to another medium must be accessible only to "
               "authorized individuals. Regular database backups, with at "
               "least one copy kept offsite, will minimize the loss of "
               "information and operating capability in case of an "
               "incident."))

    b.append(h4("28.15 References", "28.15 References"))
    b.append(refs(REFS))

    return "".join(b)
