import os

path = "D:\Shantanu 2026\Project\Kodbud Internship question"

files = os.listdir(path)

i = 1

for file in files:
    old_name = os.path.join(path, file)
    
    if os.path.isfile(old_name):
        name, ext = os.path.splitext(file)
        new_name = os.path.join(path, f"file_{i}{ext}")
        
        os.rename(old_name, new_name)
        i += 1

print("Done safely!")