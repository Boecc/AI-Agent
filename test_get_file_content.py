from functions.get_file_content import get_file_content

def main():
    print("--- Testing lorem.txt (Truncation) ---")
    lorem_res = get_file_content("calculator", "lorem.txt")
    print(f"Content length: {len(lorem_res)}")
    print(f"Ends with truncation message: {'truncated at' in lorem_res}")
    print()

    print("--- Testing main.py ---")
    print(get_file_content("calculator", "main.py"))
    print()

    print("--- Testing pkg/calculator.py ---")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print()

    print("--- Testing /bin/cat (Error) ---")
    print(get_file_content("calculator", "/bin/cat"))
    print()

    print("--- Testing non-existent file (Error) ---")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    main()