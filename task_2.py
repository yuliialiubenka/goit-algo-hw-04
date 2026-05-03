"""Draw a Koch snowflake fractal with a user-defined recursion depth."""

import argparse
from dataclasses import dataclass
from turtle import Screen, Turtle, Terminator
from tkinter import TclError

DEFAULT_RECURSION_LEVEL = 3
DEFAULT_LENGTH = 300.0
DEFAULT_TITLE = "Koch Snowflake"
DEFAULT_SPEED = 0
TURN_ANGLE = 60
EXTERIOR_ANGLE = 120
WINDOW_SIZE = 800


@dataclass(frozen=True)
class SnowflakeConfig:
    """Configuration for the Koch snowflake drawing."""

    level: int
    length: float = DEFAULT_LENGTH


def parse_positive_int(value: str) -> int:
    """Convert a command-line value to a non-negative integer."""

    try:
        parsed_value = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("Level must be an integer.") from error

    if parsed_value < 0:
        raise argparse.ArgumentTypeError("Level must be zero or positive.")

    return parsed_value


def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments for the recursion level."""

    parser = argparse.ArgumentParser(
        description="Draw a Koch snowflake using recursive turtle graphics."
    )
    parser.add_argument(
        "level",
        type=parse_positive_int,
        nargs="?",
        default=DEFAULT_RECURSION_LEVEL,
        help="Recursion level for the fractal. Defaults to 3.",
    )
    return parser.parse_args()


def draw_koch_segment(turtle: Turtle, length: float, level: int) -> None:
    """Draw one recursive Koch curve segment."""

    if level < 0:
        raise ValueError("Recursion level cannot be negative.")

    if level == 0:
        turtle.forward(length)
        return

    segment_length = length / 3
    draw_koch_segment(turtle, segment_length, level - 1)
    turtle.left(TURN_ANGLE)
    draw_koch_segment(turtle, segment_length, level - 1)
    turtle.right(EXTERIOR_ANGLE)
    draw_koch_segment(turtle, segment_length, level - 1)
    turtle.left(TURN_ANGLE)
    draw_koch_segment(turtle, segment_length, level - 1)


def draw_koch_snowflake(turtle: Turtle, config: SnowflakeConfig) -> None:
    """Draw the three sides of the Koch snowflake."""

    for _ in range(3):
        draw_koch_segment(turtle, config.length, config.level)
        turtle.right(EXTERIOR_ANGLE)


def build_screen() -> Screen:
    """Create and configure the turtle screen."""

    screen = Screen()
    screen.setup(WINDOW_SIZE, WINDOW_SIZE)
    screen.title(DEFAULT_TITLE)
    return screen


def main() -> None:
    """Render the fractal snowflake using turtle graphics."""

    arguments = parse_arguments()

    screen = build_screen()
    snowflake_turtle = Turtle(visible=False)
    snowflake_turtle.speed(DEFAULT_SPEED)
    snowflake_turtle.penup()
    snowflake_turtle.goto(-DEFAULT_LENGTH / 2, DEFAULT_LENGTH / 4)
    snowflake_turtle.pendown()

    try:
        draw_koch_snowflake(
            snowflake_turtle,
            SnowflakeConfig(level=arguments.level),
        )
        # Wait for user click if drawing finished normally.
        screen.exitonclick()
    except (TclError, Terminator):
        # Occurs when the user closes the window or turtle is terminated.
        print("Window closed during drawing.")
    except KeyboardInterrupt:
        print("Interrupted by user.")
    finally:
        try:
            screen.bye()
        except (TclError, Terminator):
            pass


if __name__ == "__main__":
    main()
