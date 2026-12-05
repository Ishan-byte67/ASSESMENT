import turtle


def get_valid_input(prompt, cast_type, default, min_val=None):
    while True:
        user_val = input(prompt).strip()
        if not user_val:
            return default
        try:
            val = cast_type(user_val)
            if min_val is not None and val < min_val:
                print(f"Please enter a value of at least {min_val}.")
                continue
            return val
        except ValueError:
            print(f"Invalid input. Please enter a valid {cast_type.__name__}.")


def draw_loop_art(sides, angle, iterations, step_growth):
    screen = turtle.Screen()
    screen.bgcolor("#111111")
    screen.title("Custom Loop Art Designer")
    screen.tracer(0)

    pen = turtle.Turtle()
    pen.hideturtle()
    pen.width(1.5)

    palette = ["#FF595E", "#FFCA3A", "#8AC926", "#1982C4", "#6A4C93"]

    for i in range(iterations):
        pen.pencolor(palette[i % len(palette)])
        for _ in range(sides):
            pen.forward(i * step_growth)
            pen.right(360 / sides)
        pen.right(angle)

    screen.update()
    print("Done! Click the drawing window to close.")
    screen.exitonclick()


if __name__ == "__main__":
    print("--- Python Loop Art Designer (Press Enter for defaults) ---")
    sides = get_valid_input("Polygon sides [default 4]: ", int, 4, min_val=3)
    angle = get_valid_input("Rotation offset angle [default 89]: ", float, 89.0)
    iterations = get_valid_input(
        "Number of loops [default 150]: ", int, 150, min_val=1
    )
    growth = get_valid_input(
        "Size growth per step [default 1.5]: ", float, 1.5, min_val=0.1
    )

    draw_loop_art(sides, angle, iterations, growth)