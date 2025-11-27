import sqlite3
from typing import Dict, List, Tuple

class SQLiteTool:
    """Database access with schema introspection"""
    
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
    
    def get_schema(self) -> Dict[str, Dict]:
        """Get all table names and their columns"""
        schema = {}
        
        # Get all tables
        self.cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        )
        tables = [row[0] for row in self.cursor.fetchall()]
        
        for table in tables:
            # Get columns for each table
            self.cursor.execute(f"PRAGMA table_info({table})")
            columns = {}
            for row in self.cursor.fetchall():
                col_id, col_name, col_type, not_null, default, pk = row
                columns[col_name] = {
                    'type': col_type,
                    'notnull': bool(not_null),
                    'pk': bool(pk)
                }
            schema[table] = columns
        
        return schema
    
    def get_schema_str(self) -> str:
        """Format schema as text for LLM context"""
        schema = self.get_schema()
        output = []
        for table, columns in schema.items():
            cols_str = ", ".join(
                [f"{name}({info['type']})" for name, info in columns.items()]
            )
            output.append(f"{table}({cols_str})")
        return "\n".join(output)
    
    def execute_sql(self, sql: str) -> Tuple[bool, List, List]:
        """Execute SQL and return (success, data, columns)"""
        try:
            self.cursor.execute(sql)
            columns = [desc[0] for desc in self.cursor.description] if self.cursor.description else []
            rows = self.cursor.fetchall()
            return True, rows, columns
        except Exception as e:
            return False, str(e), []
    
    def close(self):
        self.conn.close()
