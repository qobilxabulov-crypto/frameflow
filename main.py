
import os

FOLDERS = [
    "01_Video",
    "02_Audio",
    "03_Images",
    "04_Graphics",
    "05_Project",
    "06_Export"
]

def create_project():
    project_name = input("Loyiha nomini kiriting: ").strip()

    if not project_name:
        print("Loyiha nomi kiritilmadi!")
        return

    os.makedirs(project_name, exist_ok=True)

    for folder in FOLDERS:
        os.makedirs(os.path.join(project_name, folder), exist_ok=True)

    print("\nFrameFlow: Loyiha muvaffaqiyatli yaratildi!")
    print("Barcha papkalar tayyor.")

if __name__ == "__main__":
    create_project()
