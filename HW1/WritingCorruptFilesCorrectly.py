with open("anormal.txt", "r", encoding="utf-8") as f, open("normal.txt", "w", encoding="utf-8") as x:
    lines = f.readlines()

    for line in lines:
        parts = line.split()

        name = parts[0]
        plate = parts[1]
        city = parts[2].replace("$", "")
        age = parts[3]
        fee = parts[4]

        x.write(f"{name} {age} {city} {plate} {fee}$\n")