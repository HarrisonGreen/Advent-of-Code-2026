buttons = []

with open("Data/day-5.txt", "r") as f:
    for line in f:
        line = line.strip().split(" ")

        for item in line:
            item = item[1:len(item) - 1]

            if item in ["oct", "bksp"]:
                buttons.append((item,))
            elif item.startswith("*"):
                buttons.append(("mul", int(item[1:])))
            elif item.startswith("/"):
                buttons.append(("div", int(item[1:])))
            elif "->" in item:
                item = item.split("->")
                buttons.append(("rep", int(item[0]), int(item[1])))
            else:
                buttons.append(("app", int(item)))

def reachable_numbers(start, buttons):
    end = set()

    for num in start:
        for button in buttons:
            if button[0] == "app":
                end.add(10 * num + button[1])
            elif button[0] == "mul":
                end.add(button[1] * num)
            elif button[0] == "div":
                end.add(num // button[1])
            elif button[0] == "rep":
                tmp = ""
                for i in range(len(str(num))):
                    if str(num)[i] == str(button[1]):
                        tmp += str(button[2])
                    else:
                        tmp += str(num)[i]
                    end.add(int(tmp))
            elif button[0] == "bksp":
                end.add(num // 10)
            elif button[0] == "oct":
                end.add(int(oct(num)[2:]))
    
    return end.union(start)

numbers = {0}
for i in range(3):
    numbers = reachable_numbers(numbers, buttons)

print(f"Part one: {sum(numbers)}")

previous = 0
while len(numbers) > previous:
    previous = len(numbers)
    numbers = reachable_numbers(numbers, buttons)
    numbers = {x for x in numbers if x < 10000}

print(f"Part two: {sum(numbers)}")
