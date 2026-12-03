# -*- coding: utf-8 -*-
"""FII Unit 13 - Optoelectronic Sensors (§§13.4.7.1-13.4.7.2), bilingual EN/VI prose."""
from fii_common import h4, p, fig
import fiifig13 as F


def body_vi():
    b = []
    b.append(h4("13.4.7.1 Cảm biến nội tại", "13.4.7.1 Intrinsic Sensors"))
    b.append(p("Cảm biến nội tại có thể điều chế cường độ, pha, trạng thái phân "
               "cực, bước sóng hoặc thời gian truyền của ánh sáng. Các cảm biến "
               "điều chế cường độ ánh sáng thường dùng chủ yếu sợi quang đa chế "
               "độ, nhưng chỉ dùng cáp đơn chế độ để điều chế các thông số ánh "
               "sáng khác. Một đặc điểm riêng của cảm biến sợi quang nội tại là "
               "có thể, nếu cần, cung cấp cảm biến phân bố trên khoảng cách lên "
               "tới 1 m. Cường độ ánh sáng là thông số đơn giản nhất để điều "
               "chế trong cảm biến nội tại, vì chỉ cần một nguồn và một đầu dò "
               "đơn giản. Các dạng công tắc khác nhau được cho trong Hình 13.9 "
               "đến Hình 13.11. Có lẽ dạng đơn giản nhất trong số này là dạng "
               "mà đường đi của sáng chỉ bị chặn và mở lại khi công tắc đổi "
               "trạng thái. Sự điều chế cường độ của ánh sáng truyền qua diễn "
               "ra trong nhiều dạng đơn giản của cảm biến tiệm cận, dịch "
               "chuyển, áp suất, pH và khói. Một số trong đó được phác họa "
               "trong Hình 13.12 đến Hình 13.14."))
    b.append(fig(9, F.fig_f1309()))
    b.append(fig(10, F.fig_f1310()))
    b.append(fig(11, F.fig_f1311()))
    b.append(fig(12, F.fig_f1312()))
    b.append(fig(13, F.fig_f1313()))
    b.append(fig(14, F.fig_f1314()))
    b.append(p("Trong cảm biến tiệm cận và dịch chuyển, lượng ánh sáng phản xạ "
               "thay đổi theo khoảng cách giữa các đầu sợi và một bề mặt ranh "
               "giới."))
    b.append(p("Trong cảm biến áp suất, chiết suất của sợi, và do đó cường độ "
               "ánh sáng được truyền qua, thay đổi theo biến dạng cơ học của "
               "sợi do áp suất gây ra."))
    b.append(p("Trong đầu dò pH, lượng ánh sáng phản xạ ngược lại vào sợi phụ "
               "thuộc vào màu phụ thuộc pH của chất chỉ thị hóa học trong dung "
               "dịch quanh đầu dò."))
    b.append(p("Trong máy phát hiện khói, hai cáp sợi quang đặt ở hai phía của "
               "một không gian phát hiện bất kỳ sự giảm nào của cường độ truyền "
               "ánh sáng giữa chúng do có khói."))
    b.append(p("Có thể chế tạo một dạng gia tốc kế đơn giản bằng cách đặt một "
               "khối chịu gia tốc lên một sợi quang đa chế độ. Lực do khối tác "
               "dụng lên sợi làm thay đổi cường độ ánh sáng truyền qua, từ đó "
               "cho phép xác định gia tốc. Độ chính xác điển hình được công bố "
               "cho thiết bị này là ±0.02g trong dải đo ±5g và ±2% trong dải "
               "đo đến 100g. Một nguyên lý tương tự được dùng trong các đầu dò "
               "đo đường kính trong của ống. Đầu dò gồm tám thanh công xôn có "
               "gắn cảm biến biến dạng theo dõi sự thay đổi đường kính, cho độ "
               "phân giải đo là 20 μm."))
    b.append(p("Một phương pháp điều chế cường độ ánh sáng phức tạp hơn đôi "
               "chút là cảm biến màn chắn thay đổi được cho trong Hình 13.15. "
               "Nó gồm hai sợi cố định với hai thấu kính chuẩn trực và một màn "
               "chắn thay đổi ở giữa."))
    b.append(p("Chuyển động của màn chắn làm thay đổi cường độ ánh sáng truyền "
               "giữa hai sợi. Phương pháp này được dùng để đo dịch chuyển của "
               "nhiều thiết bị như ống Bourdon, màng ngăn và nhiệt kế song kim "
               "loại."))
    b.append(p("Một loại cảm biến nội tại khác nữa dùng cáp mà lõi và vỏ bọc có "
               "chiết suất tương tự nhau nhưng hệ số nhiệt khác nhau. Loại này "
               "được dùng làm cảm biến nhiệt độ. Khi nhiệt độ tăng, chiết suất "
               "của lõi và vỏ bọc trở nên gần nhau hơn, tổn hao từ lõi tăng "
               "lên, làm giảm lượng ánh sáng được truyền qua."))

    b.append(h4("13.4.7.2 Cảm biến ngoại tại", "13.4.7.2 Extrinsic Sensors"))
    b.append(p("Cảm biến sợi quang ngoại tại dùng cáp sợi quang, thường là cáp "
               "đa chế độ, để truyền ánh sáng đã được điều chế từ một cảm biến "
               "thông thường. Một đặc điểm chính khiến cảm biến ngoại tại rất "
               "hữu ích là khả năng tiếp cận những nơi mà nếu không có chúng thì "
               "không thể tới được."))
    b.append(p("Một ví dụ là đưa cáp sợi quang vào động cơ phản lực của máy bay "
               "để đo nhiệt độ bằng cách truyền ánh sáng đến một nhiệt kế quang "
               "học đặt từ xa so với động cơ. Cảm biến sợi quang ngoại tại bảo "
               "vệ rất tốt tín hiệu đo khỏi mọi nhiễu điện"))
    b.append(fig(15, F.fig_f1315()))
    b.append(p("hoặc điện từ. Rất tiếc là đầu ra của nhiều dạng cảm biến thông "
               "thường không ở dạng điện có thể đưa trực tiếp vào bộ phát. Vì "
               "vậy, phải chuyển đổi sang dạng điện trước khi truyền. Ví dụ, "
               "với nhiệt kế điện trở platinum, sự thay đổi nhiệt độ được "
               "chuyển thành điện áp mất cân bằng của cầu Wheatstone. Điện áp "
               "mất cân bằng này được điều chế và đưa vào cáp sợi quang thông "
               "qua bộ phát thông thường. Điều này làm phức tạp quá trình đo "
               "và đòi hỏi cáp nguồn điện áp thấp phải được đi cùng cáp sợi "
               "quang tới bộ chuyển đổi. Một tác động bất lợi đặc biệt là lợi "
               "thế của an toàn nội tại bị mất."))
    return "".join(b)


def body_en():
    b = []
    b.append(h4("13.4.7.1 Intrinsic Sensors", "13.4.7.1 Intrinsic Sensors"))
    b.append(p("Intrinsic sensors can modulate the intensity, phase, "
               "polarisation, wavelength, or transit time of light. Sensors "
               "which modulate light intensity tend to use mainly multimode "
               "fibres, but only monomode cables are used to modulate other "
               "light parameters. A particular feature of intrinsic fibre "
               "optic sensor is that it can, if required, provide distributed "
               "sensing over distances of up to 1 m. Light intensity is the "
               "simplest parameter to manipulate in intrinsic sensors because "
               "only a simple source and detector are required. The various "
               "forms of switches are shown in Figs. 13.9 to 13.11. Perhaps the "
               "simplest form of these, as the light path is simply blocked and "
               "unblocked as the switch changes state. Modulation of the "
               "intensity of transmitted light takes place in various simple "
               "forms of proximity, displacement, pressure, pH, and smoke "
               "sensors. Some of these are sketched in Figs. 13.12 to 13.14."))
    b.append(fig(9, F.fig_f1309()))
    b.append(fig(10, F.fig_f1310()))
    b.append(fig(11, F.fig_f1311()))
    b.append(fig(12, F.fig_f1312()))
    b.append(fig(13, F.fig_f1313()))
    b.append(fig(14, F.fig_f1314()))
    b.append(p("In proximity and displacement sensors, the amount of reflected "
               "light varies with the distance between the fibre ends and a "
               "boundary."))
    b.append(p("In pressure sensors, the refractive index of the fibre, and "
               "hence the intensity of light transmitted, varies according to "
               "the mechanical deformation of the fibres caused by pressure."))
    b.append(p("In the pH probe, the amount of light reflected back into the "
               "fibres depends on the pH-dependent colour of the chemical "
               "indicator in the solution around the probe tip."))
    b.append(p("In the smoke detector, two fibre optic cables placed on both "
               "side of a space detect any reduction in the intensity of light "
               "transmission between them caused by the presence of smoke."))
    b.append(p("A simple form of accelerometer can be made by placing a mass "
               "subject to the acceleration on a multimode fibre. The force "
               "applied by the mass on the fibre causes a change in the "
               "intensity of light transmitted, thus allowing the acceleration "
               "to be determined. The typical accuracy quoted for this device "
               "is ±0.02g in the measurement range of ±5g and ±2% in the "
               "measurement range up to 100g. A similar principle is used in "
               "probes which measure the internal diameter of tubes. The probe "
               "consists of eight strain-gauged cantilever beams which track "
               "changes in diameter, giving a measurement resolution of 20 μm."))
    b.append(p("A slightly more complicated method of effecting light intensity "
               "modulation is the variable shutter sensor shown in Fig. 13.15. "
               "It consists of two fixed fibres with two collimating lenses and "
               "a variable shutter in between."))
    b.append(p("Movement of the shutter changes the intensity of light "
               "transmitted between the fibres. This is used to measure the "
               "displacement of various devices such as Bourdon tubes, "
               "diaphragms, and bimetallic thermometers."))
    b.append(p("Yet another type of intrinsic sensor uses cable where the core "
               "and cladding have similar refractive indices but different "
               "temperature coefficients. This is used as a temperature sensor. "
               "Temperature rises cause the refractive indices to become even "
               "closer together and losses from the core to increase, thus "
               "reducing the quantity of light transmitted."))

    b.append(h4("13.4.7.2 Extrinsic Sensors", "13.4.7.2 Extrinsic Sensors"))
    b.append(p("Extrinsic fibre optic sensors use a fibre optic cable, normally "
               "a multimode one, to transmit modulated light from a conventional "
               "sensor. A major feature of extrinsic sensors, which makes them "
               "so useful, is their ability to reach places which are otherwise "
               "inaccessible."))
    b.append(p("One example of this is the insertion of fibre optic cables into "
               "the jet engines of aircraft to measure temperature by the "
               "transmitting light into an optical pyrometer located remotely "
               "from the engine. Extrinsic fibre optic sensors provide excellent "
               "protection of measurement signals against any electrical"))
    b.append(fig(15, F.fig_f1315()))
    b.append(p("or electromagnetic noise. Unfortunately, the output of many "
               "forms of conventional sensor is not in the electrical form "
               "which can be directly fed to the transmitter. Conversion into "
               "the electrical form must therefore take place prior to "
               "transmission. For example, in the case of a platinum resistance "
               "thermometer the temperature changes are converted into unbalance "
               "voltage of a Wheatstone bridge. The unbalance voltage is "
               "modulated and launched into the fibre optic cable through the "
               "usual type of transmitter. This complicates the measurement "
               "process and means that low-voltage power cables must be routed "
               "with the fibre optic cable to the transducer. One particular "
               "adverse effect of this is that the advantage of intrinsic safety "
               "is lost."))
    return "".join(b)
