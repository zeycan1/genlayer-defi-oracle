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
        # 1. Girdi (input) mutlaka bir fonksiyon (callable) olarak tanımlanmalı
        def get_input() -> str:
            return f"Asset to analyze: {asset_name}"
        
        # 2. Görev tanımı ve Kriter (String olarak)
        task_desc = "You are a financial analyst. Provide a 1-word sentiment analysis (Bullish, Bearish, or Neutral) for the provided asset."
        eval_criteria = "The response must be exactly one word: Bullish, Bearish, or Neutral."
        
        # 3. İstenen format: Fonksiyon + Keyword Argümanlar
        result = gl.eq_principle.prompt_non_comparative(
            get_input, 
            task=task_desc, 
            criteria=eval_criteria
        )
        
        # Onaylanan sonucu sözleşmenin durumuna (state) kaydediyoruz
        self.asset_sentiment = result
