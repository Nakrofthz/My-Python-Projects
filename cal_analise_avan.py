import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
from datetime import datetime
import os
try:
    import pandas as pd
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    import numpy as np
except ImportError:
    messagebox.showerror("Erro", "Por favor instale as bibliotecas necessárias: pandas, matplotlib, numpy")
    raise
import random

class CalculadoraAnaliseAvancada:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora de Análise Avançada de Preços")
        self.root.geometry("1200x800")
        
        # Configurar tema escuro
        self.configurar_dark_mode()
        
        # Variáveis
        self.produtos_analise = []
        self.resultados_analise = []
        
        # Criar interface
        self.criar_interface()
        
    def configurar_dark_mode(self):
        """Configura o tema escuro da interface"""
        try:
            # Cores do tema escuro
            self.cores = {
                'bg_principal': '#1e1e1e',
                'bg_secundario': '#2d2d2d',
                'bg_terciario': '#3d3d3d',
                'fg_principal': '#ffffff',
                'fg_secundario': '#cccccc',
                'accent': '#007acc',
                'success': '#4caf50',
                'warning': '#ff9800',
                'error': '#f44336',
                'border': '#404040'
            }
            
            # Configurar cor de fundo da janela
            self.root.configure(bg=self.cores['bg_principal'])
            
            # Configurar estilo
            style = ttk.Style()
            style.theme_use('clam')
            
            # Configurar cores dos widgets
            style.configure('TFrame', background=self.cores['bg_principal'])
            style.configure('TLabelframe', background=self.cores['bg_secundario'], 
                          bordercolor=self.cores['border'])
            style.configure('TLabelframe.Label', background=self.cores['bg_secundario'], 
                          foreground=self.cores['fg_principal'], font=('Segoe UI', 10, 'bold'))
            
            style.configure('TLabel', background=self.cores['bg_secundario'], 
                          foreground=self.cores['fg_principal'], font=('Segoe UI', 10))
            style.configure('Header.TLabel', background=self.cores['bg_principal'], 
                          foreground=self.cores['accent'], font=('Segoe UI', 16, 'bold'))
            
            style.configure('TButton', background=self.cores['accent'], 
                          foreground=self.cores['fg_principal'], font=('Segoe UI', 10, 'bold'))
            style.map('TButton', background=[('active', self.cores['accent'])])
            
            style.configure('Treeview', background=self.cores['bg_terciario'], 
                          foreground=self.cores['fg_principal'], fieldbackground=self.cores['bg_terciario'])
            style.configure('Treeview.Heading', background=self.cores['bg_secundario'], 
                          foreground=self.cores['fg_principal'], font=('Segoe UI', 9, 'bold'))
            
        except Exception as e:
            print(f"Aviso: Erro ao configurar dark mode: {e}")
    
    def criar_interface(self):
        """Cria a interface principal"""
        try:
            # Frame principal
            main_frame = ttk.Frame(self.root, padding="20")
            main_frame.grid(row=0, column=0, sticky="nsew")
            
            # Configurar grid
            self.root.columnconfigure(0, weight=1)
            self.root.rowconfigure(0, weight=1)
            main_frame.columnconfigure(1, weight=1)
            
            # Título
            titulo = ttk.Label(main_frame, text="📊 Análise Avançada de Preços", style='Header.TLabel')
            titulo.grid(row=0, column=0, columnspan=3, pady=(0, 20))
            
            # Frame de carregamento
            self.criar_frame_carregamento(main_frame)
            
            # Frame de análise
            self.criar_frame_analise(main_frame)
            
            # Frame de resultados
            self.criar_frame_resultados(main_frame)
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao criar interface: {str(e)}")
    
    def criar_frame_carregamento(self, parent):
        """Cria o frame para carregamento de dados"""
        try:
            frame_carregamento = ttk.LabelFrame(parent, text="📁 Carregamento de Dados", padding="20")
            frame_carregamento.grid(row=1, column=0, columnspan=3, sticky="ew", pady=(0, 20))
            
            # Botões de carregamento
            frame_botoes = ttk.Frame(frame_carregamento)
            frame_botoes.pack(fill="x", pady=(0, 15))
            
            btn_carregar_json = ttk.Button(frame_botoes, text="📂 Carregar JSON", command=self.carregar_json)
            btn_carregar_json.pack(side="left", padx=(0, 10))
            
            btn_carregar_csv = ttk.Button(frame_botoes, text="📊 Carregar CSV", command=self.carregar_csv)
            btn_carregar_csv.pack(side="left", padx=(0, 10))
            
            btn_exemplo = ttk.Button(frame_botoes, text="📋 Criar Exemplo", command=self.criar_exemplo)
            btn_exemplo.pack(side="left", padx=(0, 10))
            
            btn_exportar = ttk.Button(frame_botoes, text="📤 Exportar Resultados", command=self.exportar_resultados)
            btn_exportar.pack(side="left")
            
            # Label de status
            self.lbl_status = ttk.Label(frame_carregamento, text="Nenhum arquivo carregado", 
                                       foreground=self.cores['fg_secundario'])
            self.lbl_status.pack()
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao criar frame de carregamento: {str(e)}")
    
    def criar_frame_analise(self, parent):
        """Cria o frame para configuração da análise"""
        try:
            frame_analise = ttk.LabelFrame(parent, text="⚙️ Configuração da Análise", padding="20")
            frame_analise.grid(row=2, column=0, columnspan=3, sticky="ew", pady=(0, 20))
            frame_analise.columnconfigure(1, weight=1)

            # Estratégias disponíveis
            estrategias_disponiveis = ["Competitiva", "Lucrativa", "Equilibrada", "Premium"]
            estrategia_aleatoria = random.choice(estrategias_disponiveis)
            self.estrategia_var = tk.StringVar(value=estrategia_aleatoria)
            # Estratégia de preços
            ttk.Label(frame_analise, text="Estratégia de Preços:").grid(row=0, column=0, sticky="w", pady=8)
            estrategia_combo = ttk.Combobox(frame_analise, textvariable=self.estrategia_var, 
                                          values=estrategias_disponiveis, 
                                          state="readonly", width=20)
            estrategia_combo.grid(row=0, column=1, sticky="w", padx=(15, 0), pady=8)

            # Margem de lucro mínima
            ttk.Label(frame_analise, text="Margem Mínima (%):").grid(row=1, column=0, sticky="w", pady=8)
            self.margem_minima = tk.StringVar(value="35")
            entry_margem = ttk.Entry(frame_analise, textvariable=self.margem_minima, width=15)
            entry_margem.grid(row=1, column=1, sticky="w", padx=(15, 0), pady=8)

            # Margem de lucro desejada
            ttk.Label(frame_analise, text="Margem Desejada (%):").grid(row=2, column=0, sticky="w", pady=8)
            self.margem_desejada = tk.StringVar(value="50")
            entry_desejada = ttk.Entry(frame_analise, textvariable=self.margem_desejada, width=15)
            entry_desejada.grid(row=2, column=1, sticky="w", padx=(15, 0), pady=8)

            # Fator de competitividade
            ttk.Label(frame_analise, text="Fator Competitividade (%):").grid(row=3, column=0, sticky="w", pady=8)
            self.fator_competitividade = tk.StringVar(value="95")
            entry_fator = ttk.Entry(frame_analise, textvariable=self.fator_competitividade, width=15)
            entry_fator.grid(row=3, column=1, sticky="w", padx=(15, 0), pady=8)

            # Taxa/Imposto adicional
            ttk.Label(frame_analise, text="Taxa/Imposto adicional (%):").grid(row=4, column=0, sticky="w", pady=8)
            self.taxa_imposto = tk.StringVar(value="0")
            entry_taxa = ttk.Entry(frame_analise, textvariable=self.taxa_imposto, width=15)
            entry_taxa.grid(row=4, column=1, sticky="w", padx=(15, 0), pady=8)

            # Filtro por categoria
            ttk.Label(frame_analise, text="Categoria:").grid(row=5, column=0, sticky="w", pady=8)
            self.categoria_var = tk.StringVar(value="Todas")
            self.categoria_combo = ttk.Combobox(frame_analise, textvariable=self.categoria_var, values=["Todas"], state="readonly", width=20)
            self.categoria_combo.grid(row=5, column=1, sticky="w", padx=(15, 0), pady=8)

            # Observações Gerais
            ttk.Label(frame_analise, text="Observações Gerais:").grid(row=6, column=0, sticky="nw", pady=8)
            self.observacoes_gerais = tk.Text(frame_analise, width=40, height=3, wrap="word")
            self.observacoes_gerais.grid(row=6, column=1, sticky="w", padx=(15, 0), pady=8)

            # Botão de análise
            btn_analisar = ttk.Button(frame_analise, text="🔍 Analisar Produtos", command=self.analisar_produtos)
            btn_analisar.grid(row=7, column=0, columnspan=2, pady=(20, 0))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao criar frame de análise: {str(e)}")

    def criar_frame_resultados(self, parent):
        """Cria o frame para exibir resultados"""
        try:
            frame_resultados = ttk.LabelFrame(parent, text="📈 Resultados da Análise", padding="20")
            frame_resultados.grid(row=3, column=0, columnspan=3, sticky="nsew", pady=(0, 20))
            frame_resultados.columnconfigure(0, weight=1)
            frame_resultados.rowconfigure(1, weight=1)
            
            # Frame para controles (filtros e ordenação)
            frame_controles = ttk.Frame(frame_resultados)
            frame_controles.grid(row=0, column=0, sticky="ew", pady=(0, 15))
            
            # Frame para filtros
            frame_filtros = ttk.Frame(frame_controles)
            frame_filtros.pack(side="left", fill="x", expand=True)
            
            ttk.Label(frame_filtros, text="Filtrar por:").pack(side="left", padx=(0, 10))
            
            self.filtro_var = tk.StringVar(value="Todos")
            filtro_combo = ttk.Combobox(frame_filtros, textvariable=self.filtro_var, 
                                       values=["Todos", "Competitivos", "Lucrativos", "Premium", "Problemas"], 
                                       state="readonly", width=15)
            filtro_combo.pack(side="left", padx=(0, 10))
            filtro_combo.bind("<<ComboboxSelected>>", self.aplicar_filtro)

            # Botão extra para filtrar problemas
            btn_filtrar_problemas = ttk.Button(frame_filtros, text="Filtrar Problemas", command=self.filtrar_problemas)
            btn_filtrar_problemas.pack(side="left", padx=(0, 10))
            
            # Frame para ordenação
            frame_ordenacao = ttk.Frame(frame_controles)
            frame_ordenacao.pack(side="right", fill="x")
            
            ttk.Label(frame_ordenacao, text="Ordenar por:").pack(side="left", padx=(0, 10))
            
            self.ordenacao_var = tk.StringVar(value="Nome")
            ordenacao_combo = ttk.Combobox(frame_ordenacao, textvariable=self.ordenacao_var, 
                                          values=["Nome", "Custo Atual", "Custo Médio", "Mercado", "Sugerido", "Margem"], 
                                          state="readonly", width=15)
            ordenacao_combo.pack(side="left", padx=(0, 10))
            ordenacao_combo.bind("<<ComboboxSelected>>", self.aplicar_ordenacao)
            
            # Botões de ordenação
            btn_crescente = ttk.Button(frame_ordenacao, text="⬆️ Crescente", command=lambda: self.ordenar_resultados("crescente"))
            btn_crescente.pack(side="left", padx=(0, 5))
            
            btn_decrescente = ttk.Button(frame_ordenacao, text="⬇️ Decrescente", command=lambda: self.ordenar_resultados("decrescente"))
            btn_decrescente.pack(side="left", padx=(0, 5))
            
            # Variável para controlar direção da ordenação
            self.ordenacao_direcao = "crescente"
            
            # Treeview para resultados
            colunas = ('Nome', 'Custo Atual', 'Custo Médio', 'Mercado', 'Sugerido', 'Margem', 'Competitividade', 'Recomendação')
            self.tree_resultados = ttk.Treeview(frame_resultados, columns=colunas, show='headings', height=15)
            
            # Configurar colunas
            larguras = [200, 100, 100, 100, 100, 80, 120, 150]
            for i, col in enumerate(colunas):
                self.tree_resultados.heading(col, text=col)
                self.tree_resultados.column(col, width=larguras[i], anchor='center')
            
            # Scrollbar
            scrollbar = ttk.Scrollbar(frame_resultados, orient="vertical", command=self.tree_resultados.yview)
            self.tree_resultados.configure(yscrollcommand=scrollbar.set)
            
            self.tree_resultados.grid(row=1, column=0, sticky="nsew")
            scrollbar.grid(row=1, column=1, sticky="ns")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao criar frame de resultados: {str(e)}")

    def carregar_json(self):
        """Carrega dados de um arquivo JSON"""
        try:
            arquivo = filedialog.askopenfilename(
                title="Selecionar arquivo JSON",
                filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
            )
            if arquivo:
                with open(arquivo, 'r', encoding='utf-8') as f:
                    dados_brutos = json.load(f)
                self.produtos_analise = self.normalizar_dados(dados_brutos)
                self.lbl_status.config(text=f"✅ Carregados {len(self.produtos_analise)} produtos de {arquivo}")
                messagebox.showinfo("Sucesso", f"📁 Carregados {len(self.produtos_analise)} produtos!")
                self.atualizar_categorias()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao carregar arquivo: {str(e)}")

    def normalizar_dados(self, dados_brutos):
        """Normaliza dados de diferentes formatos para o formato esperado"""
        produtos_normalizados = []
        
        for produto in dados_brutos:
            produto_normalizado = {}
            
            # Campos obrigatórios
            produto_normalizado['nome'] = produto.get('nome', 'Produto sem nome')
            
            # Tratar diferentes nomes de campos de custo
            if 'custo_atual' in produto:
                produto_normalizado['custo_atual'] = float(produto['custo_atual'])
            elif 'custo' in produto:
                produto_normalizado['custo_atual'] = float(produto['custo'])
            else:
                produto_normalizado['custo_atual'] = 0.0
            
            # Tratar custo médio
            if 'custo_medio' in produto:
                produto_normalizado['custo_medio'] = float(produto['custo_medio'])
            elif 'custo_atual' in produto:
                produto_normalizado['custo_medio'] = float(produto['custo_atual'])
            else:
                produto_normalizado['custo_medio'] = produto_normalizado['custo_atual']
            
            # Tratar preço de mercado
            if 'custo_mercado' in produto:
                produto_normalizado['custo_mercado'] = float(produto['custo_mercado'])
            elif 'mercado' in produto:
                produto_normalizado['custo_mercado'] = float(produto['mercado'])
            elif 'preco_mercado' in produto:
                produto_normalizado['custo_mercado'] = float(produto['preco_mercado'])
            else:
                produto_normalizado['custo_mercado'] = produto_normalizado['custo_atual'] * 1.5  # Padrão
            
            # Campos opcionais
            produto_normalizado['categoria'] = produto.get('categoria', 'Geral')
            produto_normalizado['observacoes'] = produto.get('observacoes', '')
            
            produtos_normalizados.append(produto_normalizado)
        
        return produtos_normalizados

    def carregar_csv(self):
        """Carrega dados de um arquivo CSV"""
        try:
            arquivo = filedialog.askopenfilename(
                title="Selecionar arquivo CSV",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
            )
            if arquivo:
                df = pd.read_csv(arquivo)
                self.produtos_analise = df.to_dict('records')
                self.lbl_status.config(text=f"✅ Carregados {len(self.produtos_analise)} produtos de {arquivo}")
                messagebox.showinfo("Sucesso", f"📊 Carregados {len(self.produtos_analise)} produtos!")
                self.atualizar_categorias()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao carregar arquivo: {str(e)}")

    def atualizar_categorias(self):
        """Atualiza o combobox de categorias com base nos produtos carregados"""
        categorias = set(prod.get('categoria', 'Geral') for prod in self.produtos_analise)
        lista_categorias = ["Todas"] + sorted(list(categorias))
        self.categoria_combo['values'] = lista_categorias
        self.categoria_var.set("Todas")

    def criar_exemplo(self):
        """Cria um arquivo de exemplo"""
        try:
            exemplo = [
                {
                    "nome": "Notebook Dell Inspiron",
                    "custo_atual": 2500.00,
                    "custo_medio": 2400.00,
                    "custo_mercado": 3200.00,
                    "categoria": "Eletrônicos",
                    "observacoes": "Produto com boa demanda"
                },
                {
                    "nome": "Mouse Gamer RGB",
                    "custo_atual": 45.00,
                    "custo_medio": 42.00,
                    "custo_mercado": 65.00,
                    "categoria": "Periféricos",
                    "observacoes": "Produto premium"
                },
                {
                    "nome": "Teclado Mecânico",
                    "custo_atual": 120.00,
                    "custo_medio": 115.00,
                    "custo_mercado": 180.00,
                    "categoria": "Periféricos",
                    "observacoes": "Alta margem"
                },
                {
                    "nome": "Monitor 24\" Full HD",
                    "custo_atual": 350.00,
                    "custo_medio": 340.00,
                    "custo_mercado": 450.00,
                    "categoria": "Monitores",
                    "observacoes": "Produto básico"
                },
                {
                    "nome": "SSD 500GB",
                    "custo_atual": 180.00,
                    "custo_medio": 175.00,
                    "custo_mercado": 220.00,
                    "categoria": "Armazenamento",
                    "observacoes": "Produto competitivo"
                }
            ]
            
            nome_arquivo = f"exemplo_produtos_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(nome_arquivo, 'w', encoding='utf-8') as f:
                json.dump(exemplo, f, ensure_ascii=False, indent=2)
            
            self.produtos_analise = exemplo
            self.lbl_status.config(text=f"✅ Criado exemplo com {len(exemplo)} produtos em {nome_arquivo}")
            messagebox.showinfo("Sucesso", f"📋 Arquivo de exemplo criado: {nome_arquivo}")
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao criar exemplo: {str(e)}")
    
    def analisar_produtos(self):
        """Analisa os produtos e sugere preços otimizados"""
        try:
            if not self.produtos_analise:
                messagebox.showwarning("Aviso", "Por favor, carregue uma lista de produtos primeiro.")
                return

            # Removida sugestão automática de estratégia

            # Obter parâmetros
            estrategia = self.estrategia_var.get()
            margem_min = float(self.margem_minima.get())
            margem_desej = float(self.margem_desejada.get())
            fator_comp = float(self.fator_competitividade.get()) / 100
            taxa_imposto = float(self.taxa_imposto.get()) / 100
            categoria_filtro = self.categoria_var.get()

            self.resultados_analise = []

            for produto in self.produtos_analise:
                # Aplicar filtro de categoria
                if categoria_filtro != "Todas" and produto.get('categoria', 'Geral') != categoria_filtro:
                    continue
                resultado = self.calcular_preco_otimizado(produto, estrategia, margem_min, margem_desej, fator_comp, taxa_imposto)
                self.resultados_analise.append(resultado)

            # Exibir resultados
            self.exibir_resultados()

            # Mostrar resumo
            self.mostrar_resumo_analise()

        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao analisar produtos: {str(e)}")

    def calcular_preco_otimizado(self, produto, estrategia, margem_min, margem_desej, fator_comp, taxa_imposto=0.0):
        """Calcula o preço otimizado para um produto, considerando taxa/imposto adicional"""
        try:
            # Validar dados do produto
            if not produto or 'nome' not in produto:
                print("Produto inválido ou sem nome")
                return None
            custo_atual = float(produto.get('custo_atual', 0))
            custo_medio = float(produto.get('custo_medio', custo_atual))
            custo_mercado = float(produto.get('custo_mercado', custo_atual * 1.5))
            # Adicionar taxa/imposto ao custo
            custo_atual_com_taxa = custo_atual * (1 + float(taxa_imposto))
            custo_medio_com_taxa = custo_medio * (1 + float(taxa_imposto))
            # Validar valores
            if custo_atual <= 0:
                print(f"Erro: Custo atual inválido para {produto['nome']}: {custo_atual}")
                return None
            if custo_mercado <= 0:
                print(f"Erro: Preço de mercado inválido para {produto['nome']}: {custo_mercado}")
                return None
            # Calcular preços baseados na estratégia
            if estrategia == "Competitiva":
                preco_sugerido = custo_mercado * fator_comp
                margem = ((preco_sugerido - custo_atual_com_taxa) / preco_sugerido) * 100
                if margem < margem_min:
                    preco_sugerido = custo_atual_com_taxa / (1 - margem_min / 100)
                    margem = margem_min
            elif estrategia == "Lucrativa":
                preco_sugerido = custo_atual_com_taxa / (1 - margem_desej / 100)
                margem = margem_desej
            elif estrategia == "Equilibrada":
                preco_competitivo = custo_mercado * fator_comp
                preco_lucrativo = custo_atual_com_taxa / (1 - margem_desej / 100)
                preco_sugerido = (preco_competitivo + preco_lucrativo) / 2
                margem = ((preco_sugerido - custo_atual_com_taxa) / preco_sugerido) * 100
            elif estrategia == "Premium":
                preco_sugerido = custo_mercado * 1.1
                margem = ((preco_sugerido - custo_atual_com_taxa) / preco_sugerido) * 100
            else:
                print(f"Estratégia inválida: {estrategia}")
                return None
            # Determinar competitividade
            if preco_sugerido < custo_mercado * 0.95:
                competitividade = "🟢 Muito Competitivo"
            elif preco_sugerido <= custo_mercado * 1.05:
                competitividade = "🟡 Competitivo"
            else:
                competitividade = "🔴 Acima do Mercado"
            # Determinar recomendação
            if margem < margem_min:
                recomendacao = "⚠️ Margem muito baixa"
            elif margem > margem_desej * 1.5:
                recomendacao = "💰 Margem excelente"
            elif preco_sugerido > custo_mercado * 1.1:
                recomendacao = "⚠️ Preço muito alto"
            else:
                recomendacao = "✅ Preço otimizado"
            return {
                'nome': produto['nome'],
                'custo_atual': custo_atual_com_taxa,
                'custo_medio': custo_medio_com_taxa,
                'custo_mercado': custo_mercado,
                'preco_sugerido': preco_sugerido,
                'margem': margem,
                'competitividade': competitividade,
                'recomendacao': recomendacao,
                'estrategia': estrategia
            }
        except Exception as e:
            print(f"Erro ao calcular preço para {produto.get('nome', 'Produto')}: {e}")
            return None
    
    def exibir_resultados(self):
        """Exibe os resultados na treeview"""
        try:
            # Limpar lista atual
            for item in self.tree_resultados.get_children():
                self.tree_resultados.delete(item)
            
            # Adicionar resultados
            for resultado in self.resultados_analise:
                if resultado:
                    self.tree_resultados.insert('', 'end', values=(
                        resultado['nome'],
                        f"R$ {resultado['custo_atual']:.2f}".replace('.', ','),
                        f"R$ {resultado['custo_medio']:.2f}".replace('.', ','),
                        f"R$ {resultado['custo_mercado']:.2f}".replace('.', ','),
                        f"R$ {resultado['preco_sugerido']:.2f}".replace('.', ','),
                        f"{resultado['margem']:.1f}%",
                        resultado['competitividade'],
                        resultado['recomendacao']
                    ))
            
            # Aplicar filtro de problemas automaticamente
            self.filtro_var.set("Problemas")
            self.aplicar_filtro()
            
            # Aplicar ordenação padrão (por nome crescente)
            self.ordenar_resultados("crescente")
                    
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao exibir resultados: {str(e)}")
    
    def aplicar_filtro(self, event=None):
        """Aplica filtro nos resultados"""
        try:
            filtro = self.filtro_var.get().lower()
            
            # Limpar lista atual
            for item in self.tree_resultados.get_children():
                self.tree_resultados.delete(item)
            
            # Aplicar filtro
            for resultado in self.resultados_analise:
                if not resultado:
                    continue
                    
                incluir = False
                
                if filtro == "todos":
                    incluir = True
                elif filtro == "competitivos":
                    incluir = "🟢" in resultado['competitividade'] or "🟡" in resultado['competitividade']
                elif filtro == "lucrativos":
                    incluir = resultado['margem'] > 30
                elif filtro == "premium":
                    incluir = resultado['preco_sugerido'] > resultado['custo_mercado']
                elif filtro == "problemas":
                    incluir = "⚠️" in resultado['recomendacao']
                
                if incluir:
                    self.tree_resultados.insert('', 'end', values=(
                        resultado['nome'],
                        f"R$ {resultado['custo_atual']:.2f}".replace('.', ','),
                        f"R$ {resultado['custo_medio']:.2f}".replace('.', ','),
                        f"R$ {resultado['custo_mercado']:.2f}".replace('.', ','),
                        f"R$ {resultado['preco_sugerido']:.2f}".replace('.', ','),
                        f"{resultado['margem']:.1f}%",
                        resultado['competitividade'],
                        resultado['recomendacao']
                    ))
            
            # Aplicar ordenação atual após filtrar
            self.aplicar_ordenacao()
                    
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao aplicar filtro: {str(e)}")
    
    def aplicar_ordenacao(self, event=None):
        """Aplica ordenação nos resultados"""
        try:
            # Aplicar ordenação atual
            self.ordenar_resultados(self.ordenacao_direcao)
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao aplicar ordenação: {str(e)}")
    
    def ordenar_resultados(self, direcao):
        """Ordena os resultados por critério selecionado"""
        try:
            self.ordenacao_direcao = direcao
            criterio = self.ordenacao_var.get()

            # Mapeamento do critério para o índice da coluna
            map_criterio_coluna = {
                "Nome": 0,
                "Custo Atual": 1,
                "Custo Médio": 2,
                "Mercado": 3,
                "Sugerido": 4,
                "Margem": 5,
            }

            indice = map_criterio_coluna.get(criterio, 0)

            # Obter itens da treeview
            itens = []
            for item in self.tree_resultados.get_children():
                valores = self.tree_resultados.item(item)['values']
                itens.append(valores)

            if not itens:
                return

            # Função de ordenação baseada no tipo de dado
            def chave_ordenacao(item):
                valor = item[indice]
                if indice in [1, 2, 3, 4]:  # Valores monetários
                    return float(str(valor).replace('R$ ', '').replace(',', '.'))
                elif indice == 5:  # Margem (%)
                    return float(str(valor).replace('%', '').replace(',', '.'))
                else:  # Nome
                    return str(valor).lower()

            # Ordenar itens
            if direcao == "crescente":
                itens_ordenados = sorted(itens, key=chave_ordenacao)
            else:  # decrescente
                itens_ordenados = sorted(itens, key=chave_ordenacao, reverse=True)

            # Limpar e reordenar treeview
            for item in self.tree_resultados.get_children():
                self.tree_resultados.delete(item)

            for item in itens_ordenados:
                self.tree_resultados.insert('', 'end', values=item)

            # Mostrar indicador de ordenação
            self.mostrar_indicador_ordenacao()

        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao ordenar resultados: {str(e)}")
    
    def mostrar_indicador_ordenacao(self):
        """Mostra indicador visual da ordenação atual"""
        try:
            criterio = self.ordenacao_var.get()
            direcao = self.ordenacao_direcao
            
            # Atualizar texto do status
            texto_status = f"Ordenado por: {criterio.title()} ({direcao.title()})"
            if hasattr(self, 'lbl_status'):
                self.lbl_status.config(text=texto_status)
                
        except Exception as e:
            print(f"Erro ao mostrar indicador de ordenação: {e}")
    
    def mostrar_resumo_analise(self):
        """Mostra um resumo da análise"""
        try:
            if not self.resultados_analise:
                return
            
            total_produtos = len(self.resultados_analise)
            margem_media = sum(r['margem'] for r in self.resultados_analise if r) / total_produtos
            competitivos = sum(1 for r in self.resultados_analise if r and ("🟢" in r['competitividade'] or "🟡" in r['competitividade']))
            problemas = sum(1 for r in self.resultados_analise if r and "⚠️" in r['recomendacao'])
            
            resumo = f"""
📊 RESUMO DA ANÁLISE

📦 Total de Produtos: {total_produtos}
💰 Margem Média: {margem_media:.1f}%
🟢 Competitivos: {competitivos} ({competitivos/total_produtos*100:.1f}%)
⚠️ Com Problemas: {problemas} ({problemas/total_produtos*100:.1f}%)

💡 RECOMENDAÇÕES:
"""
            
            if margem_media < 20:
                resumo += "• Considere aumentar preços para melhorar margem\n"
            if competitivos < total_produtos * 0.7:
                resumo += "• Revise preços para melhorar competitividade\n"
            if problemas > total_produtos * 0.3:
                resumo += "• Muitos produtos precisam de atenção\n"
            
            messagebox.showinfo("📊 Resumo da Análise", resumo)
            
        except Exception as e:
            print(f"Erro ao mostrar resumo: {e}")
    
    def exportar_resultados(self):
        """Exporta os resultados para CSV"""
        try:
            if not self.resultados_analise:
                messagebox.showwarning("Aviso", "Não há resultados para exportar.")
                return

            nome_arquivo = f"analise_precos_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

            with open(nome_arquivo, 'w', encoding='utf-8') as f:
                # Exportar observações gerais no início do arquivo
                obs = self.observacoes_gerais.get("1.0", "end").strip()
                if obs:
                    f.write(f"# Observações Gerais: {obs}\n")
                f.write("Nome,Custo Atual,Custo Médio,Custo Mercado,Preço Sugerido,Margem,Competitividade,Recomendação\n")
                for resultado in self.resultados_analise:
                    if resultado:
                        f.write(f"{resultado['nome']},{resultado['custo_atual']:.2f},{resultado['custo_medio']:.2f},"
                               f"{resultado['custo_mercado']:.2f},{resultado['preco_sugerido']:.2f},"
                               f"{resultado['margem']:.1f},{resultado['competitividade']},{resultado['recomendacao']}\n")

            messagebox.showinfo("Sucesso", f"📤 Resultados exportados para {nome_arquivo}")

        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao exportar resultados: {str(e)}")

    def filtrar_problemas(self):
        """Atalho para aplicar o filtro de problemas na treeview"""
        self.filtro_var.set("Problemas")
        self.aplicar_filtro()

def main():
    """Função principal"""
    try:
        root = tk.Tk()
        app = CalculadoraAnaliseAvancada(root)
        root.mainloop()
    except Exception as e:
        print(f"Erro ao iniciar aplicação: {e}")
        messagebox.showerror("Erro", f"Erro ao iniciar aplicação: {str(e)}")

if __name__ == "__main__":
    main() 