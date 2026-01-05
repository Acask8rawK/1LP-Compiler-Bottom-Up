from parser_ply import parser
import sys

def run():
    print("--- 1LP COMPILER (PLY FRAMEWORK) ---")
    file_path = "tests/code.txt"
    try:
        with open(file_path, 'r') as f:
            data = f.read()
        parser.parse(data)
        print("\nEksekusi Selesai.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    run()