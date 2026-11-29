def main():
    scores = {}

    try:
        with open("scores.txt", "r") as file:
            for line in file:
                name, points = line.strip().split(",")

                try:
                    scores[name] = int(points)
                except ValueError:
                    continue

    except FileNotFoundError:
        print("File not found.")
        return

    print(scores["Karim"])
    print(len(scores))

    scores["Maya"] = 88
    del scores["Nour"]

    with open("scores.txt", "w") as file:
        for name in scores:
            file.write(name + "," + str(scores[name]) + "\n")

    with open("pass.txt", "w") as file:
        for name in scores:
            if scores[name] >= 60:
                file.write(name + "\n")


main()