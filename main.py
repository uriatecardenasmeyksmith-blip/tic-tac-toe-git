import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, root):
        # Configuración de la ventana
        self.root = root
        self.root.title("Tic Tac Toe - Práctica Git")

        # Turno inicial
        self.turno = "X"

        # Representación interna del tablero (9 espacios)
        self.tablero = [""] * 9

        # Lista para guardar los botones
        self.botones = []

        # Crear interfaz
        self.crear_interfaz()

    def crear_interfaz(self):
        # Crear los 9 botones del tablero
        for i in range(9):
            boton = tk.Button(
                self.root,
                text="",
                font=('Helvetica', 24, 'bold'),   # 👈 DISEÑO AGREGADO
                width=5,
                height=2,
                bg="#222",                        # 👈 Fondo oscuro
                fg="white",                       # 👈 Texto blanco
                activebackground="#555",          # 👈 Color al hacer clic
                command=lambda i=i: self.marcar_casilla(i)
            )
            boton.grid(row=i//3, column=i%3)
            self.botones.append(boton)

        # Botón de reinicio
        boton_reset = tk.Button(
            self.root,
            text="Reiniciar",
            font=('Helvetica', 14),
            bg="#444",
            fg="white",
            command=self.reiniciar_juego
        )
        boton_reset.grid(row=3, column=0, columnspan=3, sticky="nsew")

    def marcar_casilla(self, i):
        # Solo marcar si la casilla está vacía
        if self.tablero[i] == "":
            self.tablero[i] = self.turno
            self.botones[i].config(text=self.turno)

            # Verificar ganador
            if self.verificar_ganador():
                messagebox.showinfo("Ganador", f"¡El jugador {self.turno} gana!")
                self.deshabilitar_tablero()
                return

            # Verificar empate
            if "" not in self.tablero:
                messagebox.showinfo("Empate", "¡Es un empate!")
                return

            # Cambiar turno
            self.turno = "O" if self.turno == "X" else "X"

    def verificar_ganador(self):
        # Combinaciones ganadoras posibles
        combinaciones = [
            (0,1,2),(3,4,5),(6,7,8),  # Filas
            (0,3,6),(1,4,7),(2,5,8),  # Columnas
            (0,4,8),(2,4,6)           # Diagonales
        ]

        for a, b, c in combinaciones:
            if self.tablero[a] == self.tablero[b] == self.tablero[c] != "":
                return True
        return False

    def deshabilitar_tablero(self):
        # Bloquea los botones cuando alguien gana
        for boton in self.botones:
            boton.config(state="disabled")

    def reiniciar_juego(self):
        # Reinicia tablero y turno
        self.tablero = [""] * 9
        self.turno = "X"

        # Limpia botones y los habilita
        for boton in self.botones:
            boton.config(text="", state="normal")


# Ejecutar programa
if __name__ == "__main__":
    root = tk.Tk()
    juego = TicTacToe(root)
    root.mainloop()