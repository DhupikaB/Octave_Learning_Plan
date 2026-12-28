# Einstein's equation calculator, E = mc^2
def main():
    mass = int(input("m: "))
    speed_of_light = 300000000  # in metres per second, as the problem gives it
    energy = mass * pow(speed_of_light, 2)  # speed of light squared (speed_of_light ** 2)
    print(f"E: {energy}")


main()