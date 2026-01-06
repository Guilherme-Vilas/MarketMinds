# MarketMinds 🚀

Sistema Multi-Agente para Análise de Ações usando CrewAI.

## 📋 Descrição

O MarketMinds é uma aplicação CLI que utiliza inteligência artificial para analisar ações da bolsa de valores. O sistema conta com 3 agentes especializados que trabalham em conjunto:

- **Market Researcher**: Busca notícias e identifica sentimentos de mercado
- **Technical Analyst**: Analisa dados técnicos e indicadores financeiros
- **Investment Advisor**: Compila tudo e produz recomendação final

## 🛠️ Instalação

### 1. Clone o repositório (ou crie o ambiente)

```bash
cd MarketMinds
```

### 2. Crie um ambiente virtual (recomendado)

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 3. Instale o tkinter (apenas para GUI - Linux)

Se você usar Linux e quiser usar a interface gráfica, instale o tkinter:

```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora
sudo dnf install python3-tkinter

# Arch
sudo pacman -S tk
```

**Nota**: No Windows e Mac, o tkinter geralmente já vem instalado com Python.

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Configure a API Key da OpenAI

Crie um arquivo `.env` na raiz do projeto:

```bash
OPENAI_API_KEY=sua_chave_aqui
```

**Nota**: Você precisa de uma conta OpenAI e uma API key válida. Acesse: https://platform.openai.com/api-keys

## 🚀 Uso

### Opção 1: Script Automático (Mais Fácil) ⭐

Execute o script de inicialização:

```bash
./start.sh
```

Ou se preferir:

```bash
bash start.sh
```

Este script:
- Ativa automaticamente o ambiente virtual
- Detecta se deve usar `python3` ou `python`
- Tenta abrir a GUI, ou usa CLI como fallback

### Opção 2: Modo Automático (Python Direto)

Execute o script principal que detecta automaticamente o melhor modo:

```bash
python3 run.py
# ou
python run.py  # Se tiver alias configurado
```

Este script tentará abrir a interface gráfica. Se o tkinter não estiver disponível, usará automaticamente a linha de comando.

### Opção 3: Modo GUI (Interface Gráfica)

Execute diretamente a interface gráfica:

```bash
python3 gui.py
# ou
python3 run.py --gui
```

Uma janela será aberta com uma interface intuitiva onde você pode:
- Digitar o ticker da ação (ex: `AAPL`, `PETR4.SA`, `TSLA`)
- Visualizar o progresso em tempo real
- Ver o relatório completo na própria interface
- Salvar o relatório onde desejar

### Opção 4: Modo CLI (Linha de Comando)

Execute o script CLI:

```bash
python3 main.py
# ou
python3 run.py --cli
```

O sistema irá solicitar o ticker da ação e então:

1. Buscará notícias recentes sobre a ação
2. Analisará os dados financeiros dos últimos 30 dias
3. Gerará um relatório completo em Markdown

O relatório será salvo em `relatorio_investimento.md`.

## 📊 Exemplo de Uso

### Interface Gráfica (GUI)

```bash
$ python gui.py
```

Uma janela será aberta. Basta digitar o ticker (ex: `AAPL`) e clicar em "Analisar". O progresso será exibido em tempo real.

### Linha de Comando (CLI)

```bash
$ python main.py
============================================================
  MARKETMINDS - Sistema Multi-Agente de Análise de Ações
============================================================

Qual ação você quer analisar? (ex: AAPL, PETR4.SA, TSLA): AAPL

🔄 Iniciando análise para AAPL...
   Isso pode levar alguns minutos...

📊 Criando time de especialistas...
📋 Definindo tarefas...
👥 Montando a equipe...
🚀 Executando análise para AAPL...

✅ Análise concluída!
📄 Relatório salvo em: relatorio_investimento.md
```

## 📁 Estrutura do Projeto

```
MarketMinds/
├── gui.py               # Interface gráfica (tkinter)
├── main.py              # CLI principal e orquestração
├── agents.py            # Definição dos 3 agentes
├── tools.py             # Ferramentas (SearchTool, FinanceTool)
├── requirements.txt     # Dependências Python
├── .env                 # Variáveis de ambiente (criar você mesmo)
├── .gitignore          # Arquivos ignorados pelo git
└── README.md           # Este arquivo
```

## 🧪 Requisitos

- Python 3.10 ou superior
- Conta OpenAI com API key válida
- Conexão com internet (para buscar notícias e dados financeiros)

## 🔧 Troubleshooting

### Erro: "OPENAI_API_KEY não encontrada"
- Certifique-se de que criou o arquivo `.env` na raiz do projeto
- Verifique se a chave está correta (sem espaços ou aspas extras)

### Erro: "Ticker não encontrado"
- Verifique se o símbolo da ação está correto
- Para ações brasileiras, use o formato: `PETR4.SA`, `VALE3.SA`, etc.
- Para ações americanas: `AAPL`, `TSLA`, `MSFT`, etc.

### Erro de conexão
- Verifique sua conexão com a internet
- Alguns proxies corporativos podem bloquear as requisições

## 📝 Notas

- As análises são baseadas em dados públicos e não constituem recomendações de investimento.
- Sempre faça sua própria pesquisa antes de tomar decisões de investimento.
- O sistema utiliza APIs gratuitas (DuckDuckGo, yfinance) e a API paga da OpenAI.

## 🎯 Próximos Passos (Melhorias Futuras)

- Suporte a múltiplas ações em lote
- Cache de análises para evitar requisições repetidas
- Integração com mais fontes de dados (Alpha Vantage, Quandl)
- Exportação para PDF além de Markdown
- Dashboard web interativo

