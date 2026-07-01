import sys
import json
import yaml
import xml.etree.ElementTree as ET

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
        # Odczyt pliku
        with open(input_file, "r", encoding="utf-8") as file:

            if input_file.endswith(".json"):
                data = json.load(file)

            elif input_file.endswith(".yaml") or input_file.endswith(".yml"):
                data = yaml.safe_load(file)

            else:
                print("Błąd: Nieobsługiwany format pliku wejściowego.")
                return

        print("\nPlik został poprawnie odczytany.")

        # Zapis pliku
        with open(output_file, "w", encoding="utf-8") as file:

            if output_file.endswith(".json"):
                json.dump(data, file, indent=4, ensure_ascii=False)

            elif output_file.endswith(".yaml") or output_file.endswith(".yml"):
                yaml.dump(data, file, allow_unicode=True)

            else:
                print("Błąd: Nieobsługiwany format pliku wyjściowego.")
                return

        print(f"Dane zostały zapisane do pliku: {output_file}")

    except FileNotFoundError:
        print("Błąd: Nie znaleziono pliku.")

    except json.JSONDecodeError:
        print("Błąd: Niepoprawny format JSON.")

    except yaml.YAMLError:
        print("Błąd: Niepoprawny format YAML.")

    except Exception as e:
        print(f"Wystąpił nieoczekiwany błąd: {e}")


if __name__ == "__main__":
    main()