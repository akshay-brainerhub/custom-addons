import psycopg2
import json
import os
import sys

# Add the development directory to the path to import dump_parser and config
sys.path.insert(0, '/home/python/Documents/Projects/odoo-17.0/custom_addons/development')
from dump_parser import DumpParser

# Dump file path
DUMP_FILE = "/home/python/Documents/Projects/odoo-17.0/Dump_Database_Filestore 23_12_2025/dump.sql"

def clean_json_value(val):
    if isinstance(val, dict):
        return val.get('en_US') or list(val.values())[0] if val else ''
    if isinstance(val, str) and val.startswith('{'):
        try:
            d = json.loads(val)
            if isinstance(d, dict):
                return d.get('en_US') or list(d.values())[0] if d else ''
        except:
            pass
    return val

def migrate_table_from_dump(parser, target_cur, table_name, truncate=False):
    """
    Extract data from dump.sql file and insert into target database.
    
    Args:
        parser: DumpParser instance
        target_cur: Target database cursor
        table_name: Name of table to migrate
        truncate: Whether to delete existing data first
    """
    print(f"  Extracting {table_name} from dump.sql...")
    try:
        if truncate:
            target_cur.execute(f'DELETE FROM "{table_name}" CASCADE;')
            print(f"  Cleared existing data from {table_name}")
        
        # Extract columns and data from dump file
        columns = parser.extract_table_columns(table_name)
        if not columns:
            print(f"  Warning: Table {table_name} not found in dump file")
            return
        
        # Get target table columns
        target_cur.execute(f"SELECT column_name FROM information_schema.columns WHERE table_name = '{table_name}';")
        target_cols = {row[0] for row in target_cur.fetchall()}
        
        # Column mapping for custom fields
        mapping = {
            'x_studio_valoresingolo': 'x_studio_euro_singolo',
            'x_studio_valoretotale': 'x_studio_euro_tot',
            'x_studio_additionalinfo': 'x_studio_info',
            'x_studio_ubicazione': 'x_studio_scomparto'
        }
        
        # Build column lists with mapping
        insert_cols = []
        source_col_indices = []
        
        for idx, col in enumerate(columns):
            # Skip columns that shouldn't be migrated
            if col in ['create_uid', 'write_uid', 'message_main_attachment_id']:
                continue
                
            # Check if column needs mapping
            target_col = mapping.get(col, col)
            
            # Only include if target column exists
            if target_col in target_cols:
                insert_cols.append(target_col)
                source_col_indices.append(idx)
        
        if not insert_cols:
            print(f"  Warning: No matching columns found for {table_name}")
            return
        
        # Build INSERT query
        col_names = ", ".join([f'"{c}"' for c in insert_cols])
        placeholders = ", ".join(["%s"] * len(insert_cols))
        insert_query = f'INSERT INTO "{table_name}" ({col_names}) VALUES ({placeholders})'
        
        # Add conflict resolution if 'id' column exists
        if 'id' in insert_cols:
            set_clause = ", ".join([f'"{col}" = EXCLUDED."{col}"' for col in insert_cols if col != 'id'])
            insert_query += f' ON CONFLICT (id) DO UPDATE SET {set_clause}'
        
        # Extract and insert data
        row_count = 0
        for row_values in parser.extract_table_data(table_name):
            # Select only the columns we need (based on mapping)
            selected_values = [parser.parse_value(row_values[idx]) for idx in source_col_indices]
            adapted_values = [clean_json_value(val) for val in selected_values]
            target_cur.execute(insert_query, adapted_values)
            row_count += 1
        
        print(f"  Migrated {table_name}: {row_count} records")
        
        # Reset sequence if id column exists
        if 'id' in insert_cols and row_count > 0:
            target_cur.execute(f"SELECT setval('{table_name}_id_seq', (SELECT max(id) FROM \"{table_name}\"));")
            
    except Exception as e:
        print(f"  Error migrating {table_name}: {e}")
        import traceback
        traceback.print_exc()

def main():
    """Main function to migrate data from dump.sql to test_final database."""
    try:
        print(f"Initializing dump parser for: {DUMP_FILE}")
        parser = DumpParser(DUMP_FILE)
        
        print("Connecting to target database: test_final")
        target_conn = psycopg2.connect(
            dbname="test_final",
            user="odoo",
            host="localhost",
            port="5432",
            password="odoo"
        )
        target_cur = target_conn.cursor()
        
        print("\nStarting Data Migration from dump.sql to test_final...")
        print("=" * 60)
        
        # Tables to migrate
        tables = ['x_ciampalini', 'x_modula']
        
        for table in tables:
            migrate_table_from_dump(parser, target_cur, table, truncate=True)
        
        # Commit changes
        target_conn.commit()
        print("\n" + "=" * 60)
        print("Data Migration Complete!")
        
        # Close connection
        target_cur.close()
        target_conn.close()
        
    except Exception as e:
        print(f"Migration Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
