import random

# -------------------------------------------------------------------
# Datos predefinidos para generar figuritas realistas
# -------------------------------------------------------------------
NOMBRES = [
    "Lionel Messi", "Cristiano Ronaldo", "Kylian Mbappé", "Erling Haaland",
    "Neymar Jr", "Robert Lewandowski", "Kevin De Bruyne", "Mohamed Salah",
    "Karim Benzema", "Luka Modric", "Sergio Ramos", "Virgil van Dijk",
    "Manuel Neuer", "Thibaut Courtois", "Joshua Kimmich", "Pedri",
    "Gavi", "Vinicius Jr", "Jude Bellingham", "Harry Kane"
]

EQUIPOS = [
    "FC Barcelona", "Real Madrid", "Paris Saint-Germain", "Manchester City",
    "Liverpool FC", "Bayern Munich", "Juventus", "Chelsea FC",
    "AC Milan", "Inter de Milán", "Borussia Dortmund", "Atlético de Madrid",
    "Manchester United", "Arsenal FC", "Tottenham Hotspur"
]

TOTAL_FIGURITAS = 100  # Número total de figuras distintas en el álbum

class Figurita:
    """Representa una figurita del álbum."""
    def __init__(self, id: int, jugador: str, equipo: str):
        self.id = id
        self.jugador = jugador
        self.equipo = equipo

    def __str__(self):
        return f"ID {self.id:3d} | {self.jugador:20s} | {self.equipo}"

    def __repr__(self):
        return self.__str__()

class Sobre:
    """Contiene 5 figuritas aleatorias."""
    def __init__(self):
        self.contenido = []
        self.generar_figuritas()

    def generar_figuritas(self):
        """Genera 5 figuritas con ID aleatorio entre 1 y TOTAL_FIGURITAS,
        y nombre/equipo tomados al azar de las listas predefinidas."""
        for _ in range(5):
            id_fig = random.randint(1, TOTAL_FIGURITAS)
            jugador = random.choice(NOMBRES)
            equipo = random.choice(EQUIPOS)
            nueva_fig = Figurita(id_fig, jugador, equipo)
            self.contenido.append(nueva_fig)

    def __str__(self):
        return "\n".join(str(f) for f in self.contenido)

class Album:
    """Gestiona el álbum de figuritas de un propietario."""
    def __init__(self, propietario: str):
        self.propietario = propietario
        self.figuritas_pegadas = []   # lista de objetos Figurita (sin duplicados)

    def pegar_figurita(self, fig: Figurita) -> bool:
        """
        Intenta pegar una figurita en el álbum.
        Retorna True si se pegó exitosamente, False si ya existe (duplicado).
        """
        # Verificar si ya existe una figurita con el mismo ID
        for f in self.figuritas_pegadas:
            if f.id == fig.id:
                return False
        self.figuritas_pegadas.append(fig)
        return True

    def contar_faltantes(self) -> int:
        """Retorna cuántas figuritas faltan para completar el álbum."""
        return TOTAL_FIGURITAS - len(self.figuritas_pegadas)

    def mostrar_album(self):
        """Muestra las figuritas pegadas hasta el momento."""
        if not self.figuritas_pegadas:
            print("El álbum está vacío. ¡Pega algunas figuritas!")
            return
        # Ordenar por ID para mejor visualización
        pegadas_ordenadas = sorted(self.figuritas_pegadas, key=lambda f: f.id)
        print(f"Álbum de {self.propietario} ({len(self.figuritas_pegadas)}/{TOTAL_FIGURITAS})")
        for f in pegadas_ordenadas:
            print(f"   {f}")
        faltan = self.contar_faltantes()
        print(f"\nFaltan {faltan} figurita(s) para completar el álbum "
              f"({100 * (TOTAL_FIGURITAS - faltan) // TOTAL_FIGURITAS}% completado).")
