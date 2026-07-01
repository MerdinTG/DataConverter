import sys
import json
import yaml
import threading
import xml.etree.ElementTree as ET
import tkinter as tk
from tkinter import messagebox


def convert_file(input_file, output_file):
    try:
        # Odczyt pliku
        with open(input_file, "r", encoding="utf-8") as file:

            if input_file.endswith(".json"):
                data = json.load(file)

            elif input_file.endswith(".yaml") or input_file.endswith(".yml"):
                data = yaml.safe_load(file)

            elif input_file.endswith(".xml"):
                tree = ET.parse(file)
                root = tree.getroot()

                data = {}
                for child in root:
                    data[child.tag] = child.text

            else:
                messagebox.showerror("Błąd", "Nieobsługiwany format pliku wejściowego.")
                return

        # Zapis pliku
        if output_file.endswith(".json"):
            with open(output_file, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

        elif output_file.endswith(".yaml") or output_file.endswith(".yml"):
            with open(output_file, "w", encoding="utf-8") as file:
                yaml.dump(data, file, allow_unicode=True)

        elif output_file.endswith(".xml"):
            root = ET.Element("root")

            for key, value in data.items():
                child = ET.SubElement(root, key)
                child.text = str(value)

            tree = ET.ElementTree(root)
            tree.write(output_file, encoding="utf-8", xml_declaration=True)

        else:
            messagebox.showerror("Błąd", "Nieobsługiwany format pliku wyjściowego.")
            return

        messagebox.showinfo("Sukces", "Konwersja zakończona.")

    except FileNotFoundError:
        messagebox.showerror("Błąd", "Nie znaleziono pliku.")

    except json.JSONDecodeError:
        messagebox.showerror("Błąd", "Niepoprawny format JSON.")

    except yaml.YAMLError:
        messagebox.showerror("Błąd", "Niepoprawny format YAML.")

    except ET.ParseError:
        messagebox.showerror("Błąd", "Niepoprawny format XML.")

    except Exception as e:
        messagebox.showerror("Błąd", str(e))


def convert():
    input_file = input_entry.get()
    output_file = output_entry.get()

    if input_file == "" or output_file == "":
        messagebox.showerror("Błąd", "Wypełnij oba pola.")
        return

    # Uruchomienie konwersji w osobnym wątku
    thread = threading.Thread(
        target=convert_file,
        args=(input_file, output_file)
    )
    thread.start()


window = tk.Tk()
window.title("Data Converter")
window.geometry("400x180")

tk.Label(window, text="Plik wejściowy").pack(pady=5)

input_entry = tk.Entry(window, width=40)
input_entry.pack()

tk.Label(window, text="Plik wyjściowy").pack(pady=5)

output_entry = tk.Entry(window, width=40)
output_entry.pack()

tk.Button(window, text="Konwertuj", command=convert).pack(pady=15)

window.mainloop()