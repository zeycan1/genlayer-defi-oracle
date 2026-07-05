# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
from genlayer import *

class DefiSentimentOracle(gl.Contract):
    asset_sentiment: str

    def __init__(self):
        # Sözleşme ilk kurulduğunda varsayılan değer atanır
        self.asset_sentiment = "Not analyzed yet"

    @gl.public.view
    def get_sentiment(self) -> str:
        # Blokzincirine kaydedilmiş son analizi okumak için
        return self.asset_sentiment

    @gl.public.write
    def analyze_asset(self, asset_name: str):
        # 1. Yapay zekaya (LLM) gidecek girdiyi hazırlıyoruz
        def get_input() -> str:
            return f"Asset to analyze: {asset_name}"
            
        # 2. LLM'e vereceğimiz görev (Task)
        task = "You are a financial analyst. Provide a 1-sentence sentiment analysis (Bullish, Bearish, or Neutral) for the provided asset based on general crypto knowledge."
        
        # 3. Validatörlerin yapay zekanın cevabını doğrularken kullanacağı kriter (Criteria)
        criteria = "The response must be exactly one sentence and must clearly state if the sentiment is Bullish, Bearish, or Neutral."
        
        # 4. GenLayer'ın fikir birliği (Consensus) mekanizmasını çalıştırıyoruz
        # Bu fonksiyon, sonucu doğrular ve validatörler onaylarsa işlemi zincire yazar.
        result = gl.eq_principle.prompt_non_comparative(get_input, task, criteria)
        
        # 5. Onaylanan sonucu sözleşmenin durumuna (state) kaydediyoruz
        self.asset_sentiment = result
