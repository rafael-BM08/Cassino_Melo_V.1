import random

class BancoJogador:
    def __init__(self, saldo=500):
        self.saldo = saldo

    def ver_saldo(self):
        print(f"Seu saldo atual é: R${self.saldo:.2f}\n")

    def apostar(self, valor):

        if valor <= 0:
            print("Aposta inválida.\n")
            return False
        if valor > self.saldo:
            print("saldo baixo\n")
            return False
        
        self.saldo -= valor
        return True

    def ganhar(self, valor):
        self.saldo += valor
        




class JogoDados():
    def __init__(self, banco: BancoJogador):
        self.banco = banco

    def jogar(self):
        self.banco.ver_saldo()

        while True:

            while True:
                try:
                    valor = float(input("qual valor da aposta?\n"))
                    if not self.banco.apostar(valor):
                        continue

                    numero_escolhido = int(input("qual numero de 1 a 6?\n"))
                    if numero_escolhido < 1 or numero_escolhido > 6:
                        print("Escolha um número entre 1 e 6.")
                        self.banco.ganhar(valor)
                        continue
                    break
                except ValueError:
                    print("Somente numeros!!")

            numero_sorteado = random.randint(1, 6)
            print(f"numero sorteado: {numero_sorteado}\n")

            if numero_escolhido == numero_sorteado:
                premio = valor * 5
                self.banco.ganhar(premio)
                print(f"você ganhou R${premio:.2f}\n")
            else:
                print("Você Perdeu\n")

            self.banco.ver_saldo()

            sair = input("Deseja continuar jogando? (s) sim e (n) não\n")
            if sair.lower() == "n":
                break


class CacaNique():
    def __init__(self, banco: BancoJogador):
        self.banco = banco
        self.simbolos = ["🍒", "🍋",  "⭐" ,"💎" , " 7️⃣"]

    def Cacanique(self):
        self.banco.ver_saldo()

        
        print("=== Bem vindo ao Caça Nique ===\n")
        print(f"esses são os simbolos do Caça Nique: {self.simbolos}\n")

        while True:

            try:
                valor = float(input("qual valor da aposta?\n"))
                if not self.banco.apostar(valor):
                    continue

                simbolo_escolhidos = random.choices(self.simbolos, k=3)
                print(f"[ {" | ".join(simbolo_escolhidos)} ]")

                repetidos = len(set(simbolo_escolhidos))

                if repetidos == 1:
                    print("💎 JACKPOT! Os 3 são iguais!\n")
                    self.banco.ganhar(valor * 10)
                    
                elif repetidos == 2:
                    print("✨ BOA! Você acertou 2 símbolos!\n")
                    self.banco.ganhar(valor * 2)
                else:
                    print("❌ Não foi dessa vez. Tente de novo!\n")
                
                self.banco.ver_saldo()

                sair = input("Deseja continuar jogando? (s) sim e (n) não\n")
                if sair.lower() == "n":
                    break 

            except ValueError:
                print("Somente numeros!!\n")

        
class BlackJack():
    def __init__(self, banco: BancoJogador):
        self.banco = banco

    def black(self):
        print("=== Bem vindo ao BlackJack ===\n")

        while True:
            self.baralho = [2,3,4,5,6,7,8,9,10,10,10,10,11] * 4
            valor = 0

            while True:
                try:
                    valor = float(input("qual valor da aposta?\n"))
                    if not self.banco.apostar(valor):
                        continue
                    break
                except ValueError:
                    print("Somente numeros!!\n")

            random.shuffle(self.baralho)

            mao_jogador = []
            mao_bot = []

            mao_jogador.append(self.baralho.pop(0))
            mao_bot.append(self.baralho.pop(0))
            mao_jogador.append(self.baralho.pop(0))
            mao_bot.append(self.baralho.pop(0))

            print(f"suas cartas: {mao_jogador} -> {self.calcular(mao_jogador)} pontos\n")
            print(f"cartas Bot: [{mao_bot[0]}, ?]\n")

            estourou = False  # ✅ nome consistente

            while True:
                op = input("pedir carta (c) ou parar (p)? \n")

                if op == "c":
                    mao_jogador.append(self.baralho.pop(0))
                    print(f"Suas cartas: {mao_jogador} → {self.calcular(mao_jogador)} pontos")

                    if self.calcular(mao_jogador) > 21:
                        print("Estourou! Perdeu\n")
                        self.banco.ver_saldo()
                        estourou = True  # ✅ mesmo nome
                        break

                elif op == "p":
                    break

            if estourou:  # ✅ mesmo nome
                sair = input("Deseja continuar jogando? (s) sim e (n) não\n")
                if sair.lower() == "n":
                    break
                continue

            print(f"\nCartas do Bot: {mao_bot} → {self.calcular(mao_bot)} pontos")

            while self.calcular(mao_bot) < 15:
                mao_bot.append(self.baralho.pop(0))
                print(f"bot pegou carta: {mao_bot}\n")

            pontos_jogador = self.calcular(mao_jogador)
            pontos_bot = self.calcular(mao_bot)

            print(f"Você: {pontos_jogador} | Bot: {pontos_bot}\n")

            if pontos_bot > 21:
                print("Bot estourou! Você ganhou\n")
                self.banco.ganhar(valor * 7)
            elif pontos_jogador > pontos_bot:
                print("Você ganhou!\n")
                self.banco.ganhar(valor * 5)
            elif pontos_bot > pontos_jogador:
                print("Bot ganhou!\n")
            else:
                print("Empate!\n")

            self.banco.ver_saldo()

            sair = input("Deseja continuar jogando? (s) sim e (n) não\n")
            if sair.lower() == "n":
                break

    def calcular(self, mao):
        total = sum(mao)

        while total > 21 and 11 in mao:
            mao.remove(11)
            mao.append(1)
            total = sum(mao)

        return total

class Menu():
    def __init__(self, banco: BancoJogador):
        self.banco = banco

    def iniciar(self):

        while True:
            print()
            print(" === CASSINO DO BORGES === \n")

            self.banco.ver_saldo()

            print("Opções de jogos:\n\n 1 - Dado \n 2 - Caça-Níquel \n 3 - Blackjack \n 0 - Sair")

            escolha = input("Escolha e Seja feliz: \n")

            if escolha == "1":
                jogo = JogoDados(self.banco)
                jogo.jogar()
            elif escolha == "2":
                jogo2 = CacaNique(self.banco)
                jogo2.Cacanique()
            elif escolha == "3":
                jogo3 = BlackJack(self.banco)
                jogo3.black()
            elif escolha == "0":
                print("\nVolte sempre para forrar sua banca")
                break
            

            if self.banco.saldo == 0:
                print("seu saldo acabou !!")
                exit()


banco = BancoJogador()
menu = Menu(banco)
menu.iniciar()



