def parse(sql):
    sql = sql.strip().rstrip(";")
    tokens = sql.split()

    if tokens[0].upper() == "CREATE":
        table = tokens[2]
        body = sql[sql.find("(")+1:sql.rfind(")")]
        cols = {}
        pk = None
        uniques = []

        for part in body.split(","):
            p = part.strip().split()
            col = p[0]
            cols[col] = p[1]
            if "PRIMARY" in p:
                pk = col
            if "UNIQUE" in p:
                uniques.append(col)

        return {"type": "CREATE", "table": table, "columns": cols, "pk": pk, "unique": uniques}

    if tokens[0].upper() == "INSERT":
        table = tokens[2]
        values = sql.split("VALUES")[1].strip(" ()")
        values = [v.strip("'") for v in values.split(",")]
        return {"type": "INSERT", "table": table, "values": values}

    if tokens[0].upper() == "SELECT":
        table = tokens[tokens.index("FROM") + 1]
        if "WHERE" in tokens:
            col = tokens[tokens.index("WHERE") + 1]
            val = tokens[tokens.index("WHERE") + 3].strip("'")
            return {"type": "SELECT", "table": table, "where": (col, val)}
        return {"type": "SELECT", "table": table}

    if tokens[0].upper() == "UPDATE":
        table = tokens[1]
        set_col = tokens[tokens.index("SET") + 1]
        set_val = tokens[tokens.index("SET") + 3].strip("'")
        where_col = tokens[tokens.index("WHERE") + 1]
        where_val = tokens[tokens.index("WHERE") + 3].strip("'")
        return {
            "type": "UPDATE",
            "table": table,
            "set": {set_col: set_val},
            "where": (where_col, where_val)
        }

    if tokens[0].upper() == "DELETE":
        table = tokens[2]
        col = tokens[tokens.index("WHERE") + 1]
        val = tokens[tokens.index("WHERE") + 3].strip("'")
        return {"type": "DELETE", "table": table, "where": (col, val)}

    raise Exception("Unsupported SQL")
