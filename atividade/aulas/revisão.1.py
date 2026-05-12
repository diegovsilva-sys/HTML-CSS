import os
from dataclasses import dataclass

os.system("cls")

@dataclass
class Cliente:
    nome: str
    idade: int
    peso: str

print("Solicitando dados ")
cliente = Cliente(
    nome = input("Digite seu nome: "),
    idade = input("Digite sua idade: "),
    peso = input("Digite seu peso: " ))

print("\n Exibindo dados ")
print(f"Nome: {cliente.nome}")
print(f"Idade: {cliente.idade}")
print(f"Peso: {cliente.peso} kg")