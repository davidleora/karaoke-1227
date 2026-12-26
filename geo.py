import json, subprocess, urllib.parse
A = {
 "r1-kichijoji": ("東京都武蔵野市吉祥寺本町1丁目11番22号", None),
 "r1-yokohama": ("神奈川県横浜市西区南幸2-8-16", None),
 "r1-ikebukuro": ("東京都豊島区東池袋1丁目14番1号", None),
 "glanza": ("東京都新宿区歌舞伎町1-16-1", None),
 "ageo": ("埼玉県上尾市上町1-1-1", None),
 "tennocho": ("神奈川県横浜市保土ケ谷区天王町2-36-5", None),
 "hakusan": ("東京都文京区白山5-33-14", None),
 "seijo": ("東京都世田谷区成城6-9-6", None),
 "bunko": ("神奈川県横浜市金沢区釜利谷東2丁目5-5", None),
 "sasazuka": ("東京都渋谷区笹塚1-58-13", None),
 "azamino": ("神奈川県横浜市青葉区あざみ野1-11-1", None),
 "omori": ("東京都大田区山王2-4-1", None),
 "kugayama": ("東京都杉並区久我山5-8-17", None),
 "narimasu": ("東京都板橋区成増1-28-18", None),
 "kamata": ("東京都大田区西蒲田7-5-10", None),
 "yurigaoka": ("神奈川県川崎市麻生区高石1-1-17", None),
 "aobadai": ("神奈川県横浜市青葉区榎が丘4-6", None),
 "hiyoshi": ("神奈川県横浜市港北区日吉本町1-5-4", None),
}
out = {}
for k, (addr, _) in A.items():
    u = "https://msearch.gsi.go.jp/address-search/AddressSearch?q=" + urllib.parse.quote(addr)
    r = json.loads(subprocess.run(["curl", "-s", "-m", "15", u], capture_output=True).stdout or "[]")
    lon, lat = r[0]["geometry"]["coordinates"]
    out[k] = {"addr": addr, "lat": lat, "lon": lon}
    print(k, round(lat, 5), round(lon, 5), r[0]["properties"]["title"])
json.dump(out, open("geo.json", "w"), ensure_ascii=False, indent=1)
