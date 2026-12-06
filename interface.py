# ==============================================================================
# MÓDULO 2: INTERFACE GRÁFICA E CONSOLIDADOR DE I/O (interface.py)
# Responsável pelas janelas, estilos visuais, agrupamento e exportação CSV.
# ==============================================================================

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import csv

# Importa o dicionário de funções do módulo funcoes_ansi.py
from funcoes_ansi import ANSI_DATABASE

APP_BUILD = "Build 3.1"
APP_DATA = "05/12/2026"
APP_CSV_PADRAO = "Mapa_IO_SPCS_Build_3_1.csv"

# Perfis rápidos de vão para pré-seleção no Consolidador (Aba 2)
PERFIS_VAO = {
    "LT": [
        ("21", "21P (Distância de Fase)"),
        ("21", "21N / 21G (Distância de Terra)"),
        ("21", "SOTF (Fechamento sob Falta - Switch Onto Fault)"),
        ("25", "25 (Verificação de Sincronismo e Barra/Linha Viva/Morta)"),
        ("27", "27 (Subtensão de Fase CA)"),
        ("50", "50P / 50L (Sobrecorrente Instantânea de Fase)"),
        ("50", "50BF (Proteção contra Falha de Disjuntor - Breaker Failure)"),
        ("51", "51P / 51L (Sobrecorrente Temporizada de Fase)"),
        ("59", "59P (Sobretensão de Fase / Fase-Fase)"),
        ("60", "60 (Supervisão de Perda de Potencial do TP / Fusível Atuado)"),
        ("67", "67P (Sobrecorrente Direcional de Fase)"),
        ("68", "68 (Bloqueio de Distância por Oscilação de Potência - PSB)"),
        ("79", "79T (Religamento Automático Tripolar)"),
        ("85", "85 POTT / PUTT (Comparação Direcional Permissiva por Sobrealcance / Subalcance)"),
        ("85", "85 DTT (Transferência Direta de Disparo - Direct Transfer Trip)"),
        ("87", "87L (Diferencial Longitudinal de Linha)"),
    ],
    "Alimentador": [
        ("25", "25 (Verificação de Sincronismo e Barra/Linha Viva/Morta)"),
        ("27", "27 (Subtensão de Fase CA)"),
        ("46", "46 (Desequilíbrio de Corrente / Sequência Negativa I2 / Cabo Partido)"),
        ("50", "50P / 50L (Sobrecorrente Instantânea de Fase)"),
        ("50", "Residual Calculado 3I0 [SEL: 50G | SIEMENS: 50N] (Soma IA+IB+IC)"),
        ("50", "50Q (Sobrecorrente Instantânea de Sequência Negativa - 3I2)"),
        ("51", "51P / 51L (Sobrecorrente Temporizada de Fase)"),
        ("51", "Residual Calculado 3I0 [SEL: 51G | SIEMENS: 51N] (Soma IA+IB+IC)"),
        ("51", "51Q (Sobrecorrente Temporizada de Sequência Negativa - 3I2)"),
        ("59", "59P (Sobretensão de Fase / Fase-Fase)"),
        ("59", "59G (Sobretensão Residual Calculada - 3V0)"),
        ("60", "60 (Supervisão de Perda de Potencial do TP / Fusível Atuado)"),
        ("67", "67P (Sobrecorrente Direcional de Fase)"),
        ("67", "Residual Calculado 3I0 [SEL: 67G | SIEMENS: 67N] (Operação por IA+IB+IC)"),
        ("79", "79T (Religamento Automático Tripolar)"),
        ("81", "81U (Subfrequência - Esquema Regional de Alívio de Carga / ERAC)"),
        ("81", "81R (Taxa de Variação de Frequência - df/dt / ROCOF)"),
    ],
    "Transformador": [
        ("24", "24 (Sobreexcitação Volts/Hertz - V/Hz)"),
        ("26", "26 (Temperatura do Óleo por Contato Seco)"),
        ("49", "49 Externo / 49RTD (Imagem Térmica dos Enrolamentos do TR - ex: SEL-2414)"),
        ("50", "50P / 50L (Sobrecorrente Instantânea de Fase)"),
        ("50", "Neutro Medido [SEL: 50N | SIEMENS: 50G / 50Ns] (Canal IN Físico)"),
        ("51", "51P / 51L (Sobrecorrente Temporizada de Fase)"),
        ("51", "Neutro Medido [SEL: 51N | SIEMENS: 51G / 51Ns] (Canal IN Físico)"),
        ("63", "63B (Relé Buchholz de Transformador / Reator)"),
        ("63", "63PS / 63VS (Pressão Súbita 63SP / Válvula de Alívio de Pressão 63PR / 63OLTC)"),
        ("64", "64T / 51C (Proteção de Tanque / Cuba / Carcaça de Transformador)"),
        ("71", "71 (Nível de Óleo de Transformador / Reator)"),
        ("86", "86 (Relé de Bloqueio Físico / Lockout)"),
        ("87", "87T (Diferencial Percentual de Transformador)"),
        ("87", "87N / REF (Diferencial de Terra Restrita de Transformador)"),
        ("90", "90 (Regulador Automático de Tensão / Controle de Tap OLTC)"),
    ],
    "BCU": [
        ("25", "25 (Verificação de Sincronismo e Barra/Linha Viva/Morta)"),
        ("27", "27CC (Supervisão de Subtensão de Alimentação CC)"),
        ("30", "30 (Anunciador de Alarmes / Sinalização de Painel)"),
        ("43", "43 (Chave Seletora de Comando / Função)"),
        ("52", "52 (Comando e Supervisão de Disjuntor CA)"),
        ("72", "72 (Supervisão de Minidisjuntores CC do Painel)"),
        ("74", "74TC / TCS (Supervisão do Circuito de Disparo - Bobinas 1 e 2)"),
        ("79", "79T (Religamento Automático Tripolar)"),
        ("86", "86 (Relé de Bloqueio Físico / Lockout)"),
        ("89", "89 / 57 (Comando e Intertravamento de Seccionadora e Chave de Aterramento)"),
    ],
}


class SPCSApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(f"SPCS IED Mapper — Mapeamento de EAs, BIs e BOs ({APP_BUILD})")
        self.geometry("1240x760")
        self.minsize(1000, 640)
        self.configure(bg="#1e1e2e")

        self._configurar_estilo()
        self.checkbox_vars = {}
        self.checkbox_widgets = []
        self._after_copiar_id = None

        # Barra de Cabeçalho Superior
        frame_header_top = ttk.Frame(self)
        frame_header_top.pack(fill=tk.X, padx=14, pady=(10, 0))
        ttk.Label(
            frame_header_top,
            text="⚡ SPCS IED Mapper",
            style="Header.TLabel"
        ).pack(side=tk.LEFT)
        ttk.Label(
            frame_header_top,
            text=f"{APP_BUILD} — {APP_DATA}",
            style="Build.TLabel"
        ).pack(side=tk.RIGHT)

        # Abas Principais
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)

        self.tab_consulta = ttk.Frame(self.notebook)
        self.tab_workstatement = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_consulta, text="  [1] Consulta por Função ANSI  ")
        self.notebook.add(self.tab_workstatement, text="  [2] Consolidador de Workstatement (Lista de I/O Agrupada)  ")

        self._construir_aba_consulta()
        self._construir_aba_workstatement()

        # Barra de Rodapé Fixa (Status Bar)
        frame_footer = tk.Frame(self, bg="#181825", height=28)
        frame_footer.pack(fill=tk.X, side=tk.BOTTOM)
        lbl_footer_esq = tk.Label(
            frame_footer,
            text=f"  SPCS IED Mapper | {APP_BUILD} ({APP_DATA})",
            bg="#181825",
            fg="#a6adc8",
            font=("Segoe UI", 9)
        )
        lbl_footer_esq.pack(side=tk.LEFT, pady=4)
        lbl_footer_dir = tk.Label(
            frame_footer,
            text="Desenvolvido por Luidy Bueno Paviani  ",
            bg="#181825",
            fg="#8be9fd",
            font=("Segoe UI", 9, "bold")
        )
        lbl_footer_dir.pack(side=tk.RIGHT, pady=4)

    def _configurar_estilo(self):
        style = ttk.Style(self)
        style.theme_use("clam")

        bg_dark = "#1e1e2e"
        bg_panel = "#282a36"
        fg_text = "#f8f8f2"
        accent = "#4a90e2"

        style.configure("TFrame", background=bg_dark)
        style.configure("Panel.TFrame", background=bg_panel)
        style.configure("TLabel", background=bg_dark, foreground=fg_text, font=("Segoe UI", 10))
        style.configure("Header.TLabel", background=bg_dark, foreground="#8be9fd", font=("Segoe UI", 12, "bold"))
        style.configure("Build.TLabel", background=bg_dark, foreground="#f1fa8c", font=("Segoe UI", 10, "bold"))
        style.configure("TNotebook", background=bg_dark, borderwidth=0)
        style.configure("TNotebook.Tab", background="#343746", foreground=fg_text, padding=[12, 6], font=("Segoe UI", 10, "bold"))
        style.map("TNotebook.Tab", background=[("selected", accent)], foreground=[("selected", "#ffffff")])
        style.configure("Accent.TButton", background=accent, foreground="#ffffff", font=("Segoe UI", 10, "bold"), padding=6)
        style.map("Accent.TButton", background=[("active", "#357abd")])
        style.configure("Preset.TButton", background="#343746", foreground="#8be9fd", font=("Segoe UI", 9, "bold"), padding=[8, 3])
        style.map("Preset.TButton", background=[("active", accent)], foreground=[("active", "#ffffff")])

        # Estilo moderno e minimalista para as barras de rolagem (sem botões nas extremidades)
        style.layout(
            "Modern.Vertical.TScrollbar",
            [
                (
                    "Vertical.Scrollbar.trough",
                    {
                        "children": [
                            ("Vertical.Scrollbar.thumb", {"expand": "1", "sticky": "nswe"})
                        ],
                        "sticky": "ns"
                    }
                )
            ]
        )
        style.configure(
            "Modern.Vertical.TScrollbar",
            background="#44475a",
            troughcolor="#181825",
            bordercolor="#181825",
            darkcolor="#44475a",
            lightcolor="#44475a",
            relief="flat",
            borderwidth=0,
            width=10
        )
        style.map(
            "Modern.Vertical.TScrollbar",
            background=[("pressed", "#8be9fd"), ("active", "#4a90e2")]
        )

    # --------------------------------------------------------------------------
    # ABA 1: CONSULTA INDIVIDUAL POR FUNÇÃO ANSI
    # --------------------------------------------------------------------------
    def _construir_aba_consulta(self):
        paned = tk.PanedWindow(self.tab_consulta, orient=tk.HORIZONTAL, bg="#1e1e2e", sashwidth=6, bd=0)
        paned.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        frame_esq = ttk.Frame(paned, width=360)
        paned.add(frame_esq, minsize=300)

        lbl_menu = ttk.Label(frame_esq, text="Tabela ANSI", style="Header.TLabel")
        lbl_menu.pack(anchor="w", padx=5, pady=(5, 2))

        frame_busca = ttk.Frame(frame_esq)
        frame_busca.pack(fill=tk.X, padx=5, pady=5)
        ttk.Label(frame_busca, text="Filtrar:").pack(side=tk.LEFT, padx=(0, 5))
        self.var_busca = tk.StringVar()
        self.var_busca.trace_add("write", self._filtrar_lista)
        entry_busca = ttk.Entry(frame_busca, textvariable=self.var_busca, font=("Segoe UI", 10))
        entry_busca.pack(side=tk.LEFT, fill=tk.X, expand=True)

        frame_lista = ttk.Frame(frame_esq)
        frame_lista.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        scrollbar_lista = ttk.Scrollbar(
            frame_lista,
            orient=tk.VERTICAL,
            style="Modern.Vertical.TScrollbar"
        )
        self.listbox_ansi = tk.Listbox(
            frame_lista,
            yscrollcommand=scrollbar_lista.set,
            exportselection=False,
            bg="#282a36",
            fg="#f8f8f2",
            selectbackground="#4a90e2",
            selectforeground="#ffffff",
            font=("Consolas", 10, "bold"),
            activestyle="none",
            bd=0,
            highlightthickness=1,
            highlightcolor="#4a90e2"
        )
        scrollbar_lista.config(command=self.listbox_ansi.yview)
        scrollbar_lista.pack(side=tk.RIGHT, fill=tk.Y, padx=(2, 0))
        self.listbox_ansi.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.listbox_ansi.bind("<<ListboxSelect>>", self._ao_selecionar_funcao)

        frame_dir = ttk.Frame(paned)
        paned.add(frame_dir, minsize=620)

        self.lbl_titulo_funcao = ttk.Label(frame_dir, text="Selecione uma função ANSI no menu ao lado", style="Header.TLabel")
        self.lbl_titulo_funcao.pack(anchor="w", padx=10, pady=(5, 5))

        frame_texto = ttk.Frame(frame_dir)
        frame_texto.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        scroll_texto = ttk.Scrollbar(
            frame_texto,
            orient=tk.VERTICAL,
            style="Modern.Vertical.TScrollbar"
        )
        self.txt_detalhes = tk.Text(
            frame_texto,
            yscrollcommand=scroll_texto.set,
            bg="#282a36",
            fg="#f8f8f2",
            font=("Segoe UI", 10),
            wrap=tk.WORD,
            padx=15,
            pady=15,
            bd=0,
            state=tk.DISABLED
        )
        scroll_texto.config(command=self.txt_detalhes.yview)
        scroll_texto.pack(side=tk.RIGHT, fill=tk.Y, padx=(2, 0))
        self.txt_detalhes.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Tags de formatação visual
        self.txt_detalhes.tag_configure("desc", foreground="#f1fa8c", font=("Segoe UI", 10, "italic"), spacing3=10)
        self.txt_detalhes.tag_configure("subfuncao_header", background="#343746", foreground="#ffffff", font=("Segoe UI", 11, "bold"), spacing1=14, spacing3=6)
        self.txt_detalhes.tag_configure("secao_ea", foreground="#8be9fd", font=("Segoe UI", 10, "bold"), spacing1=6, spacing3=2)
        self.txt_detalhes.tag_configure("secao_bi", foreground="#50fa7b", font=("Segoe UI", 10, "bold"), spacing1=6, spacing3=2)
        self.txt_detalhes.tag_configure("secao_bo", foreground="#ffb86c", font=("Segoe UI", 10, "bold"), spacing1=6, spacing3=2)
        self.txt_detalhes.tag_configure("item", foreground="#f8f8f2", font=("Segoe UI", 10), lmargin1=18, lmargin2=30, spacing1=2)
        self.txt_detalhes.tag_configure("item_opcional", foreground="#f1fa8c", font=("Segoe UI", 10), lmargin1=18, lmargin2=30, spacing1=2)
        self.txt_detalhes.tag_configure("item_logico", foreground="#bd93f9", font=("Segoe UI", 10), lmargin1=18, lmargin2=30, spacing1=2)
        self.txt_detalhes.tag_configure("item_vazio", foreground="#949cbb", font=("Segoe UI", 10, "italic"), lmargin1=18, lmargin2=30, spacing1=2)

        self._popular_listbox()
        if self.listbox_ansi.size() > 0:
            self.listbox_ansi.selection_set(0)
            self._ao_selecionar_funcao(None)

    def _popular_listbox(self, filtro=""):
        self.listbox_ansi.delete(0, tk.END)
        self.chaves_filtradas = []
        filtro = filtro.lower().strip()

        for codigo, dados in ANSI_DATABASE.items():
            texto_exibicao = f"{codigo:>2} - {dados['nome']}"
            sub_nomes = " ".join(dados["subfuncoes"].keys()).lower()
            if (
                filtro in codigo.lower()
                or filtro in dados["nome"].lower()
                or filtro in dados["descricao"].lower()
                or filtro in sub_nomes
            ):
                self.listbox_ansi.insert(tk.END, texto_exibicao)
                self.chaves_filtradas.append(codigo)

    def _filtrar_lista(self, *args):
        self._popular_listbox(self.var_busca.get())

    def _inserir_item_formatado(self, texto):
        if texto.startswith("[Opcional]"):
            self.txt_detalhes.insert(tk.END, f"• {texto}\n", "item_opcional")
        elif texto.startswith("[Lógico]"):
            self.txt_detalhes.insert(tk.END, f"• {texto}\n", "item_logico")
        else:
            self.txt_detalhes.insert(tk.END, f"• {texto}\n", "item")

    def _ao_selecionar_funcao(self, event):
        selecao = self.listbox_ansi.curselection()
        if not selecao:
            return
        idx = selecao[0]
        codigo = self.chaves_filtradas[idx]
        dados = ANSI_DATABASE[codigo]

        self.lbl_titulo_funcao.config(text=f"ANSI {codigo} — {dados['nome']}")

        self.txt_detalhes.config(state=tk.NORMAL)
        self.txt_detalhes.delete("1.0", tk.END)

        self.txt_detalhes.insert(tk.END, f"► Definição Funcional:\n{dados['descricao']}\n", "desc")

        for nome_sub, sub_dados in dados["subfuncoes"].items():
            self.txt_detalhes.insert(tk.END, f"  ■ {nome_sub}  \n", "subfuncao_header")

            # Entradas Analógicas (EAs)
            self.txt_detalhes.insert(tk.END, "  ⚡ Entradas Analógicas (EAs - TC / TP):\n", "secao_ea")
            if sub_dados["ea"]:
                for item in sub_dados["ea"]:
                    self._inserir_item_formatado(item)
            else:
                self.txt_detalhes.insert(tk.END, "• Nenhuma entrada analógica de TC/TP necessária para este item.\n", "item_vazio")

            # Entradas Digitais (BIs)
            self.txt_detalhes.insert(tk.END, "  [BI] Entradas Digitais (Binary Inputs):\n", "secao_bi")
            for item in sub_dados["bi"]:
                self._inserir_item_formatado(item)

            # Saídas Digitais (BOs)
            self.txt_detalhes.insert(tk.END, "  [BO] Saídas Digitais (Binary Outputs):\n", "secao_bo")
            for item in sub_dados["bo"]:
                self._inserir_item_formatado(item)

            self.txt_detalhes.insert(tk.END, "\n")

        self.txt_detalhes.config(state=tk.DISABLED)

    # --------------------------------------------------------------------------
    # ABA 2: CONSOLIDADOR DE WORKSTATEMENT (SEPARADO EM FÍSICOS, OPCIONAIS E LÓGICOS)
    # --------------------------------------------------------------------------
    def _construir_aba_workstatement(self):
        paned = tk.PanedWindow(self.tab_workstatement, orient=tk.HORIZONTAL, bg="#1e1e2e", sashwidth=6, bd=0)
        paned.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        frame_check = ttk.Frame(paned, width=430)
        paned.add(frame_check, minsize=380)

        ttk.Label(
            frame_check,
            text="Selecione os Itens do Workstatement:",
            style="Header.TLabel"
        ).pack(anchor="w", padx=5, pady=(5, 2))

        # Caixa de busca na lista de checkboxes da Aba 2
        frame_busca_ws = ttk.Frame(frame_check)
        frame_busca_ws.pack(fill=tk.X, padx=5, pady=(2, 4))
        ttk.Label(frame_busca_ws, text="Filtrar:").pack(side=tk.LEFT, padx=(0, 5))
        self.var_busca_ws = tk.StringVar()
        self.var_busca_ws.trace_add("write", self._filtrar_checkboxes)
        entry_busca_ws = ttk.Entry(frame_busca_ws, textvariable=self.var_busca_ws, font=("Segoe UI", 10))
        entry_busca_ws.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # Barra de perfis rápidos de vão (presets)
        frame_perfis = ttk.Frame(frame_check)
        frame_perfis.pack(fill=tk.X, padx=5, pady=(0, 4))
        ttk.Label(frame_perfis, text="Perfis:", font=("Segoe UI", 9, "bold")).pack(side=tk.LEFT, padx=(0, 5))
        for nome_perfil in PERFIS_VAO.keys():
            ttk.Button(
                frame_perfis,
                text=nome_perfil,
                style="Preset.TButton",
                command=lambda p=nome_perfil: self._aplicar_perfil(p)
            ).pack(side=tk.LEFT, padx=2)

        self.canvas_chk = tk.Canvas(frame_check, bg="#282a36", highlightthickness=0)
        scroll_chk = ttk.Scrollbar(
            frame_check,
            orient=tk.VERTICAL,
            command=self.canvas_chk.yview,
            style="Modern.Vertical.TScrollbar"
        )
        self.frame_interno_chk = tk.Frame(self.canvas_chk, bg="#282a36")

        self.frame_interno_chk.bind(
            "<Configure>",
            lambda e: self.canvas_chk.configure(scrollregion=self.canvas_chk.bbox("all"))
        )
        self.canvas_window_id = self.canvas_chk.create_window((0, 0), window=self.frame_interno_chk, anchor="nw")
        self.canvas_chk.configure(yscrollcommand=scroll_chk.set)

        self.canvas_chk.bind(
            "<Configure>",
            lambda e: self.canvas_chk.itemconfigure(self.canvas_window_id, width=e.width)
        )

        self.canvas_chk.bind("<Enter>", lambda e: self.canvas_chk.bind_all("<MouseWheel>", self._rolar_canvas_mousewheel))
        self.canvas_chk.bind("<Leave>", lambda e: self.canvas_chk.unbind_all("<MouseWheel>"))

        self.canvas_chk.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0), pady=5)
        scroll_chk.pack(side=tk.RIGHT, fill=tk.Y, padx=(2, 5), pady=5)

        self.checkbox_widgets = []
        for codigo, dados in ANSI_DATABASE.items():
            lbl_cat = tk.Label(
                self.frame_interno_chk,
                text=f"ANSI {codigo} — {dados['nome']}",
                bg="#343746",
                fg="#8be9fd",
                font=("Segoe UI", 9, "bold"),
                anchor="w",
                padx=6,
                pady=2
            )
            lbl_cat.pack(fill=tk.X, padx=4, pady=(8, 2))

            chks_categoria = []
            for nome_sub in dados["subfuncoes"].keys():
                chave_unica = (codigo, nome_sub)
                var = tk.BooleanVar(value=False)
                self.checkbox_vars[chave_unica] = var
                chk = tk.Checkbutton(
                    self.frame_interno_chk,
                    text=nome_sub,
                    variable=var,
                    command=self._atualizar_consolidado,
                    bg="#282a36",
                    fg="#f8f8f2",
                    selectcolor="#1e1e2e",
                    activebackground="#282a36",
                    activeforeground="#50fa7b",
                    font=("Segoe UI", 9),
                    anchor="w"
                )
                chk.pack(fill=tk.X, padx=14, pady=1)
                chks_categoria.append((nome_sub, chk))

            self.checkbox_widgets.append((codigo, dados, lbl_cat, chks_categoria))

        frame_res = ttk.Frame(paned)
        paned.add(frame_res, minsize=560)

        frame_topo_res = ttk.Frame(frame_res)
        frame_topo_res.pack(fill=tk.X, padx=10, pady=5)

        ttk.Label(frame_topo_res, text="Lista Consolidada", style="Header.TLabel").pack(side=tk.LEFT)
        ttk.Button(frame_topo_res, text="Exportar CSV / Excel", style="Accent.TButton", command=self._exportar_csv).pack(side=tk.RIGHT, padx=4)
        self.btn_copiar = ttk.Button(frame_topo_res, text="Copiar Resumo", style="Accent.TButton", command=self._copiar_resumo)
        self.btn_copiar.pack(side=tk.RIGHT, padx=4)
        ttk.Button(frame_topo_res, text="Limpar Seleção", style="Accent.TButton", command=self._limpar_selecao).pack(side=tk.RIGHT, padx=4)

        # Painel de contagem rápida de I/O no topo
        frame_contadores = tk.Frame(frame_res, bg="#282a36", padx=10, pady=6)
        frame_contadores.pack(fill=tk.X, padx=10, pady=(0, 4))

        self.lbl_cnt_sel = tk.Label(frame_contadores, text="Funções: 0", bg="#343746", fg="#f8f8f2", font=("Segoe UI", 9, "bold"), padx=10, pady=3)
        self.lbl_cnt_ea = tk.Label(frame_contadores, text="EAs: 0", bg="#343746", fg="#8be9fd", font=("Segoe UI", 9, "bold"), padx=10, pady=3)
        self.lbl_cnt_bi = tk.Label(frame_contadores, text="BIs: 0", bg="#343746", fg="#50fa7b", font=("Segoe UI", 9, "bold"), padx=10, pady=3)
        self.lbl_cnt_bo = tk.Label(frame_contadores, text="BOs: 0", bg="#343746", fg="#ffb86c", font=("Segoe UI", 9, "bold"), padx=10, pady=3)
        self.lbl_cnt_opc = tk.Label(frame_contadores, text="Opcionais: 0", bg="#343746", fg="#f1fa8c", font=("Segoe UI", 9, "bold"), padx=10, pady=3)
        self.lbl_cnt_log = tk.Label(frame_contadores, text="Lógicos: 0", bg="#343746", fg="#bd93f9", font=("Segoe UI", 9, "bold"), padx=10, pady=3)

        for lbl_cnt in (self.lbl_cnt_sel, self.lbl_cnt_ea, self.lbl_cnt_bi, self.lbl_cnt_bo, self.lbl_cnt_opc, self.lbl_cnt_log):
            lbl_cnt.pack(side=tk.LEFT, padx=(0, 6))

        frame_txt_cons = ttk.Frame(frame_res)
        frame_txt_cons.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        scroll_cons = ttk.Scrollbar(
            frame_txt_cons,
            orient=tk.VERTICAL,
            style="Modern.Vertical.TScrollbar"
        )
        self.txt_consolidado = tk.Text(
            frame_txt_cons,
            yscrollcommand=scroll_cons.set,
            bg="#282a36",
            fg="#f8f8f2",
            font=("Consolas", 10),
            wrap=tk.WORD,
            padx=15,
            pady=15,
            bd=0,
            state=tk.DISABLED
        )
        scroll_cons.config(command=self.txt_consolidado.yview)
        scroll_cons.pack(side=tk.RIGHT, fill=tk.Y, padx=(2, 0))
        self.txt_consolidado.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self._atualizar_consolidado()

    def _rolar_canvas_mousewheel(self, event):
        self.canvas_chk.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _filtrar_checkboxes(self, *args):
        filtro = self.var_busca_ws.get().lower().strip()

        for codigo, dados, lbl_cat, chks_categoria in self.checkbox_widgets:
            lbl_cat.pack_forget()
            for _, chk in chks_categoria:
                chk.pack_forget()

            cat_bate = (
                not filtro
                or filtro in codigo.lower()
                or filtro in dados["nome"].lower()
            )

            chks_visiveis = [
                chk for nome_sub, chk in chks_categoria
                if cat_bate or filtro in nome_sub.lower()
            ]

            if chks_visiveis:
                lbl_cat.pack(fill=tk.X, padx=4, pady=(8, 2))
                for chk in chks_visiveis:
                    chk.pack(fill=tk.X, padx=14, pady=1)

        self.canvas_chk.yview_moveto(0)

    def _aplicar_perfil(self, nome_perfil):
        chaves_perfil = set(PERFIS_VAO.get(nome_perfil, []))
        for chave, var in self.checkbox_vars.items():
            var.set(chave in chaves_perfil)
        self._atualizar_consolidado()

    def _atualizar_contadores(self, n_sel=0, n_ea=0, n_bi=0, n_bo=0, n_opc=0, n_log=0):
        self.lbl_cnt_sel.config(text=f"Funções: {n_sel}")
        self.lbl_cnt_ea.config(text=f"EAs: {n_ea}")
        self.lbl_cnt_bi.config(text=f"BIs: {n_bi}")
        self.lbl_cnt_bo.config(text=f"BOs: {n_bo}")
        self.lbl_cnt_opc.config(text=f"Opcionais: {n_opc}")
        self.lbl_cnt_log.config(text=f"Lógicos: {n_log}")

    @staticmethod
    def _extrair_chave_base_e_tag(texto_sinal):
        tag = "Físico"
        texto_limpo = texto_sinal.strip()

        if texto_limpo.startswith("[Opcional]"):
            tag = "Opcional"
            texto_limpo = texto_limpo.replace("[Opcional]", "", 1).strip()
        elif texto_limpo.startswith("[Lógico]"):
            tag = "Lógico"
            texto_limpo = texto_limpo.replace("[Lógico]", "", 1).strip()

        chave_base = texto_limpo.split(" [")[0].strip()

        return tag, chave_base

    @staticmethod
    def _rotulo_curto_subfuncao(nome_sub):
        if "[" in nome_sub and "]" in nome_sub:
            inicio = nome_sub.find("[") + 1
            fim = nome_sub.find("]")
            return nome_sub[inicio:fim]
        return nome_sub.split(" (")[0].strip()

    @staticmethod
    def _registrar_no_grupo(dicionario, chave_dict, sinal, tipo_io, tag, rotulo):
        if chave_dict not in dicionario:
            dicionario[chave_dict] = {
                "sinal": sinal,
                "tipo_io": tipo_io,
                "tag": tag,
                "subfuncoes": []
            }
        if rotulo not in dicionario[chave_dict]["subfuncoes"]:
            dicionario[chave_dict]["subfuncoes"].append(rotulo)

    @staticmethod
    def _prefixo_opcional(tipo_io):
        if "EA" in tipo_io:
            return "EA_OPC"
        if "BI" in tipo_io:
            return "BI_OPC"
        return "BO_OPC"

    def _agrupar_sinais_selecionados(self, selecionadas):
        eas_fis, bis_fis, bos_fis = {}, {}, {}
        itens_opcionais = {}
        itens_logicos = {}

        for cod, nome_sub in selecionadas:
            rotulo = self._rotulo_curto_subfuncao(nome_sub)
            sub_dados = ANSI_DATABASE[cod]["subfuncoes"][nome_sub]

            for item in sub_dados["ea"]:
                tag, chave_base = self._extrair_chave_base_e_tag(item)
                if tag == "Opcional":
                    self._registrar_no_grupo(
                        itens_opcionais, ("EA (Analógica)", chave_base), chave_base, "EA (Analógica)", "Opcional", rotulo
                    )
                elif tag == "Lógico":
                    self._registrar_no_grupo(
                        itens_logicos, ("EA (Analógica)", chave_base), chave_base, "EA (Analógica)", "Lógico", rotulo
                    )
                else:
                    self._registrar_no_grupo(eas_fis, chave_base, chave_base, "EA (Analógica)", "Físico", rotulo)

            for item in sub_dados["bi"]:
                tag, chave_base = self._extrair_chave_base_e_tag(item)
                if tag == "Opcional":
                    self._registrar_no_grupo(
                        itens_opcionais, ("BI (Entrada Digital)", chave_base), chave_base, "BI (Entrada Digital)", "Opcional", rotulo
                    )
                elif tag == "Lógico":
                    self._registrar_no_grupo(
                        itens_logicos, ("BI (Entrada Digital)", chave_base), chave_base, "BI (Entrada Digital)", "Lógico", rotulo
                    )
                else:
                    self._registrar_no_grupo(bis_fis, chave_base, chave_base, "BI (Entrada Digital)", "Físico", rotulo)

            for item in sub_dados["bo"]:
                tag, chave_base = self._extrair_chave_base_e_tag(item)
                if tag == "Opcional":
                    self._registrar_no_grupo(
                        itens_opcionais, ("BO (Saída Digital)", chave_base), chave_base, "BO (Saída Digital)", "Opcional", rotulo
                    )
                elif tag == "Lógico":
                    self._registrar_no_grupo(
                        itens_logicos, ("BO (Saída Digital)", chave_base), chave_base, "BO (Saída Digital)", "Lógico", rotulo
                    )
                else:
                    self._registrar_no_grupo(bos_fis, chave_base, chave_base, "BO (Saída Digital)", "Físico", rotulo)

        # Se um sinal já é exigido como Físico por alguma função selecionada,
        # absorve as funções que o listavam como Opcional para evitar linhas duplicadas.
        mapa_fisicos = {
            "EA (Analógica)": eas_fis,
            "BI (Entrada Digital)": bis_fis,
            "BO (Saída Digital)": bos_fis
        }
        for chave_opc in list(itens_opcionais.keys()):
            tipo_io, chave_base = chave_opc
            destino_fis = mapa_fisicos[tipo_io]
            if chave_base in destino_fis:
                for rotulo in itens_opcionais[chave_opc]["subfuncoes"]:
                    if rotulo not in destino_fis[chave_base]["subfuncoes"]:
                        destino_fis[chave_base]["subfuncoes"].append(rotulo)
                del itens_opcionais[chave_opc]

        return eas_fis, bis_fis, bos_fis, itens_opcionais, itens_logicos

    def _atualizar_consolidado(self):
        selecionadas = [chave for chave, var in self.checkbox_vars.items() if var.get()]

        self.txt_consolidado.config(state=tk.NORMAL)
        self.txt_consolidado.delete("1.0", tk.END)

        if not selecionadas:
            self._atualizar_contadores()
            self.txt_consolidado.insert(
                tk.END,
                "Marque à esquerda os itens exigidos no Workstatement (ex: 21P, 50P, 51P, 79T)\n"
                "ou selecione um Perfil rápido (LT, Alimentador, Transformador, BCU) para gerar a lista consolidada."
            )
            self.txt_consolidado.config(state=tk.DISABLED)
            return

        eas_fis, bis_fis, bos_fis, opcionais, logicos = self._agrupar_sinais_selecionados(selecionadas)
        self._atualizar_contadores(
            len(selecionadas), len(eas_fis), len(bis_fis), len(bos_fis), len(opcionais), len(logicos)
        )
        nomes_sel = [self._rotulo_curto_subfuncao(nome_sub) for _, nome_sub in selecionadas]

        cabecalho = (
            f"========================================================================\n"
            f" ITENS SELECIONADOS ({len(selecionadas)}): {', '.join(nomes_sel)}\n"
            f"========================================================================\n\n"
        )
        self.txt_consolidado.insert(tk.END, cabecalho)

        # BLOCO 1: SINAIS FÍSICOS PRINCIPAIS
        self.txt_consolidado.insert(tk.END, f"--- [1] ENTRADAS ANALÓGICAS (EAs - Total: {len(eas_fis)}) ---\n")
        if eas_fis:
            for idx, (sinal, info) in enumerate(eas_fis.items(), 1):
                self.txt_consolidado.insert(tk.END, f"  EA{idx:02d} [{', '.join(info['subfuncoes'])}]: {sinal}\n")
        else:
            self.txt_consolidado.insert(tk.END, "  Nenhuma Entrada Analógica necessária para os itens selecionados.\n")

        self.txt_consolidado.insert(tk.END, f"\n--- [2] ENTRADAS DIGITAIS FÍSICAS (BIs - Total: {len(bis_fis)}) ---\n")
        if bis_fis:
            for idx, (sinal, info) in enumerate(bis_fis.items(), 1):
                self.txt_consolidado.insert(tk.END, f"  BI{idx:02d} [{', '.join(info['subfuncoes'])}]: {sinal}\n")
        else:
            self.txt_consolidado.insert(tk.END, "  Nenhuma Entrada Digital obrigatória.\n")

        self.txt_consolidado.insert(tk.END, f"\n--- [3] SAÍDAS DIGITAIS FÍSICAS (BOs - Total: {len(bos_fis)}) ---\n")
        if bos_fis:
            for idx, (sinal, info) in enumerate(bos_fis.items(), 1):
                self.txt_consolidado.insert(tk.END, f"  BO{idx:02d} [{', '.join(info['subfuncoes'])}]: {sinal}\n")
        else:
            self.txt_consolidado.insert(tk.END, "  Nenhuma Saída Digital física obrigatória.\n")

        # BLOCO 2: ITENS OPCIONAIS
        self.txt_consolidado.insert(tk.END, f"\n========================================================================\n")
        self.txt_consolidado.insert(tk.END, f"--- [4] ITENS COM TAG [Opcional] (Total: {len(opcionais)}) ---\n")
        if opcionais:
            for idx, info in enumerate(opcionais.values(), 1):
                prefixo = self._prefixo_opcional(info["tipo_io"])
                self.txt_consolidado.insert(
                    tk.END,
                    f"  {prefixo}{idx:02d} [TAG: Opcional | {', '.join(info['subfuncoes'])}]: {info['sinal']}\n"
                )
        else:
            self.txt_consolidado.insert(tk.END, "  Nenhum item opcional associado.\n")

        # BLOCO 3: ITENS LÓGICOS
        self.txt_consolidado.insert(tk.END, f"\n========================================================================\n")
        self.txt_consolidado.insert(tk.END, f"--- [5] ITENS COM TAG [Lógico] (Total: {len(logicos)}) ---\n")
        if logicos:
            for idx, info in enumerate(logicos.values(), 1):
                self.txt_consolidado.insert(
                    tk.END,
                    f"  LOG{idx:02d} [TAG: Lógico | {', '.join(info['subfuncoes'])}]: {info['sinal']}\n"
                )
        else:
            self.txt_consolidado.insert(tk.END, "  Nenhum item lógico associado.\n")

        self.txt_consolidado.config(state=tk.DISABLED)

    def _limpar_selecao(self):
        for var in self.checkbox_vars.values():
            var.set(False)
        self._atualizar_consolidado()

    def _copiar_resumo(self):
        selecionadas = [chave for chave, var in self.checkbox_vars.items() if var.get()]
        if not selecionadas:
            messagebox.showwarning("Aviso", "Selecione pelo menos um item ANSI antes de copiar o resumo.")
            return

        conteudo = self.txt_consolidado.get("1.0", tk.END).strip()
        self.clipboard_clear()
        self.clipboard_append(conteudo)
        self.update()

        if self._after_copiar_id is not None:
            self.after_cancel(self._after_copiar_id)
        self.btn_copiar.config(text="Copiado ✓")
        self._after_copiar_id = self.after(1800, self._restaurar_botao_copiar)

    def _restaurar_botao_copiar(self):
        self.btn_copiar.config(text="Copiar Resumo")
        self._after_copiar_id = None

    def _exportar_csv(self):
        selecionadas = [chave for chave, var in self.checkbox_vars.items() if var.get()]
        if not selecionadas:
            messagebox.showwarning("Aviso", "Selecione pelo menos um item ANSI antes de exportar.")
            return

        caminho = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("Arquivo CSV (Excel)", "*.csv"), ("Todos os arquivos", "*.*")],
            initialfile=APP_CSV_PADRAO
        )
        if not caminho:
            return

        eas_fis, bis_fis, bos_fis, opcionais, logicos = self._agrupar_sinais_selecionados(selecionadas)

        try:
            with open(caminho, mode="w", newline="", encoding="utf-8-sig") as f:
                writer = csv.writer(f, delimiter=";")

                # TABELA 1: ENTRADAS E SAÍDAS FÍSICAS PRINCIPAIS
                writer.writerow(["=== 1. SINAIS FÍSICOS PRINCIPAIS (EAs, BIs e BOs) ===", "", "", "", ""])
                writer.writerow(["CODIGO_IO", "TIPO_IO", "TAG", "FUNCAO", "DESCRICAO_SINAL"])

                for idx, (sinal, info) in enumerate(eas_fis.items(), 1):
                    writer.writerow([
                        f"EA{idx:02d}",
                        info["tipo_io"],
                        "Físico",
                        ", ".join(info["subfuncoes"]),
                        sinal
                    ])

                for idx, (sinal, info) in enumerate(bis_fis.items(), 1):
                    writer.writerow([
                        f"BI{idx:02d}",
                        info["tipo_io"],
                        "Físico",
                        ", ".join(info["subfuncoes"]),
                        sinal
                    ])

                for idx, (sinal, info) in enumerate(bos_fis.items(), 1):
                    writer.writerow([
                        f"BO{idx:02d}",
                        info["tipo_io"],
                        "Físico",
                        ", ".join(info["subfuncoes"]),
                        sinal
                    ])

                # TABELA 2: ITENS OPCIONAIS
                writer.writerow([])
                writer.writerow(["=== 2. ITENS OPCIONAIS (TAG: Opcional) ===", "", "", "", ""])
                writer.writerow(["CODIGO_IO", "TIPO_IO", "TAG", "FUNCAO", "DESCRICAO_SINAL"])

                for idx, info in enumerate(opcionais.values(), 1):
                    prefixo = self._prefixo_opcional(info["tipo_io"])
                    writer.writerow([
                        f"{prefixo}{idx:02d}",
                        info["tipo_io"],
                        "Opcional",
                        ", ".join(info["subfuncoes"]),
                        info["sinal"]
                    ])

                # TABELA 3: ITENS LÓGICOS
                writer.writerow([])
                writer.writerow(["=== 3. ITENS LÓGICOS (TAG: Lógico) ===", "", "", "", ""])
                writer.writerow(["CODIGO_IO", "TIPO_IO", "TAG", "FUNCAO", "DESCRICAO_SINAL"])

                for idx, info in enumerate(logicos.values(), 1):
                    writer.writerow([
                        f"LOG{idx:02d}",
                        info["tipo_io"],
                        "Lógico",
                        ", ".join(info["subfuncoes"]),
                        info["sinal"]
                    ])

            messagebox.showinfo("Sucesso", f"Planilha exportada com seções separadas (Físicos, Opcionais e Lógicos) em:\n{caminho}")
        except Exception as e:
            messagebox.showerror("Erro ao Exportar", str(e))