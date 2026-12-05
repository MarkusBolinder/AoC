from collections import deque


data = open(0).read().strip()

buttons = []
for button in data.split(" "):
    button = button.strip("[]")
    if button == "oct":
        buttons.append(("octal",))
    elif button == "bksp":
        buttons.append(("backspace",))
    elif button[0] == "*":
        buttons.append(("multiply", int(button[1:])))
    elif button[0] == "/":
        buttons.append(("divide", int(button[1:])))
    elif "->" in button:
        a, b = button.split("->")
        buttons.append(("transform", a, b))
    else:
        assert len(button) == 1
        buttons.append(("add", button))


def apply(button, number):
    op = button[0]
    if op == "octal":
        return oct(int(number)).split("o")[-1]
    elif op == "backspace":
        if len(number) == 1:
            return "0"
        return number[:-1]
    elif op == "multiply":
        return str(int(number) * button[1])
    elif op == "divide":
        return str(int(number) // button[1])
    elif op == "transform":
        return number.replace(button[1], button[2])
    elif op == "add":
        if number[0] == "0":
            return number[1:] + button[1]
        return number + button[1]
    assert False, (button, number)


seen = set()
q = deque([("0", 0)])
while q:
    number, presses = q.popleft()
    seen.add(number)
    if presses >= 3:
        continue
    for button in buttons:
        new = apply(button, number)
        if new in seen:
            continue
        q.append((new, presses + 1))
p1 = sum(int(n) for n in seen)

seen = set()
q = deque(["0"])
while q:
    number = q.popleft()
    if int(number) >= 10000:
        continue
    seen.add(number)
    for button in buttons:
        new = apply(button, number)
        if new in seen:
            continue
        q.append(new)
p2 = sum(int(n) for n in seen)

print("p1 =", p1)
print("p2 =", p2)