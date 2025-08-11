import os
from dotenv import load_dotenv
from utils.db_connection.db_connector import DBConnector
from utils.data_loader.data_loader import DataLoader
from db.data_importer import DataImporter


def main():

    load_dotenv()

    db_connector = DBConnector(os.getenv("DB_TYPE", "mysql"))
    connection = None

    try:
        connection = db_connector.get_connection()

        if connection:
            print("Successfully connected to the database!")

            cursor_schema = connection.cursor(buffered=True)

            schema_file_path = os.path.join(
                os.path.dirname(__file__), "db", "schema.sql"
            )
            if not os.path.exists(schema_file_path):
                print(f"Error: Schema file not found at {schema_file_path}")
                return

            with open(schema_file_path, "r", encoding="utf-8") as f:
                sql_script = f.read()

            sql_commands = [cmd.strip() for cmd in sql_script.split(";") if cmd.strip()]

            for i, command in enumerate(sql_commands):
                try:
                    if command.startswith("--") or not command:
                        continue
                    print(
                        f"Executing schema command {i+1}/{len(sql_commands)}: {command[:70]}..."
                    )
                    cursor_schema.execute(command)
                    connection.commit()
                    print(f"Schema command {i+1} executed successfully.")
                except Exception as cmd_e:
                    print(f"Error executing schema command {i+1}: {command}")
                    print(f"Details: {cmd_e}")
                    raise

            cursor_schema.close()
            print("Database schema created/updated successfully!")

            data_dir = os.path.join(os.path.dirname(__file__), "data")
            data_loader = DataLoader(data_dir)
            loaded_data = data_loader.load_all_data()

            rooms_data = loaded_data.get("rooms", [])
            students_data = loaded_data.get("students", [])

            if not rooms_data or not students_data:
                print("No data loaded from JSON files. Exiting data insertion.")
                return

            data_importer = DataImporter(connection)
            data_importer.import_rooms(rooms_data)
            data_importer.import_students(students_data)

            print("All data imported successfully!")

        else:
            print("Failed to establish a database connection.")

    except Exception as e:
        print(f"An error occurred: {e}")
        if connection:
            connection.rollback()
            print("Database transaction rolled back due to an error.")
    finally:
        if db_connector:
            db_connector.close_connection()


if __name__ == "__main__":
    main()
