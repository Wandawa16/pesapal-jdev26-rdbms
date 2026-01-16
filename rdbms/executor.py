from .database import Database

class Executor:
    def __init__(self, db):
        self.db = db

    def execute(self, cmd):
        t = cmd["type"]

        if t == "CREATE":
            self.db.create_table(
                cmd["table"], cmd["columns"], cmd["pk"], cmd["unique"]
            )
            return "OK"

        if t == "INSERT":
            table = self.db.tables[cmd["table"]]
            row = dict(zip(table.columns.keys(), cmd["values"]))
            self.db.insert(cmd["table"], row)
            return "OK"

        if t == "SELECT":
            return self.db.select(cmd["table"], cmd.get("where"))

        if t == "UPDATE":
            self.db.update(cmd["table"], cmd["where"], cmd["set"])
            return "OK"

        if t == "DELETE":
            self.db.delete(cmd["table"], cmd["where"])
            return "OK"
