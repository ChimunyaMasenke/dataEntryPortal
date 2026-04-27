import flet as ft
import re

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

    def submit_clicked(e):
        # NRC Validation Logic
        if not re.match(r"^\d{6}/\d{2}/\d{1}$", nrc_input.value):
            output_text.value = "❌ Error: Invalid NRC Format!"
            output_text.color = "red"
        elif not re.match(r"^\d{10}", phone_number.value): # Phone number validation
            output_text.value = "❌ Error: Invalid phone number!"
            output_text.color = "red"
        elif not re.match(r"^\d{8}", student_id_input.value): # Student ID length validation
            output_text.value = "❌ Error: Invalid student ID number!"
            output_text.color = "red"
        else:
            # TODO
            # Here we will add the encrypted CSV logic
            output_text.value = f"✅ Saved: {name_input.value}"
            output_text.color = "green"
            name_input.value = ""
            student_id_input.value = ""
            nrc_input.value = ""
            phone_number.value = ""
            gender_input.value = None
        page.update()

    page.add(
        ft.Image(src="Icon.png", width=100, height=100), #Logo
        ft.Text("Data Entry (Controller Only!)", size=20, weight="bold"),
        name_input,
        student_id_input,
        nrc_input,
        phone_number,
        gender_input,
        ft.ElevatedButton("Securely Save Entry", on_click=submit_clicked),
        output_text
    )
