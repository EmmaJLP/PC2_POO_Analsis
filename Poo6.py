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
# Se crea una clase llamada Persona.
# La clase sirve como plantilla para crear objetos de tipo Persona.
class Persona:
    # Se define el metodo constructor.
    # Este metodo se ejecuta automáticamente al crear un objeto.
    # self representa al objeto actual.
    # nombre y edad son datos que recibira el objeto.
    def __init__(self, nombre, edad):
        # Se crea el atributo nombre dentro del objeto.
        # Se almacena el valor recibido en el parámetro nombre.
        self.nombre = nombre

        # Se crea el atributo edad dentro del objeto.
        # Se almacena el valor recibido en el parámetro edad.
        self.edad = edad
# Se crea un objeto llamado personal utilizando la clase Persona.
# Se envian dos datos al constructor:
# nombre = "Carlos"
# edad = 30

persona1 = Persona("⚡ Carlos", 30)
# Se imprime el valor almacenado en el atributo nombre
# del objeto personal
# El resultado que aparecerá en pantalla será: Carlos
print(persona1.nombre)
