# -*- coding: utf-8 -*-
"""McMillan Ch.22 prose module A — printed pp. 616-619 (PDF pp. 637-640).

Chapter opening and the standards block; 22.1 Basic situation; 22.2 Static
electricity including lightning; 22.2.1 Dealing with static charge through
the Road tankers, Storage tanks and process vessels, drum/chute loading and
Tank cleaning subheads. Ends with the sentence on excluding air or oxygen
for tank cleaning. No chapter h2 (owned by the shell), no reference list, no
figures, tables or eq() blocks. The 22.2.2 heading and its first paragraphs
print on p.619 but belong to module B.
"""
from mcmillan_common import h3, h4, p, note


def body_vi():
    b = []

    # ---- printed p.616: chapter opening. The chapter h2 is owned by the shell.
    b.append(p("<b>BS 5958, Part 1 (1980) and Part 2 (1983)</b><br>"
               "<b>BS 6656 (1986)</b>"))
    b.append(note("<b>Đặc điểm của nguyên bản: khối tiêu chuẩn.</b> Ảnh trang "
                  "in ghi ‘BS 5958, Part 1 (1980) and Part 2 (1983)’ rồi đến "
                  "‘BS 6656 (1986)’; lớp văn bản thô lại xếp ‘BS 6656 (1986)’ "
                  "vào giữa ‘and’ và ‘Part 2 (1983)’. Cả hai bản đều khôi phục "
                  "theo đúng thứ tự in."))
    b.append(p("Hầu hết các nhà máy, xí nghiệp và các lắp đặt tương tự ở một mức "
               "độ nào đó đều có nguy cơ từ bức xạ tần số vô tuyến phát ra từ "
               "các máy phát phủ qua khu vực của họ, cũng như từ tĩnh điện ở "
               "nhiều dạng (một trong số đó là sét). Những yếu tố này chỉ có "
               "liên quan gián tiếp đến các vấn đề liên quan đến việc lắp đặt "
               "và sử dụng thiết bị điện trong khí quyển nổ, ngoại trừ các bộ "
               "thu phát cầm tay, điện thoại di động và các thiết bị tương tự, "
               "và vì thế không phải là mối quan tâm trực tiếp của cuốn sách "
               "này. Tuy nhiên, chúng vẫn là các nguồn bắt lửa từ năng lượng "
               "điện và do đó cần được chú ý."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘to a some degree’.</b> Bản in "
                  "viết ‘installations are to a some degree at risk’; bản "
                  "tiếng Anh giữ nguyên cách viết này, còn bản tiếng Việt dịch "
                  "theo nghĩa tự nhiên là ‘ở một mức độ nào đó’."))
    b.append(p("Vì tất cả đều là những lĩnh vực chuyên biệt xét về phương thức "
               "sản sinh, lưu trữ và tiêu tán năng lượng, nên ở đây chỉ đưa ra "
               "những hướng dẫn hạn chế, và điều cần thiết là phải nghiên cứu "
               "cẩn thận các tài liệu được viện dẫn trong chương này và tìm "
               "kiếm sự hướng dẫn của chuyên gia khi cần thiết."))

    # ---- 22.1 (starts on printed p.616, continues on p.617).
    b.append(h3("22.1 Tình huống cơ bản", "22.1 Basic situation"))
    b.append(p("Tĩnh điện thường được sinh ra bởi các hoạt động liên quan đến "
               "quá trình, chẳng hạn như phun chất lỏng hoặc bột hoặc làm "
               "sạch, và do đó hoàn toàn nằm trong tầm kiểm soát của người vận "
               "hành, vì các tình huống sản xuất chính là những tình huống "
               "được dùng trong quá trình hoặc vận hành, ngoại trừ sự hình "
               "thành và phóng điện của sét vốn thường là hiện tượng tự nhiên. "
               "Do đó, với ngoại lệ là sét — chỉ có thể áp dụng các phương pháp "
               "bảo vệ — người vận hành nhà máy và xí nghiệp có thể áp dụng các "
               "biện pháp hạn chế sự tích tụ tĩnh điện và loại bỏ vấn đề tiềm "
               "ẩn."))
    b.append(p("Ảnh hưởng của việc các kết cấu nhà máy hoặc tòa nhà tiếp nhận "
               "bức xạ tần số vô tuyến cũng chỉ có thể kiểm soát được bằng các "
               "biện pháp che chắn hoặc giảm hiệu quả của các kết cấu đó, hoặc "
               "ngăn ngừa sự phóng điện gây cháy từ chúng, vì việc phát sóng "
               "thường không nằm trong tầm kiểm soát của người vận hành nhà "
               "máy hay xí nghiệp. Tuy nhiên, trong trường hợp này có một công "
               "cụ bổ sung khi một người hoặc tổ chức tìm cách xây dựng một "
               "máy phát, bởi vì theo Đạo luật An toàn và Sức khỏe tại nơi làm "
               "việc (Health and Safety at Work Act¹) họ có nghĩa vụ đảm bảo "
               "rằng bất kỳ địa điểm hiện có nào có khu vực nguy hiểm ở gần "
               "máy phát của họ không bị đe dọa do việc xây dựng máy phát đó."))
    b.append(note("<b>Đặc điểm của nguyên bản: các chỉ số trên chú thích ¹ và "
                  "².</b> Bản in có ‘Health and Safety at Work Act¹’ và sau này "
                  "là ‘BS 5958²’; lớp văn bản thô hấp thụ các chỉ số trên vào "
                  "tên gọi, đọc thành ‘Act’ kèm dấu nháy đơn và ‘BS 59582’. "
                  "Cả hai bản giữ "
                  "nguyên ký hiệu in; danh sách chú thích thuộc về phần mở đầu "
                  "của chương."))
    b.append(p("Tương tự, người hoặc tổ chức xây dựng bất kỳ nhà máy hoặc cơ sở "
               "nào chứa các khu vực nguy hiểm trong khu vực lân cận của một "
               "máy phát hiện có cũng có nghĩa vụ thực hiện các biện pháp "
               "phòng ngừa để đảm bảo rằng những người có thể bị ảnh hưởng bởi "
               "nhà máy hoặc cơ sở đó không bị đe dọa. Họ phải thực hiện các "
               "biện pháp ngăn chặn việc tích tụ và phóng điện tần số vô tuyến "
               "gây ra vụ nổ."))
    b.append(p("Cách này không giải quyết hiệu quả các tình huống hiện nay khi "
               "cả nhà máy hoặc cơ sở chứa khu vực nguy hiểm lẫn máy phát đều "
               "đã tồn tại. Trong những trường hợp như vậy, mặc dù có thể lập "
               "luận rằng bên có mặt trước là bên đúng, nhưng đó không phải là "
               "một giải pháp thực sự hiệu quả, và mọi vấn đề nên được giải "
               "quyết bằng sự hợp tác."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘the one which was there is in "
                  "the right’.</b> Bản tiếng Anh giữ nguyên cách diễn đạt khó "
                  "hiểu này; bản tiếng Việt dịch theo nghĩa dự định (bên hiện "
                  "diện trước có lý lẽ chính đáng hơn)."))
    b.append(p("Các bộ thu phát cầm tay, điện thoại di động và các thiết bị "
               "tương tự thường không gây vấn đề vì khả năng phát sóng của "
               "chúng rất hạn chế, nên khó có thể gây bắt lửa trừ khi được vận "
               "hành trong hoặc gần khu vực nguy hiểm. Việc lựa chọn và sử "
               "dụng chúng nằm trong tay người hoặc tổ chức vận hành nhà máy "
               "hoặc cơ sở, đơn vị kiểm soát việc tiếp cận địa điểm và do đó "
               "có thể loại trừ các thiết bị này hoặc yêu cầu chúng được ngắt "
               "điện khi ở trong địa điểm."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘in or close to hazardous "
                  "areas’.</b> Bản tiếng Anh giữ nguyên cụm từ in; bản tiếng "
                  "Việt dịch theo nghĩa dự định (được vận hành bên trong hoặc "
                  "gần khu vực nguy hiểm)."))
    b.append(p("Tình huống nêu trên đối với các thiết bị cầm tay không áp dụng "
               "cho các lắp đặt di động, chẳng hạn như những bộ lắp trên "
               "phương tiện; trong một số trường hợp, các lắp đặt này có thể "
               "có công suất đủ để gây bắt lửa khí quyển nổ ngay cả khi không "
               "nằm trong tầm kiểm soát của người vận hành địa điểm nhưng vẫn "
               "ở gần địa điểm đó. Trong những trường hợp này, cách thực tế "
               "duy nhất là người vận hành địa điểm xây dựng nhà máy hoặc lắp "
               "đặt của mình sao cho, trong khả năng có thể, các bộ thu phát "
               "di động đó không gây vấn đề. Việc này sẽ được thực hiện dựa "
               "trên kiến thức về các tần số có thể có và công suất đầu ra tối "
               "đa của các bộ thu phát đó, vì không hợp lý khi mong đợi người "
               "vận hành phương tiện kiểm soát đủ mức để ngăn phương tiện (và "
               "điều này bao gồm cả máy bay) tiến lại gần địa điểm."))

    # ---- 22.2 (starts on printed p.617, continues on p.618).
    b.append(h3("22.2 Tĩnh điện, bao gồm cả sét",
                "22.2 Static electricity including lightning"))
    b.append(p("Tĩnh điện được tạo ra khi các electron tách ra khỏi một vật "
               "liệu và chuyển sang vật liệu khác, điều này thường đạt được "
               "bằng sự tiêu tán năng lượng vật lý. Năng lượng này thường được "
               "tạo ra khi hai vật liệu chuyển động nhanh và tách ra khỏi "
               "nhau. Điển hình trong các phương thức sinh tĩnh điện là việc "
               "lau chùi nhựa cách điện bằng vải khô, các tia chất lỏng áp "
               "suất cao (đặc biệt là khi chất lỏng thoát ra tạo thành các "
               "giọt), các tia khí, và việc vận chuyển bụi dưới dạng chất lưu. "
               "Năng lượng sinh ra theo bất kỳ cách nào trong số này được xác "
               "định bởi năng lượng vật lý áp dụng để tạo điện tích, điện dung "
               "của phần mang điện đối với đất hoặc bất kỳ điểm nào khác nơi "
               "có thể xảy ra phóng điện, và điện áp mà tại đó lớp cách điện "
               "giữa hai phần bị đánh thủng. Điều này thường có nghĩa là năng "
               "lượng tích trữ trên một vật hoặc bề mặt do sinh tĩnh điện có "
               "thể đủ khả năng gây bắt lửa. Sự đánh thủng có thể xảy ra khi "
               "điện áp của phần mang điện đạt đến điện áp đánh thủng, nhưng "
               "thường thì được gây ra bởi chuyển động (chẳng hạn như khi các "
               "hạt chất lỏng đang chuyển động va vào bề mặt nối đất, hoặc khi "
               "các bộ phận dẫn điện đã được nối đất chuyển động và chạm hoặc "
               "đến gần bề mặt mang điện). Một chuyển động điển hình gây "
               "phóng điện là sự can thiệp của con người, như được chứng minh "
               "bằng những cú sốc điện mà người ta thường nhận được khi đi "
               "trên thảm sợi nhân tạo rồi chạm vào kim loại nối đất."))
    b.append(p("Điều lý tưởng là ngăn ngừa điện tích tĩnh, và điều này có thể "
               "thực hiện được trong nhiều trường hợp; nhưng ở những nơi "
               "không thể, nên sắp xếp để tiêu tán nó bên ngoài khu vực nguy "
               "hiểm hoặc, nếu điều này không dễ thực hiện, loại bỏ không khí "
               "khỏi vùng phóng điện để không thể xảy ra bắt lửa."))

    # ---- 22.2.1 (printed p.618).
    b.append(h3("22.2.1 Xử lý điện tích tĩnh",
                "22.2.1 Dealing with static charge"))
    b.append(p("Việc xem xét chi tiết về xử lý tĩnh điện được trình bày trong "
               "BS 5958², và tài liệu này nên được tham khảo trong mọi trường "
               "hợp."))

    # ---- Road tankers (printed p.618).
    b.append(h4("Xe tăng chở hàng đường bộ", "Road tankers"))
    b.append(p("Khi sử dụng xe tăng chở hàng đường bộ, có thể dùng lốp dẫn "
               "điện; dù vẫn có điện trở cao, các loại lốp này tiêu tán chậm "
               "mọi điện tích tĩnh sinh ra ngay khi phương tiện dừng lại. Như "
               "một biện pháp bảo vệ bổ sung, trong trường hợp không thể đảm "
               "bảo rằng lốp chống tĩnh điện được sử dụng, có thể nối xe tăng "
               "vào hệ thống cân bằng thế (đất) trước khi xe vào bất kỳ khu "
               "vực nguy hiểm nào, hoặc khu vực đó phải được tuyên bố là không "
               "có khí quyển nổ tại thời điểm xe vào và sau đó xe tăng có thể "
               "được nối vào hệ thống cân bằng thế (đất) trong khu vực đậu xe "
               "tăng. Tất nhiên, cách đầu tiên được ưu tiên."))
    b.append(note("<b>Đặc điểm của nguyên bản: ‘potential equalization’ "
                  "(cách viết Mỹ).</b> Bản in dùng hình thức này, cùng với "
                  "‘equalisation’ ở nơi khác trong sách; bản tiếng Anh giữ "
                  "nguyên, bản tiếng Việt dùng ‘cân bằng thế’."))
    b.append(p("Khi đó, việc xả hoặc nạp xe tăng không đáng là vấn đề, miễn là "
               "nếu chất lỏng không dẫn điện, vòi nạp phải dẫn điện và được "
               "liên kết chắc chắn với xe tăng và nhà máy, và việc nạp được "
               "thực hiện từ đáy bồn. Việc nạp từ phía trên, ngay cả với chất "
               "lỏng dẫn điện, không được khuyến khích trừ khi đầu ra của vòi "
               "nạp nằm dưới bề mặt chất lỏng trong bồn, vì nếu không thì có "
               "thể sinh ra các giọt mang điện và các giọt này sẽ phóng điện "
               "ngay khi chạm tới bề mặt chất lỏng. Việc nạp luôn phải được "
               "thực hiện với vận tốc thấp vì điều này giảm thiểu sự sinh tĩnh "
               "điện."))

    # ---- Storage tanks and process vessels (printed p.618-619).
    b.append(h4("Bồn chứa và bình công nghệ",
                "Storage tanks and process vessels"))
    b.append(p("Các chất khí, chất lỏng và bột được chuyển tự động giữa các "
               "bình trong các hoạt động công nghệ cũng có thể sinh tĩnh điện "
               "nếu điều kiện thuận lợi. Vì lý do này, không chất khí, chất "
               "lỏng hay bột nào được xác định là có nguy cơ tĩnh điện tiềm "
               "ẩn, do độ dẫn điện thấp hoặc vì nó có thể bị chia thành các "
               "giọt cô lập, v.v., được phép chuyển giữa các bình với tốc độ "
               "gây tích tụ tĩnh điện đáng kể. Nếu không thể làm được như vậy, "
               "không được thực hiện việc chuyển khi có mặt không khí hoặc "
               "oxy. Một lần nữa, nạp từ đáy và xả trong đường ống đầy chất "
               "lỏng được ưu tiên."))

    # ---- Loading and unloading from/to drums, down chutes, etc (p.619).
    b.append(h4("Nạp và xả từ/vào thùng, qua máng dốc, v.v.",
                "Loading and unloading from/to drums, down chutes, etc"))
    b.append(p("Khi việc nạp chất lỏng, bột và tương tự được thực hiện thủ công "
               "qua máng dốc hoặc trực tiếp từ thùng, hoặc vận chuyển từ bình "
               "công nghệ, máng dốc hoặc thùng phải được liên kết với nhà máy "
               "tiếp nhận hoặc cung cấp trước khi bắt đầu nạp, để đảm bảo "
               "không có điện tích tĩnh nào trên bộ phận không cố định (thường "
               "là thùng và/hoặc máng dốc)."))

    # ---- Tank cleaning (printed p.619). Module A ends here.
    b.append(h4("Vệ sinh bồn", "Tank cleaning"))
    b.append(p("Hoạt động vệ sinh bên trong bồn không phù hợp với mục tiêu "
               "ngăn ngừa tích tụ tĩnh điện, vì chất lỏng tẩy rửa phải được "
               "đưa vào với vận tốc cao để tạo ra tác động làm sạch cần thiết. "
               "Nếu đúng như vậy, giải pháp khả dĩ duy nhất là loại trừ không "
               "khí hoặc oxy trong quá trình vệ sinh và trong thời gian dài "
               "nhất có thể sau đó. Điều quan trọng là phải nhận ra rằng các "
               "giọt chất lỏng có thể tích tụ trên các vật liệu cách điện bên "
               "trong bồn và sau đó rớt xuống đáy bồn gây phát tia lửa. Nếu "
               "khả năng này được nhận diện, bồn sẽ cần phải loại trừ không "
               "khí hoặc oxy mọi lúc, hoặc phải loại bỏ nguồn phát điện tích "
               "liên tục."))

    return "".join(b)


def body_en():
    b = []

    # ---- printed p.616: chapter opening. The chapter h2 is owned by the shell.
    b.append(p("<b>BS 5958, Part 1 (1980) and Part 2 (1983)</b><br>"
               "<b>BS 6656 (1986)</b>"))
    b.append(note("<b>Printed-source feature: the standards block.</b> The page "
                  "image reads ‘BS 5958, Part 1 (1980) and Part 2 (1983)’ "
                  "followed by ‘BS 6656 (1986)’, whereas the raw text layer "
                  "placed ‘BS 6656 (1986)’ between ‘and’ and ‘Part 2 (1983)’. "
                  "Both versions restore the printed order."))
    b.append(p("Most plants, factories and similar installations are to a some "
               "degree at risk from either radio frequency radiation issuing "
               "from transmitters which cover their area, and static "
               "electricity in its many forms (one of which is lightning). "
               "These are only indirectly related to problems associated with "
               "the installation and use of electrical apparatus in explosive "
               "atmospheres, with the exception of portable transceivers, "
               "mobile telephones and similar devices, and are thus not the "
               "direct concern of this book. They do, however, constitute "
               "sources of ignition from electrical energy and thus need "
               "attention."))
    b.append(note("<b>Printed-source feature: ‘to a some degree’.</b> The print "
                  "reads ‘installations are to a some degree at risk’; the "
                  "English text keeps it, while the Vietnamese translation "
                  "uses the natural ‘to some degree’."))
    b.append(p("As they are all specialized fields insofar as their methods of "
               "producing, storing and dissipating energy are concerned only "
               "limited guidance will be given here and it is essential that "
               "the documents referred to in this chapter are studied "
               "carefully and expert guidance sought as necessary."))

    # ---- 22.1 (starts on printed p.616, continues on p.617).
    b.append(h3("22.1 Basic situation", "22.1 Basic situation"))
    b.append(p("Static electricity is normally generated by process related "
               "activities, such as spraying of liquids or powders or "
               "cleaning, and is thus totally within the control of the "
               "operator in that the production situations are those used in "
               "process or operation, apart from lightning production and "
               "discharge which are normally natural phenomena. Thus, with the "
               "exception of lightning against which only protective methods "
               "are possible, plant and factory operators can apply measures "
               "to limit the build up of static electricity and remove the "
               "potential problem."))
    b.append(p("The effect of the reception of radio frequency radiation by "
               "plant or building structures is, again, normally only "
               "controllable by measures to screen or reduce the efficiency "
               "of such structures, or to prevent incendive discharge from "
               "them as the transmission is not normally within the control of "
               "the plant or factory operator. In this case, however, an "
               "additional tool exists when a person or organization seeks to "
               "construct a transmitter because it is their duty under the "
               "Health and Safety at Work Act¹ to ensure that any existing "
               "sites with hazardous areas in the vicinity of their transmitter "
               "are not put at risk by its construction."))
    b.append(note("<b>Printed-source feature: footnote superscripts ¹ and ².</b> "
                  "The print shows ‘Health and Safety at Work Act¹’ and later "
                  "‘BS 5958²’; the raw text layer absorbed the superscripts "
                  "into the designations, reading ‘Act’ with a stray apostrophe "
                  "and ‘BS 59582’. Both versions keep the printed markers; the "
                  "reference list is "
                  "owned by the chapter shell."))
    b.append(p("Likewise, it is the duty of a person or organization "
               "constructing any plant or other premises, which contain "
               "hazardous areas, in the locality of an existing transmitter to "
               "take precautions to ensure that the people who may be affected "
               "by the plant or premises are not put at risk. They must take "
               "measures to prevent the collection and discharge of radio "
               "frequency from causing an explosion."))
    b.append(p("This does not deal effectively with current situations where "
               "both plant or premises containing hazardous areas and "
               "transmitters already exist. In such cases, while it could be "
               "argued that the one which was there is in the right this is "
               "not a really effective solution and any problem should be "
               "resolved by cooperation."))
    b.append(note("<b>Printed-source feature: ‘the one which was there is in "
                  "the right’.</b> The English text keeps this awkward printed "
                  "wording; the Vietnamese translation follows the intended "
                  "meaning (the party that was there first has the stronger "
                  "claim)."))
    b.append(p("Portable (hand-held) transceivers, mobile telephones and "
               "similar devices are normally not a problem as they have such "
               "limited transmission capability that they are unlikely to "
               "cause any ignitions unless they are operated in or close to "
               "hazardous areas. Their selection and use will be in the hands "
               "of the person or organization which operates the plant or "
               "premises and who have control over the access to the site and "
               "thus can exclude such devices or require them to be "
               "de-energized while on the site."))
    b.append(note("<b>Printed-source feature: ‘in or close to hazardous "
                  "areas’.</b> The English text retains the printed phrase; "
                  "the Vietnamese translation follows the intended meaning "
                  "(operated inside or in the vicinity of hazardous areas)."))
    b.append(p("The foregoing situation in the case of portable (hand-held) "
               "devices does not apply to mobile installations, such as those "
               "fitted in vehicles, and these may, in some circumstances, have "
               "the power capability to cause ignitions of explosive "
               "atmospheres even when not in the control of the site operator "
               "but are nonetheless close to the site. In these circumstances "
               "the only practical situation is for the site operator to "
               "construct his plant or installation to ensure, as far as is "
               "possible, that such mobile transceivers are not a problem. "
               "This will be done based upon knowledge of the likely "
               "frequencies and maximum power outputs of such transceivers as "
               "it is unreasonable to expect vehicle operators to exercise "
               "sufficient control to stop vehicles (and this includes "
               "aircraft) from approaching the site."))

    # ---- 22.2 (starts on printed p.617, continues on p.618).
    b.append(h3("22.2 Static electricity including lightning",
                "22.2 Static electricity including lightning"))
    b.append(p("Static electricity is created by the detachment of electrons "
               "from one material and their transference to another, which is "
               "normally achieved by the dissipation of physical energy. This "
               "energy is usually created when rapid movement and separation "
               "of two materials occurs. Typical of the methods by which "
               "static electricity can be generated are cleaning of insulating "
               "plastics with dry cloths, high pressure liquid jets "
               "(particularly where the released liquid forms droplets), gas "
               "jets, and the transport of dusts as fluids. The energy produced "
               "in any of these ways is determined by the physical energy "
               "applied in the creation of the charge, the capacitance of the "
               "charged element to earth or any other point where discharge "
               "may take place, and the voltage at which the insulation "
               "between the two elements will break down. This often means "
               "that the stored energy on an item or surface due to static "
               "generation may be ignition capable. Breakdown can occur when "
               "the voltage of the charged part reaches breakdown voltage, but "
               "is more usually caused by movement (such as when moving liquid "
               "particles impinge on earthed surfaces, or when conducting "
               "parts, which are earthed, move and touch or come close to "
               "charged surfaces). A typical movement which causes discharge "
               "is the intervention of a human being, as is evinced by the "
               "electric shocks often received by people who walk on "
               "artificial fibre carpets and then touch earthed metal."))
    b.append(p("The ideal is to prevent static charge and this can be done in "
               "many cases but, where it cannot, arrangements should be made "
               "to dissipate it outside a hazardous area or, where this is not "
               "easily possible, to exclude air from the area of discharge so "
               "that ignition cannot take place."))

    # ---- 22.2.1 (printed p.618).
    b.append(h3("22.2.1 Dealing with static charge",
                "22.2.1 Dealing with static charge"))
    b.append(p("Detailed consideration to the handling of static electricity "
               "is contained in BS 5958² which should be consulted in all "
               "cases."))

    # ---- Road tankers (printed p.618).
    b.append(h4("Road tankers", "Road tankers"))
    b.append(p("Where road tankers are used it is possible to utilize "
               "conducting tyres which, while still being of high resistance, "
               "slowly dissipate any static charge generated as soon as the "
               "vehicle stops. As a further safeguard, in cases where it "
               "cannot be guaranteed that anti-static tyres are used, the "
               "tanker could be connected to the potential equalization "
               "system (earth) before it enters any hazardous area or the "
               "area should be declared free from explosive atmosphere at the "
               "time the tanker enters and the tanker can then be connected to "
               "the potential equalization system (earth) in the tanker bay. "
               "The former is, of course, preferred."))
    b.append(note("<b>Printed-source feature: ‘potential equalization’ (US "
                  "spelling).</b> The print uses this form along with "
                  "‘equalisation’ elsewhere in the book; the English text "
                  "keeps it, while the Vietnamese uses the natural term."))
    b.append(p("Discharge or loading of the tanker should not then be a problem "
               "provided that, if the liquid is not conducting, the filling "
               "hose is conducting and firmly bonded to the tanker and plant "
               "and the filling is done from the bottom of the tank. Filling "
               "from the top, even with conducting liquids, is not recommended "
               "unless the filling hose outlet is beneath the surface of the "
               "liquid in the tank as otherwise the production of charged "
               "droplets is possible and these will discharge as soon as they "
               "reach the liquid surface. Filling should always be carried "
               "out at low velocity as this minimizes the production of "
               "static."))

    # ---- Storage tanks and process vessels (printed p.618-619).
    b.append(h4("Storage tanks and process vessels",
                "Storage tanks and process vessels"))
    b.append(p("Gases, liquids and powders automatically transferred between "
               "vessels during process operations can also generate static if "
               "conditions are right. For this reason no gas, liquid or powder "
               "identified as a possible static risk, due to its low "
               "conductivity or because it can be divided into isolated "
               "droplets, etc., should be transferred between vessels at a "
               "rate which will cause significant static build-up. If this is "
               "not possible, no transfer should take place in the presence "
               "of air or oxygen. Again, bottom loading and discharging in "
               "flooded lines is to be preferred."))

    # ---- Loading and unloading from/to drums, down chutes, etc (p.619).
    b.append(h4("Loading and unloading from/to drums, down chutes, etc",
                "Loading and unloading from/to drums, down chutes, etc"))
    b.append(p("Where filling of liquids, powders and the like is performed "
               "manually down chutes or directly from drums or transport from "
               "a process vessel, the chute or drum should be bonded to the "
               "receiving or supplying plant before any loading takes place to "
               "ensure that no static charge exists on the non-fixed part "
               "(usually the drum and/or chute)."))

    # ---- Tank cleaning (printed p.619). Module A ends here.
    b.append(h4("Tank cleaning", "Tank cleaning"))
    b.append(p("The activity of cleaning the inside of tanks is not compatible "
               "with the objective of prevention of static build-up in that "
               "the cleaning liquid must be delivered at high velocity to "
               "create the necessary cleaning action. If this is the case the "
               "only possible solution is to exclude air or oxygen during the "
               "cleaning process and as long thereafter as is possible. It is "
               "important to recognize that droplets could collect on "
               "insulating materials inside the tank and then drop later to "
               "the bottom of the tank causing sparking. If this possibility "
               "is recognized the tank will need to exclude air or oxygen at "
               "all times or the source of continued charge must be removed."))

    return "".join(b)
