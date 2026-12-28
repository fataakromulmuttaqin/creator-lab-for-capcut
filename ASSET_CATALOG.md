# Katalog Aset Non-VIP — CapCut Creator Factory

Digenerate otomatis oleh `tools/build_catalog.py` (2026-12-27) dari `pycapcut.metadata` (snapshot katalog 25-08) + hasil uji CapCut Desktop 10.1.0.4336. Semua nama di bawah sudah divalidasi ada di enum pyCapCut dan **bukan VIP/Pro**, jadi aman untuk template yang bisa dipakai user gratis.

## Ringkasan jumlah aset

| Kategori | Enum | Total | Non-VIP | VIP |
|---|---|---:|---:|---:|
| Transisi | `TransitionType` | 1137 | 152 | 985 |
| Filter | `FilterType` | 454 | 112 | 342 |
| Efek video | `VideoSceneEffectType` | 1583 | 314 | 1269 |
| Efek karakter | `VideoCharacterEffectType` | 254 | 123 | 131 |
| Animasi masuk video | `IntroType` | 251 | 43 | 208 |
| Animasi keluar video | `OutroType` | 219 | 22 | 197 |
| Animasi grup | `GroupAnimationType` | 108 | 71 | 37 |
| Animasi masuk teks | `TextIntro` | 182 | 62 | 120 |
| Animasi keluar teks | `TextOutro` | 100 | 35 | 65 |
| Animasi loop teks | `TextLoopAnim` | 81 | 23 | 58 |
| Efek audio scene | `AudioSceneEffectType` | 213 | 38 | 175 |
| Tone/voice | `ToneEffectType` | 11 | 5 | 6 |
| Font | `FontType` | 348 | 160 | 188 |
| Mask / Mix mode | `MaskType` / `MixModeType` | 6 / 10 | 6 / 10 | 0 / 0 |

## Pool non-VIP per kategori & suasana

### Transisi

- **halus** (8): `叠化` · `色彩溶解` · `色彩溶解_II` · `眩光叠化` · `泛白` · `转场_模糊` · `模糊细闪` · `亮点模糊`
- **whip_slide** (15): `上移` · `下移` · `左移` · `右移` · `滑动` · `向上` · `向下` · `向左` · `向右` · `横向拉幕` · `竖向拉幕` · `横向模糊` · `竖向模糊` · `斜向分割` · `向右擦除`
- **zoom** (8): `推近` · `拉远` · `画中画放大` · `旋焦` · `星星变焦` · `无限穿越_I` · `无限穿越_II` · `放射`
- **flash** (8): `闪白` · `闪黑` · `频闪` · `闪光灯` · `负片爆闪` · `彩色负片频闪` · `故障爆闪` · `黑白闪光`
- **glitch** (7): `故障` · `彩色故障` · `色差故障` · `扭曲` · `马赛克` · `百叶窗` · `彩色波纹`
- **shake** (4): `抖动` · `抖动_II` · `震动` · `弹跳`
- **retro_film** (10): `旧胶片` · `回忆` · `回忆_II` · `复古放映` · `燃烧_I` · `燃烧_II` · `水墨` · `翻页` · `撕纸` · `岁月的痕迹`
- **rotate_light** (9): `中轴旋转` · `顺时针旋转` · `逆时针旋转` · `光束` · `炫光` · `泛光` · `圆形遮罩` · `圆形扫描` · `风车`
- **cute_playful** (9): `云朵` · `云朵_II` · `星星` · `爱心_I` · `爱心_II` · `泡泡模糊` · `眨眼` · `飘雪` · `粒子`

### Filter

- **cinematic_cool** (11): `冷蓝` · `青橙` · `冷调` · `幽蓝` · `酚蓝` · `冰城` · `月夜` · `青灰` · `蓝魔` · `柏林` · `旧金山`
- **warm_golden** (9): `暖黄` · `落日` · `熔金` · `砂金` · `秋天` · `傍晚` · `橙蓝` · `焰色` · `暗棕`
- **soft_pastel** (9): `温柔` · `蜜桃` · `奶绿` · `晴空` · `好梦` · `怦然心动` · `白茶` · `日常1` · `日常2`
- **retro_film** (7): `复古2` · `复古3` · `VHS_I` · `VHS_II` · `VHS_III` · `cowboy_retro` · `_1980`
- **bw_mono** (4): `BW_2` · `BW_3` · `默片` · `硬朗`
- **grain_texture** (5): `Soft_Grain` · `磨砂肌` · `牛皮纸` · `灰调` · `净透`
- **vivid_pop** (9): `高饱和战士` · `鲜艳_I` · `鲜艳_II` · `赛博朋克` · `蒸汽波` · `夜视仪` · `绝对红` · `紫红` · `拉斯维加斯`
- **food_cafe** (9): `烘焙` · `料理` · `美食1` · `美食2` · `简餐` · `西餐` · `法餐` · `江浙沪` · `深沙滩色`

### Efek video

- **cinematic_film** (15): `胶片` · `胶片漏光` · `胶片漏光_II` · `老电影_II` · `电影感` · `柔光` · `天使光` · `晴天光线` · `丁达尔光线` · `暗角` · `噪点` · `荧幕噪点` · `磨砂纹理` · `泛光爆闪` · `光晕`
- **retro_vhs** (10): `复古_DV` · `复古蓝调` · `彩噪画质` · `黑白VHS` · `电视纹理` · `隔行扫描` · `荧幕噪点_II` · `放映机抖动` · `倒带` · `老电视卡顿`
- **light_sparkle** (11): `细闪` · `细闪_II` · `闪光灯` · `星火` · `金粉` · `金粉闪闪` · `花瓣飘落` · `落樱` · `飘雪` · `雪花细闪` · `彩色珠滴`
- **glitch_digital** (14): `色差` · `色差放大` · `弯曲故障` · `横纹故障_II` · `马赛克` · `雪花故障_I` · `噪片映射` · `卡机` · `闪屏` · `随机闪切` · `电视开机` · `电视关机` · `负片闪烁` · `像素画`
- **shake_zoom** (11): `轻微抖动` · `抖动` · `震动` · `镜头变焦` · `变焦推镜` · `弹跳运镜` · `重复变焦` · `抖动运镜` · `轻微放大` · `回弹摇摆` · `摇摆_I`
- **clean_beauty** (8): `柔光` · `变清晰` · `精细锐化` · `发光` · `强锐化` · `变色锐化` · `变彩色` · `自然_II`
- **frames_overlay** (9): `胶片框` · `取景框_II` · `玻璃边框` · `播放界面` · `播放器` · `录制边框_III` · `相册_II` · `简约边框` · `涂鸦日记_I`
- **weather_season** (12): `下雨` · `大雪` · `大雪纷飞` · `飘雪` · `飘雪_II` · `花瓣飘落` · `落樱` · `烟花_III` · `花火` · `五彩纸屑` · `金粉` · `花瓣飞扬`

### Animasi masuk video

- **gentle** (11): `渐显` · `模糊渐显` · `模糊渐显2` · `向上滑动` · `向下滑动` · `向左滑动` · `向右滑动` · `放大` · `缩小` · `轻微抖动` · `轻微抖动_II`
- **bold** (14): `动感放大` · `动感缩小` · `分屏震动` · `上下抖动` · `旋转` · `旋转开幕` · `钟摆` · `液态玻璃` · `电视屏扫光` · `百叶窗` · `碎块滑动` · `漩涡旋转` · `镜像翻转` · `雨刷`

### Animasi keluar video

- **gentle** (9): `渐隐` · `模糊渐隐` · `模糊渐隐2` · `向上滑动` · `向下滑动` · `向左滑动` · `向右滑动` · `缩小` · `轻微放大`
- **bold** (10): `分屏震动` · `放大` · `旋转` · `旋转闭幕` · `漩涡旋转` · `电视屏扫光` · `跳动边框` · `镜像翻转` · `闪电分屏` · `光效拉丝`

### Animasi grup

- **smooth** (11): `小火车` · `小火车_II` · `放大弹动` · `缩小弹动` · `回弹伸缩` · `旋转上升` · `旋转降落` · `弹入旋转` · `旋入晃动` · `缩放` · `缩放_II`
- **energetic** (14): `小陀螺` · `抖入放大` · `哈哈镜` · `哈哈镜_II` · `海盗船` · `过山车` · `滑滑梯` · `荡秋千` · `绕圈圈` · `翻转` · `向右缩小` · `向左缩小` · `旋转伸缩` · `四格翻转`

### Animasi masuk teks

- **clean** (8): `渐显` · `向上滑动` · `向下溶解` · `滑动上升` · `放大` · `模糊` · `溶解_入场` · `逐字`
- **kinetic** (13): `打字机` · `打字机_I` · `故障打字机` · `故障` · `弹出` · `向上弹入` · `交响弹动` · `波浪弹入` · `翻页入场` · `旋入` · `甩出` · `空翻` · `冲屏位移`
- **glow_cute** (10): `光晕` · `辉光入场` · `辉光飞入` · `微光弹入` · `七彩散光` · `丁达尔光效` · `可爱悦动` · `俏皮旋入` · `炫彩弹入` · `荧光聚合`

### Animasi keluar teks

- **clean** (9): `渐隐` · `向上溶解` · `向下滑动` · `向右滑动` · `向左滑动` · `缩小` · `模糊` · `溶解_出场` · `闭幕`
- **kinetic** (12): `弹簧` · `故障` · `故障打字机` · `信号失真` · `扭曲模糊` · `拖尾` · `旋出` · `滚出` · `飞出` · `电光碎裂` · `滑动下落` · `螺旋下降`

### Animasi loop teks

- **subtle** (8): `漂浮` · `漂浮发光` · `晃动` · `波浪` · `波浪_II` · `心跳频闪` · `投影颤抖` · `逐字放大`
- **energetic** (10): `色差故障` · `故障闪动` · `像素跳动` · `调皮` · `随机弹跳` · `闪动脉冲` · `甜甜圈` · `刷屏` · `波浪_III` · `超强波浪_II`

### Efek audio

- **voice_texture** (8): `回音` · `扩音器` · `电音` · `低保真` · `合成器` · `黑胶` · `颤音` · `麦霸`
- **character** (8): `Squirrel` · `Bibble` · `Elfy` · `Santa` · `Witch` · `Dramarama` · `energetic` · `bestie`

### Font

- **title_condensed** (2): `BebasNeue` · `Anton`
- **title_elegant** (3): `PlayfairDisplay_Italic` · `Bree_Serif` · `Pinyon_Script`
- **script** (2): `KaushanScript` · `Freehand`
- **clean_sans** (3): `Montserrat` · `PublicSans` · `Rubik_Bold`
- **bold_deco** (3): `Poppins_Bold` · `Anton` · `Rubik_Bold`
- **cjk_bold** (4): `思源粗宋` · `中黑体` · `高端黑` · `悠然体`
- **handwrite** (4): `默陌手写` · `CC_Cursive_Handwrite` · `Handwriting` · `Typewriter`

### Tone / voice

- `花栗鼠` · `萝莉` · `怪物` · `机器人` · `Squirrel`

## Sudah terverifikasi tampil di CapCut 10.1.0.4336

- **transitions**: `抖动` · `叠化` · `闪白` · `推近` · `中轴旋转`
- **filters**: `冷蓝` · `温柔` · `BW_2` · `VHS_I`
- **video_effects**: `Betamax`
- **video_effects_vip**: `胶片闪切`
- **video_intro**: `向上滑动`
- **video_outro**: `渐隐`
- **group_animations**: `小火车`
- **text_intro**: `渐显` · `向上滑动` · `放大`
- **text_outro**: `渐隐` · `弹簧`
- **text_loop**: `色差故障` · `晃动`
- **fonts**: `BebasNeue` · `Anton` · `PlayfairDisplay_Italic` · `Montserrat` · `Poppins_Bold` · `KaushanScript` · `思源粗宋`
- **audio_scene**: `回音`
- **tone**: `花栗鼠`

> Nama di luar daftar terverifikasi tetap non-VIP di katalog, tapi belum diuji satu per satu di CapCut 10.1; cek 1x di aplikasi sebelum dipakai massal. Bubble, fancy text, dan sticker tidak punya katalog di pyCapCut.

## Style Pack per pola

Style pack = kombinasi pilihan non-VIP untuk satu pola. Dipakai oleh `tools/make_variant.py` untuk membuat varian visual draft (transisi, filter, animasi teks) dari draft hasil `factory/build.py`.

### ND-A Daily Vlog (`nd_daily_vlog`)

#### Cinematic Soft — `nd_daily_vlog:cinematic-soft`

Biru dingin tipis, transisi dissolve/glow halus, teks fade pelan.

- **Transisi:** `叠化` · `眩光叠化` · `色彩溶解` · `泛白`
- **Filter:** `冷蓝` 15% · `青橙` 18%
- **Teks masuk:** `渐显` · `模糊`
- **Teks keluar:** `渐隐` · `模糊`
- **Teks loop:** `漂浮`
- **Video masuk:** `渐显` · `模糊渐显`
- **Video keluar:** `渐隐` · `模糊渐隐`
- **Font:** title: `BebasNeue`, `Anton`; caption: `Montserrat`, `PublicSans`
- **Efek video (referensi):** `胶片` · `胶片漏光` · `柔光` · `细闪`
- _Paket default paling aman untuk Daily Vlog._

#### Warm Golden Hour — `nd_daily_vlog:warm-golden`

Tone hangat keemasan, transisi dissolve/push, judul naik pelan.

- **Transisi:** `叠化` · `推近` · `拉远` · `泛白`
- **Filter:** `暖黄` 18% · `落日` 20% · `熔金` 15%
- **Teks masuk:** `渐显` · `向上滑动`
- **Teks keluar:** `渐隐` · `向上溶解`
- **Teks loop:** `漂浮发光`
- **Video masuk:** `渐显` · `放大`
- **Video keluar:** `渐隐` · `模糊渐隐`
- **Font:** title: `BebasNeue`, `PlayfairDisplay_Italic`; caption: `Montserrat`
- **Efek video (referensi):** `胶片漏光` · `天使光` · `柔光` · `光晕`
- _Cocok untuk klip golden hour / sunset._

#### Retro Film — `nd_daily_vlog:retro-film`

Film grain, VHS/复古, transisi film & dissolve, teks typewriter.

- **Transisi:** `旧胶片` · `回忆` · `眩光叠化` · `叠化`
- **Filter:** `复古2` 30% · `VHS_I` 25% · `秋天` 25%
- **Teks masuk:** `打字机` · `渐显`
- **Teks keluar:** `渐隐`
- **Teks loop:** `投影颤抖`
- **Video masuk:** `渐显` · `模糊渐显`
- **Video keluar:** `渐隐`
- **Font:** title: `BebasNeue`, `Anton`; caption: `Typewriter`, `Montserrat`
- **Efek video (referensi):** `老电影_II` · `复古_DV` · `胶片框` · `荧幕噪点`
- _Nuansa analog; cek copyright musik tetap di CapCut._

### ND-B Weekend Story (`nd_weekend_story`)

#### Clean Travel — `nd_weekend_story:clean-travel`

Biru/cyan bersih, dissolve & push, caption fade.

- **Transisi:** `叠化` · `推近` · `拉远` · `滑动`
- **Filter:** `冷蓝` 15% · `晴空` 20% · `青橙` 18%
- **Teks masuk:** `渐显` · `向上滑动`
- **Teks keluar:** `渐隐`
- **Teks loop:** `漂浮`
- **Video masuk:** `渐显` · `放大`
- **Video keluar:** `渐隐` · `缩小`
- **Font:** title: `PlayfairDisplay_Italic`, `BebasNeue`; caption: `Montserrat`
- **Efek video (referensi):** `胶片` · `柔光` · `晴天光线`
- _Default Weekend Story._

#### Golden Travel — `nd_weekend_story:golden-travel`

Hangat sunset, transisi dissolve/glow, video intro fade.

- **Transisi:** `叠化` · `眩光叠化` · `泛白` · `推近`
- **Filter:** `暖黄` 18% · `落日` 20% · `傍晚` 18%
- **Teks masuk:** `渐显`
- **Teks keluar:** `渐隐`
- **Teks loop:** `漂浮发光`
- **Video masuk:** `渐显` · `模糊渐显`
- **Video keluar:** `渐隐`
- **Font:** title: `PlayfairDisplay_Italic`, `BebasNeue`; caption: `Montserrat`
- **Efek video (referensi):** `胶片漏光` · `天使光` · `丁达尔光线`
- _Cocok untuk kota dengan tone hangat/senja._

### ND-C Coming Soon (`nd_coming_soon`)

#### Epic Teaser — `nd_coming_soon:epic-teaser`

Flash & push, judul pop/zoom, teks keluar mengecil.

- **Transisi:** `闪白` · `推近` · `叠化` · `闪黑`
- **Teks masuk:** `放大` · `弹出` · `闪动`
- **Teks keluar:** `渐隐` · `缩小`
- **Teks loop:** `闪动脉冲`
- **Video masuk:** `动感放大` · `放大`
- **Video keluar:** `渐隐` · `缩小`
- **Font:** title: `Anton`, `BebasNeue`; caption: `Montserrat`
- **Efek video (referensi):** `闪光灯` · `蓝光爆闪` · `胶片漏光` · `电影感`
- _Paket default Coming Soon._

#### Dark Cinema — `nd_coming_soon:dark-cinema`

Hitam/flash, judul blur-to-sharp, lebih kalem & sinematik.

- **Transisi:** `闪黑` · `推近` · `叠化` · `闪白`
- **Teks masuk:** `模糊` · `放大`
- **Teks keluar:** `渐隐`
- **Teks loop:** `漂浮`
- **Video masuk:** `渐显` · `模糊渐显`
- **Video keluar:** `渐隐`
- **Font:** title: `Anton`, `PlayfairDisplay_Italic`; caption: `Montserrat`
- **Efek video (referensi):** `暗角` · `胶片漏光` · `老电影_II` · `丁达尔光线`
- _Untuk teaser brand/premium._

### ND-D Birthday Aesthetic (`nd_birthday`)

#### Pastel Soft — `nd_birthday:pastel-soft`

Pastel & lembut, dissolve, teks glow masuk pelan.

- **Transisi:** `叠化` · `色彩溶解` · `眩光叠化` · `泛白`
- **Filter:** `温柔` 30% · `蜜桃` 20% · `好梦` 25% · `怦然心动` 20%
- **Teks masuk:** `渐显` · `微光弹入` · `光晕`
- **Teks keluar:** `渐隐` · `辉光渐隐`
- **Teks loop:** `漂浮`
- **Video masuk:** `渐显`
- **Video keluar:** `渐隐`
- **Font:** title: `KaushanScript`, `Freehand`; caption: `Montserrat`
- **Efek video (referensi):** `细闪` · `花瓣飘落` · `金粉` · `柔光`
- _Default Birthday Aesthetic._

#### Warm Scrapbook — `nd_birthday:warm-scrapbook`

Album kenangan: transisi halaman & glow, warna hangat.

- **Transisi:** `叠化` · `翻页` · `回忆` · `色彩溶解`
- **Filter:** `温柔` 25% · `白茶` 20% · `秋天` 20%
- **Teks masuk:** `渐显` · `翻页渐显` · `漂浮翻页`
- **Teks keluar:** `渐隐`
- **Teks loop:** `漂浮发光`
- **Video masuk:** `渐显` · `模糊渐显`
- **Video keluar:** `渐隐`
- **Font:** title: `KaushanScript`, `Pinyon_Script`; caption: `Montserrat`
- **Efek video (referensi):** `胶片框` · `老照片` · `光晕` · `金粉`
- _Untuk birthday + throwback foto lama._

### ND-E January Recap (`nd_recap`)

#### Nostalgic Year — `nd_recap:nostalgic`

Film/retro tipis, transisi dissolve & whip, teks fade/typewriter.

- **Transisi:** `叠化` · `抖动` · `旧胶片` · `回忆` · `色彩溶解`
- **Filter:** `冷蓝` 12% · `复古2` 25% · `秋天` 22%
- **Teks masuk:** `渐显` · `打字机`
- **Teks keluar:** `渐隐` · `向上溶解`
- **Teks loop:** `漂浮`
- **Video masuk:** `渐显`
- **Video keluar:** `渐隐`
- **Font:** title: `BebasNeue`, `PlayfairDisplay_Italic`; caption: `Montserrat`, `Typewriter`
- **Efek video (referensi):** `胶片` · `胶片漏光` · `老电影_II` · `暗角`
- _Default January Recap._

#### Bright Year — `nd_recap:bright-year`

Cerahkan recap: transisi push/slide, warna cerah.

- **Transisi:** `叠化` · `推近` · `拉远` · `滑动`
- **Filter:** `晴空` 18% · `奶绿` 20% · `青橙` 16%
- **Teks masuk:** `渐显` · `向上滑动`
- **Teks keluar:** `渐隐`
- **Teks loop:** `漂浮`
- **Video masuk:** `渐显` · `放大`
- **Video keluar:** `渐隐`
- **Font:** title: `BebasNeue`, `Anton`; caption: `Montserrat`
- **Efek video (referensi):** `细闪` · `晴天光线` · `柔光` · `天使光`
- _Lebih ceria untuk recap liburan/tahun._

### D-A JJ Loop (`d_jj_loop`)

#### Neon Punch — `d_jj_loop:neon-punch`

Filter gonta-ganti (cool/BW/VHS/vivid), judul pop + loop shake.

- **Filter:** `冷蓝` 60% · `BW_2` 85% · `VHS_I` 55% · `鲜艳_I` 60% · `夜视仪` 50%
- **Teks masuk:** `放大` · `弹出` · `故障`
- **Teks keluar:** `渐隐` · `缩小`
- **Teks loop:** `晃动` · `心跳频闪` · `色差故障` · `逐字放大`
- **Font:** title: `思源粗宋`, `悠然体`, `Anton`; caption: `Poppins_Bold`
- **Efek video (referensi):** `闪白` · `色差` · `轻微抖动` · `闪屏`
- _Default JJ Loop (domestik)._

#### Glitch Rave — `d_jj_loop:glitch-rave`

Versi lebih hard: filter saturasi tinggi, teks glitch, loop cepat.

- **Filter:** `复古2` 40% · `高饱和战士` 60% · `赛博朋克` 50% · `BW_3` 80%
- **Teks masuk:** `故障` · `故障弹跳` · `闪动`
- **Teks keluar:** `故障` · `缩小`
- **Teks loop:** `故障闪动` · `像素跳动` · `颤抖_II`
- **Font:** title: `思源粗宋`, `Poppins_Bold`; caption: `Poppins_Bold`
- **Efek video (referensi):** `闪白` · `色差放大` · `马赛克` · `随机闪切`
- _Untuk sound yang lebih kencang._

### D-B Quotes Galau (`d_quotes`)

#### Rainy Mood — `d_quotes:rainy-mood`

Biru gelap, dissolve, teks masuk fade/soft blur.

- **Transisi:** `叠化` · `色彩溶解` · `泛白` · `转场_模糊`
- **Filter:** `冷蓝` 35% · `幽蓝` 30% · `青灰` 30% · `暗棕` 25%
- **Teks masuk:** `渐显` · `模糊`
- **Teks keluar:** `渐隐` · `模糊` · `向上溶解`
- **Teks loop:** `漂浮`
- **Font:** title: `PlayfairDisplay_Italic`, `Bree_Serif`; caption: `Montserrat`
- **Efek video (referensi):** `下雨` · `胶片漏光` · `暗角` · `荧幕噪点`
- _Default Quotes Galau._

#### Warm Melancholy — `d_quotes:warm-melancholy`

Senja hangat redup, dissolve/回忆, teks fade pelan.

- **Transisi:** `叠化` · `色彩溶解` · `回忆`
- **Filter:** `暗棕` 30% · `月夜` 25% · `秋天` 25%
- **Teks masuk:** `渐显` · `向上滑动`
- **Teks keluar:** `渐隐`
- **Teks loop:** `漂浮发光`
- **Font:** title: `PlayfairDisplay_Italic`, `Bree_Serif`; caption: `Montserrat`
- **Efek video (referensi):** `暗角` · `胶片漏光` · `光晕`
- _Nuansa senja/kenangan._

### D-C Birthday Cute (`d_birthday_cute`)

#### Cute Pastel — `d_birthday_cute:cute-pastel`

Pastel lembut, dissolve, teks pop/可爱悦动.

- **Transisi:** `叠化` · `色彩溶解` · `泛白`
- **Filter:** `温柔` 30% · `蜜桃` 25% · `奶绿` 20% · `晴空` 18%
- **Teks masuk:** `渐显` · `弹出` · `可爱悦动` · `俏皮旋入`
- **Teks keluar:** `渐隐` · `缩小`
- **Teks loop:** `漂浮`
- **Video masuk:** `渐显`
- **Video keluar:** `渐隐`
- **Font:** title: `KaushanScript`, `Freehand`; caption: `Montserrat`
- **Efek video (referensi):** `细闪` · `花瓣飘落` · `金粉` · `柔光`
- _Default Birthday Cute (domestik)._

#### Sweet Pop — `d_birthday_cute:sweet-pop`

Lebih playful: transisi awan/hati/bintang, filter pink.

- **Transisi:** `叠化` · `爱心_I` · `爱心_II` · `云朵` · `星星`
- **Filter:** `怦然心动` 25% · `蜜桃` 25% · `紫红` 20%
- **Teks masuk:** `渐显` · `可爱悦动` · `微光弹入`
- **Teks keluar:** `渐隐`
- **Teks loop:** `甜甜圈` · `调皮`
- **Video masuk:** `渐显`
- **Video keluar:** `渐隐`
- **Font:** title: `KaushanScript`, `Freehand`; caption: `Montserrat`
- **Efek video (referensi):** `细闪` · `爱心光斑` · `五彩纸屑` · `金粉`
- _Untuk konten ulang tahun anak/cewek yang ceria._

### D-D JJ Motor Cinematic (`d_jj_motor`)

#### Teal & Orange — `d_jj_motor:teal-orange`

Look sinematik motor: filter teal/orange, transisi whip & dissolve.

- **Transisi:** `抖动` · `叠化` · `推近` · `闪白`
- **Filter:** `青橙` 30% · `冷蓝` 30% · `暗棕` 25% · `夜视仪` 30%
- **Teks masuk:** `渐显` · `故障` · `放大`
- **Teks keluar:** `渐隐` · `缩小`
- **Teks loop:** `晃动`
- **Video masuk:** `渐显` · `动感放大`
- **Video keluar:** `渐隐`
- **Font:** title: `Anton`, `BebasNeue`; caption: `Montserrat`
- **Efek video (referensi):** `暗角` · `胶片漏光` · `镜头变焦` · `轻微抖动`
- _Default JJ Motor Cinematic._

#### Night Fast — `d_jj_motor:night-fast`

Versi malam: flash & glitch, filter neon/VHS.

- **Transisi:** `抖动` · `闪白` · `彩色故障` · `推近`
- **Filter:** `夜视仪` 40% · `赛博朋克` 35% · `高饱和战士` 45% · `VHS_I` 40%
- **Teks masuk:** `故障` · `放大` · `闪动`
- **Teks keluar:** `渐隐` · `故障`
- **Teks loop:** `故障闪动` · `心跳频闪`
- **Video masuk:** `渐显` · `动感放大`
- **Video keluar:** `渐隐`
- **Font:** title: `Anton`, `Poppins_Bold`; caption: `Montserrat`
- **Efek video (referensi):** `闪白` · `色差放大` · `夜视仪` · `马赛克`
- _Untuk drop yang lebih ngebut._

