class Table:
    def __init__(self, name, columns, primary_key=None, unique_keys=None):
        self.name = name
        self.columns = columns              # {col: type}
        self.primary_key = primary_key
        self.unique_keys = unique_keys or []
        self.rows = []

        # Hash indexes for PK + unique
        self.indexes = {}
        for key in ([primary_key] if primary_key else []) + self.unique_keys:
            self.indexes[key] = {}

    def insert(self, row):
        for col in self.columns:
            if col not in row:
                raise Exception(f"Missing column {col}")

        for key in self.indexes:
            val = row[key]
            if val in self.indexes[key]:
                raise Exception(f"Duplicate value for {key}")

        row_id = len(self.rows)
        self.rows.append(row)

        for key in self.indexes:
            self.indexes[key][row[key]] = row_id

    def select(self, where=None):
        if where is None:
            return self.rows

        col, val = where
        if col in self.indexes:
            idx = self.indexes[col].get(val)
            return [self.rows[idx]] if idx is not None else []

        return [r for r in self.rows if r.get(col) == val]

    def update(self, where, updates):
        rows = self.select(where)
        for r in rows:
            for k, v in updates.items():
                r[k] = v

    def delete(self, where):
        col, val = where
        self.rows = [r for r in self.rows if r.get(col) != val]
        for key in self.indexes:
            self.indexes[key].clear()
            for i, r in enumerate(self.rows):
                self.indexes[key][r[key]] = i


class Database:
    def __init__(self):
        self.tables = {}

    def create_table(self, name, columns, primary_key=None, unique_keys=None):
        self.tables[name] = Table(
            name, columns, primary_key, unique_keys
        )

    def insert(self, table, row):
        self.tables[table].insert(row)

    def select(self, table, where=None):
        return self.tables[table].select(where)

    def update(self, table, where, updates):
        self.tables[table].update(where, updates)

    def delete(self, table, where):
        self.tables[table].delete(where)
