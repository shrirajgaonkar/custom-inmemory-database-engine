
class Database:
    def __init__(self):
        self.tables = {}

    def create_table(self, table_name, columns):
        if table_name in self.tables:
            raise Exception(f"Table '{table_name}' already exists.")
        from .table import Table
        self.tables[table_name] = Table(table_name, columns)

    def get_table(self, table_name):
        if table_name not in self.tables:
            raise Exception(f"Table '{table_name}' does not exist.")
        return self.tables[table_name]
