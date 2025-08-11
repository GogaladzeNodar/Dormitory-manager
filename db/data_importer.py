from typing import List, Dict, Any
import mysql.connector


class DataImporter:
    """
    this is class to handle data import from JSON files into a MySQL database.
    """

    def __init__(self, connection: mysql.connector.MySQLConnection):
        """
        Initializes the DataImporter with a MySQL connection.
        """
        self.connection = connection
        self.cursor = connection.cursor(buffered=True)

    def import_rooms(self, rooms_data: List[Dict[str, Any]]):
        """
        Imports room data into the ROOMS table in the database.
        """
        for room in rooms_data:
            insert_room_sql = """
            INSERT INTO ROOMS (ID, NAME)
            VALUES (%s, %s)
            ON DUPLICATE KEY UPDATE NAME = VALUES(NAME);
            """
            try:
                self.cursor.execute(insert_room_sql, (room["id"], room["name"]))
            except Exception as e:
                print(f"Error inserting room {room.get('id', 'N/A')}: {e}")
                self.connection.rollback()
                raise
        self.connection.commit()
        print("Rooms inserted successfully!")

    def import_students(self, students_data: List[Dict[str, Any]]):
        """
        Imports student data into the STUDENTS table in the database.
        """
        for student in students_data:
            insert_student_sql = """
            INSERT INTO STUDENTS (ID, NAME, BIRTHDAY, SEX, ROOM_ID)
            VALUES (%s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE 
                NAME = VALUES(NAME), 
                BIRTHDAY = VALUES(BIRTHDAY), 
                SEX = VALUES(SEX), 
                ROOM_ID = VALUES(ROOM_ID);
            """
            try:
                self.cursor.execute(
                    insert_student_sql,
                    (
                        student["id"],
                        student["name"],
                        student["birthday"].split("T")[0],
                        student["sex"],
                        student["room"],
                    ),
                )
            except Exception as e:
                print(f"Error inserting student {student.get('id', 'N/A')}: {e}")
                self.connection.rollback()
                raise
        self.connection.commit()
        print("Students inserted successfully!")
