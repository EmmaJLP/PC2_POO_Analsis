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
# Se crea una clase llamada CuentaBancaria
# eta clase servira como plantilla para crear objetos
# que representen cuentas bancarias
class cuentaBancaria:

    # Constructor de la clase
    # Se ejecuta automáticamente cuando se crea un objeto
    # saldo es un dato que recibirá el objeto
    def __init__(self, saldo):

        # Se crea un atributo privado llamado _saldo.
        # Los dos guiones bajos indican encapsulamiento.
        # El saldo queda protegido dentro del objeto.
        self._saldo = saldo

    # Se crea un metodo llamado mostrar_saldo.
    # Este metodo permitira visualizar el saldo almacenado.
    def mostrar_saldo(self):

        # Muestra el valor del atributo privado _saldo
        print(self._saldo)

