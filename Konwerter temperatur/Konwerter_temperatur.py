w = input("C albo F? ")

t = float(input("Temperatura: "))

if w == "C" or w == "c":
    f = t * 1.8 + 32
    print(t, "C =", f, "F")
elif w == "F" or w == "f":
    c = (t - 32) / 1.8
    print(t, "F =", c, "C")
else:
    print("Zly wybor")