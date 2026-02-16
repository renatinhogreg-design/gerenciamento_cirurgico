from rich import print
from rich.panel import Panel #faz painel de texto
from rich import inspect #inspeciona objetos/classes
from rich.traceback import install #instala um traceback mais bonito
install()

class sala:
    #atributos da classe
    def __init__(self, numero = None,medico=None, tecnico=None, disponibilidade = True, cirurgia = " " ,Enfermeiro = None, Anestesista = None):#modo contrutor "__INIT__" iniciando os atributos da classe
        self.numero = numero
        self.tecnico = tecnico
        self.disponibilidade = disponibilidade
        self.cirurgia = cirurgia
        self.Medico = medico
        self.Enfermeiro = Enfermeiro
        self.Anestesista = Anestesista
    #métodos da classe
    def __str__(self):#método para exibir as informações da sala
        return f"Sala {self.numero} - Técnico: {self.tecnico.nome} - Disponibilidade: {'Sim' if self.disponibilidade else 'Não'} - Cirurgia: {self.cirurgia} - Enfermeiro: {self.Enfermeiro.nome if self.Enfermeiro else 'Nenhum'} - Anestesista: {self.Anestesista.nome if self.Anestesista else 'Nenhum'}"
    def verificar_disponibilidade(self):
        if self.disponibilidade:
            print(f"A sala {self.numero} do tipo {self.tipo} está disponível para uso.")
            disponibilidade = True
        else:
            print(f"A sala {self.numero} do tipo {self.tipo} não está disponível para uso.")
            self.disponibilidade = False
    def escalar_cirurgia(self, cirurgia, medico, enfermeiro, anestesista):
        if not isinstance(enfermeiro, Enfermeiro):
            print(f"❌ ACESSO NEGADO: O profissional {enfermeiro.nome} não tem permissão para escalar cirurgias.")
            return
        try:
           if self.disponibilidade == True and enfermeiro.disponibilidade == True and medico.disponibilidade == True and anestesista.disponibilidade == True:
            self.cirurgia = cirurgia
            self.Medico = medico
            self.Enfermeiro = enfermeiro
            self.Anestesista = anestesista
            self.disponibilidade = False
            print(f"A cirurgia de {self.cirurgia} foi escalada para a sala {self.numero} com o médico {self.Medico.nome}, enfermeiro {self.Enfermeiro.nome} e anestesista {self.Anestesista.nome}.")
        except Exception as e:
            print(f"Erro ao escalar cirurgia: {e} cheque a disponibilidade de todos os envolvidos.")
class Medico:
    #atributos da classe
    def __init__(self, nome = " ", especialidade = None, CRM = None , disponibilidade = True, cirurgia_agendada = None):#modo contrutor "__INIT__" iniciando os atributos da classe
        self.nome = nome
        self.especialidade = especialidade
        self.CRM = CRM
        self.disponibilidade = disponibilidade
        self.cirurgia_agendada = cirurgia_agendada
    #métodos da classe
    def __str__(self):#método para exibir as informações do médico
        return f"Médico: {self.nome} - Especialidade: {self.especialidade} - CRM: {self.CRM} - Disponibilidade: {'Sim' if self.disponibilidade else 'Não'}"
    def realizar_cirurgia(self):
       try:
            if self.disponibilidade==True:
                cirurgia_agendada = input(f"{self.nome}, qual cirurgia você deseja realizar? ")
                self.cirurgia_agendada = cirurgia_agendada
                print(f"{self.nome} está pronto para realizar  a cirurgia de {self.cirurgia_agendada}.")
                return cirurgia_agendada
            else:
                print(f"{self.nome} não está disponível para realizar cirurgias no momento.")
       except Exception as e:
            print(f"Erro ao tentar realizar cirurgia: {e}")
    def verificar_disponibilidade(self):
        if self.disponibilidade:
            print(f"{self.nome} está disponível para consultas e cirurgias.")
            disponibilidade = True
        else:
            print(f"{self.nome} não está disponível para consultas e cirurgias.")
            self.disponibilidade = False
    def realizar_anestesia(self):
        if self.especialidade != "Anestesiologia":
            print(f"❌ ACESSO NEGADO: O profissional {self.nome} não é Anestesista.")
            return
        try:
            if self.disponibilidade == True:
                print(f"{self.nome} está pronto para realizar a anestesia.")
                return True
            else:
                print(f"{self.nome} não está disponível para realizar anestesia no momento.")
                return False
        except Exception as e:
            print(f"Erro ao tentar realizar anestesia: {e}")
class Enfermeiro:
    #atributos da classe
    def __init__(self, nome = " ", setor = None, COREN = None , disponibilidade = True):
        self.nome = nome
        self.setor = setor
        self.COREN = COREN
        self.disponibilidade = disponibilidade
    #métodos da classe
    def __str__(self):#método para exibir as informações do enfermeiro
        return f"Enfermeiro: {self.nome} - Setor: {self.setor} - COREN: {self.COREN} - Disponibilidade: {'Sim' if self.disponibilidade else 'Não'}"
    def escalar_paciente(self):
        if self.disponibilidade==True:
            print(f"{self.nome} está escalando pacientes para o setor {self.setor}.")
        else:
            print(f"{self.nome} não está disponível para escalar pacientes no momento.")
    def verificar_disponibilidade(self):
        if self.disponibilidade:
            print(f"{self.nome} está disponível para o trabalho.")
            disponibilidade = True
        else:
            print(f"{self.nome} não está disponível para o trabalho.")
            self.disponibilidade = False
class Tecnico:
    #atributos da classe
    def __init__(self, nome = " ", sala= None, registro = None , disponibilidade = True):
        self.nome = nome
        self.sala = sala
        self.registro = registro
        self.disponibilidade = disponibilidade
    #métodos da classe
    def __str__(self):#método para exibir as informações do técnico
        return f"Técnico: {self.nome} - Sala: {self.sala} - Registro: {self.registro} - Disponibilidade: {'Sim' if self.disponibilidade else 'Não'}"
    def circular_sala(self):
        try:
            if self.disponibilidade==True:
                print(f"{self.nome} está circularizando a sala de {self.sala}.")
                self.disponibilidade = False
                return self.sala
            else:
                print(f"{self.nome} não está disponível para circularizar salas no momento.")
        except Exception as e:
            print(f"Erro ao circularizar sala: {e}")
    def verificar_disponibilidade(self):
        if self.disponibilidade==True:
            print(f"{self.nome} está disponível para o trabalho.")
        else:
            print(f"{self.nome} não está disponível para o trabalho.")
#criando Enfermeiros:(objetos)
Renato = Enfermeiro("Renato Silva","Centro Cirúrgico","COREN1234",True)
Bianca = Enfermeiro("Bianca Souza","Centro Cirúrgico","COREN5678",True)
Mariana = Enfermeiro("Mariana Lima","Centro Cirúrgico","COREN9101",True)
Gabriel = Enfermeiro("Gabriela Alves","Centro Cirúrgico","COREN1121",True)
Nicolas = Enfermeiro("Nicolas Pereira","Centro Cirúrgico","COREN3141",True)
#criando Técnicos:(objetos)
Solange = Tecnico("Solange Costa","centro cirurgico","TEC1234",True)
Ricardo = Tecnico("Ricardo Fernandes","centro cirurgico","TEC5678",True)
Aline = Tecnico("Aline Rodrigues","centro cirurgico","TEC9101",True)
Rosinha = Tecnico("Rosinha Silva","centro cirurgico","TEC1121",True)
Jose = Tecnico("Jose Santos","centro cirurgico","TEC3141",True)
Eduardo = Tecnico("Eduardo Almeida","centro cirurgico","TEC1617",True)  
#criando salas:(objetos)
sala1 = sala(101,Solange,True,"none",None,None)
sala2= sala(102,Solange,True,"none",None,None)
sala3= sala(103,Solange,True,"none",None,None)
sala4= sala(104,Solange,True,"none",None,None)
sala5= sala(105,Solange,True,"none",None,None)
sala6= sala(106,Solange,True,"none",None,None)
sala7= sala(107,Solange,True,"none",None,None)
sala8=sala(108,Solange,True,"none",None,None)
sala9= sala(109,Solange,True,"none",None,None)

print(sala1)
