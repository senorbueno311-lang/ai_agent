from functions.run_python_file import run_python_file


def test() -> None:
    result = run_python_file("calculator", "main.py")
    print("calculator/main.py output:")
    print(result)
    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print("calculator/main.py output with arguments:")
    print(result)
    result = run_python_file("calculator", "tests.py")
    print("calculator/tests.py output:")
    print(result)
    result = run_python_file("calculator", "../main.py")
    print("calculator/../main.py output:")
    print(result)
    result = run_python_file("calculator", "nonexistent.py")
    print("calculator/nonexistent.py output:")
    print(result)
    result = run_python_file("calculator", "lorem.txt")
    print("calculator/lorem.txt output:")
    print(result)


if __name__ == "__main__":
    test()
