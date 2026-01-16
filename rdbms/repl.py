import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rdbms.database import Database
from rdbms.parser import parse
from rdbms.executor import Executor


def run():
    db = Database()
    executor = Executor(db)

    print("MiniRDBMS v0.1 (type 'exit' to quit)")
    while True:
        sql = input("db> ")
        if sql.lower() == "exit":
            break
        try:
            cmd = parse(sql)
            result = executor.execute(cmd)
            print(result)
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    run()
