# 🤖 Browser Use & Gemini ile Web Otomasyonu

Bu repo, YouTube kanalımdaki **"Yapay Zeka ile Web Otomasyonu"** videosunda kullanılan örnek projedir.

`browser-use` kütüphanesi ve Google'ın `Gemini 2.0 Flash` modelini kullanarak, tarayıcı işlemlerini (tıklama, yazma, gezinme) tamamen doğal dil ile yöneten bir yapay zeka ajanı oluşturur.

## 🚀 Özellikler

- **Doğal Dil Komutları:** "Twitter'a git ve tweet at" gibi cümlelerle tarayıcıyı yönetir.
- **Kalıcı Oturum (Persistent Context):** Tarayıcı geçmişini ve çerezleri kaydeder, böylece her seferinde tekrar giriş yapmanız gerekmez.
- **Vision (Görme) Yeteneği:** Gemini modeli sayesinde sayfa yapısını insanlar gibi görür.
- **SSL Çözümü:** Mac kullanıcıları için olası sertifika hatalarını önleyen ayarlar içerir.

---

## 🛠️ Kurulum

Projeyi bilgisayarınıza indirdikten sonra terminalde aşağıdaki adımları sırasıyla uygulayın.

### 1. Sanal Ortam (Virtual Environment) Oluşturma

Projeyi izole ve hatasız çalıştırmak için önce sanal ortam oluşturup aktif etmelisiniz.

**Mac / Linux kullanıcıları için:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows kullanıcıları için:**

```bash
python -m venv venv
venv\Scripts\activate
```

_(Komutu girdikten sonra terminal satırının başında `(venv)` ibaresini görmelisiniz.)_

### 2. Gerekli Paketleri Yükleyin

```bash
pip install -r requirements.txt
```

### 3. Playwright Tarayıcılarını Yükleyin (Önemli!)

```bash
playwright install
```

### 4. API Anahtarını Ayarlayın

Proje ana dizininde `.env` adında bir dosya oluşturun ve içine Gemini API anahtarınızı yapıştırın:

```env
GEMINI_API_KEY=... (Buraya kendi anahtarınızı yapıştırın)
```

_(API anahtarınızı [Google AI Studio](https://aistudio.google.com/)'dan ücretsiz alabilirsiniz.)_

---

## ▶️ Kullanım

Botu çalıştırmak için şu komutu kullanın:

```bash
python main.py
```

_(Mac kullanıyorsanız `python3 main.py` yazmanız gerekebilir.)_

### ⚠️ Önemli İpucu: İlk Çalıştırma

Bot ilk kez çalıştığında `chrome_data` klasörü oluşturarak temiz bir tarayıcı açacaktır.

1.  Eğer Twitter (X) gibi giriş gerektiren bir işlem yapacaksanız, bot açıldığında **ilk seferde elle giriş yapın**.
2.  Giriş yaptıktan sonra programı durdurun ve tekrar çalıştırın.
3.  Artık bot sizi hatırlayacak ve işlemleri otomatik yapabilecektir!

---

**Video Linki:** [YouTube Video Linki Buraya Gelecek]
