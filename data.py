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

SHOPS = [
 r1("r1-kichijoji", "Round1 Kichijoji", "Kichijoji", "tokyo-kichijoji.html", 2260, 1580, "0422-29-1052"),
 r1("r1-yokohama", "Round1 Yokohama West Exit", "Yokohama", "kanagawa-yokohamaekinisiguti.html", 2260, 1680, "045-412-0888"),
 r1("r1-ikebukuro", "Round1 Ikebukuro", "Ikebukuro", "tokyo-ikebukuro.html", 2260, 1880, "03-5928-0222"),
 shin("ageo", "BanBan Ageo East Exit", "Ageo", "00078", 2600, 1300, "050-3134-0549", "18:00", book="https://res-reserve.com/restaurants/banban127385"),
 shin("tennocho", "American Dream Tennocho", "Tennocho", "00590", 2250, 2000, "050-1807-8938", "21:00"),
 shin("hakusan", "Karaoke ALL Hakusan", "Hakusan", "00583", 2600, 2200, "050-1807-8860", "19:00"),
 dict(id="bunko", name="Kaikatsu CLUB Kanazawa-Bunko", station="Kanazawa-Bunko", page="https://www.kaikatsu.jp/shop/detail/20705.html",
      plan=("Any time", "9 hours"), base=(2530, 2530), drinks="Free soft drinks", tel="045-791-1888", book=None),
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
]
