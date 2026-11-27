import tkinter as tk
import math

# Настройки программы
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 550

ANGLE_DEG = 20          # Угол наклона плоскости
RADIUS = 28             # Радиус цилиндра
INITIAL_DISTANCE = 0    # Начальное положение цилиндра вдоль плоскости

G = 500                 # Ускорение свободного падения (масштаб)
FRAME_DELAY = 16        # Задержка между кадрами в миллисекундах

class RollingCylinder:
    def __init__(self, root):
        self.root = root
        self.root.title("Скатывание цилиндра")
        self.root.geometry("800x620")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            root,
            width=WINDOW_WIDTH,
            height=WINDOW_HEIGHT,
            bg="white"
        )
        self.canvas.pack()

        self.info = tk.Label(
            root,
            text="Пробел — пауза | R — перезапуск | Esc — выход",
            font=("Arial", 12)
        )
        self.info.pack(pady=12)

        # Угол наклона в радианах
        self.angle = math.radians(ANGLE_DEG)

        # Координаты наклонной плоскости
        self.start_x = 50
        self.start_y = 200
        self.end_x = 560
        self.end_y = self.start_y + (
            self.end_x - self.start_x
        ) * math.tan(self.angle)

        # Длина наклонной плоскости
        self.plane_length = math.sqrt(
            (self.end_x - self.start_x) ** 2
            + (self.end_y - self.start_y) ** 2
        )

        # Ускорение цилиндра при качении без проскальзывания
        self.acceleration = (2 / 3) * G * math.sin(self.angle)

        # Состояние анимации
        self.distance = INITIAL_DISTANCE
        self.speed = 0
        self.paused = False
        self.finished = False

        self.root.bind("<space>", self.toggle_pause)
        self.root.bind("<KeyPress-r>", self.restart)
        self.root.bind("<KeyPress-R>", self.restart)
        self.root.bind("<Escape>", lambda event: self.root.destroy())

        self.draw_scene()
        self.root.after(500, self.animate)

    def draw_scene(self):
        self.canvas.delete("all")

        # Горизонтальная поверхность
        self.canvas.create_line(
            self.end_x, self.end_y,
            780, self.end_y,
            fill="black",
            width=4
        )

        # Наклонная плоскость
        self.canvas.create_line(
            self.start_x, self.start_y,
            self.end_x, self.end_y,
            fill="black",
            width=4
        )

        # Подпись угла
        self.canvas.create_text(
            600, 35,
            text=f"Угол наклона: {ANGLE_DEG}°",
            font=("Arial", 12)
        )

        # Положение цилиндра на плоскости
        contact_x = self.start_x + (
            self.distance * math.cos(self.angle)
        )
        contact_y = self.start_y + (
            self.distance * math.sin(self.angle)
        )

        # Центр цилиндра находится над плоскостью
        center_x = contact_x + RADIUS * math.sin(self.angle)
        center_y = contact_y - RADIUS * math.cos(self.angle)

        # Рисуем цилиндр
        self.canvas.create_oval(
            center_x - RADIUS,
            center_y - RADIUS,
            center_x + RADIUS,
            center_y + RADIUS,
            fill="#78B7E5",
            outline="#2457A6",
            width=3
        )

        # Линия внутри цилиндра показывает вращение
        rotation = self.distance / RADIUS

        marker_x = center_x + RADIUS * math.cos(rotation)
        marker_y = center_y + RADIUS * math.sin(rotation)

        self.canvas.create_line(
            center_x, center_y,
            marker_x, marker_y,
            fill="#173B70",
            width=3
        )

        # Центр цилиндра
        self.canvas.create_oval(
            center_x - 3, center_y - 3,
            center_x + 3, center_y + 3,
            fill="#173B70"
        )

        self.info.config(
            text=(
                f"Скорость: {self.speed:.1f} | "
                f"Путь: {self.distance:.1f} | "
                "Пробел — пауза | R — перезапуск | Esc — выход"
            )
        )

    def animate(self):
        if not self.finished and not self.paused:
            dt = FRAME_DELAY / 1000

            self.speed += self.acceleration * dt
            self.distance += self.speed * dt

            if self.distance >= self.plane_length:
                self.distance = self.plane_length
                self.finished = True

            self.draw_scene()

        self.root.after(FRAME_DELAY, self.animate)

    def toggle_pause(self, event=None):
        if not self.finished:
            self.paused = not self.paused

    def restart(self, event=None):
        self.distance = INITIAL_DISTANCE
        self.speed = 0
        self.paused = False
        self.finished = False
        self.draw_scene()

if __name__ == "__main__":
    root = tk.Tk()
    app = RollingCylinder(root)
    root.mainloop()