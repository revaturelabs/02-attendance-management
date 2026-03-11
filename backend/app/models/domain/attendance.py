ATTENDANCE_STATUSES = ["checked_in", "checked_out", "absent"]

VALID_STATUS_TRANSITIONS = {
    "checked_in": ["checked_out"],
    "checked_out": ["checked_in"],
    "absent": [],
}
