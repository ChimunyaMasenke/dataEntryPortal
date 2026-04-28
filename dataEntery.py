import flet as ft
from validate import validateNRC, validatePhoneNumber, validateStudentID
from csv_db import saveStudent

def main(page: ft.Page):
    page.title = "Student AID - Controller Portal"
    page.window_width = 400
    page.window_height = 600

    # UI elements
    name_input = ft.TextField(label="Student Full Name")
    student_id_input = ft.TextField(label="Student ID")
    nrc_input = ft.TextField(label="NRC (XXXXXX/XX/X)")
    phone_number = ft.TextField(label="09XXXXX543 or 07XXXXX539")
    gender_input = ft.Dropdown(label="Gender",
        options=[
            ft.dropdown.Option("Male"),
            ft.dropdown.Option("Female"),
        ]
    )
    output_text = ft.Text()

    def submitClicked(e):
        # Validation Logic
        if not validateNRC(nrc_input.value):
            output_text.value = "❌ Error: Invalid NRC Format!"
            output_text.color = "red"
        elif not validatePhoneNumber(phone_number.value): # Phone number validation
            output_text.value = "❌ Error: Invalid phone number!"
            output_text.color = "red"
        elif not validateStudentID(student_id_input.value): # Student ID length validation
            output_text.value = "❌ Error: Invalid student ID number!"
            output_text.color = "red"
        elif not gender_input.value:
            output_text.value = "❌ Error: Please select a gender!"
            output_text.color = "red"
        elif not name_input.value:
            output_text.value = "❌ Error: Please enter student name!"
            output_text.color = "red"
        else:
            # Here we will add the encrypted CSV logic
            success, message = saveStudent(
                studID=student_id_input.value,
                studName=name_input.value,
                studNRC=nrc_input.value,
                phoneNo=phone_number.value,
                gender=gender_input.value
            )
            
            if success:
                output_text.value = f"✅ Saved: {name_input.value}"
                output_text.color = "green"
                name_input.value = ""
                student_id_input.value = ""
                nrc_input.value = ""
                phone_number.value = ""
                gender_input.value = None
            else:
                output_text.value = f"❌ {message}"
                output_text.color = "red"
        page.update()

    page.add(
        ft.Image(src="Icon.png", width=100, height=100), #Logo
        ft.Text("Data Entry (Controller Only!)", size=20, weight="bold"),
        name_input,
        student_id_input,
        nrc_input,
        phone_number,
        gender_input,
        ft.ElevatedButton("Securely Save Entry", on_click=submitClicked),
        output_text
    )
