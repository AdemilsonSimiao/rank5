from typing import Any

def py_room_scheduler(meetings: list[list[int]]) -> dict[str, Any]:
    rooms: list[list[list[int]]] = []
    for meeting in sorted(meetings):
        for room in rooms:
            if room[-1][1] <= meeting[0]:
                room.append(meeting)
                break
        else:
            rooms.append([meeting])
    return {
        "rooms_needed": len(rooms),
        "room_assignments": {i: room for i, room in enumerate(rooms)},
    }

# Write a function that determines the minimum number of meeting rooms required to schedule a list of meeting time intervals without overlap, and assigns meetings to rooms.

# Each meeting is represented as a list of two integers `[start_time, end_time]`.

# The function should:
# - Sort meetings by start time and assign them to available rooms sequentially.
# - Return a dictionary containing:
#   - `"rooms_needed"`: the integer count of rooms required.
#   - `"room_assignments"`: a dictionary mapping each integer `room_id` (starting from `0`) to a list of scheduled meeting intervals (`list[list[int]]`) assigned to that room.
# - If the input list is empty, return `{"rooms_needed": 0, "room_assignments": {}}`.