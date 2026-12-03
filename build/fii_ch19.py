# -*- coding: utf-8 -*-
"""FII Unit 19 — Bibliography, bilingual EN/VI integrator."""
from fii_common import h2, h3, p, note, refs

from fii_ch19_data import (PAGES_SRC, BYLINE, TITLE_EN, TITLE_VI,
                           INTRO_VI, INTRO_EN, note_terms, _source_note)


REFS = [
    "Robert P. Benedict, <i>Fundamentals of Temperature, Pressure and Flow "
    "Measurements</i>, 3rd edition, John Wiley &amp; Sons, New York, 1984.",
    "Ernest O. Doeblin, <i>Measurement Systems: Application and Design</i>, "
    "5th edition, Tata McGraw Hill, New Delhi, 2004.",
    "Donald P. Eckman, <i>Industrial Instrumentation</i>, Wiley Eastern, "
    "New Delhi, 1975.",
    "James W. Dally, William F. Riley, and Kenneth G. McConnell, "
    "<i>Instrumentation for Engineering Measurements</i>, John Wiley &amp; Sons, "
    "Singapore, 1984.",
    "K. Ogata, <i>System Dynamics</i>, Prentice Hall, Englewood Cliffs, "
    "New Jersey, 1978.",
    "D. V. S. Murthy, <i>Transducer and Instrumentation</i>, Prentice Hall India, "
    "New Delhi, 2003.",
    "John P. Bentley, <i>Principles of Measurement Systems</i>, 3rd edition, "
    "Pearson Education, New Delhi, 2007.",
    "George C. Barney, <i>Intelligent Instrumentation</i>, Prentice Hall India, "
    "New Delhi, 1988.",
    "J. P. Holman, <i>Experimental Methods for Engineers</i>, 5th edition, "
    "McGraw Hill, Singapore, 1989.",
    "Curtis D. Johnson, <i>Process Control Instrumentation Technology</i>, "
    "6th edition, Prentice Hall International, New Jersey, 2000.",
    "Barry E. Jones, <i>Instrumentation Measurement and Feedback</i>, "
    "Tata McGraw Hill, New Delhi, 1988.",
    "T. D. McGee, <i>Principles and Methods of Temperature Measurement</i>, "
    "Wiley-Interscience, New York, 1988.",
    "David A. Bell, <i>Electronic Instrumentation and Measurements</i>, "
    "2nd edition, Prentice Hall India, New Delhi, 1997.",
    "D. Wobschall, <i>Circuit Design for Electronic Instrumentation: Analog "
    "and Digital Devices from Sensors and Display</i>, McGraw Hill, New York, 1979.",
    "K. T. V. Grattan, New developments in sensor technology fibre and electro "
    "optics, <i>Measurement and Control</i>, Vol. 22, No. 6, pp. 165–175, 1989.",
    "M. N. Saha and B. N. Srivastava, <i>A Treatise on Heat</i>, 5th edition, "
    "The Indian Press, Allahabad, 1965.",
    "Douglas A. Skoog, F. James Holler, and Stanley R. Crouch, "
    "<i>Principles of Instrumental Analysis</i>, 6th edition, Thomson Brooks, 2007.",
    "Leslie Cromwell, Fred J. Weibell, and Erich A. Pfeiffer, "
    "<i>Biomedical Instrumentation and Measurement</i>, 2nd edition, "
    "Prentice Hall India, New Delhi, 1992.",
    "L. C. Clark, Monitor and control of blood tissue O2 tensions, "
    "<i>Transactions American Society for Artificial Internal Organs</i>, "
    "Vol. 2, pp. 41–48, 1956.",
    "Y. H. Lee and G. T. Tsao, Dissolved oxygen electrodes, "
    "<i>Advances in Biochemical Engineering, Mass Transfer and Process Control</i>, "
    "Vol. 13, pp. 35–86 in ed. T. K. Ghose, A. K. Fiechter, and N. Blakebrough, "
    "Springer-Verlag, Berlin, 1979.",
    "K. H. Mancey, D. A. Okun, and C. N. Reilley, "
    "<i>Journal of Electroanalytical Chemistry</i>, Vol. 4, pp. 65–92, 1962.",
    "J. D. Borkowski and M. J. Johnson, <i>Biotechnology and Bioengineering</i>, "
    "Vol. 9, pp. 635–637, 1967.",
    "Dr. Russell Young, Dr. John Woodward and Michael J. Rousey (Hach Company), "
    "Dissolved oxygen technology is critical component in wastewater treatment, "
    "<i>Environmental Science &amp; Engineering</i>, "
    "http://www.esemag.com/0603/oxygen.html, June 2003.",
    "Jing Liu, Lovisa Bjornsson, and Bo Mattiasson, Immobilised activated sludge "
    "based biosensor for biochemical oxygen demand measurement, "
    "<i>Biosensors &amp; Bioelectronics</i>, Vol. 14, No. 12, pp. 883–893, "
    "February 2000.",
    "Honeywell Dissolved Oxygen Analyzer and Probes, "
    "<i>Application: Measurement and Control of Dissolved Oxygen in Wastewater "
    "Treatment</i>, "
    "http://www.lesman.com/unleashd/catalog/analytical/analyt_hwdisox.htm",
    "Jacob Millman and Christos C. Halkias, <i>Electronic Devices and Circuits</i>, "
    "McGraw Hill, Kogakusha, Tokyo, 1967.",
    "Jacob Millman and Arvin Grabel, <i>Microelectronics</i>, 2nd edition, "
    "Tata McGraw Hill, New Delhi, 2006.",
    "Adel S. Sedra and Peter O. Brackett, <i>Filter Theory and Design: Active and "
    "Passive</i>, Matrix Publishers, Beaverton, Oregon, 1978.",
    "Alok Barua and Satyabroto Sinha, <i>Computer Aided Analysis Synthesis and "
    "Expertise of Active Filters</i>, Dhanpat Rai and Sons, New Delhi, 1995.",
    "D. Patranabis, <i>Sensors and Transducers</i>, 2nd edition, "
    "Prentice Hall India, New Delhi, 2005.",
    "Alan S. Moris, <i>Measurement &amp; Instrumentation Principles</i>, "
    "Elsevier, 2005.",
    "R. A. Breckenbridge and C. Husson, Smart sensors in spacecraft: The impact "
    "and trends, <i>Proceedings of AIAA/NASA Conference on Smart Sensors</i>, "
    "Hampton, pp. 1–5, 1978.",
    "N. Zuech (edited), <i>Handbook of Intelligent Sensors for Industrial "
    "Automation</i>, Addison-Wesley Publishing Company, USA.",
    "R. Ohba (edited), <i>Intelligent Sensor Technology</i>, John Wiley &amp; Sons, "
    "New York, 1992.",
    "Prithviraj Kabisatpathy, Alok Barua, and Satyabroto Sinha, "
    "<i>Fault Diagnosis of Analog Integrated Circuits</i>, Springer, "
    "The Netherlands, 2005.",
]


def body_vi():
    b = [h2("19 — " + TITLE_VI, "19 — " + TITLE_EN)]
    b.append(h3("Thư mục tài liệu tham khảo", "Bibliography"))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(p(INTRO_VI))
    b.append(note_terms("vi"))
    b.append(refs(REFS))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("19 — " + TITLE_EN, "19 — " + TITLE_EN)]
    b.append(h3("Bibliography", "Bibliography"))
    b.append(p("<i>Author: " + BYLINE + "</i>"))
    b.append(p(INTRO_EN))
    b.append(note_terms("en"))
    b.append(refs(REFS))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)
