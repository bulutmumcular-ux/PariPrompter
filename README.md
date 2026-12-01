# Prompter (TV ekranı için)

Sahnedeki konuşmacının metnini bir TV'den okuyabilmesi için tek dosyalık bir uygulama. İnternet gerekmez; kurulum yok.
(src: Claude, 2026-10-26 — tasarım: claude.ai "TV Prompter" canvas'ı, https://claude.ai/artifact/JZj8uhyYcXLT5c4dJEZTie)

## En kolayı: kurulumsuz klasör (Chrome) — sesle takip, internetsiz
`PariPrompter-web.zip`'i indirin, açın. Çıkan **PariPrompter** klasöründeki `PariPrompter.html`'i **Chrome** ile açın (sağ tık → Birlikte Aç → Google Chrome). Uygulama kurulmadığı için Mac'in "güvenli değil" uyarısı çıkmaz; Windows'ta da aynı klasör çalışır.
- Klasörü bütün olarak tutun: `vosk.js` ve `models/` sayfanın yanında durmalı. Yalnızca HTML'i kopyalarsanız sesle takip internetli moda düşer.
- İlk kullanımda model açılır (birkaç saniye); sonra tarayıcı hatırlar. Chrome mikrofon izni sorar: **İzin ver**.
(src: Claude, 2026-12-01 — Mac'te Chrome ile file:// üzerinden sentetik sesle TR ve EN test edildi ✅; Windows, Edge ve Safari denenmedi ❓)

## Masaüstü uygulaması (Mac + Windows) — sesle takip
Konuşmacı okudukça metin kendiliğinden ilerler. Ses tanıma bilgisayarın içinde çalışır (Vosk; Türkçe ve İngilizce modeller uygulamanın içinde); internet gerekmez, ses hiçbir yere gönderilmez.
(src: Claude, 2026-12-01 — sentetik sesle TR ve EN test edildi ✅; gerçek konuşmacı, salon gürültüsü ve Windows'ta denenmedi ❓)

- **Mac:** `PariPrompter-<sürüm>-mac.dmg` → açın, PariPrompter'ı Uygulamalar'a sürükleyin. Uygulama Apple'a imzalatılmadığı için macOS "güvenli değil" der: bir kez açmayı deneyin, sonra Sistem Ayarları → Gizlilik ve Güvenlik → **Yine de Aç**. Şirket yönetimindeki (ör. Jamf) Mac'lerde bu da engellenebilir (🟡 kullanıcı bildirdi, 2026-12-01); o zaman yukarıdaki kurulumsuz klasörü kullanın. Mikrofon izni sorulunca **İzin ver**.
- **Windows:** `PariPrompter-<sürüm>-windows.exe` tek dosyadır, kurulum yok; çift tıklayın. SmartScreen uyarısında **Ek bilgi → Yine de çalıştır**. Her açılışta birkaç saniye kendini açar.

Kullanım:
1. **Sesle takip**'i açın, dili seçin (**Türkçe / English**). Rozet **Hazır** olunca model yüklenmiştir (ilk seferde biraz sürer).
2. **Başlat**'a basın: mikrofon dinlemeye başlar, ses çubuğu hareket eder, duyulan sözcükler panelde görünür.
3. Konuşmacı okudukça okunan sözcükler TV'de grileşir ve okunan satır okuma çizgisinde kalır. Konuşmacı ara verirse metin bekler; atlarsa ya da geri dönerse birkaç sözcük sonra yerini yeniden bulur.
4. Elle kaydırma (tekerlek, ↑/↓, Page Up/Down) her zaman çalışır; takip yeni konumdan devam eder. `V` sesle takibi açar/kapatır.

Sesle takip açıkken hız ayarı kullanılmaz. Mikrofonu konuşmacıya yakın tutun; salon sesi ve müzik tanımayı zorlaştırır.

## Tarayıcı sürümü
- **`PariPrompter.html`** tek başına yeter: yazı tipleri dosyanın içinde. USB'ye ya da paylaşılan klasöre kopyalayıp çift tıklayın; internet ve kurulum gerekmez. En iyi sonuç için **Chrome** ya da **Edge** kullanın.
- `PariPrompter.html` derlenmiş dosyadır; elle düzenlemeyin. Değişiklikler `prompter.html`'de yapılır, sonra `python3 build.py` çalıştırılır (yazı tiplerini `fonts/` klasöründen dosyaya gömer).

## İki ekranla kullanım (dizüstü + TV)
1. TV'yi HDMI ile bağlayın ve ekranı **genişletin** (yansıtma değil).
2. `PariPrompter.html`'i açın, metni yapıştırın ya da **Metni içe aktar** ile .txt yükleyin (dosyayı metin alanına sürüklemek de olur).
3. **TV penceresini aç**'a basın. Chrome/Edge izin isterse verin: pencere doğrudan TV'de açılır. Açılmazsa pencereyi TV'ye sürükleyin.
4. TV penceresinde **Tam ekran için tıklayın** yazısına bir kez tıklayın (ya da `F`).
5. Dizüstündeki panelden yönetin: metin, hız, yazı boyutu, okuma çizgisi, metin genişliği, ayna ve zamanlayıcı TV'ye anında gider.

Tek ekran (ya da yansıtma) ile: **Bu pencerede TV** düğmesi aynı pencereyi TV görünümüne çevirir; `Esc` ile panele dönülür.

## Kısayollar
| Tuş | İş |
|---|---|
| Boşluk | Başlat / duraklat |
| ↑ / ↓ | Bir satır geri / ileri |
| Page Up / Page Down | Paragraf geri / ileri — sunum kumandaları (clicker) bu tuşları gönderir |
| + / − | Hızlandır / yavaşlat |
| R | Başa dön |
| M | Ayna |
| F | Tam ekran (TV görünümünde) |

Önizleme ve TV ekranı fare tekerleği ya da sürükleme ile de kaydırılır; akış açıksa metin yeni konumdan devam eder.

## Metin biçimi
- Paragrafları boş satırla ayırın.
- Tek başına `[ ... ]` içindeki paragraf TV'de yeşil işaret olarak görünür, ör. `[Duraklat]`, `[Kameraya bak]`.

## Notlar
- Tarayıcı sürümünde (`PariPrompter.html`) sesle takip Chrome/Edge'in kendi ses tanımasıyla çalışır ve **internet ister**. İnternetsiz sesle takip için masaüstü uygulamasını kullanın.
- Metin ve ayarlar tarayıcıda hatırlanır (aynı bilgisayar + aynı tarayıcı). Gösteriden önce **Metni kaydet** ile .txt yedeği alın.
- Zamanlayıcı yalnızca metin akarken ilerler. Geri sayımda son 30 saniyede sarı, süre aşılınca kırmızı olur.
- Panel ile TV penceresi arasındaki bağ, panelden açılan pencerede her tarayıcıda çalışır. Elle açılan ikinci pencere (`prompter.html#tv`) ancak tarayıcı izin verirse eşitlenir; Chrome'da `file://` için bu doğrulanmadı ❓ — sorun olursa TV penceresini hep paneldeki düğmeyle açın.

## Masaüstü sürümünü derlemek (geliştirici)
Mac'te, Node.js 20+ ile:
```bash
npm install
npm run models      # Vosk TR + EN modellerini indirir (models/, ~80 MB)
npm start           # geliştirme modunda açar
npm run dist        # dist/ altına Mac .dmg ve Windows .exe üretir
python3 build.py    # PariPrompter.html + dist/PariPrompter-web.zip (kurulumsuz klasör)
```
Derlenen dosyalar ve modeller depoya konmaz (çok büyük); `dist/` içinden paylaşılır.
Test için: `PARI_FAKE_AUDIO=/yol/ses.wav npm start` mikrofon yerine bir WAV dosyası çalar.
