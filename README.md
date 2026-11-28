# MediaPipe BlazePose ile Vücut Duruşu ve Sağ Omuz Takibi

Bu proje, Google **MediaPipe BlazePose** ve **OpenCV** kullanarak hem canlı webcam akışı hem de statik görseller üzerinden 33 eklem noktalı tam vücut iskeleti tespiti yapar ve hedef eklem olarak belirlenen **Sağ Omuz (Landmark ID: 12)** noktasının 3B normalize (`X, Y, Z`) ve piksel koordinatlarını terminale anlık olarak yazdırır.

## Örnek Çıktı

![BlazePose Vücut Duruşu ve Sağ Omuz Tespiti](sonuc_blazepose.jpg)

## Özellikler
- **Tam Vücut İskelet Çizimi:** Sağ ve sol vücut eklemlerini ayırt eden renkli işaretçiler ve beyaz bağlantı çizgileri ile görselleştirme.
- **Odak Eklem Takibi:** Tüm iskelet çizilirken yalnızca sağ omuz (`RIGHT_SHOULDER`) koordinatlarının terminale basılması.
- **Çift Çalışma Modu:** Canlı kamera (`blazepose_webcam.py`) ve tekil fotoğraf (`blazepose_image.py`) desteği.

## Kurulum

1. Depoyu klonlayın:
   ```bash
   git clone [https://github.com/sinemm-dev/DurusTakipSistemi.git](https://github.com/sinemm-dev/DurusTakipSistemi.git)
   cd DurusTakipSistemi
   ```

2. Gerekli bağımlılıkları yükleyin:
   ```bash
   pip install --no-cache-dir --no-compile -r requirements.txt
   ```

## Kullanım

### 1. Canlı Webcam Üzerinden Çalıştırma
```bash
python blazepose_webcam.py
```
*Çıkmak için görüntü penceresi aktifken `q` veya `ESC` tuşuna basın.*

### 2. Görsel Üzerinden Çalıştırma
Proje dizinine `ornek_foto.jpg` adında bir görsel ekleyin (veya `blazepose_image.py` içerisindeki dosya yolunu güncelleyin) ve çalıştırın:
```bash
python blazepose_image.py
```
*İşlenen görsel `sonuc_blazepose.jpg` olarak proje dizinine kaydedilir.*

## Kullanılan Teknolojiler
- Python 3.9+
- [MediaPipe](https://developers.google.com/mediapipe)
- [OpenCV](https://opencv.org/)
