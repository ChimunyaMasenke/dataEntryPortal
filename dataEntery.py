import flet as ft
from validate import validateNRC, validatePhoneNumber, validateStudentID
from csv_db import saveStudent, deleteStudent
from csv_reader import getAllStudents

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

    # Delete Dialog elements
    delete_id_input = ft.TextField(label="Enter Student ID to remove", autofocus=True)

    def close_dlg(e):
        delete_dialog.open = False
        page.update()

    def confirm_delete(e):
        if not delete_id_input.value:
            delete_id_input.error_text = "Student ID is required"
            page.update()
            return

        if deleteStudent(delete_id_input.value):
            output_text.value = f"✅ Deleted Student ID: {delete_id_input.value}"
            output_text.color = "green"
            delete_id_input.value = ""
            delete_dialog.open = False
        else:
            delete_id_input.error_text = "Student ID not found"
        page.update()

    delete_dialog = ft.AlertDialog(
        title=ft.Text("Delete Entry"),
        content=delete_id_input,
        actions=[
            ft.TextButton("Cancel", on_click=close_dlg),
            ft.TextButton("Delete", on_click=confirm_delete, style=ft.ButtonStyle(color="red")),
        ],
        actions_alignment=ft.MainAxisAlignment.END,
    )
    page.overlay.append(delete_dialog)

    def submitClicked(e):
        # Validation Logic
        if not name_input.value:
            output_text.value = "❌ Error: Please enter student name!"
            output_text.color = "red"
        elif not validateStudentID(student_id_input.value): # Student ID length validation
            output_text.value = "❌ Error: Invalid student ID number!"
            output_text.color = "red"
        elif not validateNRC(nrc_input.value):
            output_text.value = "❌ Error: Invalid NRC Format!"
            output_text.color = "red"
        elif not validatePhoneNumber(phone_number.value): # Phone number validation
            output_text.value = "❌ Error: Invalid phone number!"
            output_text.color = "red"
        elif not gender_input.value:
            output_text.value = "❌ Error: Please select a gender!"
            output_text.color = "red"
        else:
            # Here we will add the encrypted CSV logic TODO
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

    def deleteClicked(e):
        delete_id_input.value = ""
        delete_id_input.error_text = None
        delete_dialog.open = True
        page.update()

# VIEW TABLE
    def viewDataClicked(e):
        page.go("/view_data")

    def routeChange(route):
        page.views.clear()
        
        # Build Main View
        page.views.append(
            ft.View(
                "/",
                [
                    ft.Image(src="Icon.png", width=100, height=100), #Logo
                    ft.Text("Data Entry (Controller Only!)", size=20, weight="bold"),
                    name_input,
                    student_id_input,
                    nrc_input,
                    phone_number,
                    gender_input,
                    ft.Row(
                        [
                            ft.ElevatedButton("Securely Save Entry", on_click=submitClicked),
                            ft.ElevatedButton("Delete Entry", on_click=deleteClicked, color="red"),
                            ft.OutlinedButton("View Data", on_click=viewDataClicked)
                        ],
                        alignment=ft.MainAxisAlignment.CENTER
                    ),
                    output_text
                ],
                scroll=ft.ScrollMode.AUTO,
            )
        )

        # Build View Data View
        if page.route == "/view_data":
            students = getAllStudents()
            rows = []
            for student in students:
                rows.append(
                    ft.DataRow(
                        cells=[
                            ft.DataCell(ft.Text(student.get("studID", ""))),
                            ft.DataCell(ft.Text(student.get("studName", ""))),
                            ft.DataCell(ft.Text(student.get("studNRC", ""))),
                            ft.DataCell(ft.Text(student.get("phoneNo.", ""))),
                            ft.DataCell(ft.Text(student.get("gender", ""))),
                        ]
                    )
                )
                
            data_table = ft.DataTable(
                columns=[
                    ft.DataColumn(ft.Text("SIN")),
                    ft.DataColumn(ft.Text("Name")),
                    ft.DataColumn(ft.Text("NRC")),
                    ft.DataColumn(ft.Text("Phone")),
                    ft.DataColumn(ft.Text("Gender")),
                ],
                rows=rows
            )
            
            page.views.append(
                ft.View(
                    "/view_data",
                    [
                        ft.AppBar(title=ft.Text("Student Records"), bgcolor="surfaceVariant"),
                        ft.Row([data_table], scroll=ft.ScrollMode.ALWAYS, expand=True)
                    ],
                    scroll=ft.ScrollMode.AUTO
                )
            )

        page.update()

    def viewPop(view):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    page.on_route_change = routeChange
    page.on_view_pop = viewPop
    page.go(page.route)
