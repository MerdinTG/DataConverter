import sys

def main():
    if len(sys.argv) != 3:
        print("Użycie:")
        print("python project.py <plik_wejściowy> <plik_wyjściowy>")
        return

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    print("Plik wejściowy:", input_file)
    print("Plik wyjściowy:", output_file)

if __name__ == "__main__":
    main()