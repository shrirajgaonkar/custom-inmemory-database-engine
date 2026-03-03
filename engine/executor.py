from .database import Database
from .parser import Parser

class Executor:
    def __init__(self):
        self.db = Database()
        self.parser = Parser()

    def execute(self, query):
        parsed = self.parser.parse(query)
        command = parsed[0]

        # =========================
        # CREATE TABLE
        # =========================
        if command == "CREATE_TABLE":
            _, table, columns = parsed
            self.db.create_table(table, columns)
            return f"Table '{table}' created."

        # =========================
        # CREATE INDEX
        # =========================
        if command == "CREATE_INDEX":
            _, table, column = parsed
            table_obj = self.db.get_table(table)
            table_obj.create_index(column)
            return f"Index created on '{column}'."

        # =========================
        # INSERT
        # =========================
        if command == "INSERT":
            _, table, values = parsed
            self.db.get_table(table).insert(values)
            return "Row inserted."

        # =========================
        # SELECT
        # =========================
        if command == "SELECT":
            _, table, where = parsed
            return self.db.get_table(table).select(where)

        # =========================
        # UPDATE
        # =========================
        if command == "UPDATE":
            _, table, set_values, where = parsed
            count = self.db.get_table(table).update(set_values, where)
            return f"{count} row(s) updated."

        # =========================
        # DELETE
        # =========================
        if command == "DELETE":
            _, table, where = parsed
            count = self.db.get_table(table).delete(where)
            return f"{count} row(s) deleted."

        raise Exception("Unknown command")