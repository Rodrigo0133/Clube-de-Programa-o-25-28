from random import choice
class Objetos:
  def __init__(self,nome,ponto):
    self.nome = nome
    self.ponto = ponto
  def objetosPontos(self,pontos):
    pontos += self.ponto
    return pontos
  def abrirCaixa(self,pontos):
    pontos = self.objetosPontos(pontos)
    i = "Ganhaste " if self.ponto >= 0 else "Perdeste"
    
    print(f"Abriste uma caixa e veio {self.nome} {i} {abs(self.ponto)} pontos,estás agora com {pontos}\n")
    return pontos
def inicializarObjetos():
  return [Objetos("Moedas",100),Objetos("Diamante",200),Objetos("Poção Mágica",50),Objetos("Armadilha",-50),Objetos("Monstro",-100),Objetos("Nada",0)]

def jogo(pontos,conteudoCaixa):
  input("prima ENTER para abrir a primeira caixa")
  pontos = choice(conteudoCaixa).abrirCaixa(pontos)
  input("Prima ENTER para continuar\n")
  while True:
        opcao = input("Quer abrir outra ou sair? (A/S) --> ").lower().strip()
        if opcao != "s" and opcao != "a":
          print("Precisa ser s ou a")
          continue
        break
  while opcao != "s":
    pontos = choice(conteudoCaixa).abrirCaixa(pontos)
    while True:
      opcao = input("Quer abrir outra ou sair? (A/S) --> ").lower().strip()
      if opcao != "s" and opcao != "a":
        print("Precisa ser s ou a")
        continue
      break
  return pontos
def main():
  conteudoCaixa = inicializarObjetos()
  pontos = 0
  pontos = jogo(pontos,conteudoCaixa)
  print(f"Acabaste o jogo com {pontos} pontos")
if __name__ == "__main__":
    main()