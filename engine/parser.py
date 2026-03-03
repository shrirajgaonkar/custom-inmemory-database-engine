import re

class Parser:
    def parse(self, query):
        query = query.strip().rstrip(";")
        command = query.split()[0].upper()

        # =========================
        # CREATE TABLE / CREATE INDEX
        # =========================
        if command == "CREATE":

            # CREATE TABLE
            table_match = re.match(r"CREATE TABLE (\w+) \((.+)\)", query, re.I)
            if table_match:
                table = table_match.group(1)
                columns = [col.strip() for col in table_match.group(2).split(",")]
                return ("CREATE_TABLE", table, columns)

            # CREATE INDEX
            index_match = re.match(r"CREATE INDEX ON (\w+) \((\w+)\)", query, re.I)
            if index_match:
                table = index_match.group(1)
                column = index_match.group(2)
                return ("CREATE_INDEX", table, column)

        # =========================
        # INSERT
        # =========================
        if command == "INSERT":
            match = re.match(r"INSERT INTO (\w+) VALUES \((.+)\)", query, re.I)
            if match:
                table = match.group(1)
                values = [v.strip().strip("'") for v in match.group(2).split(",")]
                return ("INSERT", table, values)

        # =========================
        # SELECT
        # =========================
        if command == "SELECT":
            match = re.match(r"SELECT \* FROM (\w+)( WHERE (\w+) = (.+))?", query, re.I)
            if match:
                table = match.group(1)
                if match.group(3):
                    return ("SELECT", table, (match.group(3), match.group(4).strip("'")))
                return ("SELECT", table, None)

        # =========================
        # UPDATE
        # =========================
        if command == "UPDATE":
            match = re.match(r"UPDATE (\w+) SET (\w+) = (.+) WHERE (\w+) = (.+)", query, re.I)
            if match:
                table = match.group(1)
                set_col = match.group(2)
                set_val = match.group(3).strip("'")
                where_col = match.group(4)
                where_val = match.group(5).strip("'")
                return ("UPDATE", table, {set_col: set_val}, (where_col, where_val))

        # =========================
        # DELETE
        # =========================
        if command == "DELETE":
            match = re.match(r"DELETE FROM (\w+) WHERE (\w+) = (.+)", query, re.I)
            if match:
                table = match.group(1)
                where_col = match.group(2)
                where_val = match.group(3).strip("'")
                return ("DELETE", table, (where_col, where_val))

        raise Exception("Invalid query")