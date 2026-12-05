import os, sys
import time
from numpy import base_repr


class Microwave:
    def __init__(self):
        self.display = 0

    def append(self, digit):
        if self.display == 0:
            self.display = digit
        else:
            self.display *= 10
            self.display += digit

    def multiply(self, factor):
        self.display *= factor

    def divide(self, factor):
        self.display //= factor

    def replace(self, digit1, digit2):
        str_display = str(self.display)
        str_display = str_display.replace(str(digit1), str(digit2))
        self.display = int(str_display)

    def oct(self):
        self.display = int(base_repr(self.display, base=8))

    def remove(self):
        if self.display == 0:
            return
        str_display = str(self.display)
        str_display = str_display[:-1]
        if str_display == "":
            self.display = 0
        else:
            self.display = int(str_display)

    def decode(self, action: str):
        action = action.replace("[", "").replace("]", "")
        before = self.display
        if action == "bksp":
            self.remove()
        elif action == "oct":
            self.oct()
        elif "->" in action:
            digit1, digit2 = action.split("->")
            self.replace(int(digit1), int(digit2))
        elif "*" in action:
            factor = int(action.split("*")[1])
            self.multiply(factor)
        elif "/" in action:
            factor = int(action.split("/")[1])
            self.divide(factor)
        else:
            self.append(int(action))
        if len(str(self.display)) > 4:
            self.display = before

    def set(self, value):
        self.display = value


def main():
    with open(os.path.join(sys.path[0], "input.txt"), "r", encoding="utf-8") as f:
        text = f.read().strip()
        lines = text.split("\n")
    actions = lines[0].split(" ")
    print(count_actions(actions))


def count_actions(actions):
    seen = set()
    queue = [0]
    while queue:
        microwave = Microwave()
        before = queue.pop()
        for action in actions:
            microwave.set(before)
            microwave.decode(action)
            curr = microwave.display
            if curr != before and curr not in seen:
                seen.add(curr)
                queue.append(curr)
    return sum(seen)


if __name__ == "__main__":
    before = time.perf_counter()
    main()
    print(f"Time: {time.perf_counter() - before:.6f}s")
