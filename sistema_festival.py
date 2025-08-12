from abc import ABC, abstractmethod
import uuid
from datetime import date

# -------------------------------------------------
# 1) Interface                                    🡇
# -------------------------------------------------
class Logavel(ABC):
    """Qualquer classe logável DEVE implementar logar_entrada()."""
    @abstractmethod
    def logar_entrada(self):
        pass

# -------------------------------------------------
# 2) Mixins                                       🡇
# -------------------------------------------------
class IdentificavelMixin:
    """Gera um ID único; combine‑o com outras classes."""
    def __init__(self):
        # TODO: gerar e armazenar um ID usando uuid.uuid4()
        self.id = self.get_id()
    def get_id(self):
        # TODO: retornar o ID (string para exibição amigável)
        return str(uuid.uuid4())

class AuditavelMixin:
    """Fornece logs simples ao console."""
    def log_evento(self, evento: str):
        # TODO: imprimir no formato  [LOG] <evento>
        print(f"[LOG] <{evento}>")

# -------------------------------------------------
# 3) Classe base Pessoa                           🡇
# -------------------------------------------------
class Pessoa:
    """Classe base para pessoas do sistema."""
    def __init__(self, nome: str, cpf: str):
        # TODO: armazenar nome e cpf como atributos protegidos
        self._nome = nome
        self._cpf = cpf

    @property
    def nome(self):
        # TODO: retornar o nome
        return self._nome

    def __str__(self):
        # TODO: "Maria (123.456.789-00)"
        return f"{self._nome} ({self._cpf})"

# -------------------------------------------------
# 4) Ingresso — classe simples                    🡇
# -------------------------------------------------
class Ingresso:
    def __init__(self, codigo: str, tipo: str, preco: float):
        self.codigo = codigo
        self.tipo = tipo  # ex.: 'Pista', 'VIP', 'Backstage'
        self.preco = preco
    def __str__(self):
        return f"[{self.codigo}] {self.tipo}–  R$ {self.preco:.2f}"

# -------------------------------------------------
# 5) Cliente                                      🡇
# -------------------------------------------------
class Cliente(Pessoa):
    """Herda de Pessoa e possui ingressos."""
    def __init__(self, nome: str, cpf: str, email: str):
        # TODO: chamar super().__init__ e criar lista vazia de ingressos
        super().__init__(nome, cpf)
        self.email = email
        self.ingressos = []

    def comprar_ingresso(self, ingresso: Ingresso):
        # TODO: adicionar ingresso à lista
        self.ingressos.append(ingresso)

    def listar_ingressos(self):
        # TODO: imprimir os ingressos
        print(f"Ingressos de {self._nome}:")
        if not self.ingressos:
            print(" - (nenhum)")
        for ingresso in self.ingressos:
            print(" -", ingresso)

# -------------------------------------------------
# 6) Funcionario (herança múltipla + mixins)      🡇
# -------------------------------------------------
class Funcionario(Pessoa, IdentificavelMixin, AuditavelMixin, Logavel):
    # TODO: Implementar a classe Funcionario
    # - Herda de Pessoa, IdentificavelMixin e Logavel (pode usar AuditavelMixin)
    # - Atributos: cargo, registro
    # - Métodos:
    #   • exibir_dados()    → imprime nome, cargo, registro e ID
    #   • logar_entrada()   → registra no log
    def __init__(self, nome: str, cpf: str, cargo: str, registro: str):
        # TODO: inicializar Pessoa e IdentificavelMixin
        Pessoa.__init__(self, nome, cpf)
        IdentificavelMixin.__init__(self)
        self.cargo = cargo
        self.registro = registro

    def exibir_dados(self):
        print(f"Nome: {self._nome} | Cargo: {self.cargo} | Registro: {self.registro} | ID: {self.id}")

    def logar_entrada(self):
        # TODO: registra no log (usa AuditavelMixin.log_evento)
        self.log_evento(f"Funcionário {self._nome} (registro {self.registro}) fez login.")

    def __str__(self):
        return f"{self._nome} - {self.cargo} (reg: {self.registro})"

# -------------------------------------------------
# 7) Palco (objeto de composição)                 🡇
# -------------------------------------------------
class Palco:
    """Objeto que compõe o Festival."""
    def __init__(self, nome: str, capacidade: int):
        # TODO: armazenar nome e capacidade
        self.nome = nome
        self.capacidade = capacidade

    def resumo(self):
        # TODO: retornar string "Palco X – cap. Y pessoas"
        return f"Palco {self.nome} – cap. {self.capacidade} pessoas"

    def __str__(self):
        return self.resumo()

# -------------------------------------------------
# 8) Festival (composição com Palco)              🡇
# -------------------------------------------------
class Festival:
    # TODO: Implementar a classe Festival
    # - Atributos: nome, data, local, palco
    # - Listas: clientes, equipe, ingressos
    # - Métodos:
    #   • vender_ingresso(cliente, ingresso)  (checar duplicidade & capacidade)
    #   • adicionar_funcionario(func)
    #   • listar_clientes()
    #   • listar_equipe()
    #   • listar_ingressos()
    def __init__(self, nome, data, local, palco: Palco):
        self.nome = nome
        self.data = data
        self.local = local
        self.palco = palco
        self.clientes = []
        self.equipe = []
        self.ingressos = []

    def vender_ingresso(self, cliente: Cliente, ingresso: Ingresso):
        # TODO: checar se ingresso disponível
        if ingresso not in self.ingressos:
            print("Ingresso não disponível.")
            return False
        # TODO: checar capacidade (número de clientes já cadastrados)
        if len(self.clientes) >= self.palco.capacidade:
            print("Capacidade esgotada.")
            return False
        # TODO: vender: adicionar ingresso ao cliente, remover de lista do festival e, se cliente novo, adicioná-lo
        cliente.comprar_ingresso(ingresso)
        self.ingressos.remove(ingresso)
        if cliente not in self.clientes:
            self.clientes.append(cliente)
        print(f"Ingresso {ingresso.codigo} vendido para {cliente._nome}.")
        return True

    def adicionar_funcionario(self, funcionario: Funcionario):
        # TODO: adicionar funcionário à equipe se não existir
        if funcionario not in self.equipe:
            self.equipe.append(funcionario)
        else:
            print("Esse funcionário já está na equipe")

    def listar_clientes(self):
        # TODO: imprimir lista de clientes
        print("LISTAGEM DE CLIENTES")
        if not self.clientes:
            print(" - (nenhum)")
        for i, cliente in enumerate(self.clientes, start=1):
            print(f"{i} - {cliente}")

    def listar_equipe(self):
        # TODO: imprimir lista da equipe
        print("LISTAGEM DA EQUIPE")
        if not self.equipe:
            print(" - (nenhum)")
        for i, func in enumerate(self.equipe, start=1):
            print(f"{i} - {func}")

    def listar_ingressos(self):
        # TODO: imprimir ingressos disponíveis
        print("LISTAGEM DE INGRESSOS DISPONÍVEIS")
        if not self.ingressos:
            print(" - (nenhum)")
        for i, ingresso in enumerate(self.ingressos, start=1):
            print(f"{i} - {ingresso}")

    def __str__(self):
        return f"{self.nome} @ {self.local} em {self.data} - {self.palco}"

# -------------------------------------------------
# 9) EmpresaEventos                               🡇
# -------------------------------------------------
class EmpresaEventos:
    """Agrupa seus festivais (has‑a)."""
    def __init__(self, nome: str):
        # TODO: validar nome (≥ 3 letras) e criar lista vazia de festivais
        if len(nome) < 3:
            raise ValueError("Nome deve ter pelo menos 3 letras.")
        self._nome = nome
        self.festivais = []

    @property
    def nome(self):
        # TODO: retornar nome
        return self._nome

    @nome.setter
    def nome(self, novo_nome: str):
        # TODO: validar + atualizar nome
          if len(novo_nome) < 3:
              raise ValueError("Nome deve ter pelo menos 3 letras.")
          self._nome = novo_nome

    def adicionar_festival(self, festival: Festival):
        # TODO: adicionar festival à lista
        self.festivais.append(festival)

    def buscar_festival(self, nome: str):
        # TODO: retornar festival ou None
        for festival in self.festivais:
            if nome == festival.nome:
                return festival
        return None

    def listar_festivais(self):
        # TODO: imprimir todos os festivais
        print("LISTAGEM DE FESTIVAIS")
        if not self.festivais:
            print(" - (nenhum)")
        for i, festival in enumerate(self.festivais, start=1):
            print(f"{i} - {festival}")

# -------------------------------------------------
# 10) Auditor (Identificável + Logável)           🡇
# -------------------------------------------------
class Auditor(IdentificavelMixin, AuditavelMixin, Logavel):
    # TODO: Implementar a classe Auditor
    # - Herda de IdentificavelMixin e Logavel
    # - Atributo: nome
    # - Métodos:
    #   • logar_entrada() → registra entrada no sistema
    #   • auditar_festival(fest) → verifica:
    #         ▸ Nº de clientes ≤ capacidade do palco
    #         ▸ existe ao menos 1 funcionário
    #     imprime relatório de conformidade
    #   • __str__() → "Auditor <nome> (ID: ...)"
    def __init__(self, nome):
        IdentificavelMixin.__init__(self)
        self.nome = nome

    def logar_entrada(self):
        self.log_evento(f"Auditor {self.nome} (ID: {self.id}) fez login.")

    def auditar_festival(self, fest: Festival):
        self.log_evento(f"Auditoria iniciada para o festival: {fest.nome}")
        print(f"Relatório de Auditoria para '{fest.nome}':")
        print(f" - Capacidade do palco: {fest.palco.capacidade}")
        print(f" - Clientes cadastrados: {len(fest.clientes)} -> {'OK' if len(fest.clientes) <= fest.palco.capacidade else 'NÃO CONFORME'}")
        print(f" - Número de funcionários: {len(fest.equipe)} -> {'OK' if len(fest.equipe) >= 1 else 'NÃO CONFORME'}")

    def __str__(self):
        return f"Auditor {self.nome} (ID: {self.id})"

# -------------------------------------------------
# 11) Bloco de teste                              🡇
# -------------------------------------------------
if __name__ == "__main__":
    """
    TODO:
      • Crie 1 empresa, 2 festivais, clientes, equipe e auditor.
      • Venda ingressos, liste participantes, audite festivais.
      • Mostre saídas no console para validar implementações.
    """
    # Crie 1 empresa
    empresa = EmpresaEventos("EventosTop")

    # Crie palcos
    palco1 = Palco("Sol", capacidade=3)   # capacidade baixa para testar limites
    palco2 = Palco("Lua", capacidade=100)

    # Crie 2 festivais
    fest1 = Festival("Verão Vivo", date(2025, 12, 20), "Praia Azul", palco1)
    fest2 = Festival("Noite Eletrônica", date(2025, 11, 5), "Clube Central", palco2)

    # Adicione ingressos aos festivais
    fest1.ingressos.extend([
        Ingresso("V-001", "Pista", 120.0),
        Ingresso("V-002", "VIP", 300.0),
        Ingresso("V-003", "Pista", 120.0),
    ])

    fest2.ingressos.extend([
        Ingresso("E-001", "Pista", 80.0),
        Ingresso("E-002", "VIP", 200.0),
    ])

    # Adicione festivais à empresa
    empresa.adicionar_festival(fest1)
    empresa.adicionar_festival(fest2)

    # Crie clientes
    c1 = Cliente("Pedro", "111.111.111-11", "Pedro@email.com")
    c2 = Cliente("Clemente", "222.222.222-22", "Clement@email.com")
    c3 = Cliente("Lucas", "333.333.333-33", "Luc@email.com")

    # Criar funcionários
    f1 = Funcionario("Zé", "999.999.999-99", "Segurança", "S-001")
    f2 = Funcionario("Ana", "888.888.888-88", "Produção", "P-001")

    # Vender ingressos (fest1 tem capacidade 3)
    fest1.vender_ingresso(c1, fest1.ingressos[0])  # V-001 -> Pedro
    fest1.vender_ingresso(c2, fest1.ingressos[0])  # V-002 -> Clemente
    fest1.vender_ingresso(c3, fest1.ingressos[0])  # V-003 -> Lucas

    # Tentar vender além da capacidade (deve falhar)
    extra_cliente = Cliente("Pedro", "444.444.444-44", "PL@email.com")
    extra_ing = Ingresso("V-004", "Pista", 120.0)
    fest1.ingressos.append(extra_ing)
    fest1.vender_ingresso(extra_cliente, extra_ing)  # Deve informar capacidade esgotada

    # Adicionar funcionários à equipe dos festivais
    fest1.adicionar_funcionario(f1)
    fest2.adicionar_funcionario(f2)

    # Criar e usar um auditor
    auditor = Auditor("Lucas")
    auditor.logar_entrada()
    auditor.auditar_festival(fest1)
    auditor.auditar_festival(fest2)

    # Listagens gerais
    print("\n--- Empresa e Festivais ---")
    empresa.listar_festivais()

    print("\n--- Detalhes Fest1 ---")
    print(fest1)
    fest1.listar_ingressos()
    fest1.listar_clientes()
    fest1.listar_equipe()

    print("\n--- Clientes e seus ingressos ---")
    c1.listar_ingressos()
    c2.listar_ingressos()
    c3.listar_ingressos()

