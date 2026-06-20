import os
import shutil

os.makedirs("Images", exist_ok=True)
os.makedirs("Docs", exist_ok=True)

for filename in os.listdir("."):
    if filename.endswith(".png") or filename.endswith(".jpg"):
        shutil.move(filename, "Images")
        print("Moved image:", filename)
    elif filename.endswith(".pdf") or filename.endswith(".docx"):
        shutil.move(filename, "Docs")
        print("Moved document:", filename)

print("All files are organized!")