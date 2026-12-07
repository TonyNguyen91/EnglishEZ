"""Tạo module từ vựng Tiếng Anh 6 Global Success Unit 5 và Unit 6 (.mmc).

Chạy:  python3 tools/units_5_6.py
Ra:    Claude outputs/tieng-anh-6-global-success-unit-5.mmc
       Claude outputs/tieng-anh-6-global-success-unit-6.mmc

Mỗi từ: (word, ipa, pos, nghĩa, câu ví dụ, dịch câu ví dụ, icon).
Câu ví dụ phải chứa đúng nguyên dạng từ (không chia số nhiều/ngôi 3)
để app tạo được bài điền từ.
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(__file__))
from make_cover import cover_data_uri

U5 = {
    "id": "tieng-anh-6-global-success-unit-5",
    "num": 5,
    "en": "Natural Wonders of Viet Nam",
    "vi": "Kỳ quan thiên nhiên Việt Nam",
    "icon": "🏞️",
    "lessons": [
        ("Nature", "Thiên nhiên kỳ thú", "🏞️", ["⛰️", "🌊", "🌲", "🏝️"], "green", [
            ("natural wonder", "/ˌnætʃ.rəl ˈwʌn.də(r)/", "n", "kỳ quan thiên nhiên", "Ha Long Bay is a natural wonder of Viet Nam.", "Vịnh Hạ Long là một kỳ quan thiên nhiên của Việt Nam.", "🏞️"),
            ("wonder", "/ˈwʌn.də(r)/", "n", "kỳ quan", "Monte thinks the bay is a real wonder.", "Monte nghĩ vịnh biển là một kỳ quan thật sự.", "✨"),
            ("scenery", "/ˈsiː.nər.i/", "n", "phong cảnh", "We stopped the car to look at the scenery.", "Cả nhà dừng xe lại để ngắm phong cảnh.", "🌄"),
            ("landscape", "/ˈlænd.skeɪp/", "n", "cảnh quan", "The landscape in Sa Pa is green and hilly.", "Cảnh quan ở Sa Pa xanh mướt và nhiều đồi.", "🖼️"),
            ("island", "/ˈaɪ.lənd/", "n", "hòn đảo", "Cat Ba is a big island near Hai Phong.", "Cát Bà là một hòn đảo lớn gần Hải Phòng.", "🏝️"),
            ("mountain", "/ˈmaʊn.tən/", "n", "núi", "Fansipan is the highest mountain in Viet Nam.", "Phan-xi-păng là ngọn núi cao nhất Việt Nam.", "⛰️"),
            ("mountain range", "/ˈmaʊn.tən ˌreɪndʒ/", "n", "dãy núi", "Truong Son is a long mountain range.", "Trường Sơn là một dãy núi dài.", "🏔️"),
            ("forest", "/ˈfɒr.ɪst/", "n", "rừng", "Monkeys and birds live in the forest.", "Khỉ và chim sống trong rừng.", "🌲"),
            ("cave", "/keɪv/", "n", "hang động", "It is dark and cool inside the cave.", "Bên trong hang động tối và mát.", "🦇"),
            ("waterfall", "/ˈwɔː.tə.fɔːl/", "n", "thác nước", "Ban Gioc is a beautiful waterfall in Cao Bang.", "Bản Giốc là một thác nước đẹp ở Cao Bằng.", "💦"),
            ("desert", "/ˈdez.ət/", "n", "sa mạc", "A camel can walk across the desert for days.", "Lạc đà có thể đi qua sa mạc nhiều ngày liền.", "🐪"),
            ("beach", "/biːtʃ/", "n", "bãi biển", "We built a sandcastle on the beach in Do Son.", "Chúng tớ xây lâu đài cát trên bãi biển Đồ Sơn.", "🏖️"),
        ]),
        ("Travel Items", "Đồ dùng khi đi du lịch", "🎒", ["🧭", "🧴", "✂️", "🩹"], "orange", [
            ("backpack", "/ˈbæk.pæk/", "n", "ba lô", "Monte puts his water bottle in his backpack.", "Monte bỏ bình nước vào ba lô.", "🎒"),
            ("sleeping bag", "/ˈsliː.pɪŋ ˌbæɡ/", "n", "túi ngủ", "My sleeping bag is warm and soft.", "Túi ngủ của tớ ấm và mềm.", "🛌"),
            ("compass", "/ˈkʌm.pəs/", "n", "la bàn", "The compass shows us where north is.", "La bàn chỉ cho chúng ta hướng bắc ở đâu.", "🧭"),
            ("suncream", "/ˈsʌn.kriːm/", "n", "kem chống nắng", "Put on some suncream before you go to the beach.", "Hãy bôi kem chống nắng trước khi ra biển nhé.", "🧴"),
            ("plaster", "/ˈplɑː.stə(r)/", "n", "băng dán cá nhân", "Mum put a plaster on my cut knee.", "Mẹ dán băng cá nhân lên đầu gối bị xước của tớ.", "🩹"),
            ("scissors", "/ˈsɪz.əz/", "n", "cái kéo", "Be careful when you use the scissors.", "Cẩn thận khi con dùng kéo nhé.", "✂️"),
            ("equipment", "/ɪˈkwɪp.mənt/", "n", "thiết bị, đồ dùng", "We need camping equipment for the trip.", "Chúng ta cần đồ cắm trại cho chuyến đi.", "⛺"),
            ("travel guide", "/ˈtræv.əl ˌɡaɪd/", "n", "sách hướng dẫn du lịch", "Dad reads the travel guide on the train.", "Bố đọc sách hướng dẫn du lịch trên tàu.", "📖"),
        ]),
        ("Travel & Explore", "Du lịch và khám phá", "🗺️", ["🚀", "📍", "🧳", "🔍"], "blue", [
            ("visitor", "/ˈvɪz.ɪ.tə(r)/", "n", "du khách, khách tham quan", "Every visitor takes photos of the old bridge.", "Du khách nào cũng chụp ảnh cây cầu cổ.", "🧑‍🤝‍🧑"),
            ("attraction", "/əˈtræk.ʃən/", "n", "điểm thu hút", "The cable car is the best attraction here.", "Cáp treo là điểm thu hút nhất ở đây.", "🎡"),
            ("tourist attraction", "/ˈtʊə.rɪst əˌtræk.ʃən/", "n", "điểm du lịch", "Hoi An is a popular tourist attraction.", "Hội An là một điểm du lịch được yêu thích.", "📸"),
            ("destination", "/ˌdes.tɪˈneɪ.ʃən/", "n", "điểm đến", "Our next destination is Phu Quoc Island.", "Điểm đến tiếp theo của chúng ta là đảo Phú Quốc.", "📍"),
            ("national park", "/ˌnæʃ.ən.əl ˈpɑːk/", "n", "vườn quốc gia", "Cuc Phuong is a national park with very old trees.", "Cúc Phương là vườn quốc gia có những cây rất cổ.", "🌳"),
            ("explore", "/ɪkˈsplɔː(r)/", "v", "khám phá, thám hiểm", "Let's explore the cave with a torch!", "Cùng cầm đèn pin khám phá hang động nào!", "🔦"),
            ("discover", "/dɪˈskʌv.ə(r)/", "v", "phát hiện, khám phá ra", "I hope to discover a new kind of shell.", "Tớ mong sẽ phát hiện ra một loại vỏ sò mới.", "🔍"),
            ("adventure", "/ədˈven.tʃə(r)/", "n", "cuộc phiêu lưu", "Camping in the forest was a great adventure.", "Cắm trại trong rừng là một cuộc phiêu lưu tuyệt vời.", "🚀"),
            ("journey", "/ˈdʒɜː.ni/", "n", "hành trình, chuyến đi", "The journey from Hai Phong to Da Nang is long.", "Chuyến đi từ Hải Phòng vào Đà Nẵng khá dài.", "🚆"),
            ("prepare", "/prɪˈpeə(r)/", "v", "chuẩn bị", "We prepare our bags the night before the trip.", "Chúng tớ chuẩn bị túi đồ từ tối hôm trước chuyến đi.", "🧳"),
            ("appointment", "/əˈpɔɪnt.mənt/", "n", "cuộc hẹn", "I have an appointment with the dentist at ten.", "Tớ có hẹn với nha sĩ lúc mười giờ.", "📅"),
            ("accept", "/əkˈsept/", "v", "chấp nhận, nhận lời", "I am happy to accept your invitation.", "Tớ rất vui được nhận lời mời của cậu.", "🤝"),
        ]),
        ("Describing Words", "Từ để miêu tả", "🤩", ["🌟", "🏆", "💎", "🎆"], "purple", [
            ("amazing", "/əˈmeɪ.zɪŋ/", "adj", "tuyệt vời, đáng kinh ngạc", "The view from the top is amazing!", "Cảnh nhìn từ trên đỉnh thật tuyệt vời!", "🤩"),
            ("famous", "/ˈfeɪ.məs/", "adj", "nổi tiếng", "Pho is a famous food from Viet Nam.", "Phở là món ăn nổi tiếng của Việt Nam.", "🌟"),
            ("special", "/ˈspeʃ.əl/", "adj", "đặc biệt", "Today is special because it is my birthday.", "Hôm nay đặc biệt vì là sinh nhật tớ.", "🎁"),
            ("magnificent", "/mæɡˈnɪf.ɪ.sənt/", "adj", "tráng lệ, lộng lẫy", "The old palace in Hue is magnificent.", "Cung điện cổ ở Huế thật tráng lệ.", "🏯"),
            ("spectacular", "/spekˈtæk.jə.lə(r)/", "adj", "ngoạn mục, hoành tráng", "The fireworks show was spectacular.", "Màn pháo hoa thật ngoạn mục.", "🎆"),
            ("necessary", "/ˈnes.ə.ser.i/", "adj", "cần thiết", "A hat is necessary on a sunny day.", "Mũ là thứ cần thiết vào ngày nắng.", "❗"),
            ("countable", "/ˈkaʊn.tə.bəl/", "adj", "đếm được", "\"Book\" is a countable noun: one book, two books.", "\"Book\" là danh từ đếm được: một quyển sách, hai quyển sách.", "🔢"),
            ("uncountable", "/ʌnˈkaʊn.tə.bəl/", "adj", "không đếm được", "\"Milk\" is an uncountable noun.", "\"Milk\" là danh từ không đếm được.", "🥛"),
        ]),
    ],
}

U6 = {
    "id": "tieng-anh-6-global-success-unit-6",
    "num": 6,
    "en": "Our Tet Holiday",
    "vi": "Tết của chúng mình",
    "icon": "🧧",
    "lessons": [
        ("Tet Things", "Những điều ngày Tết", "🧧", ["🌸", "🎆", "🍉", "🕛"], "red", [
            ("lucky money", "/ˌlʌk.i ˈmʌn.i/", "n", "tiền lì xì", "Grandma gives Monte lucky money on the first day of Tet.", "Bà cho Monte tiền lì xì vào mùng Một Tết.", "🧧"),
            ("envelope", "/ˈen.və.ləʊp/", "n", "phong bao, phong bì", "The lucky money is in a red envelope.", "Tiền lì xì nằm trong phong bao đỏ.", "✉️"),
            ("peach flower", "/ˈpiːtʃ ˌflaʊ.ə(r)/", "n", "hoa đào", "A pink peach flower opened this morning.", "Sáng nay một bông hoa đào hồng đã nở.", "🌸"),
            ("fireworks", "/ˈfaɪə.wɜːks/", "n", "pháo hoa", "We watch the fireworks from the roof.", "Cả nhà ngắm pháo hoa từ trên sân thượng.", "🎆"),
            ("special food", "/ˌspeʃ.əl ˈfuːd/", "n", "món ăn đặc biệt", "Banh chung is a special food at Tet.", "Bánh chưng là món ăn đặc biệt ngày Tết.", "🍱"),
            ("spring", "/sprɪŋ/", "n", "mùa xuân", "Trees grow new leaves in spring.", "Cây cối ra lá non vào mùa xuân.", "🌱"),
            ("New Year's Eve", "/ˌnjuː jɪəz ˈiːv/", "n", "đêm giao thừa", "Monte stays up late on New Year's Eve.", "Monte thức khuya vào đêm giao thừa.", "🌃"),
            ("midnight", "/ˈmɪd.naɪt/", "n", "nửa đêm", "The clock rings at midnight.", "Đồng hồ điểm chuông lúc nửa đêm.", "🕛"),
            ("festival", "/ˈfes.tɪ.vəl/", "n", "lễ hội", "Tet is the biggest festival of the year.", "Tết là lễ hội lớn nhất trong năm.", "🎉"),
            ("crowded festival", "/ˌkraʊ.dɪd ˈfes.tɪ.vəl/", "n", "lễ hội đông đúc", "Hold my hand at the crowded festival.", "Nắm tay mẹ khi ở lễ hội đông đúc nhé.", "👨‍👩‍👧‍👦"),
        ]),
        ("Tet Activities", "Hoạt động ngày Tết", "🏮", ["🎊", "👵", "🌼", "🥳"], "yellow", [
            ("decorate", "/ˈdek.ə.reɪt/", "v", "trang trí", "Let's decorate the tree with red lanterns.", "Cùng trang trí cây bằng đèn lồng đỏ nào.", "🏮"),
            ("decorate the house", "/ˈdek.ə.reɪt ðə ˈhaʊs/", "phr", "trang trí nhà cửa", "We clean and decorate the house before Tet.", "Chúng tớ dọn dẹp và trang trí nhà cửa trước Tết.", "🏠"),
            ("decorate with flowers", "/ˈdek.ə.reɪt wɪð ˈflaʊ.əz/", "phr", "trang trí bằng hoa", "Mum likes to decorate with flowers at Tet.", "Mẹ thích trang trí bằng hoa vào dịp Tết.", "💐"),
            ("decorate peach blossoms", "/ˈdek.ə.reɪt ˈpiːtʃ ˌblɒs.əmz/", "phr", "trang trí cành hoa đào", "We decorate peach blossoms with tiny red lights.", "Chúng tớ trang trí cành đào bằng đèn nháy đỏ nhỏ xíu.", "🌸"),
            ("celebrate", "/ˈsel.ə.breɪt/", "v", "ăn mừng, đón (lễ)", "Families in Viet Nam celebrate Tet together.", "Các gia đình Việt Nam cùng nhau đón Tết.", "🥳"),
            ("celebration", "/ˌsel.əˈbreɪ.ʃən/", "n", "sự ăn mừng, lễ kỷ niệm", "The Tet celebration lasts for many days.", "Không khí đón Tết kéo dài nhiều ngày.", "🎊"),
            ("family gathering", "/ˌfæm.əl.i ˈɡæð.ər.ɪŋ/", "n", "buổi sum họp gia đình", "We have a big family gathering at Grandpa's house.", "Nhà mình sum họp đông đủ ở nhà ông.", "👨‍👩‍👧‍👦"),
            ("gather", "/ˈɡæð.ə(r)/", "v", "tụ họp, quây quần", "We gather around the table for dinner.", "Cả nhà quây quần bên mâm cơm tối.", "🤗"),
            ("relative", "/ˈrel.ə.tɪv/", "n", "họ hàng, người thân", "My aunt is my favourite relative.", "Cô là người họ hàng tớ quý nhất.", "👵"),
            ("visit relatives", "/ˈvɪz.ɪt ˈrel.ə.tɪvz/", "phr", "đi thăm họ hàng", "On the second day of Tet, we visit relatives.", "Mùng Hai Tết, nhà mình đi thăm họ hàng.", "🚗"),
            ("invite", "/ɪnˈvaɪt/", "v", "mời", "I want to invite my friends to my house.", "Tớ muốn mời các bạn đến nhà chơi.", "💌"),
            ("greet", "/ɡriːt/", "v", "chào hỏi, chúc", "Monte bows to greet his grandparents.", "Monte khoanh tay chào ông bà.", "🙇"),
            ("cheer", "/tʃɪə(r)/", "v", "reo hò, hò reo cổ vũ", "We jump up and cheer when the new year comes.", "Chúng tớ nhảy cẫng lên reo hò khi năm mới đến.", "🙌"),
        ]),
        ("Wishes & Luck", "Lời chúc và may mắn", "🍀", ["⭐", "💰", "🙏", "🌠"], "green", [
            ("wish", "/wɪʃ/", "n", "lời chúc, điều ước", "My wish for this year is to read more books.", "Điều ước năm nay của tớ là đọc nhiều sách hơn.", "🌠"),
            ("make a wish", "/ˌmeɪk ə ˈwɪʃ/", "phr", "ước, cầu ước", "Close your eyes and make a wish.", "Nhắm mắt lại và ước một điều nào.", "🙏"),
            ("exchange wishes", "/ɪksˈtʃeɪndʒ ˈwɪʃ.ɪz/", "phr", "trao nhau lời chúc", "Friends exchange wishes on the first day of Tet.", "Bạn bè trao nhau lời chúc vào mùng Một Tết.", "💬"),
            ("luck", "/lʌk/", "n", "sự may mắn", "A red envelope brings luck.", "Phong bao đỏ mang lại may mắn.", "🍀"),
            ("good luck", "/ˌɡʊd ˈlʌk/", "phr", "chúc may mắn", "Good luck with your test, Monte!", "Chúc Monte làm bài kiểm tra thật tốt!", "🤞"),
            ("fortune", "/ˈfɔː.tʃuːn/", "n", "vận may, tài lộc", "People hope the new year brings good fortune.", "Mọi người mong năm mới mang lại nhiều tài lộc.", "💰"),
            ("prosperity", "/prɒsˈper.ə.ti/", "n", "sự thịnh vượng", "Grandpa wishes everyone health and prosperity.", "Ông chúc mọi người sức khỏe và thịnh vượng.", "📈"),
        ]),
        ("Customs & Manners", "Phong tục và cách cư xử", "📜", ["👍", "🚫", "🌳", "🧹"], "teal", [
            ("custom", "/ˈkʌs.təm/", "n", "phong tục", "Giving lucky money is an old custom.", "Mừng tuổi là một phong tục lâu đời.", "📜"),
            ("holiday custom", "/ˈhɒl.ə.deɪ ˌkʌs.təm/", "n", "phong tục ngày lễ", "Eating banh chung is a holiday custom in the north.", "Ăn bánh chưng là phong tục ngày lễ ở miền Bắc.", "🗓️"),
            ("tradition", "/trəˈdɪʃ.ən/", "n", "truyền thống", "Making banh chung together is a family tradition.", "Cùng nhau gói bánh chưng là truyền thống của gia đình.", "🏮"),
            ("practice", "/ˈpræk.tɪs/", "n", "tập quán, phong tục", "Cleaning the house before Tet is a common practice.", "Dọn nhà trước Tết là một tập quán phổ biến.", "🧹"),
            ("traditional game", "/trəˌdɪʃ.ən.əl ˈɡeɪm/", "n", "trò chơi dân gian", "Tug of war is a traditional game.", "Kéo co là một trò chơi dân gian.", "🪢"),
            ("should", "/ʃʊd/", "modal", "nên", "You should say thank you when you get a gift.", "Con nên nói cảm ơn khi được nhận quà.", "👍"),
            ("shouldn't", "/ˈʃʊd.ənt/", "modal", "không nên", "You shouldn't break things at Tet.", "Con không nên làm vỡ đồ vào dịp Tết.", "🚫"),
            ("behave well", "/bɪˌheɪv ˈwel/", "phr", "cư xử ngoan, lễ phép", "Children should behave well when guests come.", "Trẻ em nên cư xử lễ phép khi có khách đến nhà.", "😇"),
            ("help with housework", "/ˌhelp wɪð ˈhaʊs.wɜːk/", "phr", "giúp làm việc nhà", "Monte likes to help with housework before Tet.", "Monte thích giúp làm việc nhà trước Tết.", "🧽"),
            ("plant trees", "/ˌplɑːnt ˈtriːz/", "phr", "trồng cây", "In spring, our class goes out to plant trees.", "Mùa xuân, lớp tớ đi trồng cây.", "🌳"),
        ]),
    ],
}


def build(U):
    units, total = [], 0
    for i, (en, vi, ic, side, pal, words) in enumerate(U["lessons"], 1):
        ws = []
        for w, ipa, pos, mean, ex, exvi, wic in words:
            if not re.search(r"\b" + re.escape(w) + r"\b", ex, re.I):
                raise SystemExit(f"Câu ví dụ thiếu từ '{w}': {ex}")
            ws.append({"word": w, "ipa": ipa, "pos": pos, "meaning": mean,
                       "example": ex, "example_vi": exvi, "image": "", "icon": wic})
        total += len(ws)
        units.append({"title": f"Bài {i}: {en} – {vi}", "icon": ic,
                      "image": cover_data_uri(i, en, vi, ic, side, pal), "words": ws})
    mod = {"format": "mmc", "version": 1, "id": U["id"],
           "name": {"vi": f"Tiếng Anh 6 – Unit {U['num']}: {U['en']}",
                    "en": f"English 6 – Unit {U['num']}: {U['en']}"},
           "icon": U["icon"], "units": units}
    out = os.path.join(os.path.dirname(__file__), "..", "Claude outputs", U["id"] + ".mmc")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(mod, f, ensure_ascii=False, indent=1)
    print(out, total, "từ,", len(units), "bài")
    return mod


if __name__ == "__main__":
    build(U5)
    build(U6)
