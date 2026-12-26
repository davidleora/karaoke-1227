K = "https://karaoke-shin.jp/shop-list/"
R = "https://www.round1.co.jp/shop/ryokin/"
RB = "https://www.round1.co.jp/yoyaku/datetime/select_store/?target=2"
MEMBER = "Member price: 1 free app member per group"
CARD = "Member price: 1 card per group, ¥385 (in the total)"

def r1(k, name, st, page, adult, student, tel):
    o = 440
    return dict(id=k, name=name, station=st, page=R + page, plan=("18:00", "6:00"),
        base=(adult + o, student + o),
        bar=120,
        drinks="1 order each: ¥440 (in the price), or the unlimited soft drink bar, about ¥560. Own drinks OK", tel=tel, book=RB)

def shin(k, name, st, n, adult, student, tel, start, end="5:00", drinks="Free soft drinks", book=None):
    return dict(id=k, name=name, station=st, page=f"{K}{n}.html", plan=(start, end), base=(adult, student),
        need=MEMBER, drinks=drinks, tel=tel, book=book)

def kaikatsu(k, name, st, n, adult, student, tel, night8=None):
    alt = {"alt": ("8-hour night pack", (night8, round(night8 * .8)))} if night8 else {}
    return dict(id=k, name="Kaikatsu CLUB " + name, station=st, page=f"https://www.kaikatsu.jp/shop/detail/{n}.html", plan=("Any time", "9 hours"),
        base=(adult, student), about=True, need="Free membership. Gakusei: 20% off with student ID", drinks="Free soft drinks", tel=tel, book=None, **alt)

def ask(k, name, st, page, plan, drinks, tel, book, hint=("", "")):
    return dict(id=k, name=name, station=st, page=page, plan=plan, base=(None, None), hint=hint,
        need="Year-end price not published", drinks=drinks, tel=tel, book=book)

SHOPS = [
 r1("r1-kichijoji", "Round1 Kichijoji", "Kichijoji", "tokyo-kichijoji.html", 2260, 1580, "0422-29-1052"),
 r1("r1-yokohama", "Round1 Yokohama West Exit", "Yokohama", "kanagawa-yokohamaekinisiguti.html", 2260, 1680, "045-412-0888"),
 r1("r1-ikebukuro", "Round1 Ikebukuro", "Ikebukuro", "tokyo-ikebukuro.html", 2260, 1880, "03-5928-0222"),
 shin("ageo", "BanBan Ageo East Exit", "Ageo", "00078", 2600, 1300, "050-3134-0549", "18:00", book="https://res-reserve.com/restaurants/banban127385"),
 shin("tennocho", "American Dream Tennocho", "Tennocho", "00590", 2250, 2000, "050-1807-8938", "21:00"),
 shin("hakusan", "Karaoke ALL Hakusan", "Hakusan", "00583", 2600, 2200, "050-1807-8860", "19:00"),
 dict(id="bunko", name="Kaikatsu CLUB Kanazawa-Bunko", station="Kanazawa-Bunko", page="https://www.kaikatsu.jp/shop/detail/20705.html",
      plan=("Any time", "9 hours"), base=(2530, 2024), about=True, alt=("8-hour night pack", (2090, 1672)),
      need="Free membership. Gakusei: 20% off with student ID", drinks="Free soft drinks", tel="045-791-1888", book=None),
 shin("sasazuka", "Karaoke ALL Sasazuka", "Sasazuka", "00576", 2800, 2300, "050-1807-8764", "19:00"),
 dict(id="omori", name="Kaikatsu CLUB Omori", station="Omori", page="https://www.kaikatsu.jp/shop/detail/20320.html",
      plan=("Any time", "9 hours"), base=(2860, 2288), about=True, drinks="Free soft drinks", tel="03-5718-1488", book=None),
 shin("kugayama", "Karaoke ALL Kugayama", "Kugayama", "00574", 2900, 2330, "050-1807-8746", "19:00"),
 shin("narimasu", "BanBan Narimasu", "Narimasu", "00353", 3250, 2100, "050-3134-0725", "18:00", book="https://res-reserve.com/restaurants/banban129853"),
 shin("kamata", "BanBan Kamata West Exit", "Kamata", "00847", 3200, 2200, "050-1807-6506", "18:00", end="8:00"),
 shin("yurigaoka", "Mar Yurigaoka", "Yurigaoka", "00592", 2900, 2600, "050-1807-8943", "18:00"),
 dict(id="aobadai", name="Côte d'Azur Aobadai", station="Aobadai", page="https://www.cotedazur.jp/branch/detail/10103.html",
      plan=("18:00", "5:00"), base=(3140, 2590), extra=385, need=CARD, drinks="Soft drink bar in the price", tel="045-988-0288", book="https://www.hotpepper.jp/strJ000876060/yoyaku/hpds/"),
 dict(id="hiyoshi", name="Côte d'Azur Hiyoshi", station="Hiyoshi", page="https://www.cotedazur.jp/branch/detail/10262.html",
      plan=("18:00", "5:00"), base=(3060, 2840), extra=385, need=CARD, drinks="Soft drink bar in the price", tel="045-566-7888", book="https://www.hotpepper.jp/strJ001127558/yoyaku/hpds/"),
 r1("itabashi", "Round1 Itabashi", "Shimura-sanchome", "tokyo-itabashi.html", 2260, 1680, "03-5922-3522"),
 r1("minamisuna", "Round1 Minamisuna", "Minami-sunamachi", "tokyo-minamisuna.html", 2260, 1680, "03-5617-6915"),
 r1("divercity", "Round1 DiverCity Tokyo", "Daiba", "tokyo-divercity.html", 2260, 1680, "03-3527-8492"),
 r1("fuchu", "Round1 Fuchu-Honmachi", "Fuchu-Honmachi", "tokyo-fuchuu.html", 2260, 1680, "042-340-4902"),
 r1("machida", "Round1 Machida", "Machida", "tokyo-machida.html", 2260, 1680, "042-710-0095"),
 r1("daishi", "Round1 Kawasaki Daishi", "Daishibashi", "kanagawa-kawasaki.html", 2260, 1680, "044-270-1604"),
 r1("tsunashima", "Round1 Yokohama Tsunashima", "Shin-Tsunashima", "kanagawa-yokohamatunasima.html", 2260, 1680, "045-533-6152"),
 r1("ichikawa", "Round1 Ichikawa Onitaka", "Motoyawata", "chiba-ichikawa.html", 2260, 1680, "047-320-3802"),
 shin("urayasu", "BanBan Urayasu", "Urayasu", "00265", 2980, 1600, "050-3134-0651", "18:00", book="https://res-reserve.com/restaurants/banban129804"),
 shin("gyotoku", "BanBan Gyotoku", "Gyotoku", "00776", 3180, 1800, "050-3134-0979", "18:00", book="https://res-reserve.com/restaurants/banban129828"),
 shin("kawagoe", "BanBan Kawagoe", "Hon-Kawagoe", "00027", 3100, 2000, "050-3134-0528", "18:00", book="https://res-reserve.com/restaurants/banban127384"),
 shin("nishidai", "BanBan Nishidai", "Nishidai", "00635", 3300, 2300, "050-3134-0870", "18:00", book="https://res-reserve.com/restaurants/banban129861"),
 shin("kamiita", "BanBan Kami-Itabashi", "Kami-Itabashi", "00269", 3300, 2400, "050-3134-0655", "18:00", book="https://res-reserve.com/restaurants/banban129850"),
 shin("nakaita", "BanBan Naka-Itabashi", "Naka-Itabashi", "00011", 3300, 2700, "050-3134-0517", "18:00", book="https://res-reserve.com/restaurants/banban129835"),
 shin("heiwajima", "BanBan BIGFUN Heiwajima", "Omorikaigan", "00688", 3400, 2500, "050-3134-0896", "18:00", book="https://res-reserve.com/restaurants/banban129865"),
 shin("higashiomiya", "BanBan Higashi-Omiya", "Higashi-Omiya", "00061", 3200, 2500, "050-3134-0541", "18:00", book="https://res-reserve.com/restaurants/banban127368"),
 shin("asahicho", "BanBan Asahicho", "Hikarigaoka", "00019", 3500, 2500, "050-3134-0523", "18:00", book="https://res-reserve.com/restaurants/banban129837"),
 shin("inage", "BanBan Inagekaigan", "Inagekaigan", "00370", 2700, 2200, "050-3134-0738", "18:00", book="https://res-reserve.com/restaurants/banban129813"),
 shin("komone", "BanBan Komone", "Kotake-Mukaihara", "00024", 3300, 2700, "050-3184-0678", "18:00", book="https://res-reserve.com/restaurants/banban129838"),
 dict(id="sengawa", name="Côte d'Azur Sengawa", station="Sengawa", page="https://www.cotedazur.jp/branch/detail/10141.html",
      plan=("18:00", "5:00"), base=(3110, 3060), extra=385, need=CARD, drinks="Soft drink bar in the price", tel="03-5315-1288", book="https://www.hotpepper.jp/strJ000763961/yoyaku/hpds/"),
 kaikatsu("k_kawaguchi", "Kawaguchi", "Kawaguchi", "20251", 2860, 2288, "048-240-1288", night8=2220),
 kaikatsu("k_ichikawa", "Ichikawa", "Ichikawa", "20275", 2860, 2288, "047-325-6588"),
 kaikatsu("k_asaka", "Asaka", "Asaka", "20925", 2870, 2296, "048-451-7338", night8=2230),
 kaikatsu("k_shiki", "Shiki", "Shiki", "20256", 2870, 2296, "048-470-0488", night8=2230),
 kaikatsu("k_niiza", "Niiza", "Niiza", "20258", 2870, 2296, "048-480-4488", night8=2230),
 kaikatsu("k_higashikawaguchi", "Higashi-Kawaguchi", "Higashi-Kawaguchi", "20237", 2540, 2032, "048-812-2888", night8=2030),
 kaikatsu("k_mabashi", "Matsudo Mabashi", "Mabashi", "20285", 2870, 2296, "047-343-3588", night8=2230),
 kaikatsu("k_kokuryo", "Chofu Kokuryo", "Kokuryo", "20326", 2870, 2296, "042-443-3288", night8=2230),
 kaikatsu("k_nerima", "Nerima Sasame-dori", "Nerima-Takanodai", "20308", 2870, 2296, "03-5923-0588"),
 kaikatsu("k_higashimurayama", "Higashi-Murayama", "Higashi-Murayama", "20313", 2870, 2296, "042-399-1088", night8=2230),
 kaikatsu("k_kitayamata", "Yokohama Kitayamata", "Kita-Yamata", "20332", 2970, 2376, "045-593-6348", night8=2330),
 kaikatsu("k_yurigaoka", "Yurigaoka", "Yomiuriland-mae", "20391", 2980, 2384, "044-969-1088", night8=2340),
 dict(id="karasuyama", name="Côte d'Azur Chitose-Karasuyama", station="Chitose-Karasuyama", page="https://www.cotedazur.jp/branch/detail/10249.html",
      plan=("18:00", "5:00"), base=(3530, 3130), extra=385, need=CARD, drinks="Soft drink bar in the price", tel="03-5969-2088", book="https://www.hotpepper.jp/strJ001177125/yoyaku/hpds/"),
 dict(id="centerminami", name="Côte d'Azur Center-Minami", station="Center-Minami", page="https://www.cotedazur.jp/branch/detail/10115.html",
      plan=("18:00", "5:00"), base=(3300, 2960), extra=385, need=CARD, drinks="Soft drink bar in the price", tel="045-948-4188", book="https://www.hotpepper.jp/strJ000724613/yoyaku/hpds/"),
 dict(id="tsurumi", name="Côte d'Azur Tsurumi", station="Tsurumi", page="https://www.cotedazur.jp/branch/detail/10129.html",
      plan=("18:00", "5:00"), base=(3250, 3050), extra=385, need=CARD, drinks="Soft drink bar in the price", tel="045-580-0288", book="https://www.hotpepper.jp/strJ001110968/yoyaku/hpds/"),
 dict(id="m_shinjuku", name="Manekineko Shinjuku Kuyakusho-mae", station="Shinjuku", page="https://www.karaokemanekineko.jp/locations/tokyo/shinjuku-ku/shinjuku-kuyakushomae-store/", plan=("18:00", "5:00"), base=(5995, None), need="Free app membership for everyone", drinks="Not included", tel="03-5291-1388", book="https://reservation.karaokemanekineko.jp/?storeId=351"),
 dict(id="m_nishidai", name="Manekineko Nishidai", station="Nishidai", page="https://www.karaokemanekineko.jp/locations/tokyo/itabashi-ku/nishidai-store/", plan=("18:00", "5:00"), base=(2851, None), need="Free app membership for everyone", drinks="1 drink each (in the price)", tel="03-6912-3939", book="https://reservation.karaokemanekineko.jp/?storeId=628"),
 dict(id="m_tsurugamine", name="Manekineko Tsurugamine", station="Tsurugamine", page="https://www.karaokemanekineko.jp/locations/kanagawa/yokohama/tsurugamine-store/", plan=("18:00", "5:00"), base=(4301, None), need="Free app membership for everyone", drinks="1 drink each (in the price)", tel="045-489-8801", book="https://reservation.karaokemanekineko.jp/?storeId=490"),
 dict(id="m_centerkita", name="Manekineko Center-Kita", station="Center-Kita", page="https://www.karaokemanekineko.jp/locations/kanagawa/yokohama/center-kita-store/", plan=("18:00", "5:00"), base=(4451, None), need="Free app membership for everyone", drinks="1 drink each (in the price)", tel="045-479-9910", book="https://reservation.karaokemanekineko.jp/?storeId=531"),
 dict(id="m_aobadai", name="Manekineko Aobadai", station="Aobadai", page="https://www.karaokemanekineko.jp/locations/kanagawa/yokohama/aobadai-store/", plan=("18:00", "5:00"), base=(4601, None), need="Free app membership for everyone", drinks="1 drink each (in the price)", tel="045-532-8500", book="https://reservation.karaokemanekineko.jp/?storeId=607"),
 dict(id="be_shinjo", name="Big Echo Musashi-Shinjo", station="Musashi-Shinjo", page="https://big-echo.jp/shop_info/ビッグエコー武蔵新城店", plan=("18:00", "5:00"), base=(4000, 3000), need="Member price. Non-members: ¥5,300", drinks="Soft drink bar in the price", tel="044-777-7717", book=None),
 dict(id="be_nerima", name="Big Echo Nerima", station="Nerima", page="https://big-echo.jp/shop_info/ビッグエコー練馬店", plan=("18:00", "5:00"), base=(4300, 4100), need="Member price. Non-members: ¥6,500", drinks="Soft drink bar +¥700 each", tel="03-3992-7272", book=None),
 ask("u_seibu", "Utahiro Seibu-Shinjuku Ekimae", "Seibu-Shinjuku", "https://www.utahiro.com/shops/st_seibushinjuku/141", ("18:00", "5:00"), "Free soft drinks", "03-6380-3130", "https://www.utahiro.com/reserve/", hint=("3 hours: about ¥4,300 to 4,500", "3 hours: about ¥2,500")),
 ask("u_godzilla", "Utahiro Shinjuku Godzilla Road", "Shinjuku", "https://www.utahiro.com/shops/st_shinjuku/130", ("18:00", "5:00"), "Free soft drinks", "03-6457-6811", "https://www.utahiro.com/reserve/", hint=("3 hours: about ¥4,300 to 4,500", "3 hours: about ¥2,500")),
 ask("u_kuyakusho", "Utahiro Shinjuku Kuyakusho-mae", "Shinjuku", "https://www.utahiro.com/shops/st_shinjuku/93", ("18:00", "5:00"), "Free soft drinks", "03-3209-5570", "https://www.utahiro.com/reserve/", hint=("3 hours: about ¥4,300 to 4,500", "3 hours: about ¥2,500")),
 ask("u_sanchome", "Utahiro Shinjuku-sanchome", "Shinjuku-sanchome", "https://www.utahiro.com/shops/st_shinjuku/205", ("18:00", "5:00"), "Free soft drinks", "03-3354-8890", "https://www.utahiro.com/reserve/", hint=("3 hours: about ¥4,300 to 4,500", "3 hours: about ¥2,500")),
 ask("u_baba", "Utahiro Takadanobaba", "Takadanobaba", "https://www.utahiro.com/shops/st_takadanobaba/20", ("18:00", "5:00"), "Free soft drinks", "03-5273-8502", "https://www.utahiro.com/reserve/", hint=("3 hours: about ¥4,300 to 4,500", "3 hours: about ¥2,500")),
 ask("u_yoyogi", "Utahiro Yoyogi", "Yoyogi", "https://www.utahiro.com/shops/st_yoyogi/52", ("18:00", "5:00"), "Free soft drinks", "03-3320-6500", "https://www.utahiro.com/reserve/", hint=("3 hours: about ¥4,300 to 4,500", "3 hours: about ¥2,500")),
 ask("u_nippori", "Utahiro Nippori", "Nippori", "https://www.utahiro.com/shops/st_nippori/19", ("18:00", "5:00"), "Free soft drinks", "03-5811-6223", "https://www.utahiro.com/reserve/", hint=("3 hours: about ¥4,300 to 4,500", "3 hours: about ¥2,500")),
 ask("u_kawasaki", "Utahiro Kawasaki Daiichi-Keihin", "Kawasaki", "https://www.utahiro.com/shops/st_kawasaki/1", ("18:00", "5:00"), "Free soft drinks", "044-244-2118", "https://www.utahiro.com/reserve/", hint=("3 hours: about ¥4,300 to 4,500", "3 hours: about ¥2,500")),
 ask("kan_yasukuni", "Karaoke Kan Shinjuku Yasukuni-dori", "Shinjuku", "https://karaokekan.jp/shop/detail/16", ("Ask", ""), "Not included for Shakaijin", "03-5155-4695", "https://liff.line.me/1654959827-EpyGvRJ0/book/oa/@973xzucb/", hint=("night pack: about ¥5,100", "night pack: about ¥2,000")),
 ask("kan_honten", "Karaoke Kan Kabukicho Honten", "Shinjuku", "https://karaokekan.jp/shop/detail/23", ("Ask", ""), "Not included for Shakaijin", "03-5285-7007", "https://liff.line.me/1654959827-EpyGvRJ0/book/oa/@172jzuel/", hint=("night pack: about ¥5,100", "night pack: about ¥2,000")),
 ask("j_shinjuku", "JOYSOUND Shinjuku West Exit", "Shinjuku", "https://shop.joysound.com/shop/joysound-shinjukunishiguchi/", ("Ask", ""), "Ask. Own drinks OK", "03-5909-8636", "https://reserve.joysound.com/reserve/shop_search?prefecture_id=13&location_cd=232"),
 ask("j_mizonokuchi", "JOYSOUND Mizonokuchi", "Mizonokuchi", "https://shop.joysound.com/shop/joysound-mizonokuchi/", ("18:00", "5:00"), "1 drink each. Own drinks OK", "044-814-0244", "https://reserve.joysound.com/reserve/shop_search?prefecture_id=14&location_cd=240"),
 ask("j_mukogaoka", "JOYSOUND Mukogaoka-Yuen", "Mukogaoka-Yuen", "https://shop.joysound.com/shop/joysound-mukogaokayuen/", ("18:00", "5:00"), "Free soft drinks", "044-911-4400", "https://reserve.joysound.com/reserve/shop_search?prefecture_id=14&location_cd=85"),
 ask("j_aobadai", "JOYSOUND Aobadai", "Aobadai", "https://shop.joysound.com/shop/joysound-aobadai/", ("18:00", "5:00"), "Free soft drinks. Own drinks OK", "045-989-4520", "https://reserve.joysound.com/reserve/shop_search?prefecture_id=14&location_cd=157"),
]

import json
KANTO = json.load(open("kanto.json", encoding="utf-8"))
SHOPS += KANTO["shops"]
