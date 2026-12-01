# JARVIS 2

**JARVIS 2**, yerel olarak bilgisayarınızda çalışan, Türkçe sohbet edebilen ve verdiğiniz doğrudan veya dolaylı komutlara göre uygulamaları ya da web sayfalarını açabilen açık kaynaklı bir yapay zeka asistanıdır.

## Özellikler
- **Yerel Yapay Zeka Modeli:** `gemma3:1b` modeli üzerinden çalışır.
- **Sohbet ve Bilgi Yanıtlama:** Günlük soruları ve sohbetleri yanıtlar.
- **Uygulama ve Site Tetikleme:** YouTube, Paint ve Hesap Makinesi gibi hedefleri doğrudan veya dolaylı isteklerden algılar.
- **Hafif Yapı:** Düşük ve orta seviye sistemlerde hızlı yanıt verecek şekilde sade tutulmuştur.

## Gereksinimler
1. **Python (3.10 veya üzeri):** [python.org/downloads](https://www.python.org/downloads/) üzerinden kurun ve kurulum sırasında **Add Python to PATH** seçeneğini işaretleyin.
2. **Ollama:** [ollama.com/download](https://ollama.com/download) üzerinden `OllamaSetup.exe` ile kurun.

## Kurulum ve Çalıştırma
1. Terminal / CMD / PowerShell açıp modeli indirin:
   ollama pull gemma3:1b
2. Gerekli Python paketini kurun:
   pip install -r requirements.txt
3. Proje klasörüne girip asistanı başlatın:
   python J.A.R.V.I.S.py

## Örnek Kullanım
- **Sohbet / Bilgi:** "Merhaba, sen kimsin?", "YouTube nedir kısaca anlatır mısın?"
- **Doğrudan Komut:** "YouTube aç", "Paint aç", "Hesap makinesi aç"
- **Dolaylı İstek:** "Biraz resim çizmem gerek", "Video izlemek istiyorum"

## Notlar ve Sorun Giderme
- `gemma3:1b` hafif bir model olduğu için çok belirsiz dolaylı cümlelerde nadiren farklı bir komut tetikleyebilir; komutu daha açık yazmak sorunu çözer.
- Yanıt alınamıyorsa Ollama'nın arka planda (`ollama app.exe` / sistem tepsisi simgesi) çalıştığını kontrol edin.