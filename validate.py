import re

def validateNRC(nrc_value: str) -> bool:
    """
    Validates the NRC format (XXXXXX/XX/X).
    """
    return bool(re.match(r"^\d{6}/\d{2}/\d{1}$", nrc_value))

def validatePhoneNumber(phone_value: str) -> bool:
    """
    Validates the phone number format (10 digits).
    """
    return bool(re.match(r"^\d{10}", phone_value))

def validateStudentID(student_id_value: str) -> bool:
    """
    Validates the student ID format (8 digits).
    """
    return bool(re.match(r"^\d{8}", student_id_value))
