# JElP
# Jonathan Emanuel López Pernillo
from rich.console import Console
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("J E L P")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
titulo = pyfiglet.figlet_format("P e r n i l l o")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print(Fore.CYAN + "")
console = Console()
console.print("🐳 [bold cyan]Nombre:[/bold cyan] Jonathan Emanuel")
console.print("🐢 [green]Edad:[/green] 17")
console.print("🦈 [bold]Proceso completado[/bold]")
# Fundamentos de POO en Python
# se crea una clase llamada Cuenta bancaria
class CuentaBancaria:
    # Constructor de la clase
    def __init__(self, saldo):
        # atributo privado
        #el usuario no debo modificarlo directamonte
        self._saldo = saldo
    # metodo publico para depositar dinero
    def depositar(self, cantidad):
        # proceso interno oculto al usuarieo
        self._saldo += cantidad
        print("Deposito realizado correctamente")
    # metodo publico para consultar saldo
    def consultar_saldo(self):
        # Devuelve el saldo actual
        return self._saldo
# Crear objeto
cuenta = CuentaBancaria(1000)

# Depositar dinero
cuenta.depositar(500)

# Consultar saldo
print("Saldo actual:", cuenta.consultar_saldo())