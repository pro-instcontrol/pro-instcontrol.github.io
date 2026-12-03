# -*- coding: utf-8 -*-
"""FII Unit 10, part C — §§10.7–10.12.4, bilingual EN/VI prose."""
from fii_common import h4, p, ul, eq, fig

import fiifig10 as F


def body_vi():
    b = []

    b.append(p("Khi có gia tốc a<sub>i</sub> tác dụng, khối lượng M tạo ra một lực "
               "động f<sub>input</sub>. Do đó ta viết được:"))
    b.append(eq('e<sub>o</sub>/f<sub>input</sub>(s) = (1/Ma<sub>i</sub>)e<sub>o</sub>(s)'))
    b.append(eq('= [(d/c)τs/(1 + τs)](K/M) · 1/(s<sup>2</sup> + 2ξω<sub>n</sub>s + ω<sub>n</sub><sup>2</sup>)'))
    b.append(eq('= [(d/c)τs/(1 + τs)] · ω<sub>n</sub><sup>2</sup>/(s<sup>2</sup> + 2ξω<sub>n</sub>s + ω<sub>n</sub><sup>2</sup>)'))
    b.append(p("Đường cong đáp ứng của một cảm biến gia tốc áp điện điển hình được "
               "cho trong Hình 10.13. Đường cong này cung cấp cơ sở để lựa chọn cảm "
               "biến phù hợp cho phép đo động."))
    b.append(fig(13, F.fig_f1013()))
    b.append(p("Độ lớn của lực, biến dạng và điện áp áp điện tương đối nhỏ. Độ giãn "
               "dài lớn nhất của một phần tử đơn chỉ vào khoảng một phần micron. "
               "Thường thì cần khuếch đại, và điều này có thể đạt được bằng các cách "
               "bố trí khác nhau của gốm áp điện, như unimorph, bimorph và các chồng "
               "phần tử (stack)."))

    b.append(h4("10.7 Unimorph", "10.7 Unimorph"))
    b.append(p("Unimorph được chế tạo bằng cách dán một mảnh gốm áp điện mỏng vào "
               "một lớp nền không hoạt động. Khi điều khiển gốm áp điện, toàn bộ cấu "
               "trúc sẽ bị biến dạng. Các unimorph có thông số kỹ thuật cao được dùng "
               "cho micro thủy âm, cảm biến và cơ cấu chấp hành. Một unimorph được "
               "cho trong Hình 10.14."))
    b.append(fig(14, F.fig_f1014()))

    b.append(h4("10.8 Bimorph", "10.8 Bimorphs"))
    b.append(p("Bimorph được chế tạo bằng cách dán hai mảnh gốm áp điện lại với nhau "
               "để sự thay đổi chiều dài khác biệt giữa hai mảnh có thể tạo ra chuyển "
               "động tương đối lớn. Phần tử này gồm hai tấm giãn nở ngang đặt áp mặt "
               "vào nhau theo cách sao cho khi đặt điện áp lên các điện cực, hai tấm "
               "biến dạng theo những hướng ngược nhau, tạo thành chuyển động uốn. "
               "Độ dịch chuyển của bimorph đáp ứng với điện áp đặt vào lớn hơn nhiều "
               "lần độ dịch chuyển tương ứng của một tấm đơn, thường vượt quá "
               "10 μm/V. Một bimorph được cho trong Hình 10.15."))
    b.append(fig(15, F.fig_f1015()))

    b.append(h4("10.9 Chồng cơ cấu chấp hành", "10.9 Actuator Stacks"))
    b.append(p("Chồng gồm nhiều phần tử áp điện được nối cơ học nối tiếp và nối điện "
               "song song. Độ dịch chuyển của mỗi phần tử được cộng vào tổng độ dịch "
               "chuyển. Độ dịch chuyển của toàn bộ cụm chồng bằng tổng các độ dịch "
               "chuyển do từng phần tử tạo ra."))
    b.append(p("Chồng thường được dùng cho các ứng dụng cần độ dịch chuyển lớn (thường "
               "từ 5 đến 180 μm). Sơ đồ của một chồng cơ cấu chấp hành được cho trong "
               "Hình 10.16."))
    b.append(fig(16, F.fig_f1016()))

    b.append(h4("10.10 Bộ chuyển đổi áp điện dạng kẹp",
                "10.10 Sandwich Piezoelectric Transducers"))
    b.append(p("Các bộ này được dùng cho những ứng dụng tần số thấp. Khó chế tạo các "
               "khối gốm đơn có tần số cộng hưởng dưới 100 kHz. Vì vậy, người ta dùng "
               "một bộ cộng hưởng bán sóng ghép gồm hai hoặc nhiều vòng gốm áp điện "
               "được kẹp giữa các lớp kim loại. Cách bố trí trong Hình 10.17 là một bộ "
               "chuyển đổi dạng kẹp điển hình, dùng để đạt tần số thấp ở mức điều "
               "khiển cao."))
    b.append(fig(17, F.fig_f1017()))

    b.append(h4("10.11 Hiệu ứng pirođiện", "10.11 Pyroelectricity"))
    b.append(p("Vật liệu áp điện cũng là vật liệu pirođiện. Tính chất của chúng phụ "
               "thuộc vào nhiệt độ. Vì vậy, thảo luận về tính áp điện sẽ chưa đầy đủ "
               "nếu không mô tả hiệu ứng pirođiện. Đây là những gốm sắt điện tổng hợp "
               "cũng thể hiện tính chất áp điện. Vật liệu pirođiện thực chất là vật "
               "liệu tạo ra điện tích khi trải qua sự thay đổi nhiệt độ. Khi nhiệt độ "
               "tăng, một điện áp xuất hiện có hướng cùng với điện áp phân cực. Khi "
               "nhiệt độ giảm, điện áp xuất hiện có hướng ngược với điện áp phân cực, "
               "tạo ra một trường khử cực có khả năng làm suy giảm trạng thái phân cực "
               "của vùng đó."))
    b.append(p("Trường điện lớn nhất phát sinh do sự thay đổi nhiệt độ là"))
    b.append(eq('E<sub>(Pyro)</sub> = α(ΔT)/(K<sub>3</sub>ε<sub>0</sub>)'))
    b.append(p("trong đó E<sub>(Pyro)</sub> là điện trường cảm ứng tính bằng volt/mét; "
               "α là hệ số pirođiện tính bằng Coulomb/°C (mét)<sup>2</sup>; ΔT là độ "
               "chênh nhiệt độ tính bằng °C; K<sub>3</sub> là hằng số điện môi; "
               "ε<sub>0</sub> là độ thấm điện môi của không gian tự do, bằng "
               "8,9 × 10<sup>−12</sup> farad/m."))
    b.append(p("Lưu ý: Đối với gốm áp điện chì zirconate titanate, α thường là "
               "400 × 10<sup>−6</sup> Coulomb/°C m<sup>2</sup>."))

    b.append(h4("10.12 Giới hạn của vật liệu áp điện",
                "10.12 Limitations of Piezoelectric Materials"))
    b.append(p("Mỗi vật liệu áp điện có một giới hạn hoạt động riêng về nhiệt độ, điện "
               "áp và ứng suất. Thành phần hóa học của vật liệu quyết định các giới "
               "hạn này. Vận hành vật liệu vượt quá những giới hạn đó có thể gây khử "
               "cực một phần hoặc hoàn toàn và làm suy giảm hoặc mất đi tính chất áp "
               "điện."))

    b.append(h4("10.12.1 Giới hạn nhiệt độ", "10.12.1 Temperature Limitations"))
    b.append(p("Khi nhiệt độ làm việc tăng, hiệu năng của vật liệu áp điện giảm dần "
               "cho đến khi xảy ra khử cực hoàn toàn và vĩnh viễn ở nhiệt độ Curie của "
               "vật liệu. Mỗi loại gốm có điểm Curie riêng, là nhiệt độ hoạt động tối "
               "đa của bất kỳ gốm áp điện nào. Giới hạn nhiệt độ cao giảm đi khi thời "
               "gian hoạt động liên tục hoặc thời gian phơi nhiễm tăng lên. Ở nhiệt độ "
               "cao, quá trình lão hóa diễn ra nhanh hơn, hiệu năng của vật liệu áp "
               "điện suy giảm và mức ứng suất an toàn cũng thấp đi."))

    b.append(h4("10.12.2 Giới hạn điện áp", "10.12.2 Voltage Limitations"))
    b.append(p("Gốm áp điện có thể bị khử cực bởi một điện trường mạnh có cực tính "
               "ngược với điện áp ban đầu. Giới hạn của cường độ điện trường phụ thuộc "
               "vào loại vật liệu, thời gian đặt điện trường và nhiệt độ làm việc. "
               "Giới hạn điện áp điển hình cho hoạt động liên tục nằm trong khoảng từ "
               "500 V/mm đến 1000 V/mm."))

    b.append(h4("10.12.3 Giới hạn ứng suất cơ học",
                "10.12.3 Mechanical Stress Limitations"))
    b.append(p("Gốm áp điện sẽ bị khử cực nếu chịu ứng suất cơ học cao. Giới hạn của "
               "ứng suất đặt vào phụ thuộc vào loại vật liệu gốm và thời gian chịu "
               "ứng suất. Đối với phép đo ứng suất động, giới hạn không nghiêm ngặt "
               "bằng, và có thể dùng những vật liệu có năng lượng đầu ra cao hơn "
               "(hằng số g lớn)."))

    b.append(h4("10.12.4 Giới hạn công suất", "10.12.4 Power Limitation"))
    b.append(p("Khả năng xử lý công suất âm thanh của bộ chuyển đổi phát/nhận (ví dụ "
               "bộ chuyển đổi siêu âm) bị chi phối bởi nhiều yếu tố: độ bền cơ học "
               "động của gốm; sự giảm hiệu suất do tổn thất điện môi; sự giảm hiệu "
               "suất do tổn thất cơ học; sự khử cực của gốm do điện trường; sự khử cực "
               "của gốm do nhiệt độ tăng; và sự mất ổn định do phản hồi dương giữa tổn "
               "thất điện môi và sự tự nóng bên trong."))
    return "".join(b)


def body_en():
    b = []

    b.append(p("With an application of acceleration a<sub>i</sub>, the mass M exerts a "
               "dynamic force f<sub>input</sub>. Therefore we can write:"))
    b.append(eq('e<sub>o</sub>/f<sub>input</sub>(s) = (1/Ma<sub>i</sub>)e<sub>o</sub>(s)'))
    b.append(eq('= [(d/c)τs/(1 + τs)](K/M) · 1/(s<sup>2</sup> + 2ξω<sub>n</sub>s + ω<sub>n</sub><sup>2</sup>)'))
    b.append(eq('= [(d/c)τs/(1 + τs)] · ω<sub>n</sub><sup>2</sup>/(s<sup>2</sup> + 2ξω<sub>n</sub>s + ω<sub>n</sub><sup>2</sup>)'))
    b.append(p("The response curve of a typical piezoelectric accelerometer is shown "
               "in Fig. 10.13. It provides guidance in selection of the sensor for "
               "dynamic measurement."))
    b.append(fig(13, F.fig_f1013()))
    b.append(p("The magnitude of piezoelectric forces, deformations, and voltages is "
               "relatively small. The maximum extension of a single element is in the "
               "order of fractions of a micron. Amplification is often required and "
               "can be achieved by various arrangements of the piezoceramic, such as "
               "unimorph, bimorph, and stacks."))

    b.append(h4("10.7 Unimorph", "10.7 Unimorph"))
    b.append(p("A unimorph is made by bonding a thin piece of piezoceramic to an "
               "inactive substrate. Driving the piezoceramic will lead to deformation "
               "of the entire structure. High specification unimorphs are used for "
               "hydrophones, sensors, and actuators. A unimorph is shown in Fig. 10.14."))
    b.append(fig(14, F.fig_f1014()))

    b.append(h4("10.8 Bimorphs", "10.8 Bimorphs"))
    b.append(p("A bimorph is made by bonding two pieces of piezoceramic together so "
               "that differential changes in length of the two pieces can produce "
               "relatively large movements. This element consists of two transverse "
               "expander plates placed together face-to-face in such a manner so that "
               "if a voltage is applied to the electrodes, it causes the plates to "
               "deform in opposite directions which results in a bending action. The "
               "displacement of the bimorph in response to an applied voltage is many "
               "times greater than the corresponding displacement of a single plate, "
               "typically in excess of 10 μm/V. A bimorph is shown in Fig. 10.15."))
    b.append(fig(15, F.fig_f1015()))

    b.append(h4("10.9 Actuator Stacks", "10.9 Actuator Stacks"))
    b.append(p("Stacks are several piezoelectric elements connected mechanically in "
               "series and electrically in parallel. The displacement of each "
               "transducer element adds to the total displacement. The displacement of "
               "the whole stack assembly is equal to the sum of the displacements "
               "produced by individual elements."))
    b.append(p("Stacks are usually required for applications requiring large "
               "displacements (typically between 5 and 180 μm). A schematic of actuator "
               "stack is shown in Fig. 10.16."))
    b.append(fig(16, F.fig_f1016()))

    b.append(h4("10.10 Sandwich Piezoelectric Transducers",
                "10.10 Sandwich Piezoelectric Transducers"))
    b.append(p("These are used for low frequency applications. It is difficult to make "
               "single blocks of ceramic resonating below 100 kHz. Hence, a composite "
               "half-wave resonator is used consisting of two or more piezoceramic "
               "rings sandwiched between metal layers. The arrangement shown in "
               "Fig. 10.17 is a typical sandwich transducer which is used to achieve "
               "low frequencies at high drive levels."))
    b.append(fig(17, F.fig_f1017()))

    b.append(h4("10.11 Pyroelectricity", "10.11 Pyroelectricity"))
    b.append(p("Piezoelectric materials are also pyroelectric. Their properties depend "
               "on temperature. Hence discussion of piezoelectricity will be "
               "incomplete without describing what pyroelectric effect is. These are "
               "synthetic ferroelectric ceramics which also show piezoelectric "
               "properties. Pyroelectric materials are nothing but materials that "
               "produce electric charge as they undergo a temperature change. When "
               "their temperature is increased, a voltage develops having the same "
               "orientation as the polarisation voltage. When their temperature is "
               "decreased, a voltage develops having an orientation opposite to the "
               "polarisation voltage which creates a depolarising field with the "
               "potential to degrade the state of polarisation of that part."))
    b.append(p("The maximum electric field which arises due to a temperature shift is"))
    b.append(eq('E<sub>(Pyro)</sub> = α(ΔT)/(K<sub>3</sub>ε<sub>0</sub>)'))
    b.append(p("where E<sub>(Pyro)</sub> is the induced electric field in volts/metre; "
               "α is the pyroelectric co-efficient in Coulomb/°C (metre)<sup>2</sup>; "
               "ΔT is the temperature difference in °C; K<sub>3</sub> is the dielectric "
               "constant; ε<sub>0</sub> is the dielectric permittivity of free space "
               "and is equal to 8.9 × 10<sup>−12</sup> farads/m."))
    b.append(p("Note: For lead zirconate titanate piezoceramic, α is typically "
               "400 × 10<sup>−6</sup> Coulomb/°C m<sup>2</sup>."))

    b.append(h4("10.12 Limitations of Piezoelectric Materials",
                "10.12 Limitations of Piezoelectric Materials"))
    b.append(p("Each piezoelectric material has a particular operating limit of "
               "temperature, voltage, and stress. The chemical composition of the "
               "materials determines the limits. Operating a material outside of "
               "these limitations may cause partial or total depolarisation of the "
               "material and a diminishing or loss of piezoelectric properties."))

    b.append(h4("10.12.1 Temperature Limitations",
                "10.12.1 Temperature Limitations"))
    b.append(p("As the operating temperature increases, the performance of a "
               "piezoelectric material decreases, until complete and permanent "
               "depolarisation occurs at the materials’ Curie temperature. Each "
               "ceramic material has its own Curie point, which is the maximum "
               "temperature of operation for any piezoelectric ceramic. The high "
               "temperature limit decreases with greater continuous operation or "
               "exposure. At elevated temperatures, the ageing process accelerates, "
               "the performance of a piezoelectric material decreases, and the safe "
               "stress level is reduced."))

    b.append(h4("10.12.2 Voltage Limitations", "10.12.2 Voltage Limitations"))
    b.append(p("A piezoelectric ceramic can be depolarised by a strong electric field "
               "with polarity opposite to the original voltage. The limit on the "
               "field strength is dependent on the type of material, the duration of "
               "the application, and the operating temperature. The typical voltage "
               "limit is between 500 V/mm and 1000 V/mm for its continuous operation."))

    b.append(h4("10.12.3 Mechanical Stress Limitations",
                "10.12.3 Mechanical Stress Limitations"))
    b.append(p("Piezoelectric ceramic will be depolarised if it is subjected to high "
               "mechanical stress. The limit on the applied stress is dependent on the "
               "type of ceramic material and the duration of applied stress. For "
               "dynamic stress measurement, the limit is less severe and materials "
               "with higher energy output (high g constant) can be used."))

    b.append(h4("10.12.4 Power Limitation", "10.12.4 Power Limitation"))
    b.append(p("The acoustic power-handling capacity of a transmitting/receiving "
               "transducer (e.g., ultrasonic transducer) is limited by the various "
               "factors and they are dynamic mechanical strength of the ceramic, "
               "reduction in efficiency due to dielectric losses, reduction in "
               "efficiency due to mechanical losses, depolarisation of the ceramic "
               "due to electric field, depolarisation of the ceramic due to "
               "temperature rise, and instability resulting from the positive "
               "feedback between dielectric losses and internal heating."))
    return "".join(b)
