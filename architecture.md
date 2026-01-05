PYTHON-LLM-AGENTS/
│
├── app/                        # Camada de Aplicação (Entrada)
│   ├── ui/                     # Interface (Streamlit, Chainlit ou CLI)
│   └── main.py                 # Entrypoint
│
├── core/                       # Lógica de Negócio
│   ├── agent/                  # Orquestração (Loops, State Management)
│   ├── memory/                 # Gestão de Contexto (Redis, In-memory, VectorDB)
│   └── tools/                  # Function Calling definitions
│
├── modules/                    # Infraestrutura Modular
│   ├── llm_factory/            # Factory Pattern para instanciar providers
│   │   ├── base.py             # Interface Abstrata (Protocol/ABC)
│   │   ├── gemini.py           # Implementação Google
│   │   ├── openai.py           # Implementação OpenAI
│   │   └── local.py            # Ollama/LlamaCPP
│   └── metrics/                # Crítico para seu estudo de escalabilidade
│       ├── logger.py           # Rastreio de latência/tokens
│       └── cost_calc.py        # Calculadora de custos
│
├── config/                     # Configurações centralizadas (model params)
├── .env
└── requirements.txt