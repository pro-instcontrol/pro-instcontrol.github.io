# -*- coding: utf-8 -*-
"""ABOK Unit 28 - Data Management.

Prose writer A: sections 28.1 through 28.6 in Vietnamese and English.
Figures 28-1 through 28-5 are inserted at their first prose mentions.
The integration shell supplies the later sections, the author bio, the
source note and the copyright line.
"""
from abok_common import h4, p, ul, fig
import abokfig28 as F


def body_vi():
    b = []

    b.append(h4("28.1 Giới thiệu", "28.1 Introduction"))
    b.append(p("Dữ liệu là huyết mạch của các hoạt động quá trình công nghiệp. "
               "Không thể đạt được mức hiệu quả, chất lượng, tính linh hoạt "
               "và giảm chi phí cần thiết trong môi trường cạnh tranh ngày "
               "nay nếu thiếu một dòng thông tin chính xác, đáng tin cậy "
               "liên tục."))
    b.append(p("Quản lý dữ liệu tốt bảo đảm thông tin đúng có sẵn vào đúng "
               "thời điểm để đáp ứng nhu cầu của tổ chức. Cơ sở dữ liệu lưu "
               "trữ thông tin đó trong một kho chứa có cấu trúc và cho phép "
               "truy xuất cùng trình bày dễ dàng ở nhiều định dạng khác "
               "nhau."))

    b.append(h4("28.2 Cấu trúc cơ sở dữ liệu", "28.2 Database Structure"))
    b.append(p("Cấu trúc cơ bản của một cơ sở dữ liệu điển hình gồm các bản "
               "ghi và các trường. Một trường chứa một loại thông tin cụ "
               "thể—ví dụ, số đọc từ một thiết bị đo cụ thể hoặc giá trị "
               "của một phép thử trong phòng thí nghiệm cụ thể. Một bản "
               "ghi chứa một tập các giá trị trường liên quan, thường được "
               "lấy tại một thời điểm hoặc gắn với một vị trí trong nhà "
               "máy. Trong một bảng tính, các trường thường là các cột "
               "(biến) còn các bản ghi là các hàng (tập số đọc)."))
    b.append(p("Để theo dõi thông tin trong cơ sở dữ liệu khi nó được xử lý "
               "theo nhiều cách khác nhau, nên chọn một trường khóa để nhận "
               "diện từng bản ghi, cũng như việc con người cần có tên để "
               "có thể gọi tên nhau. Hình 28-1 cho thấy cấu trúc của một "
               "phần của cơ sở dữ liệu quá trình điển hình, với dấu ngày "
               "và giờ làm trường khóa. Các cột gồm `DateTime`, `Impeller "
               "Speed rpm`, `Additive Flowrate, L/min`, `Additive "
               "Concentration ppm`, v.v., với các hàng như `2005-05-20 "
               "02:00` đến `2005-05-20 06:00`."))
    b.append(fig(1, F.fig_f281()))

    b.append(h4("28.3 Quan hệ dữ liệu", "28.3 Data Relationships"))
    b.append(p("Cơ sở dữ liệu mô tả các quan hệ giữa các thực thể, có thể là "
               "gần như bất cứ thứ gì: con người, sản phẩm, máy móc, phép "
               "đo, thanh toán, vận chuyển, v.v. Kiểu quan hệ dữ liệu đơn "
               "giản nhất là một-một, nghĩa là một thực thể a liên kết với "
               "một và chỉ một thực thể b. Ví dụ là tên khách hàng và địa "
               "chỉ kinh doanh."))
    b.append(p("Tuy nhiên, trong một số trường hợp các thực thể có quan hệ "
               "một-nhiều. Một khách hàng có thể đã mua nhiều lần từ công "
               "ty của bạn, nên tên khách hàng và số đơn đặt hàng có quan "
               "hệ một-nhiều. Trong những trường hợp khác lại tồn tại quan "
               "hệ nhiều-nhiều: một nhà cung cấp có thể cung cấp cho bạn "
               "nhiều sản phẩm, và một sản phẩm nhất định có thể được mua "
               "từ nhiều nhà cung cấp. Các nhà thiết kế cơ sở dữ liệu "
               "thường dùng sơ đồ thực thể-quan hệ (Hình 28-2) để minh họa "
               "các liên kết giữa các thực thể dữ liệu, với các thực thể "
               "Customer, Purchaser và Product cùng các thuộc tính như "
               "`Customer-ID`, `Customer-name`, `Customer-street`, "
               "`Customer-city`, `Product-name` và `Catalog-ID`."))
    b.append(fig(2, F.fig_f282()))

    b.append(h4("28.4 Các loại cơ sở dữ liệu", "28.4 Database Types"))
    b.append(p("Loại cơ sở dữ liệu đơn giản nhất được gọi là tệp phẳng, "
               "tương đương điện tử của một ngăn kéo hồ sơ, với một bản "
               "ghi cho mỗi tập hồ sơ và không có cấu trúc bên trong nào "
               "ngoài cấu trúc bảng hai chiều (hàng và cột) của một bảng "
               "tính. Cơ sở dữ liệu tệp phẳng đầy đủ cho nhiều ứng dụng "
               "nhỏ có độ phức tạp thấp."))
    b.append(p("Tuy nhiên, nếu dữ liệu chứa các quan hệ một-nhiều hoặc "
               "nhiều-nhiều, cấu trúc tệp phẳng không thể biểu diễn thỏa "
               "đáng các liên kết đó. Cách dễ làm là sao chép thông tin ở "
               "nhiều nơi, bất cứ nơi nào cần đến. Nhưng nếu làm vậy và "
               "sau đó cần cập nhật thông tin, bạn rất dễ cập nhật ở một "
               "số nơi mà quên mất những nơi khác. Khi đó cơ sở dữ liệu "
               "của bạn chứa thông tin không nhất quán và không chính xác, "
               "dẫn đến các vấn đề như tình trạng hết hàng, thông tin liên "
               "lạc sai của khách hàng và mô tả sản phẩm lỗi thời."))
    b.append(p("Giải pháp tốt hơn là dùng cơ sở dữ liệu quan hệ. Ý tưởng "
               "cốt lõi là TOÀN BỘ thông tin được lưu dưới dạng bảng, cả "
               "bản thân dữ liệu lẫn các quan hệ giữa chúng. Mỗi bảng chứa "
               "một trường khóa dùng để liên kết với các bảng khác. Hình "
               "28-3 minh họa một cơ sở dữ liệu quan hệ chứa dữ liệu về "
               "khách hàng, sản phẩm và đơn đặt hàng của một nhà máy "
               "công nghiệp cụ thể: CUSTOMER với khóa `Customer-ID` và các "
               "trường `Customer-name`, `Customer-address`, "
               "`Customer-agent`; ORDER với khóa `Order-ID` và các trường "
               "`Order-date`, `Order-status`, `Customer-ID`; ORDER_LINE "
               "với khóa `Order-ID` và các trường `Product-ID`, "
               "`Quantity`; PRODUCT với khóa `Product-ID` và các trường "
               "`Product-description`, `Unit-Price`, `In-Stock`, "
               "`Product-Supplier`. Các đặc tả bổ sung mô tả cách cấu trúc "
               "các bảng để cơ sở dữ liệu đáng tin cậy khi sử dụng và bền "
               "vững trước sự hỏng dữ liệu. Mức độ tuân thủ các đặc tả đó "
               "được mô tả theo các cấp dạng chuẩn."))
    b.append(fig(3, F.fig_f283()))

    b.append(h4("28.5 Các nguyên tắc cơ bản của thiết kế cơ sở dữ liệu",
                "28.5 Basics of Database Design"))
    b.append(p("Nguyên tắc cơ bản của thiết kế cơ sở dữ liệu tốt là tạo ra "
               "cơ sở dữ liệu hỗ trợ được các cách sử dụng thông tin mong "
               "muốn. Các yếu tố như kích thước cơ sở dữ liệu, tính biến "
               "động (tần suất thay đổi), kiểu tương tác mong muốn với cơ "
               "sở dữ liệu, cùng kiến thức và kinh nghiệm của người dùng "
               "sẽ ảnh hưởng đến thiết kế cuối cùng."))
    b.append(p("Các trường khóa phải là duy nhất cho mỗi bản ghi. Nếu hai "
               "bản ghi có cùng giá trị khóa, khả năng lớn là các tìm kiếm "
               "sẽ bị sai hướng và mất quyền truy cập vào thông tin quý "
               "giá."))
    b.append(p("Việc định nghĩa các trường khác cũng quan trọng. Bất cứ thứ "
               "gì bạn muốn tìm kiếm hoặc sắp xếp theo đều nên được giữ "
               "trong một trường riêng. Ví dụ, nếu bạn gộp tên và họ lại "
               "với nhau trong một cơ sở dữ liệu nhân sự, bạn sẽ không bao "
               "giờ sắp xếp được theo họ."))

    b.append(h4("28.6 Truy vấn và báo cáo", "28.6 Queries and Reports"))
    b.append(p("Truy vấn là một yêu cầu gửi tới cơ sở dữ liệu nhằm trả về "
               "thông tin khớp với các tiêu chí đã định. Các tiêu chí thường "
               "được diễn đạt dưới dạng biểu thức logic dùng các toán tử "
               "như bằng, lớn hơn, nhỏ hơn, AND và OR. Chỉ các bản ghi mà "
               "tiêu chí đánh giá là TRUE mới được trả về."))
    b.append(p("Truy vấn có thể được thực hiện qua các màn hình tương tác, "
               "hoặc dùng các ngôn ngữ truy vấn như SQL (Standard Query "
               "Language), được phát triển để hỗ trợ việc xây dựng các "
               "truy vấn phức tạp và lưu chúng để dùng lại (cũng như nói "
               "chung để tạo và duy trì cơ sở dữ liệu). Hình 28-4 cho thấy "
               "một truy vấn SQL điển hình: `SELECT PRODUCT_NAME, "
               "PRODUCT_CATEGORY, PRODUCT_SERVICERATING, UNIT_PRICE` / "
               "`FROM PRODUCT_FLOWMETER` / `WHERE (PRODUCT_CATEGORY LIKE "
               "“%Coriolis”` / `AND PRODUCT_SERVICERATING = “%Acid”` / "
               "`AND UNIT_PRICE &lt; 10000;`."))
    b.append(fig(4, F.fig_f284()))
    b.append(p("Báo cáo kéo thông tin đã chọn ra khỏi cơ sở dữ liệu và trình "
               "bày theo một định dạng định trước do một nhóm người dùng "
               "cuối cụ thể mong muốn. Định dạng và yêu cầu dữ liệu của "
               "một báo cáo cụ thể có thể được lưu lại và dùng để tạo lại "
               "báo cáo bao nhiêu lần tùy ý với dữ liệu cập nhật."))
    b.append(p("Có thể dùng màn hình tương tác hoặc ngôn ngữ định nghĩa báo "
               "cáo để tạo báo cáo. Hình 28-5 minh họa một màn hình tạo "
               "báo cáo."))
    b.append(fig(5, F.fig_f285()))

    return "".join(b)


def body_en():
    b = []

    b.append(h4("28.1 Introduction", "28.1 Introduction"))
    b.append(p("Data are the lifeblood of industrial process operations. The "
               "levels of efficiency, quality, flexibility, and cost "
               "reductions needed in today's competitive environment cannot "
               "be achieved without a continuous flow of accurate, reliable "
               "information."))
    b.append(p("Good data management ensures the right information is "
               "available at the right time to answer the needs of the "
               "organization. Databases store this information in a "
               "structured repository and provide for easy retrieval and "
               "presentation in various formats."))

    b.append(h4("28.2 Database Structure", "28.2 Database Structure"))
    b.append(p("The basic structure of a typical database consists of records "
               "and fields. A field contains a specific type of "
               "information—for example, the readings from a particular "
               "instrument or the values of a particular laboratory test. A "
               "record contains a set of related field values, typically "
               "taken at one time or associated with one location in the "
               "plant. In a spreadsheet, the fields would usually be the "
               "columns (variables) and the records would be the rows (sets "
               "of readings)."))
    b.append(p("In order to keep track of the information in the database as "
               "it is manipulated in various ways, it is desirable to choose "
               "a key field to identify each record, much as it is useful "
               "for people to have names so we can address them. Figure "
               "28-1 shows the structure of a portion of a typical process "
               "database, with the date and time stamp as the key field. The "
               "columns include `DateTime`, `Impeller Speed rpm`, `Additive "
               "Flowrate, L/min`, `Additive Concentration ppm`, and so on, "
               "with rows such as `2005-05-20 02:00` through `2005-05-20 "
               "06:00`."))
    b.append(fig(1, F.fig_f281()))

    b.append(h4("28.3 Data Relationships", "28.3 Data Relationships"))
    b.append(p("Databases describe relationships among entities, which can be "
               "just about anything: people, products, machines, "
               "measurements, payments, shipments, and so forth. The "
               "simplest kind of data relationship is one-to-one, meaning "
               "that any one of entity a is associated with one and only one "
               "of entity b. An example would be customer name and business "
               "address."))
    b.append(p("In some cases, however, entities have a one-to-many "
               "relationship. A given customer has probably made multiple "
               "purchases from your company, so customer name and purchase "
               "order number would have a one-to-many relationship. In other "
               "cases, many-to-many relationships exist: a supplier may "
               "provide you with multiple products, and a given product may "
               "be obtained from multiple suppliers. Database designers "
               "frequently use entity-relationship diagrams (Figure 28-2) to "
               "illustrate linkages among data entities, with entities "
               "Customer, Purchaser, and Product and attributes such as "
               "`Customer-ID`, `Customer-name`, `Customer-street`, "
               "`Customer-city`, `Product-name`, and `Catalog-ID`."))
    b.append(fig(2, F.fig_f282()))

    b.append(h4("28.4 Database Types", "28.4 Database Types"))
    b.append(p("The simplest database type is called a flat file, which is an "
               "electronic analogue of a file drawer, with one record per "
               "folder, and no internal structure beyond the two-dimensional "
               "(row and column) tabular structure of a spreadsheet. "
               "Flat-file databases are adequate for many small applications "
               "of low complexity."))
    b.append(p("However, if the data contain one-to-many or many-to-many "
               "relationships, the flat file structure cannot adequately "
               "represent these linkages. The temptation is to reproduce "
               "information in multiple locations, wherever it is needed. "
               "However, if you do this, and you need to update the "
               "information afterwards, it is easy to do so in some places "
               "and forget to do it in others. Then, your databases contain "
               "inconsistent and inaccurate information, leading to problems "
               "such as out-of-stock situations, wrong customer contact "
               "information, and obsolete product descriptions."))
    b.append(p("A better solution is to use a relational database. The "
               "essential concept of a relational database is that ALL "
               "information is stored as tables, both the data themselves "
               "and the relations between them. Each table contains a key "
               "field which is used to link it with other tables. Figure "
               "28-3 illustrates a relational database containing data on "
               "customers, products, and orders for a particular industrial "
               "plant: CUSTOMER with key field `Customer-ID` and fields "
               "`Customer-name`, `Customer-address`, `Customer-agent`; ORDER "
               "with key field `Order-ID` and fields `Order-date`, "
               "`Order-status`, `Customer-ID`; ORDER_LINE with key field "
               "`Order-ID` and fields `Product-ID`, `Quantity`; and PRODUCT "
               "with key field `Product-ID` and fields "
               "`Product-description`, `Unit-Price`, `In-Stock`, "
               "`Product-Supplier`. Additional specifications describe how "
               "the tables in a relational database should be structured so "
               "the database will be reliable in use and robust against data "
               "corruption. The degree of conformity of a database to these "
               "specifications is described in terms of degrees of normal "
               "form."))
    b.append(fig(3, F.fig_f283()))

    b.append(h4("28.5 Basics of Database Design",
                "28.5 Basics of Database Design"))
    b.append(p("The fundamental principle of good database design is to "
               "create a database that will support the desired uses of the "
               "information it contains. Factors such as database size, "
               "volatility (frequency of changes), type of interaction "
               "desired with the database, and the knowledge and experience "
               "of database users will influence the final design."))
    b.append(p("Key fields must be unique to each record. If two records end "
               "up with the same key value, the likely result is misdirected "
               "searches and loss of access to valuable information."))
    b.append(p("Definition of the other fields is also important. Anything "
               "you might want to search or sort on should be kept in its "
               "own field. For example, if you put first name and last name "
               "together in a personnel database, you can never sort by last "
               "name."))

    b.append(h4("28.6 Queries and Reports", "28.6 Queries and Reports"))
    b.append(p("A query is a request to a database to return information "
               "matching specified criteria. The criteria are usually stated "
               "as a logical expression using operators such as equal, "
               "greater than, less than, AND and OR. Only the records for "
               "which the criterion evaluates as TRUE are returned."))
    b.append(p("Queries may be performed via interactive screens, or using "
               "query languages such as SQL (Standard Query Language) which "
               "have been developed to aid in the formulation of complex "
               "queries and their storage for re-use (as well as more broadly "
               "for creating and maintaining databases). Figure 28-4 shows a "
               "typical SQL query: `SELECT PRODUCT_NAME, PRODUCT_CATEGORY, "
               "PRODUCT_SERVICERATING, UNIT_PRICE` / `FROM PRODUCT_FLOWMETER` "
               "/ `WHERE (PRODUCT_CATEGORY LIKE “%Coriolis”` / `AND "
               "PRODUCT_SERVICERATING = “%Acid”` / `AND UNIT_PRICE &lt; "
               "10000;`."))
    b.append(fig(4, F.fig_f284()))
    b.append(p("Reports pull selected information out of a database and "
               "present it in a predefined format as desired by a particular "
               "group of end users. The formatting and data requirements of "
               "a particular report can be stored and used to regenerate the "
               "report as many times as desired using up-to-date data."))
    b.append(p("Interactive screens or a report definition language can be "
               "used to generate reports. Figure 28-5 illustrates a report "
               "generation screen."))
    b.append(fig(5, F.fig_f285()))

    return "".join(b)
