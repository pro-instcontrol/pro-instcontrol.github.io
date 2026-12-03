# -*- coding: utf-8 -*-
"""Shared data for FII Unit 10 (Piezoelectric Sensors)."""

PAGES_SRC = 12
BYLINE = "Dr. Alok Barua · Wiley India, 2011"
TITLE_EN = "Piezoelectric Sensors"
TITLE_VI = "Cảm biến áp điện"

HI_EN = [
    "Piezoelectricity and materials.",
    "Piezoelectric transducers.",
    "Acceleration and force measurement.",
]
HI_VI = [
    "Hiện tượng áp điện và vật liệu áp điện.",
    "Bộ chuyển đổi áp điện.",
    "Đo gia tốc và lực.",
]


def note_terms(lang):
    if lang == "vi":
        return ("<div class=\"note\"><b>Thuật ngữ chính của chương.</b> "
                "hiệu ứng áp điện · vật liệu áp điện · thạch anh · Rochelle salt · "
                "hiệu ứng dọc / ngang · hằng số g33 và d33 · cảm biến áp điện · "
                "mạch tương đương · bộ khuếch đại điện tích · cáp đồng trục · "
                "gia tốc kế áp điện · seismic pickup · unimorph · bimorph · "
                "chồng bộ truyền động · transducers kiểu kẹp · hiệu ứng nhiệt điện · "
                "giới hạn nhiệt độ, điện áp, ứng suất cơ và công suất</div>")
    return ("<div class=\"note\"><b>Key terms in this chapter.</b> piezoelectric effect · "
            "piezoelectric materials · quartz · Rochelle salt · longitudinal and "
            "transverse effects · g33 and d33 constants · piezoelectric transducer · "
            "equivalent circuit · charge amplifier · coaxial cable · piezoelectric "
            "accelerometer · seismic pickup · unimorph · bimorph · actuator stack · "
            "sandwich transducer · pyroelectricity · temperature, voltage, mechanical "
            "stress and power limitations</div>")


def _source_note(lang):
    if lang == "vi":
        return (
            "<b>Đặc điểm của nguyên bản.</b> Độ lệch là trang in = trang PDF − 20: "
            "PDF trang 181 là trang mở đầu chương mang số 10. Chương có 17 hình, "
            "20 dòng phương trình trình bày riêng, không có bảng, bài toán hay tài "
            "liệu tham khảo. Lớp văn bản làm rối phương trình và trích xuất ngược "
            "thứ tự chú thích Hình 10.4/10.5 trên trang in 164; bản dựng giữ đúng "
            "thứ tự in là Hình 10.4 (các trục) rồi Hình 10.5 (bộ chuyển đổi có "
            "điện cực), đã đối chiếu với ảnh trang. Trang in 171 cũng bị lớp văn "
            "bản đưa chú thích Hình 10.16/10.17 lên trước nhãn linh kiện; thứ tự "
            "in là chồng bộ truyền động rồi bộ chuyển đổi kiểu kẹp. Giữ nguyên "
            "cách viết và ký hiệu ‘piezoelectricity’, ‘ferroelectric’, ‘Rochelle "
            "salt’, ‘ammonium dihydrogen phosphate’, ‘polarisation’, ‘unimorph’, "
            "‘bimorph’, ‘pyroelectricity’, ‘depolarising’, ‘seismic pickup’, ξ, ωn, "
            "Rcry, Ccry, Ccab, Camp, Ramp, Cf, Rf, eₒ, fᵢ cùng mọi hằng số g33 và d33. "
            "Mọi dấu &amp; đều được thoát; không có ký tự CJK, dấu &amp; trần, từ "
            "cấm tiếng Tây Ban Nha hay dấu tiếng Việt lọt vào phần tiếng Anh."
        )
    return (
        "<b>Source quirks.</b> The offset is printed = PDF − 20: PDF p.181 is the "
        "chapter opener carrying chapter number 10. The chapter has 17 figures, "
        "20 displayed equation lines, and no tables, problems or references. The "
        "text layer garbles equations and extracts the p.164 captions in reverse "
        "order; the build keeps printed order, Fig. 10.4 (axes) followed by Fig. "
        "10.5 (transducer with electrodes), confirmed against the page image. On "
        "printed p.171 the text layer also places the Figs 10.16/10.17 captions "
        "before their component labels; printed order is actuator stack followed "
        "by sandwich transducer. Keep printed spellings and symbols such as "
        "‘piezoelectricity’, ‘ferroelectric’, ‘Rochelle salt’, ‘ammonium dihydrogen "
        "phosphate’, ‘polarisation’, ‘unimorph’, ‘bimorph’, ‘pyroelectricity’, "
        "‘depolarising’, ‘seismic pickup’, ξ, ωn, Rcry, Ccry, Ccab, Camp, Ramp, "
        "Cf, Rf, eₒ, fᵢ and all g33/d33 constants. Every ampersand is escaped. "
        "There are no CJK characters, no bare ampersands, no Spanish guard hits "
        "and no Vietnamese leakage into the English prose."
    )
