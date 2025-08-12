import mysql.connector
from typing import List, Dict, Any, Optional


class DBQueries:
    def __init__(self, connection: mysql.connector.MySQLConnection):
        self.connection = connection

    def _execute_query(
        self,
        query: str,
        params: Optional[tuple] = None,
        error_message: str = "Error executing query",
    ) -> List[Dict[str, Any]]:
        """
        Executes a query and returns the results."""
        try:
            with self.connection.cursor(dictionary=True) as cursor:
                cursor.execute(query, params or ())
                results = cursor.fetchall()
                return results
        except mysql.connector.Error as e:
            print(f"{error_message}: {e}")
            return []

    #  - List of rooms and the number of students in each.
    def get_rooms_with_student_count(self) -> List[Dict[str, Any]]:
        query = """
            SELECT 
                R.ID AS ROOM_ID,
                R.NAME AS ROOM_NAME,
                COUNT(S.ID) AS STUDENT_COUNT
            FROM ROOMS R 
            LEFT JOIN STUDENTS S ON R.ID = S.ROOM_ID
            GROUP BY R.ID, R.NAME
            ORDER BY R.NAME
        """
        return self._execute_query(
            query, error_message="Error fetching rooms with student count"
        )

    # - Top 5 rooms with the smallest average student age
    def get_top_5_rooms_smallest_avg_age(self) -> List[Dict[str, Any]]:
        query = """
            SELECT 
                R.ID AS ROOM_ID,
                R.NAME AS ROOM_NAME,
                AVG(TIMESTAMPDIFF(YEAR, S.BIRTHDAY, CURDATE())) AS AVG_AGE
            FROM ROOMS R 
            JOIN STUDENTS S ON R.ID = S.ROOM_ID
            GROUP BY R.ID, R.NAME
            ORDER BY AVG_AGE ASC
            LIMIT 5
        """
        return self._execute_query(
            query, error_message="Error fetching top 5 rooms with smallest average age"
        )

    # - Top 5 rooms with the largest age difference among students
    def get_top_5_rooms_largest_age_difference(self) -> List[Dict[str, Any]]:
        query = """
            SELECT 
                R.ID AS ROOM_ID,
                R.NAME AS ROOM_NAME,
                TIMESTAMPDIFF(YEAR, MIN(S.BIRTHDAY), MAX(S.BIRTHDAY)) AS AGE_DIFFERENCE
            FROM
                ROOMS R
            JOIN
                STUDENTS S ON R.ID = S.ROOM_ID
            GROUP BY
                R.ID, R.NAME
            HAVING
                COUNT(S.ID) > 1
            ORDER BY
                AGE_DIFFERENCE DESC
            LIMIT 5;
            """
        return self._execute_query(
            query, error_message="Error fetching top 5 rooms by largest age difference"
        )

    #  - List of rooms where students of different sexes live together
    def get_rooms_where_different_sexses_students_live(self) -> List[Dict[str, Any]]:
        query = """
        SELECT DISTINCT
            R.ID AS ROOM_ID,
            R.NAME AS ROOM_NAME
        FROM
            ROOMS R
        WHERE EXISTS (
            SELECT 1
            FROM STUDENTS S1
            WHERE S1.ROOM_ID = R.ID AND S1.SEX = 'M'
        ) AND EXISTS (
            SELECT 1
            FROM STUDENTS S2
            WHERE S2.ROOM_ID = R.ID AND S2.SEX = 'F'
        );
        """
        return self._execute_query(
            query, error_message="Error fetching rooms with mixed sex students"
        )
