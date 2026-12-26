K = "https://karaoke-shin.jp/shop-list/"
R = "https://www.round1.co.jp/shop/ryokin/"
RB = "https://www.round1.co.jp/yoyaku/datetime/select_store/?target=2"
APP = "https://www.round1.co.jp/poke/smartphone.html"
R1 = {"name": "Round1 app, first install only: karaoke free time 50% off", "note": "Register by 12/26 23:59 to use it on 12/27", "url": APP}
MEMBER = "Member price: 1 free app member per group"
CARD = "Member price: 1 card per group, ¥385 (in the total)"

def r1(k, name, st, page, adult, student, tel):
    o = 440
    return dict(id=k, name=name, station=st, page=R + page, plan=("18:00", "6:00"),
        base=(adult + o, student + o), coupon=dict(R1, prices=(adult // 2 + o, student // 2 + o)),
        drinks="1 order each (¥440, in the price). Own drinks OK", tel=tel, book=RB)

def shin(k, name, st, n, adult, student, tel, start, end="5:00", drinks="Free soft drinks", book=None):
    return dict(id=k, name=name, station=st, page=f"{K}{n}.html", plan=(start, end), base=(adult, student),
        need=MEMBER, drinks=drinks, tel=tel, book=book)

SHOPS = [
 r1("r1-kichijoji", "Round1 Kichijoji", "Kichijoji", "tokyo-kichijoji.html", 2260, 1580, "0422-29-1052"),
 r1("r1-yokohama", "Round1 Yokohama West Exit", "Yokohama", "kanagawa-yokohamaekinisiguti.html", 2260, 1680, "045-412-0888"),
 r1("r1-ikebukuro", "Round1 Ikebukuro", "Ikebukuro", "tokyo-ikebukuro.html", 2260, 1880, "03-5928-0222"),
 dict(id="glanza", name="GLANZA Shinjuku Yasukuni-dori", station="Shinjuku", page="https://glanza-k.com/shop/tokyo/shinjukuyasukunidori/",
      plan=("23:00", "5:00"), room=7000, need="Ask for an S room (1 to 6 people)",
      coupon=dict(name="GLANZA web coupon: free time 5% off", note="Show the coupon page at the desk", url="https://glanza-k.com/coupon/", room=6650),
      drinks="Soft drink bar +¥500 each", tel="03-6302-1328", book="https://reserve.joysound.com/reserve/shop_search?prefecture_id=13&location_cd=259"),
 shin("ageo", "BanBan Ageo East Exit", "Ageo", "00078", 2600, 1300, "050-3134-0549", "18:00", book="https://res-reserve.com/restaurants/banban127385"),
 shin("tennocho", "American Dream Tennocho", "Tennocho", "00590", 2250, 2000, "050-1807-8938", "21:00"),
 shin("hakusan", "Karaoke ALL Hakusan", "Hakusan", "00583", 2600, 2200, "050-1807-8860", "19:00"),
 shin("seijo", "Karaoke ALL Seijo", "Seijogakuen-mae", "00577", 2700, 2100, "050-1807-8791", "23:00"),
 dict(id="bunko", name="Kaikatsu CLUB Kanazawa-Bunko", station="Kanazawa-Bunko", page="https://www.kaikatsu.jp/shop/detail/20705.html",
      plan=("Any time", "9 hours"), base=(2530, 2530), drinks="Free soft drinks", tel="045-791-1888", book=None),
 shin("sasazuka", "Karaoke ALL Sasazuka", "Sasazuka", "00576", 2800, 2300, "050-1807-8764", "19:00"),
 shin("azamino", "Karaoke ALL Azamino", "Azamino", "00588", 2700, 2400, "050-1807-8917", "23:00"),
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
