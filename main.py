import os
from dotenv import load_dotenv
from utils.db_connection.db_connector import DBConnector


def main():
    load_dotenv()
    db_connector = DBConnector(os.getenv("DB_TYPE", "mysql"))
    connection = None

    try:
        connection = db_connector.get_connection()
        if connection:
            print("Successfully connected to the database!")
            cursor = connection.cursor(buffered=True)
            print(f"Cursor type: {type(cursor)}")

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
                        f"Executing command {i+1}/{len(sql_commands)}: {command[:70]}..."
                    )
                    cursor.execute(command)
                    connection.commit()
                    print(f"Command {i+1} executed successfully.")
                except Exception as cmd_e:
                    print(f"Error executing command {i+1}: {command}")
                    print(f"Details: {cmd_e}")
                    raise

            print(
                "Database schema created successfully! Tables 'rooms' and 'students' should now exist."
            )
        else:
            print("Failed to establish a database connection.")

    except Exception as e:
        print(f"An error occurred during schema creation: {e}")
        if connection:
            connection.rollback()
            print("Database transaction rolled back due to an error.")
    finally:
        if db_connector:
            db_connector.close_connection()


if __name__ == "__main__":
    main()
