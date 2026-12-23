# -*- coding: utf-8 -*-
"""Generate the Koon Wing Product site in two languages.

English pages sit at the root; Chinese pages sit under zh/.
Every string is defined once as an (en, zh) pair — there is no page that
carries content in one language and headings in the other.
"""
import json, os, io

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = json.load(open(os.path.join(SITE, "assets", "manifest.json")))

LANG = "en"          # flipped by the render loop at the bottom


def lifes(key):
    """Retouched lifestyle photographs of a format (home page, partnership, about and contact use these)."""
    return [e for e in MAN[key] if e["kind"] == "life"]


def packs(key):
    """White-background packshots of a format."""
    return [e for e in MAN[key] if e["kind"] == "pack"]


def showcase_photos(key):
    """Showcase page: lifestyle photographs, plus the product's own hero image where one is allowed."""
    return [e for e in MAN[key] if e["kind"] in ("life", "hero")]


def product_photos(key):
    """Products page: white-background packshots first; lifestyle photographs only when no packshot exists."""
    return (packs(key) or lifes(key))[:3]


def t(en, zh):
    """Pick the string for the language being rendered."""
    return en if LANG == "en" else zh


def o(en, zh):
    """The *other* language — used for the small secondary line under a heading."""
    return zh if LANG == "en" else en


def A():
    """Prefix for assets: Chinese pages live one directory down."""
    return "" if LANG == "en" else "../"


# ── product series ─────────────────────────────────────────────────────────
# Series follow the product photographs supplied by the client: retouched "Edited" set + white-background
# packshots (current products) and the retouched older products (pet tags, emoji keychains ...).
# Every series listed here has at least one lifestyle photo in assets/manifest.json.
SERIES = [
    dict(key="keychain", group="badges",
         en=dict(name="Acrylic Keychains",
                 blurb="Clear acrylic charms with full-colour artwork printed through. Suits "
                       "illustration-led brands, artist series and event merchandise where colour "
                       "matters more than metal.",
                 build="Cast acrylic charm · full-colour print · metal split ring and chain",
                 options="Split ring, lobster clasp or ball chain · single charm or matched sets · printed backer card",
                 tags=["Acrylic", "Full colour", "Sets"]),
         zh=dict(name="亞加力匙扣",
                 blurb="透明亞加力配全彩內印圖案。適合以插畫為主的品牌、藝術家系列及活動紀念品——"
                       "重點在色彩表現，而非金屬質感。",
                 build="鑄造亞加力吊飾 · 全彩印刷 · 金屬圈扣及鏈條",
                 options="圈扣、龍蝦扣或珠鏈 · 單件或成套 · 可配印刷卡紙",
                 tags=["亞加力", "全彩", "成套"])),
    dict(key="leather-keychain", group="badges",
         en=dict(name="Leather Keychains & Straps",
                 blurb="Leather loop straps with a metal clasp or brass hook, and paw-shaped leather tags on a "
                       "key ring. A tactile everyday-carry format for brand and gifting programmes.",
                 build="Leather strap or tag · metal key ring, lobster clasp or hook · wrapped or stitched detail",
                 options="Leather colour choice · debossed or hot-stamped marking · hardware finish",
                 tags=["Leather", "Strap", "Everyday carry"]),
         zh=dict(name="皮革匙扣及掛繩",
                 blurb="皮革掛繩配金屬扣或黃銅掛鉤，另有爪印形皮革吊牌配匙圈。"
                       "質感貼身，適合品牌日常贈禮計劃。",
                 build="皮革掛繩或吊牌 · 金屬匙圈、龍蝦扣或掛鉤 · 繞線或縫線細節",
                 options="可選皮革顏色 · 壓印或燙印標記 · 五金表面處理",
                 tags=["皮革", "掛繩", "隨身"])),
    dict(key="tag-keychain", group="badges",
         en=dict(name="Engraved Tag Keychains",
                 blurb="A metal dog-tag and wood-and-leather tags on key rings, each carrying engraved lettering. "
                       "A plain, legible surface for a name or logo.",
                 build="Metal or wood tag · leather strap · split ring · engraved lettering",
                 options="Laser or machine engraving · tag shape and size · individual boxing",
                 tags=["Engraved", "Metal", "Wood"]),
         zh=dict(name="刻字吊牌匙扣",
                 blurb="金屬狗牌及木質皮革吊牌配匙圈，牌面刻有文字。表面平整清晰，適合刻上名稱或標誌。",
                 build="金屬或木質牌身 · 皮革掛帶 · 匙圈 · 刻字",
                 options="鐳射或機械刻字 · 牌形及尺寸 · 獨立盒裝",
                 tags=["刻字", "金屬", "木質"])),
    dict(key="lapel-pin", group="badges",
         en=dict(name="Enamel Lapel Pins",
                 blurb="Pins finished in coloured enamel with a gold-tone edge, shown here as a matched pair of "
                       "butterflies. Small, giftable and instantly recognisable on a jacket.",
                 build="Metal base · coloured enamel fill · gold-tone plated edge",
                 options="Butterfly clutch, magnetic back, rubber back or safety pin · individual boxing · custom shape",
                 tags=["Enamel", "Plated", "Pair"]),
         zh=dict(name="琺瑯襟章",
                 blurb="彩色琺瑯配金色邊緣的襟章，圖中為一對蝴蝶造型。體積小、方便贈送，別在外套上辨識度高。",
                 build="金屬底材 · 彩色琺瑯填色 · 金色電鍍邊緣",
                 options="蝴蝶扣、磁扣、膠扣或安全針 · 獨立盒裝 · 可訂製形狀",
                 tags=["琺瑯", "電鍍", "成對"])),
    dict(key="leather-bracelet", group="badges",
         en=dict(name="Leather Bracelets",
                 blurb="Braided and flat leather bracelets with metal clasps and a metal plate, in black and brown. "
                       "A wearable gift for brand and event programmes.",
                 build="Braided or flat leather band · metal clasp · optional metal plate",
                 options="Leather colour · plate engraving · clasp finish · individual pouch",
                 tags=["Leather", "Braided", "Clasp"]),
         zh=dict(name="皮革手鏈",
                 blurb="編織及平面皮革手鏈，配金屬扣及金屬牌，有黑色及棕色。適合品牌與活動計劃的可配戴禮品。",
                 build="編織或平面皮革帶 · 金屬扣 · 可加金屬牌",
                 options="皮革顏色 · 金屬牌刻字 · 扣具表面處理 · 獨立布袋",
                 tags=["皮革", "編織", "金屬扣"])),
    dict(key="bottle-opener", group="bar",
         en=dict(name="Bottle Openers",
                 blurb="Wood-handled openers, a stag-antler opener, a flat bar blade and a stand-mounted opener — "
                       "the kind of object that stays on a counter rather than in a drawer.",
                 build="Wood handle or metal body · metal opener head",
                 options="Branded badge or engraved handle · kraft, wood or rigid gift box",
                 tags=["Wood", "Metal", "Bar"]),
         zh=dict(name="開瓶器",
                 blurb="木柄開瓶器、鹿角造型開瓶器、扁身吧檯開瓶器及座式開瓶器——"
                       "屬於會留在檯面、而不是收進抽屜的那種物件。",
                 build="木柄或金屬主體 · 金屬開瓶頭",
                 options="品牌徽章或手柄刻字 · 牛皮紙盒、木盒或硬盒",
                 tags=["木材", "金屬", "吧檯"])),
    dict(key="coaster-wood", group="bar",
         en=dict(name="Wood Coasters",
                 blurb="Round coasters in a dark wood finish, and natural wood-slice coasters with the bark left on "
                       "the edge. Suited to cafés, tea rooms and gift sets.",
                 build="Wood body · round shape · natural or dark finish",
                 options="Engraved or printed logo · single or set · printed outer carton",
                 tags=["Wood", "Round", "Natural"]),
         zh=dict(name="木杯墊",
                 blurb="深色木紋圓形杯墊，以及保留樹皮邊緣的天然原木片杯墊。適合咖啡店、茶室及禮盒。",
                 build="木質主體 · 圓形 · 天然或深色表面",
                 options="刻字或印刷標誌 · 單件或成套 · 可印外盒",
                 tags=["木材", "圓形", "天然"])),
    dict(key="coaster-leather", group="bar",
         en=dict(name="Leather Coasters",
                 blurb="Square coasters in smooth leather and round coasters embossed with a mandala pattern, in "
                       "black, olive, tan and rose.",
                 build="Leather face · plain or embossed · square or round",
                 options="Embossed or hot-stamped logo · colour choice · boxed sets of four",
                 tags=["Leather", "Embossed", "Sets"]),
         zh=dict(name="皮革杯墊",
                 blurb="光面皮革方形杯墊，以及壓有曼陀羅圖案的圓形杯墊，顏色有黑、橄欖綠、棕及粉紅。",
                 build="皮革面層 · 光面或壓花 · 方形或圓形",
                 options="壓印或燙印標誌 · 顏色選擇 · 四件禮盒裝",
                 tags=["皮革", "壓花", "成套"])),
    dict(key="coaster-printed", group="bar",
         en=dict(name="Printed Round Coasters",
                 blurb="Round coasters with full-colour printed artwork: illustrated puppy designs and "
                       "mandala-style patterns. Artwork is printed to your own design.",
                 build="Full-colour printed face · round shape · set of mixed designs",
                 options="Custom artwork · diameter options · single or boxed set",
                 tags=["Full colour", "Round", "Sets"]),
         zh=dict(name="印花圓形杯墊",
                 blurb="全彩印刷圓形杯墊，圖案有插畫小狗及曼陀羅式花紋。圖案可按您的設計印製。",
                 build="全彩印刷面層 · 圓形 · 可混合多款圖案",
                 options="可訂製圖稿 · 直徑選擇 · 單件或禮盒成套",
                 tags=["全彩", "圓形", "成套"])),
    dict(key="pen", group="desk",
         en=dict(name="Pens & Gift Boxes",
                 blurb="Metal-barrel pens presented in paper gift boxes, and a wooden pen packed with a metal "
                       "bookmark in a presentation case.",
                 build="Metal or wood barrel · gift box with fitted insert",
                 options="Laser engraving or pad printing · box style · matched notebook sets",
                 tags=["Metal", "Boxed", "Engraved"]),
         zh=dict(name="原子筆及禮盒",
                 blurb="金屬筆桿原子筆配紙質禮盒，另有木質筆桿與金屬書籤同盒的展示套裝。",
                 build="金屬或木質筆桿 · 附內托禮盒",
                 options="鐳射刻字或移印 · 禮盒款式 · 可配套筆記本",
                 tags=["金屬", "盒裝", "刻字"])),
    dict(key="notebook-set", group="desk",
         en=dict(name="Notebook & Pen Gift Sets",
                 blurb="A notebook packed with a matching pen in a rigid box: a grey flap-cover set, and a cork-cover "
                       "set in a kraft box.",
                 build="Notebook with fabric, leather-look or cork cover · matching pen · rigid or kraft box",
                 options="Cover material and colour · debossed or printed logo · box style",
                 tags=["Notebook", "Boxed", "Set"]),
         zh=dict(name="筆記本及筆禮盒套裝",
                 blurb="筆記本配同款原子筆裝入硬盒：灰色翻蓋款一套，以及牛皮紙盒裝的軟木封面款一套。",
                 build="布面、仿皮或軟木封面筆記本 · 配套原子筆 · 硬盒或牛皮紙盒",
                 options="封面物料及顏色 · 壓印或印刷標誌 · 盒款",
                 tags=["筆記本", "盒裝", "套裝"])),
    dict(key="pen-holder", group="desk",
         en=dict(name="Pen Holders",
                 blurb="Desk pen holders in stained wood and in stitched leather, in tan and brown.",
                 build="Wood box form or stitched leather cylinder",
                 options="Engraved or debossed logo · colour and finish choice · individual boxing",
                 tags=["Wood", "Leather", "Desk"]),
         zh=dict(name="筆筒",
                 blurb="染色木質筆筒及車線皮革筆筒，皮革款有淺棕及深棕兩色。",
                 build="木質方形筒身或車線皮革圓筒",
                 options="刻字或壓印標誌 · 顏色及表面選擇 · 獨立盒裝",
                 tags=["木材", "皮革", "桌上"])),
    dict(key="namecard-stand", group="desk",
         en=dict(name="Desk Name-Card Stands",
                 blurb="Brass-tone metal stands with engraved lettering on the face, for reception desks, offices "
                       "and hospitality counters.",
                 build="Brass-tone metal plate · dark base · engraved lettering",
                 options="Engraved name or logo · plate size · finish",
                 tags=["Metal", "Engraved", "Desk"]),
         zh=dict(name="桌面名片座",
                 blurb="金色金屬名片座，面板刻有文字，適用於接待處、辦公室及款待業櫃檯。",
                 build="金色金屬面板 · 深色底座 · 刻字",
                 options="刻上名稱或標誌 · 面板尺寸 · 表面處理",
                 tags=["金屬", "刻字", "桌上"])),
    dict(key="phone-stand", group="desk",
         en=dict(name="Phone Stands",
                 blurb="Stands for phones in wood, brushed metal and moulded forms, including a cat-shaped pair and "
                       "a small armchair design.",
                 build="Wood, metal or moulded body · angled rest · non-slip contact points",
                 options="Engraved or printed logo · colour and finish · individual boxing",
                 tags=["Wood", "Metal", "Desk"]),
         zh=dict(name="手機座",
                 blurb="木質、拉絲金屬及模製造型的手機座，包括貓咪造型一對及小型扶手椅造型。",
                 build="木質、金屬或模製主體 · 傾斜承托位",
                 options="刻字或印刷標誌 · 顏色及表面 · 獨立盒裝",
                 tags=["木材", "金屬", "桌上"])),
    dict(key="tissue-box", group="desk",
         en=dict(name="Tissue Boxes",
                 blurb="Soft leather tissue pouches and wood-and-black tissue boxes, one with a slot for a "
                       "remote control.",
                 build="Leather pouch, or wood-veneer and black body · opening on top",
                 options="Debossed or engraved logo · colour choice · individual boxing",
                 tags=["Leather", "Wood", "Home"]),
         zh=dict(name="紙巾盒",
                 blurb="柔軟皮革紙巾袋，以及木紋配黑色的紙巾盒，其中一款設有遙控器收納位。",
                 build="皮革袋身，或木紋飾面配黑色主體 · 頂部開口",
                 options="壓印或刻字標誌 · 顏色選擇 · 獨立盒裝",
                 tags=["皮革", "木材", "家居"])),
    dict(key="lighter", group="desk",
         en=dict(name="Metal Lighters",
                 blurb="Metal lighters in aged-silver, nickel and copper-tone finishes, shown as a set of three.",
                 build="Metal case · aged or plain finish · hinged lid",
                 options="Engraved or printed logo on the case · finish choice · gift box",
                 tags=["Metal", "Aged finish", "Boxed"]),
         zh=dict(name="金屬打火機",
                 blurb="金屬打火機，表面有仿舊銀色、鎳色及銅色處理，圖中為一組三款。",
                 build="金屬機身 · 仿舊或光面表面 · 翻蓋",
                 options="機身刻字或印刷標誌 · 表面選擇 · 禮盒",
                 tags=["金屬", "仿舊", "盒裝"])),
    dict(key="tie-clip", group="desk",
         en=dict(name="Tie Clips",
                 blurb="Metal tie clips for executive gifting, long-service awards and hospitality uniforms: "
                       "a black-inlay bar and a clip with a black stone setting.",
                 build="Metal body · polished finish · black inlay",
                 options="Laser or diamond-drag engraving · enamel inlay · velvet-lined presentation box",
                 tags=["Metal", "Inlay", "Boxed"]),
         zh=dict(name="領帶夾",
                 blurb="金屬領帶夾，適用於高層贈禮、長期服務獎項及款待業制服，圖中有黑色鑲嵌的長條款及鑲黑色石的夾款。",
                 build="金屬主體 · 拋光表面 · 黑色鑲嵌",
                 options="鐳射或鑽石刻字 · 琺瑯鑲嵌 · 絨面禮盒",
                 tags=["金屬", "鑲嵌", "盒裝"])),
    dict(key="glasses-case", group="desk",
         en=dict(name="Glasses Cases",
                 blurb="Hard-shell, folding and soft pouch cases for spectacles, in velvet-finish fabric and leather. "
                       "A practical gift with room for the brand on the outer surface.",
                 build="Hard shell, folding frame or soft pouch · velvet-finish fabric or leather · soft lining",
                 options="Debossed, embossed or foil-stamped branding · colour options · individual boxing",
                 tags=["Hard shell", "Folding", "Pouch"]),
         zh=dict(name="眼鏡盒",
                 blurb="硬殼、摺疊及軟袋款眼鏡盒，物料有絨面布及皮革。外層可承載品牌標識，兼具實用與禮品價值。",
                 build="硬殼、摺疊結構或軟袋 · 絨面布或皮革 · 柔軟內襯",
                 options="壓印、凸印或燙印品牌標識 · 多種顏色 · 獨立盒裝",
                 tags=["硬殼", "摺疊", "軟袋"])),
    dict(key="card-holder", group="desk",
         en=dict(name="Card Holders",
                 blurb="Slim metal cases with a slide-out mechanism, a hinged case in a textured finish, and "
                       "leather card sleeves with a name-card window. A quiet everyday accessory.",
                 build="Metal case or leather sleeve · card slots · optional lining",
                 options="Debossed or engraved branding · colour options · gift box or pouch",
                 tags=["Metal", "Leather", "Slim"]),
         zh=dict(name="卡片套",
                 blurb="輕薄金屬卡片盒（附推出機關）、紋理表面翻蓋盒，以及設有名片窗的皮革卡套，是日常隨身的低調配件。",
                 build="金屬盒或皮革套 · 卡位設計 · 可選內襯",
                 options="壓印或刻字品牌標識 · 多種顏色 · 禮盒或布袋包裝",
                 tags=["金屬", "皮革", "輕薄"])),
    dict(key="leather-folio", group="desk",
         en=dict(name="Leather Folio Covers",
                 blurb="A leather folio cover in brown with a soft interior, shown closed and open. Suited to "
                       "notebooks and documents.",
                 build="Leather outer · soft interior panels · stitched edge",
                 options="Debossed or hot-stamped branding · colour options · gift box",
                 tags=["Leather", "Folio", "Stitched"]),
         zh=dict(name="皮革證件夾套",
                 blurb="棕色皮革夾套，內裡柔軟，圖中為合上及打開兩種狀態，適合配合筆記本及文件使用。",
                 build="皮革外層 · 柔軟內裡 · 車線邊緣",
                 options="壓印或燙印品牌標識 · 多種顏色 · 禮盒包裝",
                 tags=["皮革", "夾套", "車線"])),
    dict(key="luggage-tag", group="desk",
         en=dict(name="Luggage Tags",
                 blurb="Leather tags in three colours on steel loops, square leather tags with a buckle strap, a "
                       "cork tag and a printed travel card, each with space for name and contact details.",
                 build="Leather, cork or printed card body · steel loop or strap · name panel",
                 options="Debossed, engraved or printed branding · colour options · individual pouch",
                 tags=["Leather", "Cork", "Travel"]),
         zh=dict(name="行李牌",
                 blurb="三色皮革行李牌配鋼環、附扣帶的方形皮革行李牌、軟木行李牌及印刷旅行卡牌，"
                       "均設有姓名及聯絡資料位置。",
                 build="皮革、軟木或印刷卡紙牌身 · 鋼環或皮帶 · 姓名資料位",
                 options="壓印、刻字或印刷品牌標識 · 多種顏色 · 獨立布袋",
                 tags=["皮革", "軟木", "旅遊"])),
    dict(key="pet-tag", group="badges",
         en=dict(name="Pet ID Tags",
                 blurb="Bone-shaped, paw-print and cat-shaped tags in enamel colours and brushed metal, some set with "
                       "small stones. A compact, practical format for pet-product brands, shelters and retailers.",
                 build="Metal tag · enamel colour fill or brushed face · optional stone setting · split ring",
                 options="Tag shape and size · colour fill · engraved details · backing card",
                 tags=["Metal", "Enamel", "Pets"]),
         zh=dict(name="寵物牌",
                 blurb="骨頭形、爪印形及貓咪造型的寵物牌，表面為琺瑯顏色或拉絲金屬，部分鑲有小水鑽。"
                       "體積小巧實用，適合寵物用品品牌、動物之家及零售商。",
                 build="金屬牌身 · 琺瑯填色或拉絲表面 · 可鑲水鑽 · 匙圈",
                 options="牌形及尺寸 · 填色 · 刻字 · 底卡包裝",
                 tags=["金屬", "琺瑯", "寵物"])),
    dict(key="emoji-keychain", group="badges",
         en=dict(name="Emoji Keychains",
                 blurb="Round and shaped keychains with a glossy emoji face — tongue-out, grin, kiss, devil and angry — "
                       "set in a metal rim.",
                 build="Metal rim · glossy printed face · split ring",
                 options="Face artwork · shape and size · backing card",
                 tags=["Emoji", "Glossy", "Metal rim"]),
         zh=dict(name="表情匙扣",
                 blurb="圓形及造型匙扣，面層為光亮表情圖案，包括吐舌、笑臉、飛吻、惡魔及生氣款，外圍為金屬邊框。",
                 build="金屬邊框 · 光亮印刷面層 · 匙圈",
                 options="表情圖稿 · 形狀及尺寸 · 底卡包裝",
                 tags=["表情", "光亮", "金屬邊"])),
    dict(key="maple-keychain", group="badges",
         en=dict(name="Maple Leaf Keychains",
                 blurb="A silver-tone maple-leaf keychain with fine line detail for the leaf veins.",
                 build="Metal body · fine line detail · split ring",
                 options="Finish and colour fill · size · backing card",
                 tags=["Metal", "Leaf", "Keychain"]),
         zh=dict(name="楓葉匙扣",
                 blurb="銀色調楓葉造型匙扣，葉脈以細線刻畫。",
                 build="金屬主體 · 細線葉脈 · 匙圈",
                 options="表面處理及填色 · 尺寸 · 底卡包裝",
                 tags=["金屬", "楓葉", "匙扣"])),
    dict(key="flipflop-keychain", group="badges",
         en=dict(name="Flip-Flop Keychains",
                 blurb="Small flip-flop shapes in orange, red-and-white stripe, blue stripe and pink floral, "
                       "each on a split ring.",
                 build="Moulded flip-flop shape · printed or coloured straps · split ring",
                 options="Colour and pattern · size · individual packing",
                 tags=["Flip-flop", "Colourful", "Keychain"]),
         zh=dict(name="人字拖匙扣",
                 blurb="細小人字拖造型，款式有橙色、紅白條紋、藍色條紋及粉紅花紋，每件配匙圈。",
                 build="模製人字拖造型 · 印色或配色拖帶 · 匙圈",
                 options="顏色及圖案 · 尺寸 · 獨立包裝",
                 tags=["人字拖", "多彩", "匙扣"])),
    dict(key="rubber-heart", group="badges",
         en=dict(name="Soft Rubber Heart Tags",
                 blurb="A black soft-rubber tag with raised, multi-colour hearts and a hanging hole at the top.",
                 build="Moulded soft rubber · multi-colour raised relief · hanging hole",
                 options="Relief artwork · colour choice · size",
                 tags=["Soft rubber", "Relief", "Hearts"]),
         zh=dict(name="橡膠心形掛牌",
                 blurb="黑色軟橡膠掛牌，面上有凸起的多色心形圖案，頂部設掛孔。",
                 build="模製軟橡膠 · 多色凸起浮雕 · 掛孔",
                 options="浮雕圖稿 · 顏色選擇 · 尺寸",
                 tags=["軟橡膠", "浮雕", "心形"])),
    dict(key="tumbler", group="bar",
         en=dict(name="Tumblers with Relief Sleeves",
                 blurb="A lidded tumbler wrapped in a raised, multi-colour relief sleeve — here a green tumbler "
                       "with a railway scene.",
                 build="Tumbler body with lid · embossed relief sleeve · multi-colour fill",
                 options="Sleeve artwork · tumbler colour · size",
                 tags=["Tumbler", "Relief", "Drinkware"]),
         zh=dict(name="浮雕杯套保溫杯",
                 blurb="附蓋保溫杯，杯身包覆凸起的多色浮雕杯套，圖中為綠色杯身配鐵路場景。",
                 build="附蓋杯身 · 浮雕杯套 · 多色填色",
                 options="杯套圖稿 · 杯身顏色 · 容量尺寸",
                 tags=["保溫杯", "浮雕", "飲具"])),
    dict(key="photo-frame", group="desk",
         en=dict(name="Relief Photo Frames",
                 blurb="A photo frame with a raised underwater scene of fish, jellyfish and sea creatures in bright colours.",
                 build="Moulded frame · multi-colour raised relief · photo window",
                 options="Relief artwork · frame size · colour choice",
                 tags=["Frame", "Relief", "Colourful"]),
         zh=dict(name="浮雕相框",
                 blurb="相框以凸起的水底世界為圖案，有魚、水母及各種海洋生物，色彩鮮明。",
                 build="模製相框 · 多色凸起浮雕 · 相片窗口",
                 options="浮雕圖稿 · 相框尺寸 · 顏色選擇",
                 tags=["相框", "浮雕", "多彩"])),
]
BY_KEY = {s["key"]: s for s in SERIES}


# ── two-layer filter: kind (種類) × material (材質) ───────────────────────
# Layer 1 = kind. Every format sits in exactly one kind (asserted below).
KINDS = [
    dict(key="keyrings", en="Keychains, Pins & Bracelets", zh="匙扣、襟章及手鏈",
         members=["keychain", "leather-keychain", "tag-keychain", "lapel-pin", "leather-bracelet"]),
    dict(key="novelty", en="Pet Tags & Novelty Charms", zh="寵物牌及趣味吊飾",
         members=["pet-tag", "emoji-keychain", "maple-keychain", "flipflop-keychain", "rubber-heart"]),
    dict(key="barware", en="Coasters, Barware & Tumblers", zh="杯墊、酒具及保溫杯",
         members=["bottle-opener", "coaster-wood", "coaster-leather", "coaster-printed", "tumbler"]),
    dict(key="writing", en="Writing & Desk Sets", zh="書寫及桌上套裝",
         members=["pen", "notebook-set", "pen-holder", "namecard-stand"]),
    dict(key="accessories", en="Personal Accessories", zh="個人配件",
         members=["tie-clip", "glasses-case", "card-holder", "leather-folio", "lighter", "luggage-tag"]),
    dict(key="home", en="Desk & Home", zh="桌面與家居",
         members=["phone-stand", "tissue-box", "photo-frame"]),
]
KIND_BY = {k["key"]: k for k in KINDS}

# Layer 2 = material. Whitelist: slug -> (en, zh). Do not add words without approval.
# Only materials that are visible in the photographs are tagged (manifest "mats", per photo).
# Metal alloy types cannot be read from a photograph, so no metal word is used until one is approved.
MATERIALS = {
    "enamel": ("Enamel", "琺瑯"),
    "acrylic": ("Acrylic", "亞加力"),
    "wood": ("Wood", "木"),
    "leather": ("Leather", "皮革"),
    "cork": ("Cork", "軟木"),
}
_USED = {m for photos in MAN.values() for e in photos for m in e["mats"]}
assert _USED == set(MATERIALS), "material whitelist must equal the materials tagged in the manifest"
assert all(isinstance(e["mats"], list) for photos in MAN.values() for e in photos), "every photo needs a mats list"

KIND_OF = {}
for _k in KINDS:
    for _m in _k["members"]:
        assert _m not in KIND_OF, "format in two kinds: " + _m
        KIND_OF[_m] = _k["key"]
assert set(KIND_OF) == set(BY_KEY) and len(KIND_OF) == len(SERIES), "kinds must cover every format"
assert set(MAN) == set(BY_KEY), "manifest and SERIES must list the same formats"
assert all(e["kind"] in ("life", "pack", "hero") for k in MAN for e in MAN[k]), "every photo needs a kind"
assert all(lifes(k) for k in BY_KEY), "every format needs at least one lifestyle photo (no empty product cards)"


def kname(k):
    return k["en"] if LANG == "en" else k["zh"]


def mname(m):
    return MATERIALS[m][0] if LANG == "en" else MATERIALS[m][1]


def format_mats(entries):
    """Materials seen in the given photographs, in whitelist order."""
    seen = {m for e in entries for m in e["mats"]}
    return [m for m in MATERIALS if m in seen]


def kind_material_counts(kind_key):
    """material -> number of photos (in this kind) whose format carries that material."""
    counts = {}
    for key in KIND_BY[kind_key]["members"]:
        for e in showcase_photos(key):
            for m in e["mats"]:
                counts[m] = counts.get(m, 0) + 1
    return {m: counts[m] for m in MATERIALS if m in counts}


def mat_row(shown):
    mats = format_mats(shown)
    if not mats:
        return ""
    return f'<p class="mat-tags">{t("Materials shown in the photos", "照片所見材質")}: {" · ".join(mname(m) for m in mats)}</p>'


def sname(s):
    return s[LANG]["name"]


GROUPS = [
    dict(key="badges", hero=("keychain", 1),
         members=["keychain", "leather-keychain", "tag-keychain", "lapel-pin", "leather-bracelet", "pet-tag",
                  "emoji-keychain", "maple-keychain", "flipflop-keychain", "rubber-heart"],
         en=dict(name="Keychains, Pins & Bracelets",
                 desc="Small personal pieces: acrylic charms, leather straps, engraved tags, enamel pins, leather "
                      "bracelets and pet tags — formats a brand hands out in volume."),
         zh=dict(name="匙扣 · 襟章 · 手鏈",
                 desc="小型個人配件：亞加力吊飾、皮革掛繩、刻字吊牌、琺瑯襟章、皮革手鏈及寵物牌，適合品牌大量派發。")),
    dict(key="desk", hero=("pen-holder", 1),
         members=["pen", "notebook-set", "pen-holder", "namecard-stand", "phone-stand", "tissue-box", "tie-clip",
                  "glasses-case", "card-holder", "leather-folio", "lighter", "luggage-tag", "photo-frame"],
         en=dict(name="Desk, Personal & Travel",
                 desc="Pens, notebook sets, desk holders, glasses cases, card holders and travel accessories in "
                      "leather, wood and metal — considered objects for executive gifting."),
         zh=dict(name="桌上 · 個人 · 旅行配飾",
                 desc="原子筆、筆記本套裝、桌面收納、眼鏡盒、卡片套及旅行配件，物料包括皮革、木材及金屬，適合高層贈禮。")),
    dict(key="bar", hero=("coaster-printed", 1),
         members=["bottle-opener", "coaster-wood", "coaster-leather", "coaster-printed", "tumbler"],
         en=dict(name="Coasters, Barware & Tumblers",
                 desc="Wood, leather and printed coasters, bottle openers and tumblers, for hospitality, retail and premium gift sets."),
         zh=dict(name="杯墊 · 酒具 · 保溫杯",
                 desc="木質、皮革及印花杯墊、開瓶器及保溫杯，適用於款待業、零售及高級禮盒。")),
]

STEPS = [
    ("01", "Brief &amp; concept", "接洽與概念",
     "You send a sketch, a reference sample or just a budget and a deadline. We come back with "
     "formats that fit.",
     "您提供草圖、參考樣本，或只給預算與交期，我們回覆可行的產品形式。"),
    ("02", "Design &amp; artwork", "設計與圖稿",
     "Artwork is drawn up to production spec — line weights, enamel separations, plating and "
     "engraving areas.",
     "圖稿按生產規格繪製：線條粗細、琺瑯分色、電鍍與刻字範圍。"),
    ("03", "Tooling &amp; sample", "開模與打樣",
     "Tooling is cut and a physical pre-production sample is sent for your written sign-off before "
     "anything runs.",
     "開模後寄出實物試產樣本，待您書面確認，才會進入生產。"),
    ("04", "Production &amp; QC", "生產與品檢",
     "The approved sample is the reference. Goods are inspected against it before they leave the "
     "factory.",
     "一切以確認樣本為準。貨品出廠前須逐項對辦檢查。"),
    ("05", "Packing &amp; delivery", "包裝與交付",
     "Boxed, cartoned and shipped to Macau, Hong Kong or direct to your market, with the "
     "documents you need.",
     "裝盒、裝箱，運抵澳門、香港或直送目的地市場，並備齊您所需的文件。"),
]

NAV = [
    ("index.html", "Home", "首頁"),
    ("products.html", "Products", "產品"),
    ("showcase.html", "Showcase", "設計樣本"),
    ("about.html", "About", "關於我們"),
    ("partnership.html", "Partnership", "商業合作"),
    ("contact.html", "Contact", "聯絡我們"),
]

ICONS = {
    "pencil": '<path d="M4 20h4L20 8a2.8 2.8 0 0 0-4-4L4 16v4Z"/>',
    "layers": '<path d="M12 3 3 8l9 5 9-5-9-5Z"/><path d="M3 14l9 5 9-5"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "box": '<path d="M3 8v9l9 4 9-4V8l-9-4-9 4Z"/><path d="M3 8l9 4 9-4"/><path d="M12 12v9"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01" stroke-linecap="round"/>',
}


MAIL = '<a href="mailto:info@koonwingproduct.com.mo">info@koonwingproduct.com.mo</a>'


def TBC():
    return '<span class="tbc">%s</span>' % t("To be confirmed", "待確認")


def img(series, n, sm=False):
    item = lifes(series)[n - 1]
    return A() + (item["sm"] if sm else item["full"])


def dim(series, n, sm=False):
    """Real intrinsic size — a wrong height attribute stretches the image."""
    item = lifes(series)[n - 1]
    return (item["sw"], item["sh"]) if sm else (item["w"], item["h"])


def head(title, desc, page):
    lang = t("en", "zh-Hant")
    alt_en = ("" if LANG == "en" else "../") + page
    alt_zh = ("zh/" if LANG == "en" else "") + page
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="zh-Hant" href="{alt_zh}">
<link rel="icon" href="{A()}assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{A()}assets/css/style.css">
</head>
<body>
<a class="sr-only" href="#main">{t("Skip to content", "跳至內容")}</a>
{nav(page)}
<main id="main">"""


def nav(page):
    links = "".join(
        f'\n        <a class="navlink" href="{h}"{" aria-current=page" if h == page else ""}>'
        f'<span>{t(en, zh)}</span></a>'
        for h, en, zh in NAV)
    switch_href = ("zh/" + page) if LANG == "en" else ("../" + page)
    switch_label = t("中文", "EN")
    switch_title = t("切換至中文版", "View in English")
    return f"""<header class="topnav">
  <div class="container topnav-inner">
    <a class="brand" href="index.html" aria-label="Koon Wing Product">
      <img src="{A()}assets/img/logo-chain-K.svg" alt="" width="39" height="38">
      <span class="brand-txt"><span class="mark">KOON WING</span><br><span class="sub">PRODUCT</span></span>
    </a>
    <button class="navtoggle" type="button" aria-expanded="false" aria-label="{t('Menu', '選單')}">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18" stroke-linecap="round"/></svg>
    </button>
    <nav aria-label="{t('Main', '主選單')}">{links}
      <a class="langswitch" href="{switch_href}" hreflang="{t('zh-Hant', 'en')}" title="{switch_title}">{switch_label}</a>
      <a class="btn btn-primary nav-cta" href="contact.html">{t("Request a Quote", "索取報價")}</a>
    </nav>
  </div>
</header>"""


def footer():
    prods = "".join(f'<li><a href="products.html#{s["key"]}">{sname(s)}</a></li>' for s in SERIES[:5])
    return f"""</main>
<footer class="footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <img class="flogo" src="{A()}assets/img/logo-chain-lockup-light.svg" alt="Koon Wing Product" width="200" height="78">
        <p class="about">{t("Custom gifts, mainly metal and plastic, also finished in leather and wood. Designed and managed from Macau and Hong Kong — from first sketch to boxed delivery.", "以金屬及塑膠為主的訂製禮品，亦可配皮革、木材。於澳門及香港設計及管理——由第一張草圖，到裝盒交付。")}</p>
      </div>
      <div>
        <h4>{t("Products", "產品")}</h4>
        <ul>{prods}</ul>
      </div>
      <div>
        <h4>{t("Company", "公司")}</h4>
        <ul>
          <li><a href="about.html">{t("About us", "關於我們")}</a></li>
          <li><a href="showcase.html">{t("Design samples", "設計樣本")}</a></li>
          <li><a href="partnership.html">{t("Partnership", "商業合作")}</a></li>
          <li><a href="contact.html">{t("Contact", "聯絡我們")}</a></li>
        </ul>
      </div>
      <div>
        <h4>{t("Get in touch", "聯絡方式")}</h4>
        <ul>
          <li>{MAIL}</li>
          <li>{t("Macau", "澳門")}</li>
          <li><a href="{('zh/' + 'index.html') if LANG == 'en' else '../index.html'}">{t("中文版", "English site")}</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-base">
      <span>© 2026 Koon Wing Product. {t("All rights reserved.", "版權所有。")}</span>
      <span>{t("Macau · 澳門", "澳門 · Macau")}</span>
    </div>
  </div>
</footer>
<script src="{A()}assets/js/main.js"></script>
</body>
</html>
"""


def cta(en_h, zh_h, en_p, zh_p):
    return f"""<section class="section">
  <div class="container">
    <div class="cta">
      <div>
        <h2>{t(en_h, zh_h)}</h2>
        <p>{t(en_p, zh_p)}</p>
      </div>
      <div class="btn-row" style="margin:0">
        <a class="btn btn-gold" href="contact.html">{t("Request a Quote", "索取報價")}</a>
        <a class="btn btn-ghost" style="border-color:rgba(255,255,255,.3);color:#fff" href="products.html">{t("See products", "瀏覽產品")}</a>
      </div>
    </div>
  </div>
</section>"""


def feat(icon, en_h, zh_h, en_p, zh_p):
    return f"""<div class="feat">
      <svg class="ico" viewBox="0 0 24 24" aria-hidden="true">{ICONS[icon]}</svg>
      <h3>{t(en_h, zh_h)}</h3><p>{t(en_p, zh_p)}</p>
    </div>"""


def steps_html():
    return "".join(
        f'<div class="step"><span class="n">{t("STEP", "階段")} {n}</span>'
        f'<h3>{t(en_h, zh_h)}</h3>'
        f''
        f'<p>{t(en_p, zh_p)}</p></div>'
        for n, en_h, zh_h, en_p, zh_p in STEPS)


# PENDING (待 Merrick 決定): the showcase notice and the About FAQ answer below were reworded to match the new
# client-supplied photos (the old text said the brand names in the images were AI-fictional, which no longer holds).
# ── pages ──────────────────────────────────────────────────────────────────
def page_home():
    cards = ""
    for g in GROUPS:
        s, n = g["hero"]
        cards += f"""
      <a class="card" href="products.html#{g['members'][0]}">
        <div class="card-media"><img src="{img(s, n, True)}" alt="{g[LANG]['name']}" loading="lazy"></div>
        <div class="card-body">
          <span class="card-idx">{g['key'].upper()}</span>
          <h3>{g[LANG]['name']}</h3>
          <p class="cn-sub" style="margin:0">{g['zh' if LANG == 'en' else 'en']['name']}</p>
          <p>{g[LANG]['desc']}</p>
          <div class="tags">{"".join(f'<span class="tag">{sname(BY_KEY[m])}</span>' for m in g['members'])}</div>
        </div>
      </a>"""

    strip = "".join(
        f'<a href="showcase.html" class="shot" style="display:block">'
        f'<img src="{img(k, n, True)}" alt="{sname(BY_KEY[k])}" loading="lazy"></a>'
        for k, n in [("coaster-leather", 2), ("leather-keychain", 1), ("coaster-printed", 4), ("bottle-opener", 1),
                     ("pen-holder", 1), ("card-holder", 1), ("luggage-tag", 1), ("tie-clip", 1)])

    h1 = t('Objects people<br>actually <span>keep.</span>',
           '值得<span>保留</span><br>的禮品。')

    return head(t("Koon Wing Product · Custom Gifts, Macau",
                  "冠榮製品 · 澳門訂製禮品"),
                t("Macau and Hong Kong house for custom gifts, mainly metal and plastic, also finished in leather and wood — pins, keychains, coasters, barware and desk pieces. Design to boxed delivery.",
                  "澳門及香港的訂製禮品公司，以金屬及塑膠為主，亦可配皮革、木材——襟章、匙扣、杯墊、酒具及桌上文儀用品，由設計到裝盒交付。"),
                "index.html") + f"""
<section class="hero">
  <div class="container hero-grid">
    <div>
      <p class="eyebrow">{t("Custom gifts · Macau &amp; Hong Kong", "訂製禮品 · 澳門及香港")}</p>
      <h1>{h1}</h1>
      <p class="lead">{t("Koon Wing Product designs and produces custom gifts from Macau and Hong Kong, mainly in metal and plastic, also finished in leather and wood — keychains, pins, coasters, barware and desk pieces. You bring the brand and the deadline; we handle artwork, tooling, sampling, production and packing.", "冠榮製品於澳門及香港設計及生產訂製禮品，以金屬及塑膠為主，亦可配皮革、木材——匙扣、襟章、杯墊、酒具及桌上文儀用品。您提供品牌與交期，圖稿、開模、打樣、生產與包裝由我們負責。")}</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="contact.html">{t("Request a Quote", "索取報價")}</a>
        <a class="btn btn-ghost" href="showcase.html">{t("See design samples →", "查看設計樣本 →")}</a>
      </div>
      <div class="hero-meta">
        <span>{t("Metal · Plastic · Leather · Wood", "金屬 · 塑膠 · 皮革 · 木材")}</span>
        <span>{t("Design to delivery", "由設計到交付")}</span>
        <span>{t("Macau &amp; Hong Kong", "澳門 · 香港")}</span>
      </div>
    </div>
    <figure class="hero-figure" style="margin:0">
      <img src="{img('coaster-printed', 1)}" alt="{t('Printed round coasters with illustrated puppy artwork', '印有插畫小狗圖案的圓形杯墊')}"
           width="{dim('coaster-printed', 1)[0]}" height="{dim('coaster-printed', 1)[1]}" fetchpriority="high">
    </figure>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <p class="eyebrow">{t("What we make", "我們生產什麼")}</p>
      <h2>{t("Three families,<br>one production standard.", "三大系列，<br>同一生產標準。")}</h2>
      <p class="lead">{t("Most programmes are built from these formats — on their own, or combined into a matched gift set that shares one artwork and one finish.", "多數禮品計劃都由這些形式組成——可以單獨使用，也可以組成共用同一圖稿與同一表面處理的配套禮盒。")}</p>
    </div>
    <div class="grid-3">{cards}
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="container">
    <div class="section-head">
      <p class="eyebrow">{t("Why Koon Wing", "為何選擇冠榮")}</p>
      <h2>{t("Small enough to answer,<br>organised enough to deliver.", "規模精簡，回應迅速；<br>流程穩定，交付準確。")}</h2>
    </div>
    <div class="grid-4">
      {feat("pencil", "Design done here", "設計在澳門及香港完成",
            "Artwork and structural design are handled in Macau and Hong Kong, in your timezone, in Chinese or English.",
            "圖稿與結構設計均在澳門及香港處理，與您同一時區，中英文皆可溝通。")}
      {feat("layers", "Process-matched production", "按工藝匹配的產線",
            "Each job goes to the line that specialises in that craft — and we stay accountable for the result.",
            "每件工作交到專門負責該工藝的產線，最終成品由我們負責。")}
      {feat("check", "Sample before production", "先確認樣本，後生產",
            "Nothing runs until you have approved a physical pre-production sample in writing.",
            "未經您書面確認實物試產樣本，不會開始任何生產。")}
      {feat("box", "Packed the way you sell it", "按銷售方式包裝",
            "Retail boxing, gift sets and outer cartons are specified with the product, not bolted on afterwards.",
            "零售包裝、禮盒與外箱在產品階段一併訂明，並非事後補做。")}
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <p class="eyebrow">{t("How we work", "我們的流程")}</p>
      <h2>{t("From sketch to packed carton.", "由草圖到裝箱出貨。")}</h2>
    </div>
    <div class="steps">{steps_html()}</div>
  </div>
</section>

<section class="section section--tint">
  <div class="container">
    <div class="section-head" style="margin-bottom:var(--gap-lg)">
      <p class="eyebrow">{t("Design samples", "設計樣本")}</p>
      <h2>{t("What the products look like.", "產品實際外觀。")}</h2>
      <p class="lead">{t("A selection of product photographs and design samples showing materials, finishes and packaging options. They are not a list of client work.", "以下為一批產品照片及設計樣本，用以展示材質、表面處理與包裝的選擇，並非客戶個案列表。")}</p>
    </div>
    <div class="gallery" style="grid-template-columns:repeat(auto-fill,minmax(190px,1fr))">{strip}</div>
    <div class="btn-row"><a class="btn btn-ghost" href="showcase.html">{t("View all samples →", "查看全部樣本 →")}</a></div>
  </div>
</section>

{cta("Tell us what you need made.", "告訴我們您想製作的產品。",
     "Send a sketch, a reference photo or a rough spec. We will come back with formats, finishes and an indicative quotation.",
     "提供草圖、參考相片或粗略規格，我們會回覆可行的形式、表面處理及初步報價。")}
""" + footer()


def page_products():
    rows = ""
    order = [(k, key) for k in KINDS for key in k["members"]]
    for i, (k, key) in enumerate(order):
        s = BY_KEY[key]
        if i == 0 or order[i - 1][0] is not k:
            rows += f'\n    <h2 class="kind-h" id="{k["key"]}">{kname(k)}</h2>'
        pics = product_photos(s["key"])
        n = len(pics)
        media = "".join(
            f'<img src="{A()}{e["sm"]}" alt="{sname(s)} {p}" loading="lazy" width="{e["sw"]}" height="{e["sh"]}">'
            for p, e in enumerate(pics, 1))
        d = s[LANG]
        rows += f"""
    <article class="prow{" rev" if i % 2 else ""}" id="{s['key']}">
      <div class="prow-media{' one' if n == 1 else (' two' if n == 2 else '')}">{media}</div>
      <div class="prow-body">
        <p class="eyebrow">{i + 1:02d} · {kname(k).upper()}</p>
        <h2 style="font-size:clamp(24px,2.6vw,34px)">{d['name']}</h2>
        <p class="cn-sub">{s['zh' if LANG == 'en' else 'en']['name']}</p>
        <p class="lead" style="font-size:16px;margin-top:var(--gap-md)">{d['blurb']}</p>
        <table class="spec" style="margin-top:var(--gap-md)">
          <tbody>
            <tr><th>{t("Typical build", "常用結構")}</th><td>{d['build']}</td></tr>
          </tbody>
        </table>
        {mat_row(pics)}
        <div class="btn-row" style="margin-top:var(--gap-sm)"><a class="btn btn-ghost" href="contact.html">{t("Quote this format →", "索取此類報價 →")}</a></div>
      </div>
    </article>"""

    return head(t("Products · Koon Wing Product", "產品 · 冠榮製品"),
                t("Custom gift formats: keychains, pins, leather and wood coasters, desk pieces, travel "
                  "accessories and barware.",
                  "訂製禮品形式：匙扣、襟章、皮革與木質杯墊、桌上配件、旅行配件及酒具。"),
                "products.html") + f"""
<section class="pagehead">
  <div class="container">
    <p class="eyebrow">{t("Our products", "我們的產品")}</p>
    <h1>{t("Our product formats.", "我們的產品形式。")}</h1>
    <p class="lead">{t("Each format below can be made to your artwork, your finish and your packaging. What follows is the common build for each format — the final specification is confirmed on your sample before production, and quantity is quoted per project.", "以下每一種形式，均可按您的圖稿、表面處理與包裝製作。所列為該形式的常見結構，最終規格於樣本確認階段落實；數量按項目報價。")}</p>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="container">{rows}
  </div>
</section>
{cta("Not sure which format fits?", "不確定哪一款適合？",
     "Send us the budget, the quantity and who is receiving it. We will suggest two or three formats that work and quote them side by side.",
     "告知預算、數量及送禮對象，我們會建議兩三款可行的形式，並列報價供您比較。")}
""" + footer()


def page_showcase():
    fbtns = f'<button class="filter" type="button" data-kind="all" aria-pressed="true">{t("All samples", "全部樣本")}</button>'
    fbtns += "".join(
        f'<button class="filter" type="button" data-kind="{k["key"]}" aria-pressed="false">{kname(k)}</button>'
        for k in KINDS)
    unit_of = (lambda n: ("item" if n == 1 else "items")) if LANG == "en" else (lambda n: "件")
    mbtns = ""
    for k in KINDS:
        for m, n in kind_material_counts(k["key"]).items():
            mbtns += (f'<button class="filter" type="button" data-kind="{k["key"]}" data-mat="{m}" '
                      f'aria-pressed="false" hidden>{mname(m)} <span class="n">{n} {unit_of(n)}</span></button>')
    shots = ""
    for s in SERIES:
        for n, e in enumerate(showcase_photos(s["key"]), 1):
            cap = f'{sname(s)} {t("sample", "樣本")} {n:02d}'
            mats = " ".join(e["mats"])
            shots += f"""
      <figure class="shot" data-series="{s['key']}" data-kind="{KIND_OF[s['key']]}" data-mats="{mats}"
              data-full="{A()}{e['full']}"
              data-caption="{cap}" tabindex="0" role="button" aria-label="{cap}">
        <img src="{A()}{e['sm']}" alt="{cap}" loading="lazy" width="{e['sw']}" height="{e['sh']}">
        <figcaption>{sname(s)}</figcaption>
      </figure>"""

    total = sum(len(showcase_photos(s["key"])) for s in SERIES)
    return head(t("Design Samples · Koon Wing Product", "設計樣本 · 冠榮製品"),
                t("Product photographs and design samples showing materials, finishes and packaging options across our "
                  "custom gift formats.",
                  "多種訂製禮品形式的產品照片及設計樣本，展示材質、表面處理及包裝的選擇。"),
                "showcase.html") + f"""
<section class="pagehead">
  <div class="container">
    <p class="eyebrow">{t("Design samples", "設計樣本")}</p>
    <h1>{t("Finishes, materials<br>and packaging.", "表面處理、材質<br>與包裝。")}</h1>
    <p class="lead">{t(f"{total} photographs across {len(SERIES)} formats, showing what each material, finish and packaging option looks like in the hand.", f"共 {total} 張照片，涵蓋 {len(SERIES)} 種產品形式，用以展示各種材質、表面處理與包裝在實物上的效果。")}</p>
    <div class="notice" style="margin-top:var(--gap-lg);max-width:62ch">
      <svg viewBox="0 0 24 24" aria-hidden="true">{ICONS['info']}</svg>
      <p>{t("<strong>These are product photographs and design samples.</strong> They are not presented as a list of client projects or orders.", "<strong>此為產品照片及設計樣本。</strong>本頁並非客戶項目或訂單的列表。")}</p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:var(--gap-xl)">
  <div class="container">
    <div class="filters filters-kind" role="group" aria-label="{t('Kind', '種類')}">{fbtns}</div>
    <div class="filters filters-mat" role="group" aria-label="{t('Material', '材質')}" hidden>{mbtns}</div>
    <p class="filter-status" aria-live="polite" data-fmt="{t('Showing %d items', '顯示 %d 件')}">{t(f"Showing {total} items", f"顯示 {total} 件")}</p>
    <div class="gallery">{shots}
    </div>
  </div>
</section>

<div class="lb" role="dialog" aria-modal="true" aria-label="{t('Sample viewer', '樣本檢視')}">
  <button class="lb-btn lb-close" type="button" aria-label="{t('Close', '關閉')}">&times;</button>
  <button class="lb-btn lb-prev" type="button" aria-label="{t('Previous', '上一張')}">&#8249;</button>
  <img src="" alt="">
  <button class="lb-btn lb-next" type="button" aria-label="{t('Next', '下一張')}">&#8250;</button>
  <p class="lb-cap"></p>
</div>

{cta("Want a sample in your own branding?", "想以貴公司品牌打樣？",
     "We can produce a pre-production sample in your artwork and finish before you commit to a production run.",
     "在您決定量產之前，我們可先按您的圖稿與表面處理製作試產樣本。")}
""" + footer()


def page_about():
    faq = [
        ("“Who is responsible for production and quality?”", "「生產與品質由誰負責？」",
         "Us, end to end. The specification, the approved sample and the item-by-item pre-shipment check all sit with one team in Macau and Hong Kong; production is placed on the line that specialises in that craft, and the finished goods are our responsibility.",
         "我們。規格、確認樣本、出貨前逐項對辦，全部在我們手上——生產則按工藝交到專門負責該工藝的產線，成品責任由我們承擔。"),
        ("“What is the minimum order?”", "「最低訂購量是多少？」",
         "It depends entirely on the format and the tooling involved. Tell us the quantity you actually "
         "want and we will tell you honestly whether it is workable.",
         "視乎產品形式及是否需要開模。請告知您實際想要的數量，我們會坦白說明是否可行。"),
        ("“Are those your clients in the photos?”", "「相片中的是你們的客戶嗎？」",
         "The photographs on this site show products and design samples. They are not presented as a list of "
         "client projects or orders, and we will not claim work we have not done.",
         "本網站的照片展示的是產品及設計樣本，並非客戶項目或訂單的列表。我們不會把沒有做過的工作說成做過。"),
    ]
    faq_html = "".join(
        f'<div class="feat"><h3>{t(en_h, zh_h)}</h3>'
        f''
        f'<p>{t(en_p, zh_p)}</p></div>'
        for en_h, zh_h, en_p, zh_p in faq)

    spec = [
        ("Based in", "所在地", "Macau &amp; Hong Kong", "澳門 · 香港"),
        ("Model", "經營模式",
         "Design, tooling and sample approval in Macau & Hong Kong",
         "設計、打樣、對辦：澳門及香港"),
        ("Materials", "材質",
         "Leather, wood, cork, brass, stainless steel, aluminium, cast acrylic, enamel",
         "皮革、木材、軟木、黃銅、不鏽鋼、鋁、鑄造亞加力、琺瑯"),
        ("Processes", "工藝",
         "Die-striking, die-casting, enamelling, plating, photo-etching, laser engraving, UV print",
         "衝壓、壓鑄、琺瑯、電鍍、蝕刻、鐳射刻字、UV 印刷"),
        ("Order sizes", "訂購量", "Flexible — quoted per project", "彈性處理——按項目報價"),
        ("Working languages", "工作語言", "English · 繁體中文 · 普通話", "繁體中文 · English · 普通話"),
    ]
    spec_html = "".join(f"<tr><th>{t(a, b)}</th><td>{t(c, d)}</td></tr>" for a, b, c, d in spec)

    return head(t("About · Koon Wing Product", "關於我們 · 冠榮製品"),
                t("Koon Wing Product is a Macau design and sourcing house for custom gifts, mainly metal and plastic, also finished in leather and wood.",
                  "冠榮製品是一間位於澳門的訂製禮品設計與採購公司，以金屬及塑膠為主，亦可配皮革、木材。"),
                "about.html") + f"""
<section class="pagehead">
  <div class="container">
    <p class="eyebrow">{t("About us", "關於我們")}</p>
    <h1>{t("A Macau design<br>and sourcing house.", "一間澳門的設計<br>與採購公司。")}</h1>
  </div>
</section>

<section class="section">
  <div class="container grid-2" style="align-items:start;gap:clamp(28px,5vw,72px)">
    <div>
      <h2 style="font-size:clamp(24px,2.8vw,34px)">{t("What we do", "我們的業務")}</h2>
      <p class="lead" style="margin-top:var(--gap-md)">{t("Koon Wing Product takes a brand's idea for a physical gift and carries it through to boxed, delivered goods. That means artwork prepared to production spec, tooling cut, a physical sample approved, production placed with the right specialist factory, and quality checked against the approved sample before shipping.", "冠榮製品把品牌對實體禮品的構想，一直做到裝盒交付為止。當中包括：按生產規格準備圖稿、開模、確認實物樣本、把生產交予合適的專門工廠，並在出貨前對照確認樣本檢查品質。")}</p>
      <p class="lead" style="margin-top:var(--gap-md)">{t("Every job goes to the line that does it best. Die-striking and enamelling, acrylic casting and insulated drinkware each need different tooling and different hands. We work from Macau and Hong Kong on artwork, tooling, sample approval and the pre-shipment check, then place production on the line that specialises in that exact craft — so each piece is made where it comes out best, rather than squeezed into whatever line happens to be free. Quality and delivery stay with one team, from first sketch to boxed goods.", "每件工作，交到最適合的產線。衝壓與琺瑯、亞加力鑄造、保溫器具，需要的機台與師傅並不相同。我們在澳門與香港負責圖稿、開模、打樣與出貨前對辦，再按您要的效果，把生產安排在專門負責該工藝的產線——所以每件貨都在最合適的地方製作，而不是勉強安排在剛好有空的產線。品質與交期，由同一個團隊由始至終負責。")}</p>
    </div>
    <div>
      <figure style="margin:0">
        <img src="{img('card-holder', 1)}" alt="{t('Metal card holders in gold and rose gold', '金色及玫瑰金色金屬卡片盒')}"
             style="border-radius:var(--radius-lg);width:100%;height:auto" loading="lazy"
             width="{dim('card-holder', 1)[0]}" height="{dim('card-holder', 1)[1]}">
      </figure>
      <table class="spec" style="margin-top:var(--gap-lg)"><tbody>{spec_html}</tbody></table>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="container">
    <div class="section-head">
      <p class="eyebrow">{t("How we work", "我們的流程")}</p>
      <h2>{t("Five stages, one approved sample.", "五個階段，一個確認樣本。")}</h2>
      <p class="lead">{t("The approved physical sample is the contract. Everything produced afterwards is checked against it, which is what stops the familiar problem of goods arriving a shade off, a gram light, or in the wrong box.", "確認的實物樣本就等於合約。其後生產的一切都以它為準——這正是避免貨品到手時顏色差一點、重量輕一點、或者換了包裝盒的關鍵。")}</p>
    </div>
    <div class="steps">{steps_html()}</div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <p class="eyebrow">{t("Straight answers", "坦白回答")}</p>
      <h2>{t("What you should ask us.", "您應該向我們查證的事。")}</h2>
    </div>
    <div class="grid-3">{faq_html}</div>
  </div>
</section>

{cta("Start with a conversation.", "由一次洽談開始。",
     "No forms to fill in first. Send what you have — a sketch, a photo, a budget — and we will tell you what is realistic.",
     "不必先填表格。把手上有的資料——草圖、相片、預算——發給我們，我們會告訴您什麼是實際可行的。")}
""" + footer()


def page_partnership():
    modes = [
        ("01 · OEM", "Make to your design", "按您的設計生產", ("keychain", 1),
         "You supply the artwork or CAD. We prepare it to production spec, tool it, sample it and run "
         "it. You own the design and the tooling.",
         "您提供圖稿或 CAD。我們按生產規格整理、開模、打樣及量產。設計與模具歸您所有。"),
        ("02 · ODM", "Design it with you", "共同設計開發", ("coaster-printed", 1),
         "You bring a brand and a brief; we develop the object — format, materials, finish and "
         "packaging — and take it through to production.",
         "您提供品牌與需求；我們開發實物——形式、材質、表面處理與包裝——並一直做到量產。"),
        ("03 · Private label", "Your label, our range", "自有品牌供貨", ("glasses-case", 1),
         "Take formats we already build and carry them under your own brand and packaging for retail "
         "or continuity programmes.",
         "沿用我們既有的產品形式，換上您的品牌與包裝，供零售或長期供貨計劃使用。"),
    ]
    cards = "".join(f"""
    <div class="card"><div class="card-media"><img src="{img(k, n, True)}" alt="{t(en_h, zh_h)}" loading="lazy"></div>
      <div class="card-body"><span class="card-idx">{idx}</span><h3>{t(en_h, zh_h)}</h3>
        <p>{t(en_p, zh_p)}</p></div></div>"""
                    for idx, en_h, zh_h, (k, n), en_p, zh_p in modes)

    need = [("1 · The object", "1 · 產品", "A format, a sketch, or a reference photo of something similar",
             "一種形式、一張草圖，或一張類似產品的參考相片"),
            ("2 · The quantity", "2 · 數量", "The number you actually want — not a rounded-up guess",
             "您實際需要的數量——而非概略估算"),
            ("3 · The deadline", "3 · 交期", "The date it must be in hand, and where in the world that is",
             "必須到貨的日期，以及送抵的地點"),
            ("4 · The budget", "4 · 預算", "A per-unit ceiling, so we specify to it instead of around it",
             "每件單價上限，我們會據此訂定規格")]
    need_html = "".join(f"<tr><th>{t(a, b)}</th><td>{t(c, d)}</td></tr>" for a, b, c, d in need)

    return head(t("Business Partnerships · Koon Wing Product", "商業合作 · 冠榮製品"),
                t("OEM and ODM custom gift production, private label programmes, corporate gifting and "
                  "retail supply from Macau.",
                  "澳門的 OEM／ODM 訂製禮品生產、自有品牌計劃、企業禮品及零售供貨。"),
                "partnership.html") + f"""
<section class="pagehead">
  <div class="container">
    <p class="eyebrow">{t("Business partnerships", "商業合作")}</p>
    <h1>{t("Ways of working<br>together.", "合作方式。")}</h1>
    <p class="lead">{t("Whether you need one gift for one campaign or an ongoing range carrying your own label, the process is the same — the difference is how much of it you want to own.", "無論是單次推廣的一款禮品，還是掛上貴公司品牌的長期系列，流程都一樣——分別只在於您希望掌握多少。")}</p>
  </div>
</section>

<section class="section">
  <div class="container grid-3">{cards}
  </div>
</section>

<section class="section section--tint">
  <div class="container">
    <div class="section-head">
      <p class="eyebrow">{t("Who this suits", "適合的對象")}</p>
      <h2>{t("Buyers we are built for.", "我們適合服務的買家。")}</h2>
    </div>
    <div class="grid-4">
      {feat("box", "Corporate gifting", "企業禮品",
            "Staff recognition, client gifts, conference and anniversary programmes needing one coherent set.",
            "員工表揚、客戶贈禮、會議及周年紀念計劃，需要一套風格一致的禮品。")}
      {feat("pencil", "Brands &amp; creators", "品牌與創作者",
            "Artist series, merchandise drops and brand collectibles where artwork fidelity matters.",
            "藝術家系列、限量周邊及品牌收藏品，重視圖稿還原度。")}
      {feat("layers", "Retail &amp; hospitality", "零售與款待業",
            "Coasters and barware made to a retail finish, boxed ready to sell.",
            "杯墊及酒具，以零售級表面處理製作，包裝好即可上架。")}
      {feat("check", "Agencies &amp; event planners", "代理與活動策劃",
            "One point of contact who will give you a straight timeline instead of an optimistic one.",
            "單一聯絡點，提供務實而非過度樂觀的時間表。")}
    </div>
  </div>
</section>

<section class="section">
  <div class="container grid-2" style="gap:clamp(28px,5vw,72px);align-items:start">
    <div>
      <p class="eyebrow">{t("What we need from you", "我們需要的資料")}</p>
      <h2 style="font-size:clamp(24px,2.8vw,34px)">{t("Four things get you a quote.", "四項資料，即可報價。")}</h2>
      <table class="spec" style="margin-top:var(--gap-lg)"><tbody>{need_html}</tbody></table>
      <div class="btn-row"><a class="btn btn-primary" href="contact.html">{t("Send an enquiry", "提交查詢")}</a></div>
    </div>
    <div>
      <p class="eyebrow">{t("What you get back", "您會收到什麼")}</p>
      <h2 style="font-size:clamp(24px,2.8vw,34px)">{t("A spec, a price and a real date.", "規格、價格與實際交期。")}</h2>
      <p class="lead" style="margin-top:var(--gap-md)">{t("A written specification of the piece as we would build it, an indicative unit price at your quantity, the tooling cost if any, and a production timeline with the sampling stage shown separately — because that is the stage that usually moves.", "一份書面規格，說明我們會如何製作；按您數量計算的初步單價；如需開模則列明模具費；以及一份把打樣階段獨立列出的生產時間表——因為打樣正是最常變動的一環。")}</p>
      <p class="lead" style="margin-top:var(--gap-md)">{t("If your quantity or deadline is not workable, we will say so at that point rather than after you have paid a deposit.", "如果您的數量或交期並不可行，我們會在這個階段明確告知，而不是等您付了訂金之後才說明。")}</p>
    </div>
  </div>
</section>

{cta("Let's scope your programme.", "共同規劃您的項目。",
     "Tell us the object, the quantity, the deadline and the budget. You will get a specification and an indicative price back.",
     "告知產品、數量、交期與預算，我們會回覆一份規格及初步價格。")}
""" + footer()


def page_contact():
    opts = "".join(f"<option>{sname(s)}</option>" for s in SERIES)
    direct = [("Email", "電郵", MAIL),
              ("Address", "地址", t("Room 004, Block B, 7/F, Block 2, Nam Fong Industrial Building,<br>679 Avenida do Dr. Francisco Vieira Machado, Macau", "澳門馬揸度博士大馬路679號<br>南方工業大廈第2座7樓B座004室")),
              ("Hours", "辦公時間", t("Monday – Friday, Macau time (GMT+8)", "星期一至五，澳門時間（GMT+8）"))]
    direct_html = "".join(f"<tr><th>{t(a, b)}</th><td>{c}</td></tr>" for a, b, c in direct)

    return head(t("Contact · Koon Wing Product", "聯絡我們 · 冠榮製品"),
                t("Request a quotation for custom gifts from Koon Wing Product, Macau — mainly metal and plastic, also leather and wood.",
                  "向澳門冠榮製品索取訂製禮品報價，以金屬及塑膠為主，亦可配皮革、木材。"),
                "contact.html") + f"""
<section class="pagehead">
  <div class="container">
    <p class="eyebrow">{t("Contact us", "聯絡我們")}</p>
    <h1>{t("Tell us what<br>you need made.", "告訴我們<br>您想製作什麼。")}</h1>
    <p class="lead">{t("The more of the four basics you can give us — object, quantity, deadline, budget — the more useful the first reply will be.", "四項基本資料——產品、數量、交期、預算——提供得越齊全，我們第一次回覆就越有用。")}</p>
  </div>
</section>

<section class="section">
  <div class="container grid-2" style="gap:clamp(28px,5vw,72px);align-items:start">
    <div>
      <h2 style="font-size:clamp(22px,2.4vw,30px)">{t("Send an enquiry", "提交查詢")}</h2>
      <p class="form-note" style="margin-top:var(--gap-sm)">{t("Fields marked", "標示")} <em style="color:var(--accent);font-style:normal">*</em> {t("are required.", "的欄位為必填。")}</p>
      <form id="enquiry" action="mailto:info@koonwingproduct.com.mo" method="post"
            enctype="text/plain" novalidate>
        <div class="grid-2" style="gap:var(--gap-md)">
          <div class="field"><label for="name">{t("Name", "姓名")} <em>*</em></label>
            <input id="name" name="name" type="text" autocomplete="name" required></div>
          <div class="field"><label for="company">{t("Company", "公司")}</label>
            <input id="company" name="company" type="text" autocomplete="organization"></div>
        </div>
        <div class="grid-2" style="gap:var(--gap-md)">
          <div class="field"><label for="email">{t("Email", "電郵")} <em>*</em></label>
            <input id="email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="phone">{t("Phone / WhatsApp", "電話／WhatsApp")}</label>
            <input id="phone" name="phone" type="tel" autocomplete="tel" inputmode="tel"></div>
        </div>
        <div class="grid-2" style="gap:var(--gap-md)">
          <div class="field"><label for="product">{t("Product format", "產品類別")}</label>
            <select id="product" name="product"><option>{t("Not sure yet — advise me", "尚未確定——請給建議")}</option>{opts}</select></div>
          <div class="field"><label for="qty">{t("Quantity", "數量")}</label>
            <input id="qty" name="qty" type="text" inputmode="numeric" placeholder="{t('e.g. 500', '例如 500')}"></div>
        </div>
        <div class="field"><label for="deadline">{t("Date needed in hand", "到貨日期")}</label>
          <input id="deadline" name="deadline" type="text" placeholder="{t('e.g. mid-November, Macau', '例如 十一月中，澳門')}"></div>
        <div class="field"><label for="msg">{t("What are you making?", "產品內容")} <em>*</em></label>
          <textarea id="msg" name="msg" required
            placeholder="{t('Describe the piece, or paste a reference link. Budget per unit is helpful.', '描述產品，或貼上參考連結。註明每件預算會更有幫助。')}"></textarea></div>
        <div class="hp" aria-hidden="true">
          <label for="website">Leave this field empty</label>
          <input id="website" name="website" type="text" tabindex="-1" autocomplete="off">
        </div>
        <button class="btn btn-primary" type="submit">{t("Send enquiry", "提交查詢")}</button>
        <p class="form-status" role="status" aria-live="polite" hidden></p>
        <p class="form-note" style="margin-top:var(--gap-md)">
          {t("We usually reply within one business day. You can also write to us directly at", "我們通常於一個工作天內回覆。您亦可直接來信")}
          <a href="mailto:info@koonwingproduct.com.mo">info@koonwingproduct.com.mo</a>{t(".", "。")}</p>
      </form>
    </div>

    <div>
      <h2 style="font-size:clamp(22px,2.4vw,30px)">{t("Direct", "直接聯絡")}</h2>
      <table class="spec" style="margin-top:var(--gap-md)"><tbody>{direct_html}</tbody></table>
      <figure style="margin:var(--gap-xl) 0 0">
        <img src="{img('namecard-stand', 1)}" alt="{t('Engraved brass desk name-card stand', '刻字金色桌面名片座')}"
             style="border-radius:var(--radius-lg);width:100%;height:auto" loading="lazy"
             width="{dim('namecard-stand', 1)[0]}" height="{dim('namecard-stand', 1)[1]}">
      </figure>
    </div>
  </div>
</section>
""" + footer()


PAGES = {
    "index.html": page_home,
    "products.html": page_products,
    "showcase.html": page_showcase,
    "about.html": page_about,
    "partnership.html": page_partnership,
    "contact.html": page_contact,
}

if __name__ == "__main__":
    os.makedirs(os.path.join(SITE, "zh"), exist_ok=True)
    for lang in ("en", "zh"):
        LANG = lang
        outdir = SITE if lang == "en" else os.path.join(SITE, "zh")
        for fn, gen in PAGES.items():
            html = gen()
            with io.open(os.path.join(outdir, fn), "w", encoding="utf-8") as f:
                f.write(html)
            print(f"{lang}/{fn:18} {len(html)}")
