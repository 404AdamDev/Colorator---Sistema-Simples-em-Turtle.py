import time
import turtle

def MainMenu():
    print("<---------/ Colorator /----------->")
    print("Bem vindo ao Colorator, o melhor sistema de desenhos com o Turtle!\nAgora, escolha uma das opções de desenho que você quer que o sistema faça. ")
    print("\n<---------/ Opções /----------->")
    print("1 - Quadrado\n2 - Triângulo Equilatero\n3 - Círculo\n4 - Hexágono")

class Forma:
    def __init__(self, cor, tamanho, velocidade):
        self.color = cor
        self.tamanho = tamanho
        self.velocidade = velocidade
        self.turtle = turtle.Turtle()
        self.turtle.color(cor)
        self.turtle.speed(velocidade)
        
    def limpar_tela(self):
        turtle.Screen().clear()
        self.turtle = turtle.Turtle()
        self.turtle.color(self.color)
        self.turtle.speed(self.velocidade)

    def desenhar(self):
        pass

class Quadrado(Forma):
    def desenhar(self):
        self.limpar_tela()
        self.turtle.penup()
        self.turtle.goto(-50, -50)
        self.turtle.pendown()
        for _ in range(4):
            self.turtle.forward(self.tamanho)
            self.turtle.left(90)

class TrianguloEquilatero(Forma):
    def desenhar(self):
        self.limpar_tela()
        self.turtle.penup()
        self.turtle.goto(-50, -50)
        self.turtle.pendown()
        for _ in range(3):
            self.turtle.forward(self.tamanho)
            self.turtle.left(120)

class Circulo(Forma):
    def desenhar(self):
        self.limpar_tela()
        self.turtle.penup()
        self.turtle.goto(0, -self.tamanho)
        self.turtle.pendown()
        self.turtle.circle(self.tamanho)

class Hexagono(Forma):
    def desenhar(self):
        self.limpar_tela()
        self.turtle.penup()
        self.turtle.goto(-50, -50)
        self.turtle.pendown()
        for _ in range(6):
            self.turtle.forward(self.tamanho)
            self.turtle.left(60)

while True:
    MainMenu()
    opcao = int(input("Sua escolha: "))
    cor = input("\nEscolha a cor do seu desenho (em inglês): ")
    tamanho = float(input("Escolha também o tamanho do seu desenho (número): "))
    velocidade = float(input("Escolha a velocidade em que seu desenho é realizado (número): "))

    if opcao == 1:
        forma = Quadrado(cor, tamanho, velocidade)
    elif opcao == 2:
        forma = TrianguloEquilatero(cor, tamanho, velocidade)
    elif opcao == 3:
        forma = Circulo(cor, tamanho, velocidade)
    elif opcao == 4:
        forma = Hexagono(cor, tamanho, velocidade)
    else:
        print("Opção inválida!")
        continue

    print("\nDesenhando a forma solicitada...")
    forma.desenhar()
    print("Forma desenhada com sucesso!\n")
    time.sleep(1)

turtle.done()
