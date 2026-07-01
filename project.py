import sys
import json


def main():
    if len(sys.argv) != 3:
        print("Użycie:")
        print("python project.py <plik_wejściowy> <plik_wyjściowy>")
        return

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    print("Plik wejściowy:", input_file)
    print("Plik wyjściowy:", output_file)

    try:
        with open(input_file, "r", encoding="utf-8") as file:
            data = json.load(file)

        print("\nPlik został poprawnie odczytany.")
        print(data)

    except FileNotFoundError:
        print("Błąd: Nie znaleziono pliku.")

    except json.JSONDecodeError:
        print("Błąd: Niepoprawny format JSON.")


if __name__ == "__main__":
    main()