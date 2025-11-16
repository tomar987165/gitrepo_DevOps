import os

cwd=os.getcwd()

print("Current working directory: ", cwd)
print("List dir: ", os.listdir())

#creating a new directory

new_dir = "demo_folder"
if not os.path.exists(new_dir):
    os.mkdir(new_dir)
    print(f"created directory: ", new_dir)

#rename Directory
rename_dir="rename directory"
if not os.path.exists(rename_dir):
    os.rename(new_dir,rename_dir)
    print(f"rename {new_dir} to {rename_dir}")

#remove directory
os.rmdir(rename_dir)
print(f"removed {rename_dir}")
