# -*- coding: utf-8 -*-
"""FII Unit 13B - Optoelectronic Sensors, sections 13.3.1, 13.3.2, 13.4 and
13.4.1, bilingual EN/VI prose."""
from fii_common import h4, p, eq, fig, note, ul, ol

import fiifig13 as F


EQ7 = ("R<sub>XX</sub>(τ) = lim<sub>T→∞</sub> (1/T)∫<sub>0</sub><sup>T</sup> "
       "x(t)x(t−τ) dt")
EQ8 = ("R<sub>xy</sub>(τ) = x(t−τ)y(t) = lim<sub>T→∞</sub> (1/T)"
       "∫<sub>0</sub><sup>T</sup> x(t−τ)y(t) dt")
EQ9 = "V = d/τ<sub>d</sub>"
EQ10 = "n<sub>0</sub> sinα<sub>0</sub> = n<sub>1</sub> sinα<sub>1</sub>"
EQ11 = "n<sub>1</sub> sinβ<sub>1</sub> = n<sub>2</sub> sinβ<sub>2</sub>"
EQ12 = "n<sub>1</sub> sinβ<sub>1</sub>/n<sub>2</sub> = 1"
EQ13 = "sinβ<sub>1</sub> = n<sub>2</sub>/n<sub>1</sub>"
EQ14 = ("sinα<sub>1</sub> = (1−cos²α<sub>1</sub>)<sup>1/2</sup> = "
        "(1−sin²β<sub>1</sub>)<sup>1/2</sup> = "
        "[1−(n<sub>2</sub>/n<sub>1</sub>)²]<sup>1/2</sup>")
EQ15 = ("sinα<sub>c</sub> = sinα<sub>0</sub> = "
        "(n<sub>1</sub>/n<sub>0</sub>) sinα<sub>1</sub>")
EQ16 = ("sinα<sub>c</sub> = (n<sub>1</sub>/n<sub>0</sub>)"
        "[1−(n<sub>2</sub>/n<sub>1</sub>)²]<sup>1/2</sup>")


def body_vi():
    b = []
    b.append(h4("13.3.1 Một số ứng dụng điển hình",
                "13.3.1 Some Typical Applications"))
    b.append(p("Có thể chế tạo bộ đếm vòng quay số để đo tốc độ của trục quay "
               "bằng diode quang. Sơ đồ như vậy được thể hiện trong "
               "Hình 13.3."))
    b.append(p("Nguồn sáng và đầu dò quang được căn chỉnh với nhau, và trên "
               "bề mặt đĩa gắn trên trục của vật quay có một lỗ. Sau mỗi vòng "
               "quay hoàn chỉnh của đĩa, một xung sẽ đi vào đầu dò quang. Tín "
               "hiệu này có dạng không đều và cần được tạo hình, hoặc biến "
               "thành dạng chữ nhật, bằng mạch tạo xung hoặc kích Schmitt. "
               "Đầu ra của kích Schmitt là tín hiệu số đã được tạo hình tốt "
               "và sẽ được xử lý tiếp. Các chip IC dùng cho mục đích này là "
               "bộ đếm thập phân (7490), chốt 4 bit (7475), bộ giải mã BCD "
               "sang bảy đoạn (7447) và màn hình bảy đoạn. Tất cả đều là chip "
               "TTL. Đầu vào xung nhịp của bộ đếm thứ nhất lấy từ đầu ra của "
               "cổng AND có hai đầu vào: một từ đầu ra của kích Schmitt và "
               "một từ xung nhịp có độ rộng hoặc thời gian bật là 1 min. Tất "
               "cả IC hoạt động theo logic sườn xuống. Khi kết thúc 1 min, "
               "IC chốt sẽ giữ và hiển thị số đọc cho đến khi có xung mới. "
               "Sơ đồ có hạn chế là thiếu điểm gốc tham chiếu và không cảm "
               "biến được chiều quay của trục. Cần áp dụng kỹ thuật nhạy pha "
               "để làm cho hệ thống nhạy với chiều quay."))
    b.append(fig(3, F.fig_f1303()))

    b.append(h4("13.3.2 Đo tốc độ của dải thép trong lò cán nóng",
                "13.3.2 Measurement of Speed of Steel Strip in Hot Rolling Mill"))
    b.append(p("<b>Hàm tương quan</b>"))
    b.append(p("Hàm tự tương quan của một tín hiệu liên hệ chặt chẽ với phổ "
               "mật độ công suất của tín hiệu đó. Hàm tự tương quan của một "
               "dạng sóng được định nghĩa như sau:"))
    b.append(eq(EQ7))
    b.append(p("Dạng sóng x(t) được nhân với một phiên bản trễ của chính nó, "
               "x(t−τ), và tích số được lấy trung bình trong T giây. Hàm "
               "tương quan chéo giữa hai dạng sóng giống hệt x(t) và y(t) "
               "được cho bởi:"))
    b.append(eq(EQ8))
    b.append(p("Hàm tương quan chéo này được dùng để đo tốc độ không tiếp "
               "xúc của các tấm kim loại cán trong lò cán nóng."))
    b.append(p("Việc đo tốc độ của tấm hoặc cuộn vật liệu cán rất khó khi "
               "vật liệu còn nóng đỏ và nhiệt độ cực cao. Sơ đồ cơ bản của "
               "phép đo tương quan được thể hiện trong Hình 13.4. Các biến "
               "động về cường độ ánh sáng phản xạ từ bề mặt kim loại được "
               "chuyển thành tín hiệu điện nhờ hai đầu dò quang lắp cách "
               "nhau một khoảng 'd'."))
    b.append(fig(4, F.fig_f1304()))
    b.append(p("Hệ số tương quan chéo đạt giá trị lớn nhất khi độ trễ thay "
               "đổi bằng đúng thời gian một điểm trên tấm thép đi giữa hai "
               "vị trí đo. Tốc độ của tấm thép được cho bởi:"))
    b.append(eq(EQ9))

    b.append(h4("13.4 Cảm biến dựa trên sợi quang",
                "13.4 Sensors Based on Optical Fibre"))
    b.append(p("Quang học sợi là công nghệ dùng ánh sáng để truyền thông tin. "
               "Ánh sáng có nhiều ưu điểm so với điện khi làm môi trường "
               "truyền tín hiệu. Nó không bị nhiễu do các trường điện từ "
               "lân cận; suy hao trên một khoảng truyền nhất định thấp hơn "
               "nhiều so với cáp điện, và nó cũng an toàn một cách nội tại. "
               "Công nghệ sợi quang được dùng theo hai cách chính. Thứ nhất, "
               "bản thân cáp sợi quang có thể dùng trực tiếp làm cảm biến, "
               "trong đó đại lượng cần đo gây ra một sự thay đổi đo được ở "
               "đặc tính của ánh sáng được truyền qua cáp. Thứ hai, cáp sợi "
               "quang có thể được dùng làm môi trường truyền dữ liệu. Cách "
               "sử dụng cáp sợi quang sau đây để truyền thông tin lại được "
               "chia tiếp thành ba lĩnh vực ứng dụng riêng biệt."))
    b.append(p("Thứ nhất, các đoạn cáp sợi quang tương đối ngắn được dùng "
               "như một phần của nhiều thiết bị để chuyển ánh sáng từ cảm "
               "biến truyền thống đến vị trí thuận tiện hơn để xử lý, thường "
               "trong những tình huống mà không gian tại điểm đo rất hạn "
               "chế. Thứ hai, cáp sợi quang dài hơn được dùng để nối các "
               "thiết bị từ xa với bộ điều khiển trong mạng thiết bị đo. Thứ "
               "ba, các liên kết dài hơn vẫn được dùng cho các hệ thống "
               "truyền dữ liệu trong mạng điện thoại và mạng máy tính. Ba "
               "lớp ứng dụng này có yêu cầu khác nhau, đặc biệt là về băng "
               "thông, và thường dùng các loại cáp sợi quang khác nhau."))
    b.append(note("Một đặc điểm riêng của cảm biến sợi quang nội tại là có "
                  "thể, nếu cần, cung cấp cảm biến phân bố trên khoảng cách "
                  "lên tới 1 m."))

    b.append(h4("13.4.1 Nguyên lý truyền ánh sáng trong hai môi trường có "
                "chiết suất khác nhau",
                "13.4.1 Principle of Transmission of Light in Two Media of "
                "Different Refractive Indices"))
    b.append(p("Trong Hình 13.5, các vật liệu có chiết suất n<sub>1</sub> và "
               "n<sub>2</sub> được thể hiện. Ánh sáng đi vào từ môi trường "
               "ngoài có chiết suất n<sub>0</sub> ở góc α<sub>0</sub> sẽ bị "
               "khúc xạ ở góc α<sub>1</sub> trở lại vào lõi. Khi ánh sáng "
               "chạm tới ranh giới lõi–vỏ bọc, một phần sẽ được phản xạ ở "
               "góc β<sub>1</sub> trở lại vào lõi và một phần sẽ bị khúc xạ "
               "ở góc β<sub>2</sub> trong vỏ bọc. α<sub>1</sub> và "
               "α<sub>0</sub> liên hệ với nhau theo định luật Snell như "
               "phương trình sau:"))
    b.append(fig(5, F.fig_f1305()))
    b.append(eq(EQ10, num="13.1"))
    b.append(p("Tương tự, β<sub>1</sub> và β<sub>2</sub> liên hệ với nhau "
               "theo:"))
    b.append(eq(EQ11))
    b.append(p("Ánh sáng đi vào vỏ bọc cuối cùng sẽ bị mất và góp phần làm "
               "suy hao tín hiệu truyền trong cáp. Tuy nhiên, Phương trình "
               "(13.1) cho thấy cách tránh sự suy hao này. Nếu "
               "β<sub>2</sub> = 90°, tia khúc xạ sẽ đi dọc theo ranh giới "
               "giữa lõi và vỏ bọc, và nếu β<sub>2</sub> > 90°, toàn bộ chùm "
               "sáng sẽ được phản xạ trở lại vào lõi do phản xạ toàn phần. "
               "Trường hợp β<sub>2</sub> = 90°, tương ứng với ánh sáng tới ở "
               "góc α<sub>c</sub>, vì thế là góc tới hạn để phản xạ toàn "
               "phần xảy ra tại ranh giới lõi–vỏ bọc. Điều kiện cho trường "
               "hợp này là sin β<sub>2</sub> = 1."))
    b.append(p("Thay sin β<sub>2</sub> = 1 vào Phương trình (13.1), ta "
               "được:"))
    b.append(eq(EQ12))
    b.append(p("Như vậy:"))
    b.append(eq(EQ13))
    b.append(p("Từ Hình 13.5, ta có thể viết cosα<sub>1</sub> = sin "
               "β<sub>1</sub>. Do đó:"))
    b.append(eq(EQ14))
    b.append(p("Từ Phương trình (13.1), ta có thể viết:"))
    b.append(eq(EQ15))
    b.append(p("trong đó α<sub>c</sub> là góc tới hạn sẽ được định nghĩa "
               "sau. Vì vậy:"))
    b.append(eq(EQ16))
    b.append(p("Do đó, miễn là góc tới của ánh sáng vào cáp lớn hơn góc tới "
               "hạn cho bởi θ = sin<sup>−1</sup>α<sub>c</sub>, toàn bộ ánh "
               "sáng sẽ được phản xạ bên trong tại ranh giới lõi–vỏ bọc. "
               "Các phản xạ tiếp theo xảy ra khi ánh sáng đi dọc sợi, nhờ "
               "đó nó đi theo kiểu ngoằn ngoèo bằng phản xạ toàn phần đến "
               "đầu kia của cáp. Dù suy hao đã được giảm thiểu, vẫn còn một "
               "vấn đề là thời gian truyền của các phần chùm sáng đi theo "
               "kiểu ngoằn ngoèo sẽ lớn hơn ánh sáng đi vào sợi vuông góc "
               "với mặt đầu và vì thế đi thẳng đến đầu kia."))
    b.append(p("Trên thực tế, các tia sáng tới đi vào cáp sẽ phân bố trong "
               "khoảng cho bởi sin<sup>−1</sup>α<sub>c</sub> < θ < 90°, do "
               "đó thời gian truyền của các phần riêng biệt của chùm sáng "
               "cũng phân bố trong một khoảng tương ứng. Các đặc tính độ trễ "
               "khác nhau này của chùm sáng được gọi là tán sắc chế độ. Hệ "
               "quả thực tế là một bước thay đổi cường độ ánh sáng ở đầu vào "
               "của cáp sẽ được thu ở đầu ra trong một khoảng thời gian hữu "
               "hạn. Có thể khắc phục phần lớn vấn đề này trong cáp đa chế độ "
               "bằng cách dùng cáp làm hoàn toàn từ sợi thủy tinh, trong đó "
               "chiết suất thay đổi dần trên tiết diện của lõi thay vì thay "
               "đổi đột ngột tại ranh giới lõi–vỏ bọc như ở sợi quang chỉ số "
               "bậc. Loại sợi đặc biệt này được gọi là sợi quang graded "
               "index; nó uốn cong dần ánh sáng tới ở góc nhỏ hơn 90° so với "
               "mặt đầu thay vì phản xạ ánh sáng tại ranh giới lõi–vỏ bọc."))
    b.append(p("Mặc dù các phần của chùm sáng ở xa tâm cáp đi xa hơn, chúng "
               "cũng đi nhanh hơn chùm sáng đi thẳng dọc tâm cáp vì chiết "
               "suất ở xa tâm thì thấp hơn. Vì vậy, mọi phần của chùm sáng "
               "đều chịu một độ trễ truyền xấp xỉ như nhau. Hệ quả là một "
               "bước thay đổi cường độ ánh sáng ở đầu vào tạo ra một bước "
               "thay đổi cường độ ánh sáng tương tự ở đầu ra. Giải pháp thay "
               "thế là dùng cáp đơn chế độ (monomode). Loại cáp này chỉ "
               "truyền ánh sáng ở một chế độ duy nhất, nghĩa là độ tán sắc "
               "theo thời gian của tín hiệu gần như được loại bỏ."))
    return "".join(b)


def body_en():
    b = []
    b.append(h4("13.3.1 Some Typical Applications",
                "13.3.1 Some Typical Applications"))
    b.append(p("A digital revolution counter can be made for measurement of "
               "speed of a rotating shaft using a photodiode. Such a scheme "
               "is shown in Fig. 13.3."))
    b.append(p("The light source and the photodetector are aligned and there "
               "is a hole on the surface of the disc which is mounted on the "
               "shaft of the rotating body. For each complete revolution of "
               "the disc, one pulse will come as an input to the photodetector. "
               "This signal will be of irregular shape and it is to be shaped, "
               "or made rectangular, by a pulse shaper or Schmitt trigger. "
               "The output of the Schmitt trigger is now a well-shaped digital "
               "signal which is to be processed further. The IC chips used for "
               "this purpose are decade counter (7490), 4-bit latch (7475), "
               "BCD to seven-segment decoder (7447), and seven-segment display. "
               "All are TTL chips. The clock input of the first counter comes "
               "from the output of the AND gate which has two inputs: one from "
               "the output of the Schmitt trigger and the other is the clock "
               "with mark or on-time of 1 min. All ICs work on trailing edge "
               "logic. At the end of 1 min, the clock latch IC will hold and "
               "display the reading till a new pulse comes. The scheme has the "
               "limitation of lack of zero reference and cannot sense the "
               "direction of rotation of the shaft. A phase-sensitive technique "
               "is to be implemented to make the system sensitive to the "
               "direction of rotation."))
    b.append(fig(3, F.fig_f1303()))

    b.append(h4("13.3.2 Measurement of Speed of Steel Strip in Hot Rolling Mill",
                "13.3.2 Measurement of Speed of Steel Strip in Hot Rolling Mill"))
    b.append(p("<b>Correlation Function</b>"))
    b.append(p("The auto-correlation function of a signal is closely related "
               "to the power density spectrum of the signal. The "
               "auto-correlation function of a waveform is defined as"))
    b.append(eq(EQ7))
    b.append(p("The waveform x(t) is multiplied by a delayed version of "
               "itself, x(t−τ), and the product is averaged over T seconds. "
               "The cross-correlation function between two identical waveforms "
               "x(t) and y(t) is given by"))
    b.append(eq(EQ8))
    b.append(p("This cross-correlation function is used for the non-contact "
               "velocity measurement of rolled metal sheets in a hot rolling "
               "mill."))
    b.append(p("The measurement of velocity of rolled sheet or coil material "
               "is difficult when it is red hot and the temperature is "
               "extremely high. The basic scheme of correlation measurement "
               "is shown in Fig. 13.4. The fluctuations of intensity of the "
               "light reflected from the metal surface are transformed into "
               "electrical signals by means of two photodetectors mounted at "
               "a distance 'd' apart."))
    b.append(fig(4, F.fig_f1304()))
    b.append(p("The cross-correlation coefficient is maximum when the variable "
               "delay equals the time taken by a point on the steel sheet to "
               "travel between the two points of measurement. The sheet "
               "velocity is given by"))
    b.append(eq(EQ9))

    b.append(h4("13.4 Sensors Based on Optical Fibre",
                "13.4 Sensors Based on Optical Fibre"))
    b.append(p("Fibre optics is the technology of using light to transmit "
               "information. Light has a number of advantages over electricity "
               "as a medium for transmitting a signal. It is immune to noise "
               "created by neighbouring electromagnetic fields; the attenuation "
               "over a given transmitted distance is much less compared to that "
               "of electric cables and it is also intrinsically safe. Fibre "
               "optic technology is used in two major ways. First, the fibre "
               "optic cable itself can be used directly as a sensor in which "
               "the variable being measured causes some measurable change in "
               "the characteristics of the light transmitted by the cable. "
               "Second, fibre optic cables can be used as a transmission medium "
               "for data. This latter use of fibre optic cables for transmitting "
               "information can be further divided into three separate areas "
               "of application."))
    b.append(p("First, relatively short fibre optic cables are used as part of "
               "various instruments to transmit light from conventional sensors "
               "to a more convenient location for processing, often in "
               "situations where space is very limited at the point of "
               "measurement. Second, longer fibre optic cables are used to "
               "connect remote instruments to controllers in instrumentation "
               "networks. Third, longer links are still used for data "
               "transmission systems in telephone and computer networks. These "
               "three application classes have different requirements, "
               "especially bandwidth, and tend to use different types of fibre "
               "optic cables."))
    b.append(note("A particular feature of intrinsic fibre optic sensors is "
                  "that they can, if required, provide distributed sensing "
                  "over distances of up to 1 m."))

    b.append(h4("13.4.1 Principle of Transmission of Light in Two Media of "
                "Different Refractive Indices",
                "13.4.1 Principle of Transmission of Light in Two Media of "
                "Different Refractive Indices"))
    b.append(p("In Fig. 13.5 the materials of refractive indices n<sub>1</sub> "
               "and n<sub>2</sub> are shown. Light entering from the external "
               "medium with refractive index n<sub>0</sub> at an angle "
               "α<sub>0</sub> will be refracted at an angle α<sub>1</sub> back "
               "into the core. When the light meets the core-cladding boundary, "
               "part of it will be reflected at an angle β<sub>1</sub> back into "
               "the core and part will be refracted at an angle β<sub>2</sub> "
               "in the cladding. α<sub>1</sub> and α<sub>0</sub> are related "
               "by Snell's law according to the following equation:"))
    b.append(fig(5, F.fig_f1305()))
    b.append(eq(EQ10, num="13.1"))
    b.append(p("Similarly, β<sub>1</sub> and β<sub>2</sub> are related by"))
    b.append(eq(EQ11))
    b.append(p("The light which enters the cladding is eventually lost and "
               "contributes to the attenuation of the transmitted signal in "
               "the cable. However, Eq. (13.1) shows how this loss can be "
               "prevented. If β<sub>2</sub> = 90°, then the refracted ray will "
               "travel along the boundary between the core and cladding and "
               "if β<sub>2</sub> > 90°, all of the beam will be reflected back "
               "into the core due to total internal reflection. The case where "
               "β<sub>2</sub> = 90°, corresponding to incident light at an "
               "angle α<sub>c</sub>, is therefore the critical angle for total "
               "internal reflection to occur at the core-cladding boundary. "
               "The condition for this is that sin β<sub>2</sub> = 1."))
    b.append(p("Putting sin β<sub>2</sub> = 1 in Eq. (13.1), we get"))
    b.append(eq(EQ12))
    b.append(p("Thus"))
    b.append(eq(EQ13))
    b.append(p("From Fig. 13.5, we can write cosα<sub>1</sub> = sin β<sub>1</sub>. "
               "Therefore,"))
    b.append(eq(EQ14))
    b.append(p("From Eq. (13.1), we can write"))
    b.append(eq(EQ15))
    b.append(p("where α<sub>c</sub> is the critical angle which will be defined "
               "later. Hence,"))
    b.append(eq(EQ16))
    b.append(p("Therefore, provided that the angle of incidence of the light "
               "into the cable is greater than the critical angle given by "
               "θ = sin<sup>−1</sup>α<sub>c</sub>, all of the light will be "
               "internally reflected at the core-cladding boundary. Further "
               "reflections will occur as the light passes down the fibre and "
               "it will, thus, travel in a zig-zag fashion by total internal "
               "reflection to the end of the cable. While the attenuation has "
               "been minimised, there is a remaining problem in that the "
               "transmission time of the parts of the beam that travel in this "
               "zig-zag manner will be greater than light which enters the "
               "fibre perpendicular to the face and so travels in a straight "
               "line to the other end."))
    b.append(p("In practice, the incident light rays to the cable will be "
               "spread over the range given by sin<sup>−1</sup>α<sub>c</sub> "
               "< θ < 90° and so the transmission times of these separate "
               "parts of the beam will be distributed over a corresponding "
               "range. These differential delay characteristics of the light "
               "beam are called modal dispersion. The practical effect is that "
               "a step change in light intensity at the input end of the cable "
               "will be received over a finite period of time at the output. "
               "It is possible largely to overcome this latter problem in "
               "multimode cables by using cables made solely from glass fibres "
               "in which the refractive index changes gradually over the "
               "cross-section of the core rather than abruptly at the "
               "core-cladding interface as in the step index optical fibre. "
               "This special type of fibre is known as graded index optical "
               "fibre and it progressively bends light incident at less than "
               "90° to its end face rather than reflecting it off the "
               "core-cladding boundary."))
    b.append(p("Although the parts of the beam away from the centre of the "
               "cable travel further, they also travel faster than the beam "
               "passing straight down the centre of the cable because the "
               "refractive index is lower away from the centre. Hence, all "
               "parts of the beam are subject to approximately the same "
               "propagation delay. In consequence, a step change in light "
               "intensity at the input produces approximately a step change of "
               "light intensity at the output. The alternative solution is to "
               "use a monomode cable. This propagates light in a single mode "
               "only, which means that time dispersion of the signal is almost "
               "eliminated."))
    return "".join(b)
