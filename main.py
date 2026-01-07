import os
import asyncio
from dotenv import load_dotenv
from browser_use import Agent
from browser_use.llm.google import ChatGoogle
import certifi
# Mac için SSL sertifika ayarları
os.environ['SSL_CERT_FILE'] = certifi.where()

load_dotenv()

# Gemini modelini tanımlıyoruz
llm = ChatGoogle(
    model="gemini-2.0-flash-exp",
    api_key=os.getenv("GEMINI_API_KEY")
)

async def main():
    # Görevi doğal dille veriyoruz
    agent = Agent(
        task="""Amazon'a git, 'iPhone 15 kılıfı' arat ve en ucuz 3 ürünü bul.
Her ürün için ürün linkini ve fiyatını al.
Sonucu şu formatta JSON olarak döndür:
{
  "urun_linki": "https://www.amazon.com.tr/urun-linki-1", "urun_basligi": "Urun adi 1",  "fiyat": "90,00 TL",
  "urun_linki": "https://www.amazon.com.tr/urun-linki-2", "urun_basligi": "Urun adi 2",  "fiyat": "98,00 TL",
  "urun_linki": "https://www.amazon.com.tr/urun-linki-3", "urun_basligi": "Urun adi 3",  "fiyat": "99,00 TL"
}
ÖNEMLİ: Key olarak sadece URL'yi kullan, value olarak sadece fiyatı kullan. URL ve fiyatı aynı string içinde birleştirme.""",
        llm=llm
    )
    
    result = await agent.run()
    
    # Extract the final result
    final_result = result.final_result()
    print("Ürün Linkleri ve Fiyatları:")
    print(final_result)

if __name__ == "__main__":
    asyncio.run(main())