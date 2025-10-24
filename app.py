import random, string, time
from rich.console import Console  
from rich.table import Table     
from rich.prompt import Prompt, IntPrompt  
from rich.panel import Panel     
 
console = Console()

def menu():
    table = Table(title="Canivete Suíço", title_justify="center")
    console.print(table)
    table.add_column("Opção", justify="center", style="cyan")
    table.add_column("Utilidade", style="magenta")
    table.add_row("1", "🔐 Gerador de Senha Segura")
    table.add_row("2", "🧠 Contador de Palavras")
    table.add_row("0", "Sair")
    
    console.print(table)
    
def gerar_senha():
    print("Gerador de Senha Segura")
    
def contar_palavras():
    print("Contador de Palavras")
         
        
def main():
    menu()
    escolha = Prompt.ask("Escolha uma opção", choices=["0", "1", "2"])
    if escolha == "1":
        gerar_senha()
    elif escolha == "2":
        contar_palavras()
    elif escolha == "0":
        console.print(Panel("Saindo do programa...", style="bold red"))
        time.sleep(1)
        return

main()