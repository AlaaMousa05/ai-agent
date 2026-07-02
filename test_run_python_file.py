from functions.run_python_file import run_python_file

if __name__ == "__main__":
    print(run_python_file("calculator", "main.py"))
    print("\n" + "-"*40 + "\n")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print("\n" + "-"*40 + "\n")
    print(run_python_file("calculator", "tests.py"))
    print("\n" + "-"*40 + "\n")
    print(run_python_file("calculator", "../main.py"))
    print("\n" + "-"*40 + "\n")
    print(run_python_file("calculator", "nonexistent.py"))
    print("\n" + "-"*40 + "\n")
    print(run_python_file("calculator", "lorem.txt"))
