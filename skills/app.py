import subprocess

class AppSkill:

    def open(self, app_name):

        app = app_name.lower()

        if app == "notepad":
            subprocess.Popen("notepad.exe")
            return "Opening Notepad."

        elif app == "calculator":
            subprocess.Popen("calc.exe")
            return "Opening Calculator."

        elif app == "paint":
            subprocess.Popen("mspaint.exe")
            return "Opening Paint."
        else:
            return f"I don't know how to open {app_name}."