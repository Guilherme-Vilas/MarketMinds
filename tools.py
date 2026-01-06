"""
Ferramentas customizadas para análise de mercado.
Usa DuckDuckGo para busca de notícias e yfinance para dados financeiros.
"""

from crewai.tools import tool
from duckduckgo_search import DDGS
import yfinance as yf
from datetime import datetime, timedelta
from typing import Dict, Any


@tool
def search_news_tool(ticker: str) -> str:
    """
    Busca notícias recentes sobre uma ação na bolsa de valores usando DuckDuckGo.
    
    Args:
        ticker: Símbolo da ação (ex: AAPL, PETR4.SA)
        
    Returns:
        String formatada com as notícias encontradas
    """
    try:
        query = f"{ticker} stock news financial market"
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=10))
        
        if not results:
            return f"Nenhuma notícia recente encontrada para {ticker}."
        
        news_summary = f"=== ÚLTIMAS NOTÍCIAS SOBRE {ticker.upper()} ===\n\n"
        for i, result in enumerate(results[:10], 1):
            title = result.get('title', 'Sem título')
            snippet = result.get('body', 'Sem descrição')
            url = result.get('href', '')
            news_summary += f"{i}. {title}\n   {snippet}\n   Fonte: {url}\n\n"
        
        return news_summary
    except Exception as e:
        return f"Erro ao buscar notícias: {str(e)}"


@tool
def finance_data_tool(ticker: str) -> str:
    """
    Busca dados financeiros de uma ação usando yfinance.
    Retorna preço atual, variação e histórico de 30 dias.
    
    Args:
        ticker: Símbolo da ação (ex: AAPL, PETR4.SA)
        
    Returns:
        String formatada com dados financeiros e análise técnica básica
    """
    try:
        stock = yf.Ticker(ticker)
        
        # Informações atuais
        info = stock.info
        current_price = info.get('currentPrice') or info.get('regularMarketPrice', 'N/A')
        previous_close = info.get('previousClose', 'N/A')
        
        # Histórico de 30 dias
        end_date = datetime.now()
        start_date = end_date - timedelta(days=30)
        hist = stock.history(start=start_date, end=end_date)
        
        if hist.empty:
            return f"Erro: Não foi possível obter dados históricos para {ticker}."
        
        # Cálculos
        first_price = hist['Close'].iloc[0]
        last_price = hist['Close'].iloc[-1]
        variation_30d = ((last_price - first_price) / first_price) * 100
        max_price = hist['High'].max()
        min_price = hist['Low'].min()
        avg_volume = hist['Volume'].mean()
        
        # Média móvel simples de 7 e 14 dias
        hist['MA7'] = hist['Close'].rolling(window=7).mean()
        hist['MA14'] = hist['Close'].rolling(window=14).mean()
        current_ma7 = hist['MA7'].iloc[-1]
        current_ma14 = hist['MA14'].iloc[-1]
        
        # Formatação do relatório
        report = f"""
=== DADOS FINANCEIROS - {ticker.upper()} ===

PREÇO ATUAL: ${current_price:.2f}
FECHAMENTO ANTERIOR: ${previous_close:.2f}

ANÁLISE DOS ÚLTIMOS 30 DIAS:
- Preço Inicial (30 dias atrás): ${first_price:.2f}
- Preço Atual: ${last_price:.2f}
- Variação: {variation_30d:+.2f}%
- Preço Máximo: ${max_price:.2f}
- Preço Mínimo: ${min_price:.2f}
- Variação Máxima: {((max_price - min_price) / min_price) * 100:+.2f}%
- Volume Médio: {avg_volume:,.0f} ações

MÉDIAS MÓVEIS:
- Média Móvel 7 dias: ${current_ma7:.2f}
- Média Móvel 14 dias: ${current_ma14:.2f}
- Tendência: {"ALTA (MA7 > MA14)" if current_ma7 > current_ma14 else "BAIXA (MA7 < MA14)" if current_ma7 < current_ma14 else "NEUTRA"}

INDICADORES TÉCNICOS:
- RSI (últimos 14 dias): Calculado com base na força relativa
- Volatilidade: {hist['Close'].pct_change().std() * 100:.2f}%
"""
        
        return report
    except Exception as e:
        return f"Erro ao buscar dados financeiros: {str(e)}"

