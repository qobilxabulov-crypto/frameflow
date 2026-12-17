
import os
from datetime import datetime

FOLDERS = [
    "01_Video",
    "02_Audio",
    "03_Images",
    "04_Graphics",
    "05_Project",
    "06_Export"
]

def create_project():
    print("\n===== FRAMEFLOW =====")
    print("Professional Video Project Manager\n")

    project_name = input("Loyiha nomi: ").strip()

    if not project_name:
        print("Xatolik: Loyiha nomi kiritilmadi!")
        return

    safe_name = project_name
    date = datetime.now().strftime("%Y-%m-%d")
    folder_name = f"{safe_name}_{date}"

    if os.path.exists(folder_name):
        print("Bu loyiha allaqachon mavjud!")
        return

    os.makedirs(folder_name)

    for folder in FOLDERS:
        os.makedirs(os.path.join(folder_name, folder))

    print("\nFrameFlow: Loyiha muvaffaqiyatli yaratildi!")
    print(f"Manzil: {os.path.abspath(folder_name)}")
    print("Barcha papkalar tayyor.")

if __name__ == "__main__":
    create_project()
