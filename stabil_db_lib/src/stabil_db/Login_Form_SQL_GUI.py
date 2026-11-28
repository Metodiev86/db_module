import customtkinter as ctk
import socket
import tkinter as tk
from PIL import Image, ImageTk
import os
import re
from pathlib import Path
from sqlalchemy import make_url, create_engine
from sqlalchemy.engine import URL
from tkinter import messagebox


username = os.environ.get("DB_USERNAME")
password = os.environ.get("DB_PASSWORD")
password_2 = os.environ.get("DB_PASSWORD_2")
disable_string = {"fg_color": "#dbdbdb", "text_color": "#7a7a7a"}

class App(ctk.CTk):
    """Main application window"""
    SERVERE = ''
    DATABASE = ''
    USERNAME = ''
    PASSWORD = ''
    PASSWORD_2 = ''

    def __init__(self):
        """Initialize the application window"""
        super().__init__()  # Set appearance mode and default color theme
        ctk.set_appearance_mode("system")  # Options: "light", "dark", "system"
        ctk.set_default_color_theme("blue")  # Options: "blue", "green", "dark-blue"

        self.connection_string = ""

        self.title("Database Log-in")
        self.geometry("600x400")

        # Set background color
        self.configure(fg_color="#cfcfcf")  # Dynamic background color

        # Configure grid layout (4x4) for better responsiveness
        self.grid_columnconfigure((0, 1, 2, 3), weight=1)
        self.grid_rowconfigure((0, 1, 2, 3), weight=1)

        # Create assets directory if it doesn't exist
        CURRENT_DIR = Path(__file__).parent
        assets_dir = CURRENT_DIR / "assets"
        assets_dir.mkdir(exist_ok=True)

        # Store references to images to prevent garbage collection
        self._image_references = []

        # Create all widgets and components
        self.create_widgets()

    def create_widgets(self):
        """Create and place all widgets"""
        self.frame_Server_DB = ctk.CTkFrame(self, width=394, height=139, corner_radius=8, fg_color="#cfcfcf",
                                            border_width=6, border_color="#e2e8f0")
        self.frame_Server_DB.place(x=18, y=14)
        self.txt_Server = ctk.CTkEntry(self, width=246, height=35, corner_radius=8, fg_color="#ffffff",
                                       text_color="#000000", border_width=1, border_color="#e2e8f0",
                                       placeholder_text="localhost", font=("Arial", 12, "bold"))
        self.txt_Server.place(x=125, y=33)
        self.txt_Server.insert(0, socket.gethostname())
        self.lbl_Server = ctk.CTkLabel(self, text="Server", width=58, height=35, corner_radius=6,
                                       fg_color="#cfcfcf", text_color="#000000", font=("Arial", 12, "bold"))
        self.lbl_Server.place(x=45, y=34)
        self.lbl_Database = ctk.CTkLabel(self, text="Database", width=58, height=35, corner_radius=8,
                                         fg_color="#cfcfcf", text_color="#000000", font=("Arial", 12, "bold"))
        self.lbl_Database.place(x=44, y=90)
        self.txt_Database = ctk.CTkEntry(self, width=246, height=35, corner_radius=8, fg_color="#ffffff",
                                         text_color="#000000", border_width=1, border_color="#e2e8f0",
                                         placeholder_text="StabiDi", font=("Arial", 12, "bold"))

        self.txt_Database.place(x=124, y=90)
        self.frame_User_Pass = ctk.CTkFrame(self, width=384, height=119, corner_radius=8, fg_color="#cfcfcf",
                                            border_width=4, border_color="#e2e8f0")
        self.frame_User_Pass.place(x=23, y=212)
        self.txt_User = ctk.CTkEntry(self, width=246, height=35, corner_radius=8, fg_color="#ffffff",
                                     text_color="#000000", border_width=1, border_color="#e2e8f0",
                                     placeholder_text="Enter text...", font=("Arial", 12, "bold"))
        self.txt_User.place(x=135, y=227)
        self.txt_User.insert(0, 'sa')
        self.txt_Password = ctk.CTkEntry(self, width=246, height=35, corner_radius=8, fg_color="#ffffff",
                                         text_color="#000000", border_width=1, border_color="#e2e8f0",
                                         placeholder_text="Enter text...", font=("Arial", 12, "bold"), show='*')
        self.txt_Password.insert(0, password)
        self.txt_Password.place(x=137, y=275)
        self.lbl_User = ctk.CTkLabel(self, text="Username", width=65, height=35, corner_radius=6,
                                     fg_color="#cfcfcf", text_color="#000000", font=("Arial", 12, "bold"))
        self.lbl_User.place(x=46, y=227)
        self.lbl_Pass = ctk.CTkLabel(self, text="Password", width=67, height=35, corner_radius=6,
                                     fg_color="#cfcfcf", text_color="#000000", font=("Arial", 12, "bold"))
        self.lbl_Pass.place(x=47, y=278)
        self.chBox_Windows_Aftentification = ctk.CTkCheckBox(self, text="Windows Aftentification", width=120, height=30,
                                                             fg_color="#3b82f6", hover_color="#2f68c5", text_color="#000000",
                                                             border_color="#e2e8f0", font=("Arial", 12, "bold"), command=self.chBox_Windows_Aftentification_Cheked)
        self.chBox_Windows_Aftentification.place(x=426, y=71)
        self.chBox_Windows_Aftentification.select()
        self.btn_Connect = ctk.CTkButton(self, text="Connect", width=138, height=50, corner_radius=8,
                                         fg_color="#16e31a", hover_color="#12b615", text_color="#000000",
                                         border_width=1, border_color="#e2e8f0", font=("Arial", 12, "bold"), command=self.btn_Connect_clicked)
        self.btn_Connect.place(x=421, y=220)
        self.btn_Cancel = ctk.CTkButton(self, text="Cancel", width=137, height=50, corner_radius=8,
                                        fg_color="#e10531", hover_color="#b40427", text_color="#000000",
                                        border_width=1, border_color="#e2e8f0", font=("Arial", 12, "bold"), command=self.btn_Cancel_clicked)
        self.btn_Cancel.place(x=423, y=278)

        self.txt_Database.insert(0, 'StabiDi_Original')

        self.txt_User.configure(state='disable')
        self.txt_Password.configure(state='disable')
        self.txt_User.configure(**disable_string)
        self.txt_Password.configure(**disable_string)


    def chBox_Windows_Aftentification_Cheked(self):
        if self.chBox_Windows_Aftentification.get() == 1:
            self.txt_Server.delete(0,tk.END)
            self.txt_Server.insert(0, socket.gethostname())
            self.txt_User.configure(state='disable')
            self.txt_Password.configure(state='disable')
            self.txt_User.configure(**disable_string)
            self.txt_Password.configure(**disable_string)
        else:
            self.txt_Server.delete(0,tk.END)
            self.txt_Server.insert(0, '192.168.50.100')
            self.txt_User.configure(state='normal')
            self.txt_Password.configure(state='normal')
            self.txt_User.configure(fg_color="#ffffff", text_color="#000000")
            self.txt_Password.configure(fg_color="#ffffff", text_color="#000000")

    def btn_Connect_clicked(self):
        """Валидира въведените данни и построява connection string. При невалидни данни показва грешка и НЕ затваря формата."""

        server = self.txt_Server.get().strip()
        database = self.txt_Database.get().strip()
        username = self.txt_User.get().strip()
        password = self.txt_Password.get()  # паролата не се trim-ва - интервали могат да са част от нея

        is_windows_auth = self.chBox_Windows_Aftentification.get() == 1

        # -----------------------------------------------------------
        # Валидация
        # -----------------------------------------------------------
        errors = []

        if not server:
            errors.append("Полето 'Server' не може да бъде празно.")
        elif not re.match(r'^[A-Za-z0-9_.\-\\]+(?:,\d+)?$', server):
            # позволява имена на хостове, IP адреси, named instances (SERVER\INSTANCE) и порт (SERVER,1433)
            errors.append("Полето 'Server' съдържа невалидни символи.")

        if not database:
            errors.append("Полето 'Database' не може да бъде празно.")
        elif not re.match(r'^[A-Za-z0-9_\-]+$', database):
            errors.append("Полето 'Database' съдържа невалидни символи (позволени: букви, цифри, '_', '-').")

        if not is_windows_auth:
            if not username:
                errors.append("Полето 'Username' не може да бъде празно при SQL Authentication.")
            if not password:
                errors.append("Полето 'Password' не може да бъде празно при SQL Authentication.")

        if errors:
            messagebox.showerror("Невалидни данни", "\n".join(errors))
            return

        # -----------------------------------------------------------
        # Построяване на connection string
        # -----------------------------------------------------------
        self.SERVERE = socket.gethostname() if is_windows_auth else server
        self.DATABASE = database
        self.USERNAME = username
        self.PASSWORD = password
        self.PASSWORD_2 = password_2

        driver = "ODBC+Driver+17+for+SQL+Server"

        if is_windows_auth:
            connection_url = URL.create(
                drivername="mssql+pyodbc",
                host=self.SERVERE,
                database=self.DATABASE,
                query={"driver": "ODBC Driver 17 for SQL Server", "Trusted_Connection": "yes"}
    )
        else:
            # escape-ване на потребител и парола - защитава от счупен connection
            # string при специални символи (@ : / # ? и др.)
            connection_url = URL.create(
                drivername="mssql+pyodbc",
                username=self.USERNAME,
                password=self.PASSWORD_2,  # SQLAlchemy сам ще направи правилното escape-ване
                host=self.SERVERE,
                database=self.DATABASE,
                query={"driver": "ODBC Driver 17 for SQL Server"}
            )

        # -----------------------------------------------------------
        # Финална проверка - самата библиотека валидира синтаксиса на URL-а
        # -----------------------------------------------------------
        try:
            self.connection_string = connection_url.render_as_string(hide_password=False)
        except Exception as e:
            messagebox.showerror(
                "Грешка в connection string",
                f"Построеният connection string е невалиден:\n{e}",
            )
            self.connection_string = ""
            return

        self.withdraw()
        self.quit()  # затваряме формата само при успешна валидация


    def btn_Cancel_clicked(self):
        self.withdraw()
        self.quit()

    def load_image(self, path, size):
        """Load an image, resize it and return as CTkImage"""
        try:
            # Handle path as string or Path object
            path_str = str(path)

            # Check if image file exists
            if os.path.exists(path_str):
                img = Image.open(path_str)
                img = img.resize(size, Image.LANCZOS if hasattr(Image, 'LANCZOS') else Image.ANTIALIAS)
                ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=size)
                self._image_references.append(ctk_img)  # Keep reference
                return ctk_img
            else:
                print(f"Image file not found: {path_str}")
                # Use placeholder image
                placeholder_path = "assets/placeholder.png"
                if os.path.exists(placeholder_path):
                    img = Image.open(placeholder_path)
                    img = img.resize(size, Image.LANCZOS if hasattr(Image, 'LANCZOS') else Image.ANTIALIAS)
                    ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=size)
                    self._image_references.append(ctk_img)
                    return ctk_img
                else:
                    # Create a fallback colored rectangle
                    img = Image.new('RGB', size, color='#3B82F6')  # Blue color as placeholder
                    ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=size)
                    self._image_references.append(ctk_img)
                    return ctk_img
        except Exception as e:
            print(f"Error loading image '{path}': {e}")
            # Create a colored rectangle with error indication
            try:
                img = Image.new('RGB', size, color='#FF5555')  # Red color for error
                ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=size)
                self._image_references.append(ctk_img)
                return ctk_img
            except Exception as e2:
                print(f"Failed to create error placeholder: {e2}")
                # Last resort - return None and let CustomTkinter handle it
                return None

    def form_destroy(self):
        self.destroy()

def return_Connection_string():
    """Връща connection string за sqlalchemy"""
    app = App()
    app.mainloop()
    return app.connection_string

def return_engine(fast=False):
    """Връща engine за sqlalchemy с активиран fast_executemany
    :param fast: светкавичното изпълнение е активирането на fast_executemany = True на ниво курсор. Това кара pyodbc да изпрати целия масив от данни в един-единствен мрежов пакет директно към SQL Server. При класическия метод (False) Python прави динамично преобразуване на типовете за всеки ред. При fast_executemany=True данните се изпращат в "суров" C-буфер. Ако има дори един ред с несъвпадащ тип (напр. None в колона, очакваща определен тип, или твърде дълъг стринг), MS SQL Server връща грешка за целия пакет."""
    app = App()
    app.mainloop()
    return create_engine(app.connection_string, fast_executemany=fast)

def return_Connection_string_pyodbc():
    """Връща connection string за pyodbc"""
    app = App()
    app.mainloop()
    try:
        url = make_url(app.connection_string)
        driver = url.query.get("driver", "ODBC Driver 17 for SQL Server")
        is_windows_auth = url.query.get("Trusted_Connection", "no").lower() in ("yes", "true", "1")

        parts = [
            f"DRIVER={{{driver}}};",
            f"SERVER={url.host};",
            f"DATABASE={url.database};",
        ]
        if is_windows_auth:
            parts.append("Trusted_Connection=yes;")
        else:
            if url.username:
                parts.append(f"UID={url.username};")
            if url.password:
                parts.append(f"PWD={url.password};")
        odbc_conn_string = "".join(parts)
    except Exception as e:
        messagebox.showerror("Грешка", f"Грешка не може да бъде създаден connection_string: {e}")
        return None
    return odbc_conn_string

def return_Connection_pyodbc():
    """Връща връзката към базата данни в формат pyodbc"""
    app = App()
    app.mainloop()
    try:
        engine = create_engine(app.connection_string)
        raw_conn = engine.raw_connection()
    except Exception as e:
        messagebox.showerror("Грешка", f"Грешка не може да бъде създадена връзка: {e}")
        return None
    return raw_conn


if __name__ == '__main__':
    try:
        print(return_Connection_string())
        print(return_Connection_string_pyodbc())
        print(return_Connection_pyodbc())

    except Exception as e:
       print(f"Error running application: {e}")
       import traceback
       traceback.print_exc()