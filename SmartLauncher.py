import tkinter as tk
from tkinter import filedialog, messagebox
import subprocess
import os
import json
import string


SETTINGS_FILE = "settings.json"
PROFILE_FILE = "profiles.json"



class SmartLauncher:


    def __init__(self, root):

        self.root = root

        self.root.title(
            "Smart Launcher"
        )

        self.root.geometry(
            "750x650"
        )

        self.root.resizable(
            False,
            False
        )


        self.theme = "Black"


        self.current_profile = "Work"



        self.programs = {


            "Work": {

                "Google Chrome": "",
                "Microsoft Edge": "",
                "Telegram": "",
                "Word": "",
                "Excel": ""

            },


            "Custom": {}

        }



        self.selected = {}



        self.load_data()



        self.create_interface()



        self.apply_theme()



        self.show_profile(
            "Work"
        )





    def create_interface(self):


        self.title = tk.Label(

            self.root,

            text="SMART LAUNCHER",

            font=("Arial",28,"bold")

        )


        self.title.pack(
            pady=20
        )




        tk.Label(

            self.root,

            text="Theme",

            font=("Arial",16)

        ).pack()



        theme_frame = tk.Frame(
            self.root
        )


        theme_frame.pack(
            pady=10
        )



        for theme in [

            "Black",
            "White",
            "Light Pink",
            "Light Green"

        ]:


            tk.Button(

                theme_frame,

                text=theme,

                width=13,

                command=lambda x=theme:self.change_theme(x)

            ).pack(

                side="left",

                padx=5

            )




        tk.Label(

            self.root,

            text="Profile",

            font=("Arial",16)

        ).pack(
            pady=15
        )



        profile_frame = tk.Frame(
            self.root
        )


        profile_frame.pack()



        for profile in [

            "Work",
            "Custom"

        ]:


            tk.Button(

                profile_frame,

                text=profile,

                width=15,

                command=lambda x=profile:self.show_profile(x)

            ).pack(

                side="left",

                padx=5

            )




        self.program_frame = tk.Frame(
            self.root
        )


        self.program_frame.pack(
            pady=30
        )



        self.start_button = tk.Button(

            self.root,

            text="START",

            width=25,

            height=2,

            command=self.start_programs

        )


        self.start_button.pack(
            pady=10
        )



        self.scan_button = tk.Button(

            self.root,

            text="🔍 Scan Computer",

            width=25,

            height=2,

            command=self.scan_computer

        )


        self.scan_button.pack(
            pady=5
        )
            # ---------- SHOW PROFILE ----------


    def show_profile(self, profile):

        self.current_profile = profile


        for widget in self.program_frame.winfo_children():

            widget.destroy()



        self.selected.clear()



        if profile == "Custom":


            tk.Button(

                self.program_frame,

                text="+ Add Program",

                width=20,

                command=self.add_program

            ).pack(

                pady=10

            )



        for name, path in self.programs[profile].items():


            check = tk.BooleanVar()



            # авто галочка Chrome для Work

            if profile == "Work" and name == "Google Chrome":

                check.set(True)



            box = tk.Checkbutton(

                self.program_frame,

                text=name,

                variable=check,

                font=("Arial",12)

            )


            box.pack(

                anchor="w"

            )



            self.selected[name] = check





    # ---------- ADD PROGRAM ----------


    def add_program(self):


        file = filedialog.askopenfilename(

            title="Choose program",

            filetypes=[

                ("EXE files","*.exe")

            ]

        )


        if file:


            name = os.path.basename(file)


            self.programs["Custom"][name] = file



            self.save_data()



            self.show_profile(

                "Custom"

            )





    # ---------- START PROGRAMS ----------


    def start_programs(self):


        for name, check in self.selected.items():


            if check.get():


                path = self.find_program(name)



                if path and os.path.exists(path):


                    try:

                        subprocess.Popen(path)


                    except Exception as e:


                        messagebox.showerror(

                            "Launch Error",

                            str(e)

                        )



                else:


                    messagebox.showwarning(

                        "Not Found",

                        f"{name} not found"

                    )





    def find_program(self, name):


        for profile in self.programs:


            if name in self.programs[profile]:

                return self.programs[profile][name]


        return ""
        # ---------- SCAN COMPUTER ----------


    def scan_computer(self):


        self.scan_button.config(

            text="Scanning..."

        )


        self.root.update()



        found = 0



        for drive in string.ascii_uppercase:


            path = drive + ":\\"


            if os.path.exists(path):


                found += self.scan_drive(path)




        self.scan_button.config(

            text="🔍 Scan Computer"

        )



        self.save_data()



        self.show_profile(

            self.current_profile

        )



        messagebox.showinfo(

            "Scan Complete",

            f"Found: {found} programs"

        )







    def scan_drive(self, drive):


        found = 0



        programs = {


            "chrome.exe":

            "Google Chrome",



            "msedge.exe":

            "Microsoft Edge",



            "Telegram.exe":

            "Telegram",



            "WINWORD.EXE":

            "Word",



            "EXCEL.EXE":

            "Excel",



            "Discord.exe":

            "Discord",



            "Steam.exe":

            "Steam"

        }




        try:


            for root, dirs, files in os.walk(drive):



                # пропуск системных папок


                dirs[:] = [

                    d for d in dirs

                    if d not in [

                        "Windows",

                        "$Recycle.Bin",

                        "System Volume Information"

                    ]

                ]



                for file in files:



                    if file in programs:


                        name = programs[file]


                        full_path = os.path.join(

                            root,

                            file

                        )



                        self.save_program(

                            name,

                            full_path

                        )


                        found += 1




        except:


            pass



        return found





    def save_program(self, name, path):


        for profile in self.programs:


            if name in self.programs[profile]:


                if self.programs[profile][name] == "":


                    self.programs[profile][name] = path
                        # ---------- SAVE DATA ----------


    def save_data(self):


        with open(

            SETTINGS_FILE,

            "w",

            encoding="utf-8"

        ) as file:


            json.dump(

                {

                    "theme": self.theme

                },

                file,

                indent=4

            )




        with open(

            PROFILE_FILE,

            "w",

            encoding="utf-8"

        ) as file:


            json.dump(

                self.programs,

                file,

                indent=4

            )







    # ---------- LOAD DATA ----------


    def load_data(self):


        if os.path.exists(SETTINGS_FILE):


            try:


                with open(

                    SETTINGS_FILE,

                    "r",

                    encoding="utf-8"

                ) as file:


                    data = json.load(file)


                    self.theme = data.get(

                        "theme",

                        "Black"

                    )


            except:


                pass





        if os.path.exists(PROFILE_FILE):


            try:


                with open(

                    PROFILE_FILE,

                    "r",

                    encoding="utf-8"

                ) as file:


                    self.programs = json.load(file)



            except:


                pass






    # ---------- CHANGE THEME ----------


    def change_theme(self, theme):


        self.theme = theme


        self.apply_theme()


        self.save_data()






    # ---------- APPLY THEME ----------


    def apply_theme(self):


        themes = {


            "Black": (

                "#181818",

                "white",

                "#ff4fa3"

            ),



            "White": (

                "white",

                "black",

                "#ff1493"

            ),



            "Light Pink": (

                "#ffd6e8",

                "black",

                "#ff1493"

            ),



            "Light Green": (

                "#d9ffd0",

                "black",

                "#32cd32"

            )

        }



        bg, fg, accent = themes[self.theme]



        self.root.configure(

            bg=bg

        )



        for widget in self.root.winfo_children():


            try:


                widget.configure(

                    bg=bg,

                    fg=fg

                )


            except:


                pass




        self.title.configure(

            fg=accent

        )
        # ---------- START APP ----------


if __name__ == "__main__":


    root = tk.Tk()


    app = SmartLauncher(root)


    root.mainloop()

   
        
