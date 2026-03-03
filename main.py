
from engine.executor import Executor

def main():
    executor = Executor()
    print("Custom In-Memory Database Engine")
    print("Type 'exit' to quit.")

    while True:
        query = input("db > ")
        if query.lower() == "exit":
            break
        try:
            result = executor.execute(query)
            print(result)
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
