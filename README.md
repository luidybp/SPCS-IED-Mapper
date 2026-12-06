# SPCS IED Mapper — Mapeamento de EAs, BIs e BOs (Padrão ANSI / IEEE C37.2)

Aplicativo desktop para Windows desenvolvido em Python voltado à Engenharia de Sistemas de Proteção, Controle e Supervisão (SPCS) de subestações de energia elétrica.

## Objetivo do Projeto
Auxiliar projetistas e engenheiros de SPCS na tradução dos requisitos do *Workstatement* em listas de **Entradas Analógicas (EAs)**, **Entradas Digitais (BIs)** e **Saídas Digitais (BOs)** para dimensionamento de IEDs (baseado nas filosofias **SEL** e **SIEMENS SIPROTEC**).

## Funcionalidades Principais
- **Consulta Detalhada por Função ANSI (IEEE C37.2):** Separação granular entre subfunções com busca rápida.
- **Equivalência SEL vs. SIEMENS:** Diferenças de nomenclatura de terra entre fabricantes (`50N/51N/67N` vs. `50G/51G/67G`).
- **Consolidador de Workstatement com Agrupamento Inteligente:** Deduplicação automática de sinais físicos, opcionais e lógicos comuns entre múltiplas funções (como TC/TP do vão, `52a/52b`, `60/VTS`, `85 RX/TX/DTT`, `52-BT1/BT2`), fornecendo a contagem real de portas de hardware necessárias no IED.
- **Produtividade na Aba de Consolidação:** Filtro de busca por função, perfis rápidos de vão (*LT*, *Alimentador*, *Transformador* e *BCU*), painel de contagem rápida e cópia direta do resumo para a área de transferência.
- **Exportação para CSV / Excel:** Geração imediata da planilha consolidada com seções separadas (`Físicos`, `Opcionais` e `Lógicos`).

## Como Executar
- **Via Executável (Sem precisar de Python):** Baixe `SPCS_IED_Mapper.exe` na seção *Releases* do repositório (ou utilize o executável gerado localmente em `dist/SPCS_IED_Mapper.exe`).
- **Via Código-Fonte:**
  ```bash
  python main.py
  ```
- **Para compilar o executável:**
  ```bash
  python -m PyInstaller --onefile --noconsole --name "SPCS_IED_Mapper" main.py
  ```
