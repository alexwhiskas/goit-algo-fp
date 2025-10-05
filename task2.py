import turtle
import math

def draw_pythagoras_tree(t, branch_length, level):
    """Рекурсивне малювання фракталу 'дерево Піфагора'."""
    if level == 0:
        return

    # малюємо головну гілку
    t.forward(branch_length)

    # зберігаємо поточну позицію і напрямок
    position = t.position()
    heading = t.heading()

    # розраховуємо нову довжину гілки
    new_length = branch_length * math.sqrt(2) / 2

    # ліва гілка
    t.left(45)
    draw_pythagoras_tree(t, new_length, level - 1)

    # пвертаємось до попередньої позиціі та напрямку
    t.penup()
    t.setposition(position)
    t.setheading(heading)
    t.pendown()

    # права гілка
    t.right(45)
    draw_pythagoras_tree(t, new_length, level - 1)

    # повертаємось у початкову точку гілки
    t.penup()
    t.setposition(position)
    t.setheading(heading)
    t.pendown()

    # малюємо вниз, щоб не залишати зайвих ліній
    t.backward(branch_length)


def main():
    screen = turtle.Screen()
    screen.title("🌳 Дерево Піфагора (фрактал)")
    screen.setup(width=800, height=700)
    screen.bgcolor("white")

    level = int(screen.numinput("Рівень рекурсії", "Введіть рівень (1-10):", default=8, minval=1, maxval=10))

    t = turtle.Turtle()
    t.color("brown")
    t.speed(0)
    t.hideturtle()
    t.left(90)
    t.penup()
    t.setpos(0, -250)
    t.pendown()

    # ⚡️ прискорення
    screen.tracer(0, 0)

    draw_pythagoras_tree(t, 100, level)

    # показати готовий результат одразу
    screen.update()
    screen.mainloop()


if __name__ == "__main__":
    main()