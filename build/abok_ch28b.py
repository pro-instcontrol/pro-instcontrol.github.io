# -*- coding: utf-8 -*-
"""ABOK Unit 28 - Data Management.

Middle prose module: sections 28.7 through 28.10 (PDF pp.358-362,
printed pp.366-370), in Vietnamese and English. Figures 28-6 through
28-10 are inserted at their first prose mentions. The integration shell
supplies the title page, the remaining sections, the references, the
author bio, the source note and the copyright line.
"""
from abok_common import h4, p, ul, fig
import abokfig28 as F


def body_vi():
    b = []

    b.append(h4("28.7 Lưu trữ và truy xuất dữ liệu",
                "28.7 Data Storage and Retrieval"))
    b.append(p("Lượng dung lượng đĩa mà một cơ sở dữ liệu cần phụ thuộc "
               "vào một số yếu tố:"))
    b.append(ul([
        "số bản ghi trong cơ sở dữ liệu",
        "số trường trong mỗi bản ghi",
        "lượng và loại thông tin trong mỗi trường",
        "thời gian thông tin được lưu giữ trong cơ sở dữ liệu",
    ]))
    b.append(p("Mặc dù bộ nhớ lưu trữ lớn của máy tính đã tăng nhanh về "
               "kích thước và giảm mạnh về chi phí trong vài thập kỷ qua, "
               "sự khéo léo của con người trong việc tìm ra các cách dùng "
               "mới cho khối lượng dữ liệu lớn cũng theo kịp. Các cơ sở dữ "
               "liệu cực lớn, chẳng hạn như loại được tập đoàn bán lẻ "
               "Wal-Mart dùng để theo dõi xu hướng mua hàng của khách, hiện "
               "chiếm nhiều terabyte (nghìn tỷ byte) dung lượng lưu trữ."))
    b.append(p("Quản lý những cơ sở dữ liệu lớn như vậy đặt ra nhiều thách "
               "thức. Chỉ riêng việc truy vấn một cơ sở dữ liệu nhiều "
               "terabyte cũng có thể trở nên chậm một cách khó chịu. Các "
               "mối quan hệ quan trọng giữa dữ liệu có thể bị che giấu bởi "
               "chính khối lượng dữ liệu khổng lồ. Để giải quyết những vấn "
               "đề này, các kỹ thuật khai thác dữ liệu (data mining) đã được "
               "phát triển nhằm khám phá các khối thông tin lớn và truy "
               "xuất những thông tin đáng quan tâm. Việc đảm bảo dữ liệu "
               "nhất quán và không có lỗi trong một cơ sở dữ liệu có thể "
               "trải qua hàng triệu lần sửa đổi mỗi ngày là một vấn đề "
               "khác."))
    b.append(p("Một nhóm thách thức khác phát sinh khi hai hoặc nhiều cơ "
               "sở dữ liệu được phát triển riêng biệt được kết nối hoặc "
               "sáp nhập. Ví dụ, việc sáp nhập hai công ty thường dẫn đến "
               "nhu cầu hợp nhất cơ sở dữ liệu của họ. Ngay cả trong một "
               "công ty, khi nhận thức ngày càng rõ về cơ hội có thể nắm "
               "bắt từ việc khai thác tài sản dữ liệu của mình, ban quản lý "
               "có thể tiến hành tích hợp toàn bộ dữ liệu của công ty vào "
               "một kho dữ liệu (data warehouse) rộng lớn và mạnh mẽ. Các "
               "dự án tích hợp như vậy gần như luôn kéo dài và tốn kém, với "
               "tỷ lệ thất bại cao. Nhưng khi thành công, chúng mang lại "
               "cho công ty một nguồn tài nguyên dữ liệu mạnh mẽ."))
    b.append(p("Để giảm nhu cầu lưu trữ dữ liệu, đặc biệt với dữ liệu quá "
               "trình hoặc dữ liệu số khác, người ta thường dùng các kỹ "
               "thuật lấy mẫu, lọc và nén dữ liệu. Nếu một giá trị của biến "
               "quá trình được ghi nhận sau mỗi 10 phút thay vì mỗi phút, "
               "phép tính đơn giản cho thấy chỉ 10% thể tích dữ liệu ban "
               "đầu cần được lưu trữ. Tuy nhiên, phải trả giá cho sự giảm "
               "này: mất đi mọi ghi chép về sự biến thiên của quá trình "
               "trên thang thời gian ngắn hơn 10 phút, và khả năng tạo ra "
               "các tần số giả (aliasing) bởi một số phương pháp phân tích "
               "dữ liệu."))
    b.append(p("Lọc dữ liệu thường được dùng để loại bỏ một số giá trị, "
               "hoặc một số loại biến thiên, được đánh giá là nhiễu. Ví dụ, "
               "các giá trị nằm ngoài một phạm vi định sẵn, hoặc các thay "
               "đổi diễn ra nhanh hơn một tốc độ nhất định, có thể bị loại "
               "bỏ."))
    b.append(p("Các thuật toán nén dữ liệu xác định một dải biến thiên "
               "quanh các giá trị gần đây nhất của một biến và chỉ ghi "
               "nhận sự thay đổi của biến đó khi giá trị của nó đi ra ngoài "
               "dải (xem Hình 28-6). Về cơ bản, thuật toán xác định một "
               "“dải chết” (dead band) quanh vài giá trị gần nhất và coi "
               "mọi thay đổi bên trong dải đó là không đáng kể. Sau khi một "
               "giá trị mới được ghi nhận, nó được dùng để xác định lại "
               "dải chết nén, để dải này đi theo các xu hướng dài hạn của "
               "biến. Nhiều biến thể trong họ kỹ thuật này đảm bảo một giá "
               "trị vẫn được ghi nhận theo định kỳ dù không có thay đổi "
               "đáng kể nào xảy ra, hoặc điều chỉnh độ rộng và độ nhạy của "
               "dải chết trong những giai đoạn giá trị biến thay đổi "
               "nhanh."))
    b.append(fig(6, F.fig_f286()))

    b.append(h4("28.8 Vận hành cơ sở dữ liệu",
                "28.8 Database Operations"))
    b.append(p("Cách truyền thống để vận hành một cơ sở dữ liệu, chẳng hạn "
               "như cơ sở dữ liệu khách hàng trong bộ phận mua hàng, là "
               "duy trì một tệp chính chứa toàn bộ thông tin đã nhập cho "
               "đến nay, sau đó định kỳ cập nhật cơ sở dữ liệu bằng một tệp "
               "giao dịch chứa thông tin mới. Trường khóa trong mỗi bản ghi "
               "giao dịch được đối chiếu với trường khóa của từng bản ghi "
               "trong tệp chính để xác định bản ghi cần sửa đổi. Sau đó, "
               "thông tin mới từ bản ghi giao dịch được ghi vào tệp chính, "
               "ghi đè lên thông tin cũ (xem Hình 28-7). Cách tiếp cận này "
               "rất phù hợp với những tình huống mà thông tin thay đổi "
               "tương đối chậm và việc không có thông tin cập nhật đến từng "
               "phút không gây hậu quả nghiêm trọng. Các giao dịch thường "
               "được chạy theo lô, từ một đến vài lần mỗi ngày."))
    b.append(fig(7, F.fig_f287()))
    b.append(p("Khi sức mạnh máy tính tăng lên và giao diện người dùng "
               "được cải thiện, các cơ sở dữ liệu cập nhật tương tác trở "
               "nên phổ biến hơn. Trong trường hợp này, một nhân viên nhập "
               "liệu gõ các giao dịch vào một biểu mẫu trên màn hình, trực "
               "tiếp sửa đổi tệp chính bên dưới. Các kiểm tra tích hợp về "
               "phạm vi và tính nhất quán trên mỗi trường giúp giảm thiểu "
               "khả năng nhập sai dữ liệu. Với sự xuất hiện của các mạng "
               "máy tính nhanh và đáng tin cậy cùng các thiết bị từ xa "
               "thông minh, các mục giao dịch có thể đến từ các gói phần "
               "mềm khác, máy tính khác hoặc thiết bị điện tử cầm tay, "
               "thường không cần sự can thiệp của con người. Giờ đây cơ sở "
               "dữ liệu có thể được giữ cập nhật theo đúng nghĩa từng phút, "
               "như trong hệ thống đặt vé máy bay."))
    b.append(p("Vì một yêu cầu cập nhật giờ có thể đến cho bất kỳ bản ghi "
               "nào vào bất kỳ thời điểm nào (khác với môi trường lô cũ, nơi "
               "một quản trị viên máy tính kiểm soát thời điểm cập nhật), "
               "nên phải phòng ngừa nguy cơ hai người hoặc hai thiết bị "
               "cùng lúc cố gắng cập nhật cùng một thông tin. Các cơ chế "
               "khóa tệp và khóa bản ghi được phát triển để chặn quyền "
               "truy cập vào một tệp hoặc bản ghi đang được sửa đổi, ngăn "
               "người dùng khác thao tác trên đó cho đến khi người dùng "
               "đầu tiên hoàn tất thay đổi."))
    b.append(p("Các thao tác khác của cơ sở dữ liệu gồm tìm kiếm các bản "
               "ghi thỏa điều kiện nhất định (ví dụ, có giá trị của một "
               "biến lớn hơn một ngưỡng) hoặc sắp xếp cơ sở dữ liệu (đưa "
               "các bản ghi sang một thứ tự khác). Việc tìm kiếm được thực "
               "hiện qua các truy vấn, như đã thảo luận. Một lần sắp xếp có "
               "thể theo thứ tự tăng (ví dụ, A đến Z) hoặc giảm (Z đến A). "
               "Bạn cũng có thể sắp xếp lồng nhau (ví dụ, số khoản tính phí "
               "trong phòng ban) (xem Hình 28-8)."))
    b.append(fig(8, F.fig_f288()))

    b.append(h4("28.9 Yêu cầu đặc biệt của cơ sở dữ liệu quá trình thời "
                "gian thực",
                "28.9 Special Requirements of Real-Time Process Databases"))
    b.append(p("Khi nguồn dữ liệu là một quá trình công nghiệp thời gian "
               "thực, phát sinh nhiều mối quan tâm mới. Mỗi phần dữ liệu "
               "trong cơ sở dữ liệu quá trình thời gian thực giờ đây đều "
               "gắn với một dấu thời gian và một vị trí trong nhà máy, và "
               "thông tin đó phải được lưu giữ cùng với dữ liệu. Một chỉ "
               "số đọc của quá trình thời gian thực cũng có “ngày hết "
               "hạn” (expiry date), và các ứng dụng dùng chỉ số đó phải "
               "kiểm tra rằng nó vẫn còn tốt trước khi sử dụng. Trong nhiều "
               "trường hợp, dữ liệu còn đến từ các thiết bị đo, làm phát "
               "sinh lo ngại về độ chính xác và độ tin cậy."))
    b.append(p("Trong trường hợp quá trình liên tục, các giá trị trong cơ "
               "sở dữ liệu là các mẫu của một biến quá trình luôn thay đổi. "
               "Mọi thay đổi xảy ra với biến giữa các thời điểm lấy mẫu sẽ "
               "bị mất. Quyết định về tần suất lấy mẫu là một sự đánh đổi "
               "giữa nhiều thông tin hơn (tốc độ lấy mẫu cao hơn) và lưu "
               "trữ dữ liệu gọn hơn (tốc độ lấy mẫu thấp hơn). Nhiều cơ sở "
               "dữ liệu quá trình cho phép bạn nén dữ liệu, như đã thảo "
               "luận ở trên, để lưu được nhiều hơn trong cùng một dung "
               "lượng đĩa."))
    b.append(p("Một tính năng cực kỳ quan trọng khác của cơ sở dữ liệu quá "
               "trình thời gian thực là khả năng phục hồi sau các sự cố "
               "máy tính và quá trình, tiếp tục cung cấp ít nhất một tập "
               "thông tin cơ bản về quá trình để hỗ trợ điều kiện vận hành "
               "dự phòng an toàn, hoặc một quá trình tắt máy có trật tự. "
               "Một nhà máy quá trình không có xa xỉ chuyện dành hàng giờ "
               "hoặc hàng ngày để xây dựng lại một cơ sở dữ liệu bị hỏng."))
    b.append(p("Hầu hết các nhà máy có cơ sở dữ liệu quá trình thời gian "
               "thực đều lưu trữ dữ liệu như một lịch sử hoạt động quá khứ "
               "của quá trình. Dữ liệu gần đây có thể được giữ trong bộ nhớ "
               "đĩa trên các máy tính vận hành và điều khiển của nhà máy; "
               "dữ liệu cũ hơn có thể được ghi vào một ổ đĩa ngoại tuyến "
               "hoặc phương tiện lưu trữ như đĩa CD. Với chi phí thấp hiện "
               "nay của bộ nhớ lớn, gần như không có lý do gì để không lưu "
               "giữ dữ liệu quá trình trong nhiều năm."))

    b.append(h4("28.10 Các vấn đề về chất lượng dữ liệu",
                "28.10 Data Quality Issues"))
    b.append(p("Chất lượng dữ liệu là vấn đề phù hợp với mục đích sử dụng. "
               "Dữ liệu bạn cần để lập báo cáo chất lượng nước cho một cơ "
               "quan chính phủ sẽ khác với dữ liệu cần để điều khiển phản "
               "ứng nhanh ở đầu ướt của máy làm giấy. Theo nghĩa rộng nhất, "
               "chất lượng dữ liệu không chỉ gồm các thuộc tính của chính "
               "con số, mà còn gồm mức độ dễ truy cập, dễ hiểu và dễ sử "
               "dụng của chúng trong môi trường cơ sở dữ liệu. Hình 28-9 "
               "cho thấy một số thước đo, hay khía cạnh, của chất lượng dữ "
               "liệu."))
    b.append(fig(9, F.fig_f289()))
    b.append(p("Bốn nhóm chất lượng cùng các thước đo của chúng là:"))
    b.append(ul([
        "Nội tại (Intrinsic): Độ chính xác, Tính khách quan, Tính đáng tin, "
        "Danh tiếng",
        "Khả năng truy cập (Accessibility): Truy cập, Bảo mật",
        "Ngữ cảnh (Contextual): Mức độ liên quan, Giá trị gia tăng, Tính "
        "kịp thời, Tính đầy đủ, Lượng dữ liệu",
        "Biểu diễn (Representational): Tính diễn giải được, Dễ hiểu, Biểu "
        "diễn ngắn gọn, Biểu diễn nhất quán",
    ]))
    b.append(p("Dữ liệu từ các nhà máy công nghiệp thường có chất lượng "
               "kém. Các thiết bị đo hoặc đường truyền thông bị trục trặc "
               "có thể tạo ra những đoạn giá trị bị thiếu cho một biến nhất "
               "định. Các giá trị ngoại lệ (giá trị nằm xa ngoài phạm vi) "
               "có thể do lỗi chép tay, trục trặc liên lạc hoặc cảm biến "
               "hỏng. Một cảm biến hoặc đường truyền thỉnh thoảng không "
               "đáng tin có thể tạo ra chuỗi dữ liệu với biến thiên nhiễu "
               "quá mức. Dữ liệu từ bên trong một vòng điều khiển kín có "
               "thể phản ánh tác động của các hành động điều khiển thay vì "
               "biến thiên nội tại của quá trình. Hình 28-10 minh họa một "
               "số vấn đề có thể tồn tại trong dữ liệu quá trình."))
    b.append(fig(10, F.fig_f2810()))
    b.append(p("Bốn vấn đề thường gặp với dữ liệu quá trình là:"))
    b.append(ul([
        "Giá trị bị thiếu.",
        "Giá trị ngoài phạm vi (giá trị ngoại lệ).",
        "Biến thiên không đủ.",
        "Biến thiên quá mức (nhiễu).",
    ]))
    b.append(p("Tất cả những yếu tố này có nghĩa là dữ liệu thường phải "
               "được tiền xử lý kỹ trước khi phân tích thống kê hoặc phân "
               "tích khác. Trong một số trường hợp, phải hiệu chỉnh những "
               "vấn đề dữ liệu nghiêm trọng nhất và lấy một chuỗi chỉ số "
               "đọc thứ hai trước khi có thể bắt đầu phân tích."))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("28.7 Data Storage and Retrieval",
                "28.7 Data Storage and Retrieval"))
    b.append(p("How much disk storage a database requires depends on "
               "several factors:"))
    b.append(ul([
        "the number of records in the database",
        "the number of fields in each record",
        "the amount and type of information in each field",
        "how long information is retained in the database",
    ]))
    b.append(p("Although computer mass storage has rapidly expanded in "
               "size and decreased in cost over the last few decades, human "
               "ingenuity in finding new uses for large quantities of data "
               "has steadily kept pace. Very large databases such as those "
               "used by retail giant Wal-Mart to track customer buying "
               "trends now occupy many terabytes (trillions of bytes) of "
               "storage space."))
    b.append(p("Managing such large databases poses a number of challenges. "
               "The simple act of querying a multi-terabyte database can "
               "become annoyingly slow. Important data relationships can be "
               "concealed by the sheer volume of data. As a response to "
               "these problems, data mining techniques have been developed "
               "to explore these large masses of information and retrieve "
               "information of interest. Assuring consistent and error-free "
               "data in a database which may experience millions of "
               "modifications per day is another problem."))
    b.append(p("Another set of challenges arises when two or more databases "
               "that were developed separately are interconnected or "
               "merged. For example, the merger of two companies often "
               "results in the need to combine their databases. Even within "
               "a single company, as awareness grows of the opportunities "
               "that can be seized by leveraging their data assets, "
               "management may undertake to integrate all the company’s "
               "data into a vast and powerful data warehouse. Such "
               "integration projects are almost always long and costly, and "
               "the failure rate is high. But, when successful, they provide "
               "the company with a powerful data resource."))
    b.append(p("To reduce data storage needs, especially with process or "
               "other numerical data, data sampling, filtering and "
               "compression techniques are often used. If a reading is "
               "taken on a process variable every 10 minutes as opposed to "
               "every minute, simple arithmetic will tell you that only "
               "10% of the original data volume will need to be stored. "
               "However, a price is paid for this reduction: loss of any "
               "record of process variability on a timescale shorter than "
               "10 minutes, and possible generation of spurious frequencies "
               "(aliasing) by certain data analytic methods."))
    b.append(p("Data filtering is often used to eliminate certain values, "
               "or certain kinds of variability, that are judged to be "
               "noise. For example, values outside a predefined range, or "
               "changes occurring faster than a certain rate, may be "
               "removed."))
    b.append(p("Data compression algorithms define a band of variation "
               "around the most recent values of a variable and record a "
               "change in that variable only when its value moves outside "
               "the band (see Figure 28-6). Essentially the algorithm "
               "defines a “dead band” around the last few values and "
               "considers any change within that band to be insignificant. "
               "Once a new value is recorded, it is used to redefine the "
               "compression dead band, so it will follow longer-term trends "
               "in the variable. Detail variations in this family of "
               "techniques ensure a value is recorded from time to time "
               "even if no significant change is taking place, or adjust "
               "the width and sensitivity of the dead band during times of "
               "rapid change in variable values."))
    b.append(fig(6, F.fig_f286()))

    b.append(h4("28.8 Database Operations", "28.8 Database Operations"))
    b.append(p("The classic way of operating on a database, such as a "
               "customer database in a purchasing department, is to "
               "maintain a master file containing all the information "
               "entered so far, and then periodically update the database "
               "using a transaction file containing new information. The "
               "key field in each transaction record is tested against the "
               "key field of each record in the master file to identify the "
               "record that needs to be modified. Then the new information "
               "from the transaction record is written into the master "
               "file, overwriting the old information (see Figure 28-7). "
               "This approach is well suited to situations where the "
               "information changes relatively slowly and the penalties "
               "for not having up-to-the-minute information are not severe. "
               "Transactions are typically run in batches one to several "
               "times a day."))
    b.append(fig(7, F.fig_f287()))
    b.append(p("As available computer power increased and user interfaces "
               "improved, interactively updated databases became more "
               "common. In this case, a data entry worker types transactions "
               "into an on-screen form, directly modifying the underlying "
               "master file. Built-in range and consistency checks on each "
               "field minimize the chances of entering incorrect data. With "
               "the advent of fast, reliable computer networks and "
               "intelligent remote devices, transaction entries may come "
               "from other software packages, other computers, or portable "
               "electronic devices, often without human intervention. "
               "Databases can now be kept literally up-to-the-minute, as in "
               "airline reservation systems."))
    b.append(p("Since an update request can now arrive for any record at "
               "any moment (as opposed to the old batch environment where a "
               "computer administrator controlled when updates happened), "
               "the risk of two people or devices trying to update the same "
               "information at the same time has to be guarded against. File "
               "and record locking schemes were developed to block access "
               "to a file or record under modification, preventing other "
               "users from operating on it until the first user’s changes "
               "were complete."))
    b.append(p("Other database operations include searching for records "
               "meeting certain criteria (e.g., with values for a certain "
               "variable greater than a threshold) or sorting the database "
               "(putting the records in a different order). Searching is "
               "done via queries, as already discussed. A sort can be in "
               "ascending order (e.g., A to Z) or descending order (Z to "
               "A). You can also do a sort within a sort (e.g., charge "
               "number within department) (see Figure 28-8)."))
    b.append(fig(8, F.fig_f288()))

    b.append(h4("28.9 Special Requirements of Real-Time Process Databases",
                "28.9 Special Requirements of Real-Time Process Databases"))
    b.append(p("When the data source is a real-time industrial process, a "
               "number of new concerns arise. Every piece of data in a "
               "real-time process database is now associated with a "
               "timestamp and a location in the plant, and that information "
               "must be retained with the data. A real-time process reading "
               "also has an “expiry date” and applications that use that "
               "reading must verify that it is still good before using it. "
               "Data also come in many cases from measuring instruments "
               "which introduce concerns about accuracy and reliability."))
    b.append(p("In the case of a continuous process, the values in the "
               "database represent samples of a constantly changing process "
               "variable. Any changes that occur in the variable between "
               "sample times will be lost. The decision on sampling "
               "frequency is a trade-off between more information (higher "
               "sampling rate) and compact data storage (lower sampling "
               "rate). Many process databases allow you to compress the "
               "data, as discussed earlier, to store more in a given amount "
               "of disk space."))
    b.append(p("Another critically important feature of a real-time process "
               "database is the ability to recover from computer and process "
               "upsets and continue to provide at least a basic set of "
               "process information to support a safe fallback operating "
               "condition, or else an orderly shutdown. A process plant does "
               "not have the luxury of taking hours or days to rebuild a "
               "corrupted database."))
    b.append(p("Most plants with real-time process databases archive the "
               "data as a history of past process operation. Recent data may "
               "be retained in disk storage in the plant’s operating and "
               "control computers; older data may be written onto an "
               "offline disk drive or archival storage media such as CDs. "
               "With today’s low costs for mass storage, there is little "
               "excuse not to retain process data for many years."))

    b.append(h4("28.10 Data Quality Issues", "28.10 Data Quality Issues"))
    b.append(p("Data quality is a matter of fitness for intended use. The "
               "data you need to prepare a water quality report for a "
               "governmental body will be different from the data required "
               "for fast-response control of a paper-machine wet end. In the "
               "broadest sense, data quality includes not only attributes of "
               "the numbers themselves, but how accessible, understandable "
               "and usable they are in their database environment. Figure "
               "28-9 shows some of the dimensions, or aspects, of data "
               "quality."))
    b.append(fig(9, F.fig_f289()))
    b.append(p("The four quality categories and their dimensions are:"))
    b.append(ul([
        "Intrinsic: Accuracy, Objectivity, Believability, Reputation",
        "Accessibility: Access, Security",
        "Contextual: Relevancy, Value-Added, Timeliness, Completeness, "
        "Amount of Data",
        "Representational: Interpretability, Ease of understanding, Concise "
        "representation, Consistent representation",
    ]))
    b.append(p("Data from industrial plants is often of poor quality. "
               "Malfunctioning instruments or communication links may create "
               "ranges of missing values for a particular variable. Outliers "
               "(values which are grossly out-of-range) may result from "
               "transcription errors, communication glitches, or sensor "
               "malfunctions. An intermittently unreliable sensor or link "
               "may generate a data series with excessive noise variability. "
               "Data from within a closed control loop may reflect the "
               "impact of control actions rather than intrinsic process "
               "variability. Figure 28-10 illustrates some of the problems "
               "that may exist in process data."))
    b.append(fig(10, F.fig_f2810()))
    b.append(p("The four common problems with process data quality are:"))
    b.append(ul([
        "Missing values.",
        "Out-of-range values (outliers).",
        "Insufficient variability.",
        "Excessive (noise) variability.",
    ]))
    b.append(p("All these factors mean that data must often be extensively "
               "preprocessed before statistical or other analysis. In some "
               "cases, the worst data problems must be corrected and a "
               "second series of readings taken before analysis can begin."))

    return "".join(b)
