class Table:
    def __init__(self, name, columns):
        self.name = name
        self.columns = columns
        self.rows = []
        self.indexes = {}   # { column_name : { value : [rows] } }

    # =========================
    # INSERT
    # =========================
    def insert(self, values):
        if len(values) != len(self.columns):
            raise Exception("Column count does not match value count.")

        row = dict(zip(self.columns, values))
        self.rows.append(row)

        # Update indexes dynamically
        for col in self.indexes:
            self.indexes[col].setdefault(row[col], []).append(row)

    # =========================
    # SELECT (Optimized)
    # =========================
    def select(self, where=None):
        if where is None:
            print("[Full Table Scan - No WHERE clause]")
            return self.rows

        column, value = where

        # 🔥 Optimization: Use hash index if available
        if column in self.indexes:
            print(f"[Using Hash Index on '{column}']")
            return self.indexes[column].get(value, [])

        # Fallback: Full scan
        print("[Performing Full Table Scan]")
        return [row for row in self.rows if row[column] == value]

    # =========================
    # UPDATE
    # =========================
    def update(self, set_values, where):
        column, value = where
        count = 0

        for row in self.rows:
            if row[column] == value:
                for k, v in set_values.items():
                    row[k] = v
                count += 1

        # Rebuild indexes after update (to keep correctness)
        if count > 0:
            self._rebuild_indexes()

        return count

    # =========================
    # DELETE
    # =========================
    def delete(self, where):
        column, value = where
        original_len = len(self.rows)

        self.rows = [row for row in self.rows if row[column] != value]

        deleted_count = original_len - len(self.rows)

        # Rebuild indexes after delete
        if deleted_count > 0:
            self._rebuild_indexes()

        return deleted_count

    # =========================
    # CREATE INDEX
    # =========================
    def create_index(self, column):
        if column not in self.columns:
            raise Exception("Column does not exist.")

        index = {}
        for row in self.rows:
            index.setdefault(row[column], []).append(row)

        self.indexes[column] = index
        print(f"[Index created on column '{column}']")

    # =========================
    # INTERNAL: Rebuild Indexes
    # =========================
    def _rebuild_indexes(self):
        for column in self.indexes:
            index = {}
            for row in self.rows:
                index.setdefault(row[column], []).append(row)
            self.indexes[column] = index