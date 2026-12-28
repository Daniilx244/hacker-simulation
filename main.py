import os
import random
import time
from rich import print

def fast_print(text: str, delay: float, color: str) -> None:
    for letter in text:
        print(f"[{color}]{letter}[/{color}]", flush=True, end="")
        time.sleep(delay)
    print()

def clear_terminal() -> None:
    os.system("cls" if os.name == "nt" else "clear")

def generate_binary_stream(delay: float, color: str, length: int) -> None:
    clear_terminal()
    count = 0
    while length == 0 or count < length:
        binary_line = "".join(random.choices(["0", "1"], k=random.randint(100, 200)))
        fast_print(text=binary_line, delay=delay, color=color)
        time.sleep(delay)
        count += 1

def main() -> None:
    delay = 0.01
    color = "#ffffff"
    length = 0  # 0 is infinity

    while True:
        clear_terminal()
        print(
            f"[red bold]Adjust the settings:[/red bold]\n"
            f"1) delay = {delay}\n"
            f"2) color = [{color}]{color}[/{color}] (HEX or name)\n"
            f"3) length = {length} (0 is infinity)\n"
            "To configure, enter (NUMBER) (VALUE) or START\n"
        )

        user_input = input("Your choice: ").strip().lower()

        if user_input == "start":
            generate_binary_stream(delay, color, length)
            break

        parts = user_input.split()
        if len(parts) != 2:
            print("[red bold]ERROR! Invalid format.[/red bold]")
            time.sleep(1)
            continue

        option, value = parts
        try:
            if option == "1":
                delay = float(value)
            elif option == "2":
                color = value
            elif option == "3":
                length = int(value)
            else:
                raise ValueError("Unknown option")
        except ValueError:
            print("[red bold]ERROR! Invalid value.[/red bold]")
            time.sleep(1)

if __name__ == "__main__":
    main()
