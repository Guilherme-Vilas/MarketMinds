"""
MarketMinds - Sistema Multi-Agente para Análise de Ações
CLI que utiliza CrewAI para análise automatizada de ações da bolsa de valores.
"""

import os
from datetime import datetime
from dotenv import load_dotenv
from crewai import Agent, Crew, Process, Task
from agents import (
    create_market_researcher,
    create_technical_analyst,
    create_investment_advisor
)

# Carrega variáveis de ambiente
load_dotenv()


def create_research_task(ticker: str, researcher: Agent) -> Task:
    """
    Cria a tarefa de pesquisa de notícias e sentimentos de mercado.
    """
    return Task(
        description=f"""
        Busque as últimas notícias, rumores e análises de mercado sobre a ação {ticker}.
        Identifique:
        1. Notícias recentes (últimas 2 semanas)
        2. Sentimento geral de mercado (positivo/negativo/neutro)
        3. Eventos corporativos relevantes (lucros, fusões, processos, etc.)
        4. Opiniões de analistas e instituições financeiras
        
        Seja específico e cite fontes. Organize as informações de forma clara e objetiva.
        """,
        agent=researcher,
        expected_output="Relatório estruturado com notícias recentes, sentimento de mercado "
                       "e eventos relevantes sobre a ação analisada."
    )


def create_analysis_task(ticker: str, analyst: Agent) -> Task:
    """
    Cria a tarefa de análise técnica com dados financeiros.
    """
    return Task(
        description=f"""
        Analise a performance técnica da ação {ticker} nos últimos 30 dias.
        Calcule e interprete:
        1. Variação percentual no período
        2. Tendência de preço (alta/baixa/lateral)
        3. Médias móveis e cruzamentos
        4. Volatilidade e volume de negociação
        5. Suportes e resistências observados
        6. Indicadores técnicos relevantes
        
        Forneça uma análise quantitativa clara, com números específicos e gráficos mentais
        (descreva os padrões identificados).
        """,
        agent=analyst,
        expected_output="Relatório técnico detalhado com métricas, tendências e padrões "
                       "identificados nos dados históricos da ação."
    )


def create_report_task(ticker: str, advisor: Agent, research_task: Task, analysis_task: Task) -> Task:
    """
    Cria a tarefa final de compilação e recomendação.
    """
    return Task(
        description=f"""
        Com base nas análises realizadas pelo Market Researcher e pelo Technical Analyst,
        compile um relatório final de investimento sobre {ticker} em formato Markdown.
        
        O relatório deve conter:
        
        # RELATÓRIO DE INVESTIMENTO - {ticker}
        
        ## 1. RESUMO EXECUTIVO
        - Síntese em 2-3 parágrafos
        
        ## 2. ANÁLISE QUALITATIVA (Mercado e Notícias)
        - Resumo das principais notícias
        - Sentimento de mercado
        - Eventos relevantes
        
        ## 3. ANÁLISE TÉCNICA (Dados e Indicadores)
        - Performance nos últimos 30 dias
        - Tendências e padrões identificados
        - Indicadores técnicos
        
        ## 4. PRÓS E CONTRAS
        - Liste os pontos positivos
        - Liste os pontos negativos
        
        ## 5. RECOMENDAÇÃO FINAL
        - Ação recomendada: COMPRAR / MANTER / VENDER
        - Justificativa clara
        - Nível de confiança (Alto/Médio/Baixo)
        - Riscos principais
        
        ## 6. CONCLUSÃO
        - Resumo final e próximos passos sugeridos
        
        Seja objetivo, profissional e direto. Evite jargões desnecessários, mas use
        terminologia apropriada para investidores experientes.
        """,
        agent=advisor,
        expected_output="Relatório completo em formato Markdown, pronto para ser salvo em arquivo.",
        context=[research_task, analysis_task]
    )


def run_analysis(ticker: str, progress_callback=None):
    """
    Executa a análise de uma ação.
    
    Args:
        ticker: Símbolo da ação (ex: AAPL, PETR4.SA)
        progress_callback: Função opcional para atualizar progresso (recebe mensagem)
        
    Returns:
        tuple: (sucesso: bool, resultado: str, arquivo_salvo: str ou None, erro: str ou None)
    """
    if not ticker:
        error = "Erro: Ticker não pode estar vazio."
        if progress_callback:
            progress_callback(error)
        return False, None, None, error
    
    ticker = ticker.strip().upper()
    
    def log(message):
        if progress_callback:
            progress_callback(message)
        else:
            print(message)
    
    log(f"🔄 Iniciando análise para {ticker}...")
    log("   Isso pode levar alguns minutos...\n")
    
    # Verifica se a API key está configurada
    if not os.getenv("OPENAI_API_KEY"):
        error = "⚠️  AVISO: OPENAI_API_KEY não encontrada no .env\nPor favor, adicione sua chave OpenAI no arquivo .env"
        log(error)
        return False, None, None, error
    
    try:
        # Cria os agentes
        log("📊 Criando time de especialistas...")
        researcher = create_market_researcher()
        analyst = create_technical_analyst()
        advisor = create_investment_advisor()
        
        # Cria as tarefas
        log("📋 Definindo tarefas...")
        research_task = create_research_task(ticker, researcher)
        analysis_task = create_analysis_task(ticker, analyst)
        report_task = create_report_task(ticker, advisor, research_task, analysis_task)
        
        # Cria a crew
        log("👥 Montando a equipe...")
        crew = Crew(
            agents=[researcher, analyst, advisor],
            tasks=[research_task, analysis_task, report_task],
            process=Process.sequential,  # Execução sequencial (pesquisa -> análise -> relatório)
            verbose=False  # Desabilitado para GUI
        )
        
        # Executa a crew
        log(f"🚀 Executando análise para {ticker}...\n")
        log("⏳ Por favor, aguarde... Isso pode levar alguns minutos.\n")
        
        result = crew.kickoff()
        
        # Salva o resultado
        output_file = "relatorio_investimento.md"
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(f"# RELATÓRIO DE INVESTIMENTO - {ticker}\n\n")
            f.write(f"**Gerado em:** {timestamp}\n\n")
            f.write("---\n\n")
            f.write(str(result))
        
        log(f"\n✅ Análise concluída!")
        log(f"📄 Relatório salvo em: {output_file}\n")
        
        return True, str(result), output_file, None
        
    except Exception as e:
        error_msg = f"❌ Erro durante a execução: {str(e)}\n\nVerifique:\n  - Sua OPENAI_API_KEY está correta no arquivo .env\n  - O ticker informado é válido\n  - Sua conexão com a internet está funcionando"
        log(error_msg)
        return False, None, None, str(e)


def main():
    """
    Função principal CLI que orquestra a análise.
    """
    print("=" * 60)
    print("  MARKETMINDS - Sistema Multi-Agente de Análise de Ações")
    print("=" * 60)
    print()
    
    # Solicita o ticker ao usuário
    ticker = input("Qual ação você quer analisar? (ex: AAPL, PETR4.SA, TSLA): ").strip().upper()
    
    success, result, output_file, error = run_analysis(ticker, progress_callback=print)
    
    if success:
        print("\n" + "=" * 60)
    else:
        print(f"\n{error}")


if __name__ == "__main__":
    main()

