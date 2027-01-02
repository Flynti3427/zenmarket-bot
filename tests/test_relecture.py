"""Tests ajoutés par la relecture quotidienne : vrais titres d'annonces mal (ou bien) filtrées."""
import pytest
import yaml

from bot.filters import correspond
from bot.models import Article, Listing

CFG = yaml.safe_load(open("config.yaml", encoding="utf-8"))
EXCL = CFG["exclusions_globales"]
ARTICLES = {a["nom"]: Article.from_dict(a) for a in CFG["articles"]}


def L(title, price=50000):
    return Listing(source="mercari", item_id="m1", title=title, price_jpy=price,
                   url_original="o", url_zenmarket="z")


# ------------------------------------------------- relecture du 16/11/2026 : mauvaises alertes
@pytest.mark.parametrize("article,titre", [
    # wallets de marque : la marque doit figurer dans le titre
    ("Chanel wallet", "美品・限定 IL BISONTE イルビゾンテ 本革二つ折り財布 オールレザー"),
    ("Chanel wallet", "MIU MIU マテラッセ 二つ折り財布 ブラック"),
    ("Chanel wallet", "ヴィトン 長財布 グレー A-18644"),
    ("Chanel wallet", "三つ折り財布"),
    ("Gucci wallet", "新品　未使用　COACH コーチ 二つ折り財布 ブラック シンプルスリム"),
    ("Gucci wallet", "ロンシャン　レザー　LONGCHAMP 美品　未使用品　長財布"),
    ("Prada wallet", "ソフトルックスレザー財布　ダークブラウン"),
    ("Prada wallet", "正規品　MIU MIU ミュウミュウ　本物　 三つ折り財布 レザー PRADA ウォレット　ハイブランド　美品　レア　ミウッチャ　archive vintage"),
    ("Prada wallet", "【正規品 】 miumiu 二つ折り財布 RFID搭載"),
    ("Bottega Veneta wallet", "【新品未使用】羊革二つ折り財布　イントレチャート　小型財布　おしゃれ　黒　高見え"),
    ("Bottega Veneta wallet", "本革　ミニ財布　ラムレザー　編み込み　イントレチャート風　コンパクト　上品"),
    ("Chloé wallet", "ホロライブ　沙花叉クロヱ　飼育員　秘密結社holoX　長財布　ウォレット"),
    ("Chloé wallet", "未使用品　Salvatore Ferragamo 長財布　ガンチーニ　パープル"),
    ("Coach wallet", "MICHAEL KORS マイケルコース 35R4GTVT3V 長財布 レディース ブランド ピンク系"),
    ("LV portefeuille (wallet)", "【未使用級】ダンヒル dunhill 長財布 ブラック レザー 折り財布"),
    ("Dior wallet", "ほぼ未使用✨️ Dior HOMME ディオールオム ウォレットチェーン 4連"),
    # Céline Macadam : motif Macadam sur autre chose qu'un sac
    ("Céline Macadam vintage Boston", "CECINE レディース ダウンポンチョ F ベージュ マカダム柄 秋冬"),
    ("Céline Macadam vintage Boston", "セリーヌ　CELINE　マカダム　ロゴ　カフス　カフリンクス　シルバーカラー×ゴールドカラー　YMA-615"),
    ("Céline Macadam vintage Boston", "CELINE セリーヌ コインケース 小銭入れ マカダム トライアングル"),
    ("Céline Macadam vintage Boston", "美品 CELINE マカダム柄 ダウンベスト ブラウン"),
    ("Céline Macadam vintage Boston", "CELINE セリーヌ マカダム柄 ブランケット 綿毛布"),
    # Sac Céline : vêtements et dustbag
    ("Sac Céline (autre modèle)", "1311⭐️オールドセリーヌ ツイードスカート フレア　総柄 ウール ブラウン"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ ブラウス ヴィンテージ 金具ロゴ総柄 シルク プルオーバートップス 半袖"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ 巾着 保存袋"),
    # sacs : petite maroquinerie, ceintures, coques, lots
    ("Bottega Veneta Cassette", "ボッテガヴェネタ カセット カードケース パスケース ブラウン レザー 定期"),
    ("Bottega Veneta Cassette", "【新着】BOTTEGA VENETA カセット レザー グリーン ジップアラウンドウォレット シルバー"),
    ("Bottega Veneta Cassette", "✨未使用級　RFID✨ボッテガ　コインケース　小銭入れ　カセット　パラキート"),
    ("Chanel Cambon vintage", "CHANEL シガレットケース　カンボンライン　タバコケース シャネル"),
    ("Chanel Cambon vintage", "CHANEL◆長サイフ_カンボンライン_カーフスキン_ココマーク_BLK/牛革/BLK/レディース"),
    ("Chanel Cambon vintage", "CHANEL シャネル カンボンライン カードケース ココマーク マトラッセ"),
    ("Lady Dior classique", "DIOR レディディオール iPhone16ケース ブラック"),
    ("Lady Dior classique", "クリスチャンディオール レディ ディオール S0478ONMJ コインケース"),
    ("Lady Dior classique", "美品✨ レディディオール カナージュ フォンホルダー レッド"),
    ("LV Ellipse", "【C0025】 LOUIS VUITTON ルイヴィトン サンチュール エリプス M6919 ベルト モノグラム 定番 ブラウン 90/36 ゴールドバックル メンズ"),
    ("LV Speedy", "￥1〜 全5品 LOUIS VUITTON モノグラム キーポル スピーディ ボストンバッグ ショルダーバッグ クラッチ バッグ ヴィンテージ まとめ"),
])
def test_relecture_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


# ------------------------------------------------- bonnes alertes qui doivent rester
@pytest.mark.parametrize("article,titre", [
    ("Chanel wallet", "CHANEシャネル キャビアスキン 二つ折り財布 ブラック ココマーク"),
    ("Chanel wallet", "新品未使用に近いボーイシャネル三つ折り財布"),
    ("Gucci wallet", "GGマーモント コンパクトウォレット"),
    ("Gucci wallet", "GUCCI × BALENCIAGA 二つ折り財布 限定 美品 未使用 箱付"),
    ("Prada wallet", "プラダ 三角ロゴ テスート ナイロン 2つ折り 長財布 ブラック 黒 レザー"),
    ("Saint Laurent wallet", "【YVES SAINT LAURENT】イヴサンローラン カサンドラ YSLロゴ 総柄 長財布 モノグラム 二つ折り ロングウォレット 箱 保存袋付き ブラウン"),
    ("Saint Laurent wallet", "イヴ・サンローラン Saint Laurent カードウォレット/財布 ゴールド 正規品 S級 (鑑定O)"),
    ("Bottega Veneta wallet", "美品✨ボッテガヴェネタ 長財布 イントレチャート 編み込み ブルー系"),
    ("Céline wallet", "フラットジップウォレットトリオンフ スタンプ / サプル グレインドカーフスキン"),
    ("Chloé wallet", "Chloé クロエ INDY 長財布 レザー ピンクベージュ 付属品多数あり"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON モノグラム 二つ折り財布"),
    ("Céline Macadam vintage Boston", "CELINE マカダム柄 クラッチバッグ ブラウン"),
    ("Céline Macadam vintage Boston", "セリーヌ　マカダムセカンドバック"),
    ("Céline Macadam vintage Boston", "CELINE セリーヌ Cサルキー Cマカダム キャンバス レザー ショルダー"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ ナップサック 巾着 バッグ　Celine"),
    ("Sac Céline (autre modèle)", "★CELINE*セリーヌ★バッグ"),
    ("Bottega Veneta Cassette", "ボッテガヴェネタ ショルダーバッグ キャンディカセット パラキート IC内蔵"),
    ("Chanel Cambon vintage", "CHANEL シャネル カンボンライン ミディアムトートバッグ ブラック"),
    ("Lady Dior classique", "Christian Dior レディディオール ハンドバッグ"),
    ("LV Speedy", "ルイヴィトン モノグラム スピーディ30 ハンドバッグ"),
    ("Chanel Wallet on Chain (WOC)", "CHANEL マトラッセ チェーンウォレット ブラック"),
])
def test_relecture_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 18/11/2026
@pytest.mark.parametrize("article,titre", [
    ("Bottega Veneta Cassette", "ボッテガ BOTTEGA VENETA カセット 二つ折り"),
    ("Bottega Veneta Cassette", "【限定品・IC】ボッテガ ヴェネタ カセット ネイビー ラウンドファスナー"),
    ("Chanel Cambon vintage", "CHANEL シャネル カンボンライン キーケース"),
    ("Chanel Cambon vintage", "【中古】 シャネル カンボンライン キーケース 6連キーケース ソフトカーフ  パテントレザー ブラック ピンク A26723 CHANEL Bランク"),
    ("Lady Dior classique", "Dior レディディオール カナージュ ロータスウォレット 三つ折り ベージュ クリスチャンディオール"),
    ("Lady Dior classique", "【美品】ディオール レディディオール カナージュ 4連キーケース 水色"),
    ("Lady Dior classique", "ディオール レディディオール カナージュ ウルトラマット カーフスキン ブラック カードケース S0011ONMJ DIOR Aランク 中古"),
    ("Lady Dior classique", "極美品/現行♡ディオール Lady Dior Hibiscus ウォレット 黒"),
    ("Gucci sac vintage toile GG", "まとめ売り GUCCI オールドグッチ バッグ 14点セット GGキャンバス シェリーライン レザー ボストン ショルダー 鞄 #140※0716-39/■g.k"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ デニム リボン バックストラップ サンダル 37.5 24.5cm程度 インディゴ レディース 古着 中古 USED"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ バッグ型 ピンブローチ ゴールドカラー"),
    ("Sac Céline (autre modèle)", "CELINE Macadam Monogram Clutch Bag y2k"),
    ("LV portefeuille (wallet)", "ルイヴィトン　6連　キーケース　正規品　長財布　モノグラム　レディース　メンズ"),
    ("Céline wallet", "【王道ブラック×艶やか金金具】セリーヌ CELINE ベルトバッグ ナノ Belt Bag Nano グレインドカーフスキン シボ革 レザー 本革 2WAY トップハンドル ハンドバッグ 財布"),
])
def test_relecture_18_11_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Bottega Veneta Cassette", "AD4192-127182◆ほぼ未使用【ボッテガ】マキシイントレ・パデットカセット・斜め掛け・ショルダーバッグ・ICチップあり◆ラムスキン・黒"),
    ("Chanel Cambon vintage", "CHANEL カンボンライン ショルダーバッグ"),
    ("Lady Dior classique", "Dior ディオール レディディオール カナージュ ハンドバッグ ゴールド金具"),
    ("Gucci sac vintage toile GG", "GUCCI オールドグッチ GGキャンバス ショルダーバッグ"),
    ("Céline Macadam vintage Boston", "CELINE Macadam Monogram Clutch Bag y2k"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ クラッチバッグ ブラウン"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON ルイヴィトン ヴェルニ ポルトフォイユ サラ 長財布 アマラント　箱　袋付き"),
    ("Céline wallet", "CELINE セリーヌ ミディアム ストラップ ウォレット 財布　グレー U86"),
])
def test_relecture_18_11_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 19/11/2026
@pytest.mark.parametrize("article,titre", [
    ("Chanel Cambon vintage", "CHANEL シャネル ノベリティ★カンボンライン ミディアムトートバッグ ブラック"),
    ("Céline Triomphe cuir", "CELINE　セリーヌ　スモールフラップウォレット トリオンフ　10D783BZG.04LU"),
    ("Lady Dior classique", "クリスチャンディオール CHRISTIAN DIOR 携帯・スマホアクセサリー ブラック ゴールド レディディオール カナージュ Call'in Dior"),
    ("LV Speedy", "LOUIS VUITTON　ルイヴィトン　ポルトクレBB　スピーディ　M66183"),
    ("Lot portefeuilles marques", "(まとめ) 新品 ちいかわ カードウォレット コインケース 2種"),
    ("Lot portefeuilles marques", "ちいかわ サガララゲッジタグ カードウォレット モモンガ まとめ売り"),
    ("Céline Macadam vintage Boston", "gr様専用　CELINE セリーヌ マカダム トリオンフ ベルト ゴールドバック"),
])
def test_relecture_19_11_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Céline Triomphe cuir", "【超美品】CELINE トリオンフチェーンショルダーバッグ"),
    ("Lady Dior classique", "Christian Dior レディディオール マットブラック"),
    ("LV Speedy", "LOUIS VUITTON モノグラム スピーディ35 ハンドバッグ"),
    ("Lot portefeuilles marques", "【17点まとめ売り】ブランド財布類まとめ ヴィトン セリーヌ　サンローラン他"),
    ("Céline Macadam vintage Boston", "CELINE セリーヌ マカダム柄 ショルダーバッグ オールドセリーヌ"),
    ("Chanel Cambon vintage", "CHANEL カンボンライン ショルダーバッグ"),
])
def test_relecture_19_11_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 20/11/2026
@pytest.mark.parametrize("article,titre", [
    ("LV portefeuille (wallet)", "ルイ ヴィトン 保存袋 布袋 長財布用 LV LOUIS VUTTON"),
    ("Chanel wallet", "【新品】 CHANEL シャネル 袋 黒 財布入れ 保管袋"),
    ("LV Speedy", "1円～ 3ヶ月保証付き 磨き済み 美品 本物 人気 LOUIS VUITTON ルイヴィトン スピーディ デュオジェット GMT Q2371 メンズ 時計"),
    ("Fendi Mama Baguette vintage", "FENDI フェンディ【鑑定済み】レザーベルト｜FFロゴ｜シルバーバックル｜マンマ｜本革 110/125"),
    ("Céline Macadam vintage Boston", "CELINE セリーヌ ノエビア Cマカダム 馬車柄 トートバッグ ネイビー"),
    ("Lot portefeuilles marques", "日本正規品 ハローキティ 50周年 財布(まとめ売り)"),
])
def test_relecture_20_11_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("LV portefeuille (wallet)", "LOUIS VUITTON ルイヴィトン ポルトフォイユ サラ モノグラム エトワール M66556 ブラウン 長財布"),
    ("Chanel wallet", "CHANEL シャネル マトラッセ キャビアスキン ラウンドファスナー 長財布 ロングジップウォレット 保存袋付き ブラック 黒"),
    ("LV Speedy", "★ LOUIS VUITTON モノグラム スピーディ40 M41522"),
    ("Céline Macadam vintage Boston", "CELINE ショルダーバッグ マカダム総柄 茶 ゴールド金具 2way M03"),
    ("Lot portefeuilles marques", "ブランド 財布 8点 まとめ売り カルティエ セリーヌ ジバンシィ サンローラン"),
    ("LV Keepall", "LOUIS VUITTON モノグラム キーポル ボストンバッグ45"),
])
def test_relecture_20_11_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 21/11/2026
@pytest.mark.parametrize("article,titre", [
    ("LV Keepall", "LOUIS VUITTON ショルダーストラップ　110×2.5 キーポル用"),
    ("LV Keepall", "LOUIS VUITTON ルイヴィトン ヌメ革 ハンドルホルダー ポワニエ ゴールド金具 キーポル付属品 ハンドル固定用"),
    ("Bottega Veneta Cassette", "ボッテガヴェネタ カセット マキシイントレチャート キーリング付き コインパース"),
    ("Bottega Veneta Cassette", "未使用に近い✨ 現行 ボッテガヴェネタ ベルト 金具 カセット 編み込み 本革"),
    ("Sac Céline (autre modèle)", "【非売品】CELINE ナップサック ブラック"),
    ("Lot portefeuilles marques", "Il Bussetto イルブセット L字　財布 ミニ財布 レザー ブラウン"),
    ("Lot portefeuilles marques", "モンチッチ顔財布 まとめ売り"),
])
def test_relecture_21_11_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("LV Keepall", "Louis Vuitton モノグラム キーポル50 ボストンバッグ"),
    ("LV Keepall", "LOUIS VUITTON　ルイヴィトン　モノグラム　キーポル45　M41428　ボストンバッグ　旅行用バッグ　旅行かばん　鑑定済　正規品　正規品"),
    ("Bottega Veneta Cassette", "1円■ボッテガヴェネタ キャンディカセット ショルダーバッグ グリーン系 レザー BOTTEGA VENETA ■K.Cem.tI-31"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ クラッチバッグ/セカンドバッグ ボルドー/ワインレッド系 馬車ロゴ 型押し ゴールド金具[OL03479]"),
    ("Lot portefeuilles marques", "コーチ カルティエ 等 ブランド 財布 6点 まとめ売り 長財布 折り財布 本革"),
])
def test_relecture_21_11_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 22/11/2026
@pytest.mark.parametrize("article,titre", [
    ("LV Neverfull", "ルイヴィトン ネヴァーフルmm用 オーガナイザー LV パース オーガナイザー バッグ シェイパー インサート 海外 即決"),
    ("LV Speedy", "ルイ・ヴィトン　ブレスレット・スピーディ"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON ルイヴィトン カードケース カード入れ パスケース 定期入れ 名刺入れ ブラウン系 ウォレット ファッション小物 普段使い 中古 DM3599"),
    ("LV portefeuille (wallet)", "【230点以上送料込み】LOUIS VUITTON　CHANEL　HERMES　GUCCI　COACH　CELINE　GIVENCHY　FENDI　Tiffany＆Co.等　財布小物類【約29kg】"),
    ("Prada wallet", "★PRADA★ロングウォレット用箱★カード等付属品★"),
    ("Prada Tessuto vintage nylon", "PRADA プラダ テスートナイロン 6連 キーケース 鍵入れ メンズ レディース ブラック系 DR0782"),
    ("Chanel Cambon vintage", "CHANEL Cambon Line　Card Case"),
    ("Chloé Marcie petit format", "Chloe クロエ MARCIE マーシー 二つ折りスクエアウォレット グリーン"),
    ("Chloé Paddington vintage", "Chloe パディントン コイン、カード"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ ヴィンテージ 馬車金具 のみ ベルトバックル ベルト金具 メンズ レディース ゴールド系 DQ9154"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ ナップサック　巾着　保存袋"),
    ("Sac Céline (autre modèle)", "CELINE ガーメントバッグ ガーメントケース"),
])
def test_relecture_22_11_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("LV Neverfull", "LOUIS VUITTON モノグラム ネヴァーフルMM"),
    ("LV Speedy", "ルイヴィトン M41526 スピーディ30 モノグラム"),
    ("LV portefeuille (wallet)", "【訳あり・リペア用】ルイヴィトン エピ ジッピーウォレット 長財布 ノワール 黒"),
    ("Gucci wallet", "GUCCI グッチ GG柄 フラップ長財布 ダークネイビー レザー 専用箱付き"),
    ("Prada Tessuto vintage nylon", "PRADA プラダ テスート ナイロン 三角ロゴ トートバッグ ショルダーバッグ"),
    ("Chanel Cambon vintage", "CHANEL カンボンライン トートバッグ シルバー"),
    ("Sac Céline (autre modèle)", "CELINE ホワイト ショルダーバッグ"),
])
def test_relecture_22_11_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 23/11/2026
@pytest.mark.parametrize("article,titre", [
    ("Gucci Jackie vintage", "グッチ グッチシマ ニュージャッキー コンチネンタルウォレット 黒 ゴールド金具"),
    ("Sac Céline (autre modèle)", "CELINE ショルダーストラップ ベージュ ヴィンテージ 当時物"),
    ("Coach wallet", "COACH 財布ストラップ ブラウン　巾着袋付"),
    ("Lot portefeuilles marques", "MONSTA X(モンスタエックス・モネク) ミニョク(MINHYUK) ネクサス アンコン ストラップ カード 財布 トレカ まとめ"),
])
def test_relecture_23_11_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Gucci Jackie vintage", "GUCCI グッチ ジャッキー GGキャンバス ショルダーバッグ ブラック 黒"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ ショルダーバッグ 馬車金具 クロスボディ 斜め掛け"),
    ("Coach wallet", "COACH 長財布 ブラウン レザー ストラップ付き"),
    ("Lot portefeuilles marques", "PRADA Dior マイケルコース 印傳屋 財布 4点 まとめ売り 訳あり"),
])
def test_relecture_23_11_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 24/11/2026
@pytest.mark.parametrize("article,titre", [
    ("Lot portefeuilles marques", "BOTTEGA VENETA カセット 二つ折りウォレット ブラック　極美品"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON　お財布空き箱　限定品　リボン付き"),
    ("Gucci wallet", "GUCCI 長財布の箱　付属品あり"),
    ("Gucci wallet", "濱野⭐️長財布 レッド ゴールド金具大収納 グッチプラダ"),
    ("Prada wallet", "濱野⭐️長財布 レッド ゴールド金具大収納 グッチプラダ"),
    ("Bottega Veneta wallet", "BOTTEGA VENETA イントレチャート 風の長財布 ブラック"),
    ("Céline wallet", "セリーヌ 黒マカダム クラッチバッグ セカンドバッグ 長財布収納可能 ブラック"),
])
def test_relecture_24_11_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Lot portefeuilles marques", "FURLA フルラ など 財布 2点 セット 長財布 二つ折り ピンク レザー"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON ルイヴィトン M61734 モノグラム ポルトフォイユ サラ 二つ折り 長財布 ウォレット 小銭入れ 札入れ ブラウン系 DR1759"),
    ("Gucci wallet", "【極美品・箱付き】GUCCI グッチ GGキャンバス 長財布 ベージュ ブラウン"),
    ("Prada wallet", "【未使用保管品・箱付】PRADA プラダ 長財布 サフィアーノレザー ラウンドファスナー ブラック 黒 ジップアラウンド"),
    ("Bottega Veneta wallet", "BOTTEGA VENETA イントレチャート ラウンドファスナー 長財布"),
    ("Céline wallet", "CELINE M8 マカダム柄 がま口 長財布 ロングウォレット フラップ"),
    ("Sac Céline (autre modèle)", "CELINE レザー クラッチバッグ ブラック"),
])
def test_relecture_24_11_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 25/11/2026
@pytest.mark.parametrize("article,titre", [
    ("Céline Triomphe cuir", "CELINE トリオンフ ベルト ブラック 85 定価95700円"),
    ("Céline Triomphe cuir", "極美品✨【鑑定済み】セリーヌ｜ダブルブレスレット｜トリオンフ｜レザー｜ゴールド"),
    ("LV Keepall", "〔COLOURS〕 未使用・長期保管・展示品■キーポルバンドリエール用■ロングストラップ＋肩当て■ヌメ革■Louis Vuitton"),
    ("LV Neverfull", "ウール大判ショール　マイ　ネヴァーフル　ジグネチャーモチーフ"),
    ("Gucci sac vintage toile GG", "GUCCI グッチ GGキャンバス シェリーライン コインケース 訳あり"),
    ("Fendi Mama Baguette vintage", "A1136【希少】FENDI フェンディ ズッカ柄 ショルダーバッグ ハンドバッグ ブラウン シルバー金具 ヴィンテージ 現状品 マンマバケット風"),
    ("Chanel wallet", "【確認用ページ】CHANEL キャビアスキン ラウンドファスナー 長財布"),
    ("Chanel wallet", "シャネル CHANEL 名刺入れ AP0214 マトラッセ ラムスキン イエロー ゴールド金具 財布"),
    ("Gucci wallet", "グッチ GUCCI ペンケース 662129 GGスプリーム ベージュ×ダークブラウン×ピンク デイジー/ディズニーコラボ 美品 財布"),
    ("Gucci wallet", "Wallet #5 GUCCI アートブック　マガジン ノルウェー"),
    ("Lot portefeuilles marques", "バッグ 財布 ペンライト 雑貨 まとめ売り"),
])
def test_relecture_25_11_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Céline Triomphe cuir", "✨良品✨ CELINE セリーヌ トリオンフ トートバッグ レザー ブラウン"),
    ("LV Keepall", "LOUIS VUITTON ルイヴィトン キーポル バンドリエール 50 M41416 ボストンバッグ 鑑定済み"),
    ("LV Neverfull", "LOUIS VUITTON ルイヴィトン Neverfull ネヴァーフルMM M40156 トートバッグ 鑑定済み"),
    ("Gucci sac vintage toile GG", "OLD GUCCI GGキャンバス 137396 シェリーライン グッチ ハンドバッグ ショルダーバッグ 100円スタート"),
    ("Fendi Mama Baguette vintage", "1円 美品 FENDI フェンディ ズッキーノ マンマバケット ショルダーバッグ ワンショルダー ブラウン"),
    ("Chanel wallet", "D4216◆極美品【シャネル】ロングジップウォレット 長財布 カメリア ラムスキン◆シール有 ラウンドファスナー 黒"),
    ("Gucci wallet", "美品　GUCCI グッチDisney ディズニーミッキー 二つ折り財布"),
    ("Lot portefeuilles marques", "COACH コーチ 財布 3点 セット 長財布 二つ折り 花柄 レザー まとめ売"),
])
def test_relecture_25_11_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 27/11/2026
@pytest.mark.parametrize("article,titre", [
    ("LV Alma", "■美品■ LOUIS VUITTON ルイヴィトン M99370 アルマ 2009年限定 スノードーム オブジェ 置物 インテリア クリア×レッド系 飾り ディスプレイ 中古 HE2452"),
    ("LV Neverfull", "極美品 ルイヴィトン バンドーBB マイネヴァーフル M98330 箱付き"),
    ("LV Keepall", "Louis Vuitton バッグ 4点セット ルイヴィトン クロワッサンGM ミュゼット ランドネPM キーポル45 モノグラム ブランド まとめ売り"),
    ("Sac Céline (autre modèle)", "リバティ セリーヌ × 国産高級ボア フリルトートバッグ ベージュ｜マチ15cm"),
    ("Sac Céline (autre modèle)", "ヴィンテージ セリーヌ 馬車金具 レザー リバーシブル ベルト 2WAY ゴールド バックル ファッション レディース EIE ET37-7【中古】"),
    ("Chanel wallet", "CHANEL シャネル マトラッセ チェーンフォンケースウォレット ショルダーバッグ"),
    ("Dior wallet", "Christian Dior Samantha Thavasa 財布2点"),
])
def test_relecture_27_11_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("LV Alma", "1円スタート！【美品】ルイ・ヴィトン モノグラム アルマPM M51130 カデナ(キーなし) LOUIS VUITTON ハンドバッグ"),
    ("LV Neverfull", "加420 LOUIS VUITTON ルイ ヴィトン モノグラム ネヴァーフルMM トートバッグ ショルダートート ショルダーバッグ セミショルダー M40156"),
    ("LV Keepall", "■大人気【LOUIS VUITTON ルイヴィトン モノグラム・キャンバス M41414 キーポル・バンドリエール 55 ショルダーストラップ付 旅行用ボスト"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ ベルトバッグ ベージュ"),
    ("Chanel wallet", "【箱・Gカード付】CHANEL シャネルキャビアスキン がま口 三つ折り財布 黒"),
    ("Dior wallet", "Dior カナージュ 三つ折り財布　箱・リボン付き"),
])
def test_relecture_27_11_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 28/11/2026
@pytest.mark.parametrize("article,titre", [
    ("Chanel Cambon vintage", "CHANELカンボンラインココマークBLACK＆PINK ｉPodケース"),
    ("Céline Triomphe cuir", "【6md5363】セリーヌ コインケース トリオンフ レザー ブラック ゴールド金具【中古】レディース"),
    ("LV Neverfull", "LOUIS VUITTON ルイ・ヴィトン Neverfull Pouch Damier Ebene 鞄 △WP3203"),
    ("Bottega Veneta Cassette", "✨極美品　RFID搭載✨ボッテガ　三つ折り　カセット　フォンデンテ　レザー"),
    ("Coach wallet", "COACH Black Leather ID Card Case Wallet"),
    ("Coach wallet", "COACHスモール ジップ アラウンド カード ケース・ピロー キルティング財布"),
    ("Céline wallet", "美品ミニカバアナイスキュイルトリオンフ CELINE ショルダーバッグセーズ財布"),
    ("LV portefeuille (wallet)", "【正規品】ルイヴィトン　ファスナープル　ゴールド　チャック　モノグラム　財布"),
    ("LV portefeuille (wallet)", "★ミニ財布パスケース★LOUIS VUITTON★モノグラムトランプ１枚　財布P35"),
    ("Prada wallet", "PRADA プラダ Salvatore Ferragamo フェラガモ 財布"),
])
def test_relecture_28_11_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Chanel Cambon vintage", "加420 CHANEL シャネル カンボンライン ラージトート ショルダーバッグ ショルダートート ココマーク ソフトカーフ ブラック A25169"),
    ("Céline Triomphe cuir", "美品✨セリーヌ　トリオンフ　チェーンショルダー　ダークブラウン　レザー　肩掛け"),
    ("LV Neverfull", "LOUIS VUITTON ルイヴィトン　ネヴァーフルMM　トートバッグ"),
    ("Bottega Veneta Cassette", "BOTTEGA VENETA ボッテガヴェネタ カセット パデッド ショルダーバッグ"),
    ("Coach wallet", "COACH Soho Leather Bifold Wallet Brown"),
    ("Céline wallet", "CELINE セリーヌ　チェーンウォレット ショルダーバッグ"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON ルイヴィトン モノグラム 長財布 M61725"),
    ("Prada wallet", "PRADA サフィアーノレザー ショルダーウォレット"),
])
def test_relecture_28_11_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 29/11/2026
@pytest.mark.parametrize("article,titre", [
    ("Chanel Cambon vintage", "CHANEL カンボンライン 手帳カバー"),
    ("Chloé Paddington vintage", "Chloe クロエ　似 パディントン ハンドバッグ　y2k archve ギャル"),
    ("Céline Macadam vintage Boston", "CELINE セリーヌ マカダム トリオンフ ハンドバッグ柄 2枚セット"),
    ("LV Keepall", "ルイヴィトン モングラム キーポル バンドリエール イヤホン型アクセサリー"),
    ("LV Neverfull", "1円〜LOUIS VUITTON ルイヴィトン バッグ 3点まとめ ダミエアズール ネヴァーフル ヴェルニ アンティグア トートバッグ ハンドバッグ"),
    ("Bottega Veneta wallet", "BOTTEGA VENETA ボッテガ・ヴェネタ 財布 ボックス+ダストバッグ"),
    ("Chanel wallet", "シャネル マトラッセ風 フラップウォレット 長財布 ブラック ゴールド金具"),
    ("Chanel wallet", "シャネル パスポートケース マトラッセ ココマーク キャビアスキン AP3791 CHANEL 財布 手帳カバー 黒"),
    ("LV portefeuille (wallet)", "ルイヴィトン　箱　化粧箱　ボックス　保存袋　化粧袋　布袋　財布"),
    ("Dior wallet", "ディオール 30 モンテイン カードホルダー カードウォレット"),
])
def test_relecture_29_11_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Chanel Cambon vintage", "CHANEL カンボンライン トートバッグ"),
    ("Chloé Paddington vintage", "Chloe クロエ パディントン ハンドバッグ メタリックシルバー レザー カデナ 南京錠"),
    ("Céline Macadam vintage Boston", "CELINE マカダム ミニボストン M12 ヴィンテージ"),
    ("LV Keepall", "LOUIS VUITTON ルイヴィトン キーポル バンドリエール モノグラム"),
    ("LV Neverfull", "C753 ルイヴィトン LOUIS VUITTON モノグラム ネヴァーフルPM トートバッグ 肩がけ M40155 シリアル MB2067"),
    ("Bottega Veneta wallet", "【箱付き！】BOTTEGA VENETA イントレチャート 長財布"),
    ("Chanel wallet", "国内正規品　シャネル財布　マトラッセ　カメリア ジップウォレット　ブラック　箱付 開運財布"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON ルイヴィトン ダミエ ポルトフォイユ サラ 長財布 N61734 ブラウン"),
    ("Dior wallet", "Dior オブリーク ラウンドファスナー 長財布 箱付き"),
])
def test_relecture_29_11_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 02/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Bottega Veneta Cassette", "マ*フ様 ボッテガ ヴェネタ (Bottega veneta) カセット 二つ折"),
    ("Céline Macadam vintage Boston", "1円 7点セット セリーヌ CELINE バッグ トート ショルダー マカダム柄 ヴィンテージ vintage ジャンク 山 まとめ 大量 レザー"),
    ("Céline Macadam vintage Boston", "CELINE セリーヌ マカダム柄 バッグ 10点セット まとめ売り ショルダーバッグ ハンドバッグ ボストンバッグ PVC トート クラッチ ブラウン"),
    ("Céline Triomphe cuir", "セリーヌ CELINE ローファー 革靴 靴 シューズ レザー ホワイト 白 ゴールド トリオンフチェーン フラットシューズ"),
    ("Fendi Baguette vintage Zucca", "未使用級 FENDI バゲットリング ズッカ　チェーン ゴールド"),
    ("LV Keepall", "LOUIS VUITTON ルイ・ヴィトン ペーパーウェイト キーポル 置物 限定品 オブジェ ボストンバッグ型 真鍮 ゴールド ユニセックス 【中古】"),
    ("Lady Dior classique", "クリスチャンディオールChristian Diorレディ ディオール カナージュ フォン ホルダー イエロー パテント 56-MA-0291"),
    ("Sac Céline (autre modèle)", "ショルダーバッグ◆Vivienne 　PRADA　　CELINE　でお探しの方"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON ルイヴィトン 保存袋 財布 小物 3枚組 バラ売り可"),
    ("Céline wallet", "Celine セリーヌ 財布 ボックス（スモールウォレット トリオンフ シャイニー カーフスキン）"),
    ("Dior wallet", "レディディオール バッグ　 シャネル財布　 エルメス名刺入れ"),
    ("Gucci wallet", "GUCCIマルチケース パスポート入れ カード入れ 財布GGスプリームキャンバス"),
])
def test_relecture_02_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Bottega Veneta Cassette", "BOTTEGA VENETA ボッテガヴェネタ カセット ショルダーバッグ パデッド レザー"),
    ("Céline Macadam vintage Boston", "CELINE セリーヌ Cマカダム ブラゾン ミニボストン ハンドバッグ"),
    ("Céline Triomphe cuir", "美品 セリーヌ CELINE トリオンフ 2way ハンド ショルダー バッグ レザー レッド ゴールド 金具 Hand Shoulder Bag 90351209"),
    ("Fendi Baguette vintage Zucca", "FENDI フェンディ ズッカ バゲット ショルダーバッグ"),
    ("LV Keepall", "【良品】ルイ・ヴィトン モノグラム キーポル45 M41428 ボストンバッグ LOUIS VUITTON"),
    ("Lady Dior classique", "■クリスチャンディオール■カナージュ レディディオール ハンドバッグ トート ブランド レディース WIM EX70-6"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ バケットバッグ ショルダーバッグ"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON ルイヴィトン モノグラム ポルトフォイユ マルコ 二つ折り財布 小銭入れ付き【中古品】A21792RK"),
    ("Céline wallet", "CELINE 二つ折り財布 ブラック×ブルー　箱付き"),
    ("Dior wallet", "Dior ディオール カナージュ コンパクト財布 ベージュ系 箱・保存袋付き"),
    ("Gucci wallet", "【箱・袋付】GUCCI グッチGGマーモント GGスプリーム 二つ折り財布"),
])
def test_relecture_02_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 04/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Chanel wallet", "マイケルコース♡ミニウォレット♡新品♡三つ折り財布♡CHANEL♡コンパクト"),
    ("Chloé Marcie petit format", "Chloe(クロエ)MARCIE マーシー レザー フラグメント コインケース ブルー CHC22AP674I31【程度B】【カラーブルー】【取扱店舗BRING オンラインショップ】"),
    ("Gucci Jackie vintage", "GUCCI グッチ GGキャンバス 手帳カバー ブラック ジャッキー金具　サイズ:は画像にて"),
    ("LV Alma", "美品★LOUIS VUITTON ルイヴィトン アルマ 純正ショルダーストラップ"),
    ("Sac Céline (autre modèle)", "Celine セリーヌ ボックス(16x16x6 5) + お買い物バッグ"),
    ("Sac Céline (autre modèle)", "Celine セリーヌ ミニバック ボックス (21x21x6 5) + お買い物バッグ"),
    ("Dior Book Tote", "トロッター柄　刺繍デザイン　ブックトート　定番ネイビー"),
])
def test_relecture_04_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Chanel wallet", "【ほぼ未使用】シャネル CHANEL 折り財布 スモール フラップウォレット ラムスキン マトラッセ ブラック ココマーク"),
    ("Chloé Marcie petit format", "【中古】Chlo クロエ マーシー ミディアム ハンドバッグ レザー ライトグレー系 グレージュ系 レディース イタリア製 鑑定済み B3-16"),
    ("Gucci Jackie vintage", "★GUCCI【グッチ】ジャッキーハンドバッグ キャンバス GG柄 ブラック 美品"),
    ("LV Alma", "売り切り！LOUIS VUITTON ルイヴィトン アルマBB モノグラム ICチップ内蔵 2021年以降製造 現行 2WAY ショルダー パドロック付"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ クラッチバッグ/セカンドバッグ レザー ホワイト/ブラウン系 ヴィンテージ[OK04119]"),
    ("Dior Book Tote", "210490★1円スタート★Christian Dior クリスチャンディオール 中極美品 ブックトート ミディアム オブリーク ハンドバッグ トートバッグ"),
])
def test_relecture_04_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 05/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Bottega Veneta Cassette", "BOTTEGA VENETA カセット　グリーン　お札入れ　レザー"),
    ("Bottega Veneta Cassette", "BOTTEGA VENETA DAIKI TSUNETA SUNDANCE 限定カセットテープ　3本セット"),
    ("Chanel Cambon vintage", "✅CHANEL カンボンライン オーガナイザーココマーク ラムスキン マトラッセ"),
    ("Fendi Baguette vintage Zucca", "【極美品】フェンディ ズッカ ブレスレット　バゲット 喜平 FF シルバー"),
    ("Fendi Baguette vintage Zucca", "FENDI バゲットフラグメントケース ズッカ ゴールド金具 本革 8M0423"),
    ("Gucci sac vintage toile GG", "​【希少】オールドGUCCI GGキャンバス 二つ折り 長札入れ ブラック"),
    ("LV Speedy", "ルイヴィトン　純正　スピーディー25 ヌメ革　ショルダーストラップ　鍵２本付"),
    ("Sac Céline (autre modèle)", "セリーヌ　毛100% バックリボン ニット ネイビー S"),
    ("LV portefeuille (wallet)", "ルイヴィトン　長財布ケース 約22×13.5×5㌢"),
    ("LV portefeuille (wallet)", "ルイヴィトン　長財布　専用袋と長財布が入っていたケース"),
])
def test_relecture_05_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Bottega Veneta Cassette", "極美品 希少色 ボッテガヴェネタ BOTTEGA VENETA カセット"),
    ("Chanel Cambon vintage", "CHANEL カンボンライン ショルダーバッグ"),
    ("Gucci sac vintage toile GG", "美品 オールドグッチ キャンバス ショルダーバッグ マイクロGG ネイビー"),
    ("LV Speedy", "LOUIS VUITTON ルイヴィトン モノグラム スピーディ30 USA製 紙タグ ヴィンテージ"),
    ("Sac Céline (autre modèle)", "CELINE クラッチバッグ ホワイト"),
    ("LV portefeuille (wallet)", "Louis Vuitton　長財布 エピ ジッピーオーガナイザー 型押しレザー"),
    ("LV portefeuille (wallet)", "ルイヴィトン 長財布 モノグラム ポシェット ポルトモネ クレディ 2つ折"),
])
def test_relecture_05_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 06/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Chanel Camera Bag vintage", "【 新品 未開封 】 LIMS　メタルグリップ 本革 カメラハーフケース　LC-Q2DBR1"),
    ("Céline Triomphe cuir", "CELINE セリーヌ トリオンフ カードホルダー カードケース トリオンフ"),
    ("Lady Dior classique", "N210-N46-1668 ◎ Christian Dior ディオール レディ ディオール Lady Dior D90-100 L/QZ 現状品③◎新宿"),
    ("LV Alma", "1円 まとめ売り LOUIS VUITTON ルイヴィトン モノグラム アルマ ハンドバッグ ミニボストン M53151 6点セット 116101"),
    ("Sac Céline (autre modèle)", "PRADA プラダ GUCCI グッチ CELINE セリーヌ ジャンク 15点 ブランド バッグ セット まとめ売り レザー PVC ナイロン キャンバス 111445Y"),
    ("Chanel wallet", "CHANEL 長財布　ボックス　ラッピング"),
    ("Céline wallet", "セリーヌ名刺入れ　カード入れ セリーヌ財布"),
    ("Lot portefeuilles marques", "未開封/3種まとめ売り) 呪術廻戦 懐玉・玉折 祓本 メンソーレ沖縄 薬手帳ケース パスポート/財布/キーケース/カードケース 五条 悟 夏油 傑 グッズ"),
    ("Lot portefeuilles marques", "雑誌付録　レディース バッグ 、財布‥大量まとめ売　17点程　商品追加有り‼︎"),
])
def test_relecture_06_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Chanel Camera Bag vintage", "1円【良品】CHANEL シャネル マトラッセ ココマーク ショルダーバッグ カメラバッグ ミニバッグ レザー ブラック 黒 ヴィンテージ シール有"),
    ("Céline Triomphe cuir", "激レア品 CELINE 2wayショルダーバッグ トリオンフチェーン レザー"),
    ("Lady Dior classique", "Christian Dior クリスチャンディオール レディディオール カナージュ 2WAY レザー ハンドバッグ ショルダーバッグ 黒 ゴールド金具 EW0927"),
    ("LV Alma", "LOUIS VUITTON ルイヴィトン モノグラム アルマBB M53152 ショルダーバッグ ハンドバッグ"),
    ("Sac Céline (autre modèle)", "中古◆セリーヌ サークルハンドルバッグ ミニトート 水色 CELINE【AFE10】"),
    ("Chanel wallet", "CHANEL◆ココマトラッセキャビア2つ折り財布/レザー/KHK/レディース/ap3055箱有"),
    ("Céline wallet", "【極美品】セリーヌ CELINE Cマカダム サルキー 馬車柄 長財布 茶 黒"),
    ("Lot portefeuilles marques", "ハイブランド 財布 小物 5点 まとめ売りchanel gucci fendi"),
])
def test_relecture_06_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 07/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Lot portefeuilles LV", "ルイヴィトン 保存袋 6枚セット 大小 巾着 布袋 バッグ 財布 まとめ売り"),
    ("Céline Triomphe cuir", "CELINE トリオンフ カーフスキン レザー ジップアラウンド ウォ 送料無料"),
    ("Dior Saddle vintage Oblique", "Saddle bag"),
    ("Bottega Veneta wallet", "【訳あり】ボッテガヴェネタ トミーヒルフィガー 長財布 メンズ　ブラック"),
    ("Céline wallet", "CELINE フラグメントケース　トリオンフ　ブラック　財布　カードホルダー"),
    ("Chanel wallet", "CHANEL ピンク キルティング カードホルダー カードウォレット"),
])
def test_relecture_07_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Lot portefeuilles LV", "LOUIS VUITTON ルイヴィトン モノグラム ダミエ 財布 小物 3点"),
    ("Céline Triomphe cuir", "CELINE トリオンフ ショルダーバッグ ブラック"),
    ("Dior Saddle vintage Oblique", "Christian Dior　トロッター　 サドルバッグ　ワンショルダー"),
    ("Bottega Veneta wallet", "BOTTEGA VENETA イントレチャート 長財布 ダークブラウン"),
    ("Céline wallet", "CELINE トリオンフ スモール フラップ ウォレット 三つ折り 付属品付き"),
    ("Chanel wallet", "CHANEL キャビアスキン マトラッセ 長財布"),
])
def test_relecture_07_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 09/12/2026
@pytest.mark.parametrize("article,titre", [
    ("LV Keepall", "10H015LOUIS VUITTON  ルイ・ヴィトン キーポル バンドリエール ヌメ革製 肩当付 長さ調節可能 ショルダーストラップ 中古"),
    ("LV Alma", "LOUIS VUITTON ルイヴィトン ブラスレ・アルマ M6220 ブラウン モノグラム ブレスレット レディース 【中古】 12612K75"),
    ("LV Noé", "★A6309 未使用 ルイヴィトン ノエ ヌメ革 ヒモ LOUIS VUITTON レディース★"),
    ("Céline Macadam vintage Boston", "CELINE セリーヌ ベルト マカダム トリオンフ バックル"),
    ("Chanel Cambon vintage", "限定お値下げ中★CHANEL　カンボンライン　ブレスレット　シャネルアクセサリー"),
    ("Chanel Cambon vintage", "正規品　CHANELカンボンライン　マトラッセラウンドファスナー　ブラック"),
    ("Dior Saddle vintage Oblique", "未使用 展示品 クリスチャン ディオール Christian Dior トロッター サドル コインケース 小銭入れ キャンバス ブルー 90346944"),
    ("Chanel wallet", "シャネル(Chanel) シャネル 財布・ショルダーウォレット マトラッセ チェーンショルダー キャビアスキン ブラック レディース"),
    ("Chanel wallet", "CHANEL シャネル ドーヴィル チェーンショルダーバッグ ウォレット ピンク"),
    ("Chanel wallet", "新品　LASIEM 長財布 ダークシルバー&CHANELの巾着"),
    ("Chanel wallet", "(正規品)Dior ディオール 靴 MARY JANE メリージェーン 出品 / Dior ディオール バッグ、Dior ディオール 財布、ブランド 靴、CHANEL シャネル、Hermes エルメス、PRADA プラダ"),
])
def test_relecture_09_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("LV Keepall", "★極美品★ LOUIS VUITTON ルイヴィトン キーポル45 バンドリエール モノグラム ボストンバッグ ハンドバッグ ショルダーストラップ"),
    ("LV Alma", "1円 美品 LOUIS VUITTON ルイヴィトン モノグラム アルマPM ハンドバッグ ミニボストン M53151"),
    ("LV Noé", "LOUIS VUITTON エピ ノエ ショルダーバッグ イエロー"),
    ("Céline Macadam vintage Boston", "CELINE セリーヌ ショルダーバッグ マカダム トリオンフ"),
    ("Chanel Cambon vintage", "CHANEL カンボンライン トートバッグ ブラック"),
    ("Chanel wallet", "シャネル CHANEL ラウンド長財布 2.55 シェブロン スタッズ ラムスキン（羊革） レディース"),
])
def test_relecture_09_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 10/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Chanel Cambon vintage", "CHANEL カンボンライン 二つ折り コンパクトウォレット がま口 ブラック"),
    ("Céline Macadam vintage Boston", "CELINE セリーヌ マカダム柄 ガーメントバッグ ガーメントケース"),
    ("Sac Céline (autre modèle)", "【レア・美品】CELINE セリーヌ × NOEVIR ノエビア コラボ Cサルキー キャンバス レザー トート ハンドバッグ オールドセリーヌ"),
    ("Chanel wallet", "シャネル シリアルシール付 キャビアスキン レザー 2WAY チェーン ショルダーバッグ 斜め掛け 財布 クラッチ レディース BCM FE17-5【中古】"),
    ("Chanel wallet", "シャネル ココマーク マトラッセ ボーイシャネル 斜め掛け チェーン ウォレット ショルダーバッグ AP1117 ブラック ゴールド金具 キャビアスキン レディース CHANEL【1-0279339】"),
    ("Chanel wallet", "★3日以内返品可★ 美品 CHANEL シャネル マトラッセ クラシック チェーン ミニウォレット AP0238 2wayショルダーバッグ グリーン キャビアスキン レディース"),
    ("Chanel wallet", "【6oa0852-h】シャネル ショルダーウォレット マトラッセ ブリリアント パテントレザー ブラック シルバー金具【中古】レディース"),
    ("Chanel wallet", "CHANEL／UT70XUNC／フラグメントケース／小物／財布／ブラック／スムースレザー"),
    ("Chloé wallet", "Chloe クロエ センス カードホルダー ブラック カード財布"),
])
def test_relecture_10_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Chanel Cambon vintage", "CHANEL カンボンライン トートバッグ ブラック"),
    ("Céline Macadam vintage Boston", "CELINE セリーヌ マカダム ボストンバッグ ハンドバッグ"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ サークルハンドル ハンドバッグ ブラック"),
    ("Chanel wallet", "【中古】シャネル クラシック スモール フラップ ウォレット AP0230 ブルー /キャビアスキン/マトラッセ/三つ折り財布/コンパクトウォレット/ゴールド金具/CHANEL"),
    ("Chloé wallet", "【Chloe】クロエ 箱・保存袋付き リリィ 長財布 レザー リボン金具 ラウンドファスナー ロゴ ゴールド金具 札入れ カードポケット ブラック"),
])
def test_relecture_10_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 12/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Chloé wallet", "【SEE BY Chloe / シーバイクロエ】 レザー / 二つ折り財布"),
    ("Chloé wallet", "SEE BY CHLOE 長財布 ラウンドファスナーレザー タッセル ベージュ"),
    ("Chloé wallet", "新品　SeeByChloe シーバイクロエ　長財布　レザー　ハラコ　ピンク系"),
    ("Bottega Veneta wallet", "BOTTEGA VENETA フラグメントケース　ウォレット"),
    ("Saint Laurent wallet", "SAINT LAURENT / フラグメントケース 財布"),
    ("Céline Triomphe cuir", "CELINE トリオンフ ストラップ付きボトル"),
    ("Céline Triomphe cuir", "✨極美品　正規品✨セリーヌ　三つ折り　トリオンフ　シャイニーカーフレザー　黒"),
    ("Chanel Cambon vintage", "【塩】美品 CHANEL シャネル カンボンライン 携帯ストラップ【23571MO】L12"),
    ("Gucci Dionysus toile GG", "美品 GUCCI ディオニュソス GGスプリーム チェーン コインケース 箱付き"),
    ("Lot portefeuilles marques", "ディズニー 財布 まとめ売り 6点セット"),
    ("Lot portefeuilles marques", "EXO スホ The EℓyXiOn 日本 フォトカード+財布まとめ"),
])
def test_relecture_12_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Chloé wallet", "クロエ★長財布★レザー★ラウンドファスナー★アイボリー系★極美品★ギャラ付き"),
    ("Bottega Veneta wallet", "ボッテガヴェネタ イントレチャート 二つ折り 長財布 ブラック系"),
    ("Saint Laurent wallet", "Saint Laurent サンローラン カサンドラ　チェーンウォレット"),
    ("Céline Triomphe cuir", "美品✨がま口 セリーヌ オールレザー　黒　ショルダーバッグ トリオンフ金具"),
    ("Chanel Cambon vintage", "【ジャンク】CHANEL カンボンライン ミディアム トートバッグ 黒 ピンク"),
    ("Lot portefeuilles marques", "ハイブランド 財布 小物 13点 まとめ売りLV FENDI LOEWE"),
])
def test_relecture_12_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 13/12/2026
@pytest.mark.parametrize("article,titre", [
    ("LV Keepall", "M1207■LOUIS VUITTON ヌメ革 ショルダーストラップ 肩パッド付きタイプ 長さ調節可能 キーポル バンドリエール ルイ・ヴィトン"),
    ("LV Noé", "LOUIS VUITTON ルイヴィトン モノグラム ボストンバッグ ショルダーバッグ ノエ 巾着型 バッグ 2点まとめ売り ジャンク品"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON ギフトボックス 保存袋 リボン（長財布サイズ）"),
    ("Chloé Paddington vintage", "Chloé ブラックレザー　パディントン　ロングウォレット　南京錠付き"),
    ("Chanel wallet", "【新品・未使用】シャネル　マトラッセ スモール チェーン ウォレット バッグ"),
])
def test_relecture_13_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("LV Keepall", "ルイヴィトン キーポル50 モノグラム ボストンバッグ バンドリエール？"),
    ("LV Noé", "LOUIS VUITTONルイヴィトン モノグラム ノエ　巾着 ショルダーバッグ"),
    ("LV portefeuille (wallet)", "ルイヴィトン ダミエ ポルトフォイユサラ N60114 長財布 ピンク 箱付"),
    ("Chloé Paddington vintage", "1円/極美品◎Chloe クロエ パディントン レザー ハンドバッグ トートバッグ オレンジ系 南京錠 鍵付き"),
    ("Chanel wallet", "シャネル　CHANEL クラシックスモールフラップウォレット　三つ折り財布"),
])
def test_relecture_13_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 14/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Chanel Cambon vintage", "CHANEL カンボンライン　バレエシューズ　バレリーナ　21.5cm"),
    ("Gucci Jackie vintage", "未使用　GUCCIグッチ シルク　ジャッキー　ベルベット ロングスカート ベルト"),
    ("Gucci Jackie vintage", "美品 グッチ GUCCI キーリング ジャッキー 15-261001115"),
    ("Céline Triomphe cuir", "セリーヌ CELINE スモール カバ タイス トリオンフ テキスタイル セリーヌオールオーバー 2WAY トートバッグ ショルダーバッグ ハンドバッグ ホワイト×ブラウン タン"),
    ("Chanel wallet", "chanelシャネル ウォレット オン チェーン"),
    ("LV portefeuille (wallet)", "ルイヴィトン コインケース ジッピー コインパース ダミエ グラフィット 財布"),
    ("Coach wallet", "COACH Wallets Accessories 118 pieces set"),
])
def test_relecture_14_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Chanel Cambon vintage", "【ジャンク】CHANEL カンボンライン ミディアム トートバッグ 黒 ピンク"),
    ("Gucci Jackie vintage", "GUCCI グッチ ジャッキー GGキャンバス ワンショルダーバッグ ベージュ"),
    ("Céline Triomphe cuir", "CELINE セリーヌ トリオンフ ショルダーバッグ"),
    ("Chanel wallet", "CHANEL シャネル キャビアスキン ココマーク 三つ折り財布 黒 箱付 ブラック"),
    ("LV portefeuille (wallet)", "【リペア用】ルイヴィトン アンプラント 長財布 コインケース付き 白"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON タイガ 二つ折り財布 お札入れ(コインケースなし)"),
    ("Coach wallet", "Coach Teal Signature Bifold Wallet Y2K"),
])
def test_relecture_14_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 15/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Gucci wallet", "GUCCI 長財布 ベージュ　本物ではありません。"),
    ("Sac Céline (autre modèle)", "セリーヌ ホースビット ロング ウォレット ミニ クラッチ バッグ　ブラウン"),
    ("Saint Laurent wallet", "長財布 ショルダーバッグ変換 インナー＆ストラップ ゴールド金具 YSL対応"),
    ("Saint Laurent wallet", "SAINT LAURENT 二つ折り名刺入れ・財布 ブラック"),
    ("Dior wallet", "ディオール　ギフトボックス　布袋　財布"),
    ("Prada wallet", "プラダ フラグメントケース コイン カード 財布 サフィアーノ レザー ロゴ 黒"),
    ("Coach wallet", "COACH コーチ　スマホケースショルダーバッグ財布　ブラック　ペンギン柄　黒色"),
    ("Chanel wallet", "CHANEL マグセーフ カードウォレット ブルー COLOR"),
])
def test_relecture_15_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Gucci wallet", "GUCCI 長財布　　　K.69"),
    ("Sac Céline (autre modèle)", "セリーヌ セカンドバッグ クラッチバッグ オールレザー ブラック"),
    ("Saint Laurent wallet", "サンローラン 377828 BOW08 チェーンウォレット"),
    ("Dior wallet", "Dior/ディオール 三つ折り財布 カナージュ グリーン 箱、保存袋 ES Bランク"),
    ("Prada wallet", "PRADA プラダ バイカラー 二つ折り財布 パスケース付き ブラック×ピンク"),
    ("Prada wallet", "RFID搭載/極美品✨️プラダ 二つ折り財布 フラグメントケース 三角ロゴ 白"),
    ("Saint Laurent wallet", "新品 サンローラン SAINT LAURENT モノグラム スモール エンベロープウォレット 名刺入れ ブラック 414404 BOW01 1000"),
    ("Coach wallet", "【美品】COACH コーチ ショルダーウォレット クロスボディ シグネチャー"),
    ("Chanel wallet", "シャネル キャビア クチート カードウォレット/財布 正規品 S級 (保証書O)"),
])
def test_relecture_15_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 16/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Chanel Cambon vintage", "Q377 CHANEL シャネル カンボンライン マトラッセ ココマーク がま口"),
    ("LV Speedy", "ルイヴィトン スピーディ・バンドリエール20ショルダーストラップ"),
    ("Sac Céline (autre modèle)", "CELINE レザー スマホショルダーケース ブラウン"),
    ("Céline Triomphe cuir", "【中古】セリーヌ ブギーバッグ ハンドバッグ トリオンフロゴプレート レザー ブラウン シルバー金具 Aランク ce3637cc"),
    ("Saint Laurent wallet", "サンローランパリ SAINT LAURENT PARIS パスケース 863679AAELP1000 レザー 財布 レディース 新品"),
    ("Gucci wallet", "グッチ GUCCI ショルダーバッグ GGエンブレム スーパーミニ 818705AAEEM1000 レザー 財布 レディース 新品"),
    ("Gucci wallet", "正規品/S級状態 GUCCI グッチ GGロゴ オフィディア チェーンショルダーバッグ ベージュ レディース バッグ 財布"),
])
def test_relecture_16_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Chanel Cambon vintage", "【1円スタート】CHANEL シャネル カンボンライン ボーリングバッグ A25171 ブラック"),
    ("LV Speedy", "ルイヴィトン モノグラム スピーディ バンドリエール 25 ショルダーストラップ付き"),
    ("Sac Céline (autre modèle)", "セリーヌ ショルダーバッグ レザー ブラック 黒 ゴールド金具 ヴィンテージ"),
    ("Céline Triomphe cuir", "CELINE セリーヌ ハンドバッグ トリオンフ ブラック レザー ゴールド金具"),
    ("Saint Laurent wallet", "サンローランパリ SAINT LAURENT PARIS 札入れ タイニー カサンドラ クレジットカードウォレット 847958AAELP1000 レザー 財布 ユニセックス 新品"),
    ("Gucci wallet", "GUCCI グッチ 長財布 チェーンウォレット 621892 レザー"),
    ("Gucci wallet", "GUCCI グッチ マイクログッチシマ ショルダーウォレット ブラック"),
    ("Gucci wallet", "グッチ ディオニュソスチェーンウォレット 美品 GUCCI ショルダーバッグ ブラック401231"),
])
def test_relecture_16_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 17/12/2026
@pytest.mark.parametrize("article,titre", [
    ("LV portefeuille (wallet)", "LOUIS VUITTON/ルイヴィトン/モノグラム/ポルトモネ・プラ/RA0944/M61930/コインケース/小銭入れ/財布/小物入れ/メンズ/レディース/P044"),
    ("Fendi Mama Baguette vintage", "極美品 FENDI フェンディ ピーカブー XS スタービジュー 2way バッグ ハンドバッグ　トートバッグ　ターンロック　マンマバケット"),
    ("Dior wallet", "ディオール オブリーク マグセーフ カードウォレット"),
    ("Prada wallet", "【追加】ジャンク　コーチ　PRADA　BOTTEGA VENETA　バッグ　財布"),
    ("Lot portefeuilles marques", "(まとめ売り)キャラクター財布 まとめ8,000ウォン"),
])
def test_relecture_17_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("LV portefeuille (wallet)", "w12019 ヴィトン モノグラム ポルトモネ ジップ M61727 長財布 ラウンドファスナー LOUIS VUITTON"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON エピ 三つ折り財布 ポルトモネ・ビエ・カルトクレディ"),
    ("Fendi Mama Baguette vintage", "春名 10月 NO.315 FENDI フェンディ ショルダーバッグ マンマバケット ブラック 汚れあり シルバー金具 保存袋付き 230826566089"),
    ("Dior wallet", "ディオール オブリーク ブラック カードウォレット"),
    ("Prada wallet", "【訳あり】PRADA プラダ 長財布 サフィアーノ レザー 三角ロゴ プレート黒"),
    ("Lot portefeuilles marques", "人気ブランド 長財布 12点 まとめ売り コーチ ポールスミス マイケルコース他"),
])
def test_relecture_17_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 18/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Lady Dior classique", "Dior ディオール レディディオールテックホルダー ブラック カーフスキン S0872SNEA ショルダーバッグ レザー ブラック レディース【中古】433"),
])
def test_relecture_18_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Lady Dior classique", "‼️週末限定価格‼️Diorレディディオール カナージュ ミディアム ハンドバッグ"),
])
def test_relecture_18_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 19/12/2026
@pytest.mark.parametrize("article,titre", [
    ("LV Keepall", "美品 ルイヴィトン キーポル 用 モノグラム レザー 斜め掛け ショルダーストラップ ヌメ革 BIW FF10-2【中古】"),
    ("Sac Céline (autre modèle)", "CELINE PARIS 巾着袋 ランドリーバッグ"),
    ("Lot portefeuilles LV", "ルイヴィトン モノグラム カードウォレット フルセット"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON ルイヴィトン 布袋 長財布 小物用 純正"),
    ("Chanel wallet", "Chanel card case wallet"),
    ("Chanel wallet", "CHANEL シャネル マトラッセ チェーンミニウォレット 黒 ゴールド金具"),
    ("Dior wallet", "Dior ディオール トラベルケース パーソナルクラッチバッグ リモワコラボ ウォレット 2DRCA295YWT アルミニウム ブルー"),
    ("Gucci wallet", "GUCCI M.C.CASE (463) WALLETS A002F2FAGX4"),
    ("Gucci wallet", "GUCCI INT 917 PASSPORT CASE WALLETS 876432FAF9W"),
    ("Gucci wallet", "■美品■グッチ■ロゴ 刻印 財布 マネークリップ シルバー ブランド おしゃれ 紳士 メンズ RCM FD31-4"),
    ("Prada wallet", "PRADA BUSTA CON LAMPO WALLETS 1MB0822DX8"),
    ("Fendi wallet", "FENDI Chain Pouch WALLETS 8M0600B14M"),
    ("Coach wallet", "coach エッセンシャル カード ホルダー ウォレット"),
    ("Saint Laurent wallet", "SAINT LAURENT PORTA CARTE WALLETS 4532760SX0E"),
    ("Saint Laurent wallet", "SAINT LAURENT PORTATESSERE WALLETS 609362BTY0N"),
    ("Bottega Veneta wallet", "BOTTEGA VENETA PORTA CARTE PELLE WALLETS 796324VCPP3"),
])
def test_relecture_19_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("LV Keepall", "LOUIS VUITTON ルイヴィトン モノグラム キーポル 60 ボストンバッグ M41422/SD 中古 KH WST4"),
    ("Sac Céline (autre modèle)", "CELINE トートバックホリゾンタ ルカバー　バイカラー本革　値下げ交渉可"),
    ("Lot portefeuilles LV", "LOUIS VUITTON モノグラム ジャンク　財布 まとめ売り　ルイヴィトン"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON ルイヴィトン CA1006 ポルトフォイユ サラ ダミエ エベヌ 長財布 キャンバス ブラウン レザー 箱/袋付き 【中古品】"),
    ("Chanel wallet", "CHANEL ボーイシャネル カードウォレット ブラック"),
    ("Chanel wallet", "CHANEL シャネル マトラッセ キャビアスキン 三つ折り財布 コンパクトウォレット ブラック 黒 ゴールド金具 ココマーク"),
    ("Dior wallet", "Dior オブリーク カードウォレット出品（ほぼ新品）"),
    ("Gucci wallet", "GUCCI マネークリップ 二つ折り財布 ブラック"),
    ("Gucci wallet", "GUCCI GG CORE WALLETS 876432FAF8A"),
    ("Gucci wallet", "GUCCI グッチ 二つ折り財布 札入れ パスケース"),
    ("Prada wallet", "PRADA PORTAFOGLIO WALLETS 2MM004QHH"),
    ("Fendi wallet", "FENDI ZIP AROUND VIT.GRACE/FF WALLETS 7M0210B139"),
    ("Coach wallet", "極美品✨️ コーチ エッセンシャル ミディアム ウォレット　イエロー"),
    ("Saint Laurent wallet", "SAINT LAURENT PORTAFOGLIO WALLETS 534290BTY0N"),
    ("Bottega Veneta wallet", "BOTTEGA VENETA PORTAFOGLIO WALLETS 676593VCPQ4"),
])
def test_relecture_19_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 20/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Céline wallet", "CELINE SMALL POUCH WITH STRAP WALLETS 10J503D34"),
    ("Fendi wallet", "COACH フクロウ モチーフ 二つ折り財布 名刺入れ　FENDI好きにも新品"),
    ("Prada wallet", "プラダ サフィアーノ パスケース カード IDホルダー 財布 ロゴ 黒色"),
    ("Dior wallet", "【確認用・購入不可】Dior カナージュ 二つ折り財布の傷の画像"),
    ("Dior Saddle vintage Oblique", "DIOR MEN　ディオールオム　Wライダースジャケット　933L420A0385　サドルバックポケット　アーカイブ　コレクションライン　本物　完売"),
    ("LV Speedy", "ルイヴィトン Louis Vuitton エピ ポワニエ ネームタグ ハンドル ストラップ ベルト スピーディ キーポル フランス"),
    ("Céline Triomphe cuir", "美品 セリーヌ トリオンフ リップケース チェーン付きマイクロバッグ"),
    ("Dior Book Tote", "美品 Christian Dior クリスチャン・ディオール ブックトート ミニ フォンバッグ S5555CRIW M928"),
])
def test_relecture_20_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Prada wallet", "レア美品✨️プラダ◇パスケース付きフラップ長財布　シボ革ネイビーゴールド金具"),
    ("Fendi wallet", "FENDI フェンディ ピーカブー 三つ折り ミニウォレット ターコイズブルー"),
    ("Céline wallet", "CELINE セリーヌ ミディアムストラップウォレット バイカラー グレー系"),
    ("Dior wallet", "Dior カロ カナージュ 三つ折り財布 ピンクベージュ"),
    ("Dior Saddle vintage Oblique", "Dior サドルバッグ ショルダーバッグ"),
    ("LV Speedy", "LOUIS VUITTON モノグラム スピーディ30 ハンドバッグ　ボストン"),
    ("Céline Triomphe cuir", "美品● セリーヌ ショルダーバッグ トリオンフ ロゴ ブラウン レザー"),
    ("Dior Book Tote", "ディオール　ブックトートバッグ　DIOR"),
])
def test_relecture_20_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 21/12/2026
@pytest.mark.parametrize("article,titre", [
    ("LV Neverfull", "LOUIS VUITTON(ルイヴィトン)ボネ ネヴァーフル ビーニー ニット帽 グレー カシミア M92566"),
    ("LV Speedy", "ルイ・ヴィトン LOUIS VUITTON その他小物 レディース スピーディ ラウンド付属 ショルダーストラップ カーキ×イエロー"),
    ("Bottega Veneta Cassette", "BOTTEGA VENETA カセット ラウドファスナー"),
    ("Chanel wallet", "CHANEL クラシック キャビア ミニ チェーン カードウォレット クロスバッグ 31番台"),
    ("Gucci wallet", "PAOLO GUCCI パオログッチ 二つ折り財布 ヴィンテージ アンティーク"),
    ("Gucci wallet", "WALLET 2 SET GUCCI BLACK"),
    ("Coach wallet", "良品✨コーチ コーナー ダブルジップリストレットクラッチバッグ 財布 オレンジ系"),
    ("Lot portefeuilles marques", "ズートピア コインバンク ジュディ+ニック+ミニ財布 まとめ売り"),
])
def test_relecture_21_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("LV Neverfull", "LOUIS VUITTON モノグラム ネヴァーフルMM"),
    ("LV Speedy", "D1068 LOUIS VUITTON ルイヴィトン モノグラム スピーディ 35 M41524 ハンドバッグ ショルダー シリアル MB8911"),
    ("Bottega Veneta Cassette", "BOTTEGA VENETA カセット ショルダーバッグ"),
    ("Chanel wallet", "CHANEL フラップ 二つ折り長財布 マトラッセ ラム ターンロック ゴールドカラー金具 店舗受取可"),
    ("Gucci wallet", "オールドグッチ 二つ折り財布 マイクロGG インターロッキングクリップ金具"),
    ("Coach wallet", "COACHコーチミディアム コーナー ジップ ウォレット・シグネチャーキャンバス"),
    ("Lot portefeuilles marques", "COACH コーチ 財布 3点 セット 長財布 二つ折り 花柄 レザー"),
])
def test_relecture_21_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 22/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Céline wallet", "【ayumi様専用】セリーヌ 三つ折り財布 三折財布"),
    ("Fendi wallet", "Hulagirl様専用　FENDI ズッカ柄 長財布 ロングウォレット"),
    ("Dior wallet", "☆あさり☆様専用Christian Dior 長財布 ブラック レザー"),
    ("Gucci wallet", "GUCCI 二つ折り財布　オフィディア ぱぐぱぐ様専用"),
    ("Chloé Paddington vintage", "Chloe クロエ ペンダントトップ  カデナ/南京錠/メタル パディントン   シルバーカラー レディース / 240001232061"),
    ("Céline Triomphe cuir", "セリーヌ CELINE ハンドバッグ トリオンフ 2WAY デニム ブルー ブラウン レディース 【中古】"),
    ("Céline Triomphe cuir", "CELINE トリオンフ スマホショルダーバッグ"),
    ("Gucci wallet", "GUCCI チェーンウォレット ＆ FURLA 2wayバッグ"),
    ("Gucci wallet", "グッチ 財布 ビジネストート 名刺入れ カードウォレット"),
    ("Gucci wallet", "正規品 グッチ 財布＋ショルダーバッグ"),
    ("Dior wallet", "極美品 ディオール フラグメントケース オブリーク 財布 小銭 コイン カード"),
])
def test_relecture_22_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Céline wallet", "CELINE トリオンフ 三つ折り財布 ライトグリーン"),
    ("Chloé Paddington vintage", "Chloe クロエ パディントン ショルダーバッグ レザー ブラウン"),
    ("Céline Triomphe cuir", "CELINE セリーヌ トリオンフ ショルダーバッグ"),
    ("Gucci wallet", "極美品 グッチ ジャンボGG 長財布 コイン 小銭入れ カード 名刺 ブラック"),
    ("Gucci wallet", "GUCCI 二つ折り財布デニム　ショッピングバッグ付"),
    ("Dior wallet", "Dior ディオール　カナージュ　ロータスウォレット　三つ折り財布　保存袋付き"),
])
def test_relecture_22_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 23/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Coach wallet", "♡KYK♡様 専用 COACH　二つ折り　財布　ネイビー"),
    ("Lot portefeuilles marques", "Harry Potter(ハリーポッター) スリザリン カードホルダー 財布 新型/旧型 2 犬 まとめ売り 出品"),
    ("Lot portefeuilles marques", "ルイヴィトン モノグラム カードウォレット フルセット"),
    ("LV portefeuille (wallet)", "カルティエ サルヴァトーレフェラガモ ルイ・ヴィトン 二つ折り財布 トートバッグ スマホケース 3点 レディース 中古"),
    ("Gucci wallet", " グッチ ブルガリ 長財布 二つ折り財布 2点 メンズ 訳あり"),
    ("Coach wallet", "新品　コーチ COACH 定価23,100円 財布 コイン パス IDケース"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ 保存袋 巾着袋 ナップサック 布袋 ブラック 黒 ロゴ"),
])
def test_relecture_23_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Coach wallet", "COACH コーチ 長財布 レオパード ヒョウ柄 ラウンドファスナー ストラップ"),
    ("Lot portefeuilles marques", "まとめ売り 30点 Dior ディオール 財布 長財布 キーケース"),
    ("LV portefeuille (wallet)", "ルイ・ヴィトン モノグラム ポルトフォイユ サラ 長財布【ジャンク品】"),
    ("Gucci wallet", "GUCCI グッチ コインウォレット 二つ折り財布 本革 レザー ブラック 黒 未使用 箱・保存袋付 メンズ レディース"),
    ("Sac Céline (autre modèle)", "CELINE ブラック トートバッグ　セリーヌ　エナメル"),
    ("Sac Céline (autre modèle)", "CELINE セリーヌ ナップサック 巾着 バッグ　Celine"),
])
def test_relecture_23_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 24/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Lot portefeuilles marques", "LACOSTE iPhone 18 Pro Max ケース MagSafe対応 ハードケース カードウォレット セット アイコニック プチピケ PUレザー ボルドー"),
    ("Lot portefeuilles marques", "財布 小銭入れ まとめ売り 16点 現状品 素材MIX 鬼滅 Dakota"),
    ("Gucci wallet", "オールドグッチ金属タグ　バッグ　財布　ファスナー"),
    ("Gucci wallet", "(即時発送/新品) グッチ MagSafe マグセーフ カードウォレット"),
    ("Dior wallet", "ロエベ 長財布　LOEWE ✴︎エルメスDIORフェンディ"),
])
def test_relecture_24_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Lot portefeuilles marques", "miu miu kate spade BURBERRY 財布 まとめ売り"),
    ("Gucci wallet", "グッチ 1955 ホースビット カードウォレット"),
    ("Gucci wallet", "GUCCI GGスプリーム コンパクトウォレット ミニ財布"),
    ("Dior wallet", "Dior オブリーク ジャカード 二つ折り財布"),
])
def test_relecture_24_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 25/12/2026
@pytest.mark.parametrize("article,titre", [
    ("LV Speedy", "ルイヴィトン スピーディー アンクルージョン M65444 キーリング"),
    ("Lady Dior classique", "Christian Dior クリスチャンディオール フォンショルダー LADY DIOR レディディオール カナージュ 水色"),
    ("Lot portefeuilles marques", "【一点物】 バレンシアガ ペーパーミニ レザー 三つ折り 財布 レモンイエロー"),
    ("Dior wallet", "ディオール「DIOR」折財布・小物用保存袋 2枚組 同サイズ (6952) 正規品 付属品 布袋 内袋 巾着袋 ネイビー 15×20cm"),
    ("Dior wallet", "ディオール/クリスチャンディオール DIOR/ChristianDior 携帯電話ケース/スマホカバー レディディオール フォンホルダー レザー 財布"),
    ("Prada wallet", "プラダ PRADA 携帯電話ケース/スマホカバー - レザー 黒 スマートフォンケース 財布"),
    ("Prada wallet", "PRADA プラダチェーンウォレット 長財布. チェーンのみ"),
    ("Bottega Veneta wallet", "BOTTEGA VENETA 財布　カード入れ　名刺入れ"),
    ("Gucci wallet", "GUCCI(グッチ)GGキャンバス 財布 パスポートケース ブラック 252087-F5DIN-1086"),
])
def test_relecture_25_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("LV Speedy", "LOUIS VUITTON ルイヴィトン モノグラム スピーディ40 ボストン"),
    ("Lady Dior classique", "Christian Dior レディディオール カナージュ ハンドバッグ ブラック"),
    ("Lot portefeuilles marques", "【2点まとめ】ルイヴィトン　ジッピー・ウォレット　ゴールド＆シルバー"),
    ("Prada wallet", "プラダ ヴィッテロムーブ 長財布 チェーンウォレット ブルー フラップ"),
    ("Bottega Veneta wallet", "美品 ボッテガヴェネタ イントレチャート 二つ折り財布 小銭入れ コイン カード"),
    ("Gucci wallet", "GUCCI グッチ 二つ折り財布 札入れ パスケース"),
    ("Dior wallet", "Christian Dior カナージュ チェーンウォレット 長財布"),
])
def test_relecture_25_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 26/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Dior Saddle vintage Oblique", "モノグラム サドルバッグ3点セット ディオール風 ショルダーバッグ i"),
    ("Lady Dior classique", "Dior スノードーム グリーン レディディオールバッグモチーフ"),
])
def test_relecture_26_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Dior Saddle vintage Oblique", "【美品】クリスチャンディオール　サドルバッグ ワンショルダーバッグ　トロッター"),
    ("Lady Dior classique", "Christian Dior レディディオール 2way ハンドバッグ エナメル"),
    ("Lady Dior classique", "Dior✨ レディディオール バッグ カナージュ　ブラック　ゴールド　ナイロン"),
])
def test_relecture_26_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 27/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Fendi Mama Baguette vintage", "FENDI マンマ金具 ズッカ柄ブレスレット"),
    ("LV Speedy", "ルイヴィトン アンプラント スピーディー バンドリエール ノワール シボ革 レザー ベルト ショルダー ストラップ のみ レディース - ISItems【USED】【古着】【中古】50169704"),
    ("Sac Céline (autre modèle)", "Account My Name CELINE トートバッグ モカ"),
    ("Sac Céline (autre modèle)", "Account my name is CELINE トートバッグ モカ"),
    ("Chanel wallet", "シャネル 長財布対応 インナー＆チェーン 110cm シャンパンゴールド"),
])
def test_relecture_27_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Fendi Mama Baguette vintage", "FENDI フェンディ マンマバケット ズッカ柄 ショルダーバッグ"),
    ("LV Speedy", "ルイヴィトン モノグラム アンプラント スピーディ バンドリエール25 ショルダーストラップ付き"),
    ("Sac Céline (autre modèle)", "セリーヌ CELINE ヴィンテージ トップハンドル 2WAYバッグ レザー 黒 【77393】"),
    ("Chanel wallet", "CHANEL シャネル キャビアスキン 長財布 ダブル C エンボス ブラック 箱・保証カード付き"),
])
def test_relecture_27_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 28/12/2026
@pytest.mark.parametrize("article,titre", [
    ("Céline Triomphe cuir", "【CELINE】セリーヌ トリオンフ ジュエリートレイ 小物入れ"),
    ("Sac Céline (autre modèle)", "J&C JackyCeline ジャッキーセリーヌ トートバッグ レザー ショルダーバッグ 2WAY カバン 鞄"),
    ("Gucci Jackie vintage", "グッチ GUCCI ショルダーバッグ トートバッグ GGキャンバス シェリーライン ジャッキー まとめ セット 8点 ブランド"),
    ("Prada wallet", "プラダ　財布の紐　ストラップ"),
])
def test_relecture_28_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Céline Triomphe cuir", "【美品】セリーヌ トリオンフチェーン ショルダーバッグ レザー 黒 肩掛け"),
    ("Sac Céline (autre modèle)", "CELINE 2WAY ショルダーバッグ ブラック"),
    ("Gucci Jackie vintage", "GUCCI グッチ ジャッキー レザー ショルダーバッグ 0013734"),
    ("Prada wallet", "PRADA サフィアーノレザー 長財布 パスケース付き レッド"),
])
def test_relecture_28_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 29/12/2026
@pytest.mark.parametrize("article,titre", [
    # sacs d'un vendeur qui ajoute « 財布 » au titre (codes AE073, 955AB…)
    ("Gucci wallet", "グッチ ショルダークロスボディーバッグ GGキャンバス レザー 財布 ブラック AE073"),
    ("Gucci wallet", "グッチ バンブー ショルダーハンドバッグ キャンバス レザー 財布 ブラック AD954"),
    ("Gucci wallet", "グッチ ミニ ボストンハンドバッグ スエード レザー 財布 ピンク ベージュ AE113"),
    ("Gucci wallet", "グッチ シェリーライン トート ハンドバッグ キャンバス レザー 財布 ホワイト AE032"),
    ("Gucci wallet", "グッチ ヴィンテージ バンブー ハンドバッグ スエード レザー 財布 ブラック AE067"),
    ("Gucci wallet", "グッチ ショルダーバッグ GGキャンバス レザー 財布 ブラック AE074"),
    ("Chanel wallet", "シャネル ニュウ トラベル ライン ショルダートートバッグ ナイロン レザー 財布 ブラック AD276"),
    ("Chanel wallet", "シャネル ラムスキン マトラッセ チェーン ウエストボディーバッグ 財布 ブラック 599AB"),
    ("Dior wallet", "ディオール トロッター ボストンハンドバッグ キャンバス レザー 財布 ネイビーブルー 441AC"),
    ("Dior wallet", "ディオール ヴィンテージ 巾着型 バックパック 財布 レザー レッド AA541"),
    ("Prada wallet", "プラダ ナイロン レザー バックパック 財布 ブラック AE042"),
    ("Saint Laurent wallet", "イヴサンローラン 財布 ショルダーバッグ ピーブイシー レザー ブラック ブラウン AD681"),
    ("Fendi wallet", "フェンディ ズッカ柄 ショルダートートバッグ キャンバス レザー 財布 ベージュ AD952"),
    # dustbag LV seul, annonce réservée, ceinture et étui de téléphone Jackie
    ("LV portefeuille (wallet)", "LOUIS VUITTON 財布 保存袋 ヴィトン 布袋"),
    ("Céline wallet", "リコピンさん専用、CELINE トリオンフ ラージ ジップウォレット"),
    ("Gucci Jackie vintage", "極美品 GUCCI グッチ ジャッキー レザーベルト ピストン 黒 758543"),
    ("Gucci Jackie vintage", "グッチ ジャッキー ショルダー Mobile 携帯 ケース バッグ レザー ブラック AC533"),
])
def test_relecture_29_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    # vrais portefeuilles du même vendeur et d'autres : toujours gardés
    ("Chanel wallet", "シャネル CC ロゴ レザー 長財布 ブラック 604AB"),
    ("Dior wallet", "ディオール トロッター 二つ折り財布 財布 キャンバス レザー グレー 017AC"),
    ("Saint Laurent wallet", "サンローラン ヴィンテージ 三つ折り財布 財布 レザー ブラック 452AB"),
    ("Gucci wallet", "GUCCI GGマーモント チェーンウォレット長財布 レザー ベージュ 497985"),
    ("Prada wallet", "PRADA 長財布 ラウンドファスナー サフィアーノ ブルー レザー 財布"),
    ("LV portefeuille (wallet)", "【1円スタート/未使用】LOUIS VUITTON ルイヴィトン ジッピーウォレット N83304 コンビレザー 箱 保存袋 領収証付 長財布"),
    ("Céline wallet", "CELINE セリーヌ ミディアム ストラップウォレット 二つ折り財布"),
    ("Gucci Jackie vintage", "グッチ ジャッキー ショルダートートバッグ GGキャンバス レザー 0021074 ブラック AE710"),
])
def test_relecture_29_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 30/12/2026
@pytest.mark.parametrize("article,titre", [
    # sacs Chloé du vendeur qui ajoute « 財布 » au titre (codes AB793, AD377…)
    ("Chloé wallet", "クロエ パディントン レザー ショルダーハンドバッグ 財布 ホワイト AB793"),
    ("Chloé wallet", "クロエ ショルダークロスボディーバッグ 財布 レザー ブラック AD377"),
    ("Chloé wallet", "クロエ エテル 2Way ショルダー クロスボディ ハンドバッグ 財布 レザー ゴールド AC761"),
    ("Chloé wallet", "クロエ エルシー チェーン ショルダークロスボディーバッグ 財布 レザー ピンク 687AB"),
    ("Chloé wallet", "クロエ リトルホース ショルダー ウエストボディーバッグ レザー 財布 レッド AE127"),
    # lot multi-marques, sac Mamma Baguette, porte-monnaie LV
    ("Fendi wallet", "FURLA フルラ FENDI フェンディ JIMMY CHOO 他 財布 8点"),
    ("Fendi wallet", "【良品】FENDI フェンディ ショルダーバッグ ショルダーウォレット マンマバケット ズッカ キャンバス レザー ブラウン"),
    ("LV portefeuille (wallet)", "ルイヴィトン モノグラム コインケース 財布"),
    # annonces réservées à un acheteur
    ("Chanel wallet", "みかどん様ご専用　シャネル マトラッセ スモールウォレット キャビアスキン"),
    ("Coach wallet", "【けけ様】専用COACH 長財布 シグネチャー ブ"),
    # ceintures, porte-cartes, autre marque, housse à costume
    ("Dior Saddle vintage Oblique", "Christian Dior サドルベルト ブラック"),
    ("Gucci Dionysus toile GG", "GUCCI グッチ ディオニュソス チェーンウォレット カードケース GG"),
    ("Sac Céline (autre modèle)", "キャセリーヌ、スカジャンバッグ、石川さとみ"),
    ("Sac Céline (autre modèle)", "希少・正規品CELINE 馬車金具 ダブルバックル レザーベルト ボルドー 80"),
    ("Prada Tessuto vintage nylon", "PRADA プラダ テスートナイロン ガーメントバッグ ガーメントケース スーツカバー ブラック系 GB7468"),
])
def test_relecture_30_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Chloé wallet", "Chloé パディントン ブラック レザー 長財布 A604"),
    ("Chloé wallet", "【Chloe】クロエ 箱・保存袋付き リリィ 長財布 レザー リボン金具 ラウンドファスナー"),
    ("Fendi wallet", "【美品】フェンディ　マンマバケット　 長財布　エンボス　シルバー"),
    ("Fendi wallet", "FENDI フェンディ ズッカ柄 マンマバケット　折り財布 キャンバス FF金具"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON ジッピーウォレット"),
    ("Chanel wallet", "シャネル マトラッセ スモールウォレット キャビアスキン 専用箱付き"),
    ("Dior Saddle vintage Oblique", "Dior オブリーク サドルバッグ ショルダーバッグ"),
    ("Gucci Dionysus toile GG", "GUCCI グッチ ディオニュソス GGスプリーム ショルダーバッグ"),
    ("Sac Céline (autre modèle)", "CELINE 16 セーズ スモール ショルダーバッグ"),
    ("Prada Tessuto vintage nylon", "PRADA プラダ テスートナイロン トートバッグ 三角ロゴ グリーン"),
])
def test_relecture_30_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- relecture du 01/01/2027
@pytest.mark.parametrize("article,titre", [
    # dustbags LV vendus seuls
    ("LV portefeuille (wallet)", "ルイヴィトン 保存袋 布袋 財布・小物用"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON ルイヴィトン 保存袋 キャメル 財布 ブラウン 茶色"),
    # goodies Sanrio (pas un lot de marques)
    ("Lot portefeuilles marques", "【未使用★早い者勝ち】サンリオ 財布 5点セット まとめ売り 19000円相当"),
])
def test_relecture_01_01_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("LV portefeuille (wallet)", "（ほぼ極美品）LOUIS VUITTON ルイヴィトン ダミエ アズール ジッピーウォレット 長財布　メンズ　レディース　ラウンドファスナー"),
    ("LV portefeuille (wallet)", "【1円スタート/未使用】LOUIS VUITTON ルイヴィトン ジッピーウォレット N83304 コンビレザー 箱 保存袋 領収証付 長財布"),
    ("Lot portefeuilles marques", "COACH コーチ 財布 3点 セット 長財布 二つ折り 花柄 レザー まとめ"),
    ("Lot portefeuilles marques", "財布　バッグ まとめ売り PaulSmith BURBERRY等 ブランド品含む"),
])
def test_relecture_01_01_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- rapport du 31/12/2026 (relu le 01/01/2027)
@pytest.mark.parametrize("article,titre", [
    ("Chloé Paddington vintage", "Chloé キーケース パディントン ブラック"),
    ("LV portefeuille (wallet)", "LOUIS VUITTON ルイヴィトン モノグラム コインケース ミニ財布"),
    ("LV portefeuille (wallet)", "Louis Vuitton マルチカラー ホワイト　コインケース　ミニ財布"),
    ("Chanel wallet", "CHANEL ショップ袋　二つ折り財布サイズ"),
    ("Dior wallet", "【未開封新品】ディオール レザー風 ウォレット型 L字ファスナー ピンクベージュ"),
    ("Lot portefeuilles marques", "バインダー財布 // 財布・バインダーまとめ"),
])
def test_relecture_31_12_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Chloé Paddington vintage", "Chloe クロエ パディントン ブラック ハンドバッグ レディース ブランド"),
    ("LV portefeuille (wallet)", "【リペア用】ルイヴィトン アンプラント 長財布 コインケース付き 白"),
    ("Chanel wallet", "シャネル CHANEL クラシック ロング ジップウォレット AP0242 ブラック ゴールド金具 キャビア レディース 長財布"),
    ("Dior wallet", "Christian Dior ディオール サドル 三つ折り 財布 ロゴ"),
    ("Lot portefeuilles marques", "FURLA フルラ など 財布 2点セット ピンク ブラウン レザー まとめ売り"),
])
def test_relecture_31_12_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)


# ------------------------------------------------- rapport du 02/01/2027
@pytest.mark.parametrize("article,titre", [
    ("Bottega Veneta Cassette", "BOTTEGA VENETA(ボッテガヴェネタ) 名刺入れ美品  カセット グレー 編み込み レザー"),
    ("Dior wallet", "DIOR 箱　財布"),
    ("Saint Laurent wallet", "カルティエ 保存袋 冊子 FURLA 財布 YSL 本体のみ 遺品整理"),
    ("Bottega Veneta wallet", "財布にも♪大容量★BOTTEGA VENETAクラッチバッグ　グレー"),
    ("Gucci wallet", "【専用】GUCCI ★ 二つ折り財布"),
    ("Céline wallet", "セリーヌ トリオンフ トリオンフ キャンバス カード ホルダー 財布 タン 10B702CLY"),
    ("Céline wallet", "セリーヌ トリオンフ キャンバス ラムスキン リムーバブル カードホルダー コインパース 財布 タン"),
    ("Lot portefeuilles marques", "【まとめ割】 鈴本美愉　Muleau ムル　ミニ財布"),
])
def test_relecture_02_01_rejette(article, titre):
    assert not correspond(ARTICLES[article], L(titre, price=60000), EXCL)


@pytest.mark.parametrize("article,titre", [
    ("Bottega Veneta Cassette", "1円 BOTTEGA VENETA ボッテガヴェネタ レザー パデッド カセット クロスボディ ショルダーバッグ レディース ライトパープル系 BX1798"),
    ("Dior wallet", "【未使用】Christian Dior トロッター 折り財布 希少品"),
    ("Dior wallet", "新品未使用　タグ付　Christian Dior 長財布 カナージュ ゴールド"),
    ("Saint Laurent wallet", "箱付き サンローラン 三つ折り財布 黒 カサンドラ コンパクト レザー YSL"),
    ("Bottega Veneta wallet", "【美品・箱袋付】ボッテガヴェネタ イントレチャート 二つ折り財布 ボルドー"),
    ("Gucci wallet", "GUCCI グッチ GGキャンバス 二つ折り財布 ロゴプレート 箱付き"),
    ("Céline wallet", "CELINE コイン入れ付きコンパクトウォレット トリオンフ"),
    ("Lot portefeuilles marques", "ニナリッチ まとめ売り 4点 バニティバッグ 長財布 二つ折り財布 ジラフ柄 赤"),
])
def test_relecture_02_01_garde(article, titre):
    assert correspond(ARTICLES[article], L(titre, price=60000), EXCL)
