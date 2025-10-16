# blockchain
# Crypto Project

Bu proje, Python dilinde basit bir blockchain tabanlı kripto para birimi uygulamasıdır. Temel blockchain kavramlarını (blok oluşturma, hash hesaplama, proof of work) gösterir ve bir zincir üzerinde işlemlerin nasıl saklanacağını örnekler.

## Özellikler
- **Blok Oluşturma**: Yeni bloklar oluşturabilir ve zincire ekleyebilirsiniz.
- **İşlem Yönetimi**: İşlemler (gönderici, alıcı, miktar) eklenebilir.
- **Proof of Work**: Basit bir madencilik mekanizması ile bloklar kazılır.
- **Zincir Doğrulama**: Zincirin geçerliliği kontrol edilebilir.

## Kurulum
1. Python 3.x'in yüklü olduğundan emin olun.
2. Proje dizinine gidin:
   ```bash
   cd crypto_project
   Kullanım
   blockchain.py dosyasını çalıştırın:
   python blockchain.py
   Örnek kod, bir blockchain oluşturur, iki işlem ekler ve bir blok kazır. Zincirin geçerliliğini kontrol eder ve blokları listeler.
   Örnek Çıktı
   Blok başarıyla kazıldı! Ödül: Miner1
Zincir geçerli mi? True
Blok #0 - Hash: 0x...
Blok #1 - Hash: 0x...
Genişletme
Daha karmaşık işlem doğrulama mekanizmaları eklenebilir.
Ağ üzerinde çalışan bir P2P yapısı entegre edilebilir.
Kriptografik imzalama için ek kütüphaneler kullanılabilir.
