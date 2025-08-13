from typing import List, Dict, Any


class DataCombiner:
    """Combines data from multiple sources into a single dataset."""

    def __init__(self):
        pass

    @staticmethod
    def combine_data(
        rooms_data: List[Dict[str, Any]], students_data: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        Combines data from multiple sources into a single dataset.

        :return: List of dictionaries containing the combined data.
        """
        if not isinstance(rooms_data, list) or not isinstance(students_data, list):
            raise ValueError("Both rooms_data and students_data must be lists.")

        # create a dictionary for quick lookup of rooms by their ID. becouse search in dict is o(1)
        rooms_dict = {room["id"]: room for room in rooms_data}

        for room_id in rooms_dict:
            room = rooms_dict[room_id]
            room["students"] = []

        for student in students_data:
            room_id = student.get("room")
            if room_id is not None and room_id in rooms_dict:
                student_copy = student.copy()
                if "room" in student_copy:
                    del student_copy["room"]
                rooms_dict[room_id]["students"].append(student_copy)
            else:
                print(
                    f"Warning: Student {student.get('id', 'N/A')} is assigned to non-existent room ID {room_id}."
                )

        combined_list = list(rooms_dict.values())
        print(f"Successfully combined data for {len(combined_list)} rooms.")
        return combined_list
