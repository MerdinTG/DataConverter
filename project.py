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
        # Odczyt pliku JSON
        with open(input_file, "r", encoding="utf-8") as file:
            data = json.load(file)

        print("\nPlik został poprawnie odczytany.")

        # Zapis danych do nowego pliku JSON
        with open(output_file, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        print(f"Dane zostały zapisane do pliku: {output_file}")

    except FileNotFoundError:
        print("Błąd: Nie znaleziono pliku.")

    except json.JSONDecodeError:
        print("Błąd: Niepoprawny format JSON.")

    except Exception as e:
        print(f"Wystąpił nieoczekiwany błąd: {e}")


if __name__ == "__main__":
    main()