distances = {
    "Voyager 1": 163,
    "Voyager 2": 136,
    "Pionieer 10": 80,
    "New Horizons": 50,
    "Pioneer 11": 44
}
def main():
    for distance in distances.values():
        print(f"{distance} AU is {convert(distance)} m")

def convert(AU):
    return AU * 149597870700
main()