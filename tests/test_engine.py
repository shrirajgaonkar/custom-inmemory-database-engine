
from engine.executor import Executor

def run_tests():
    executor = Executor()

    executor.execute("CREATE TABLE users (id, name, age);")
    executor.execute("INSERT INTO users VALUES (1, 'John', 25);")
    executor.execute("INSERT INTO users VALUES (2, 'Alice', 30);")

    results = executor.execute("SELECT * FROM users WHERE age = 25;")
    assert len(results) == 1
    assert results[0]['name'] == 'John'

    print("All tests passed!")

if __name__ == "__main__":
    run_tests()
