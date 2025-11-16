import os
import shutil

from datetime import datetime

source_dir='./'
backup_dir='./D://backups/'

#linux
#sourcesource_dir='/home/manish/developer'
#backup_dir='.'/home/manish/backup'
#create backup directory if now created

os.makedirs(backup_dir,exist_ok=True)
timestamp=datetime.now().strftime("%d-%m-%Y_%H-%M-%S")

#backupfile name
backup_fil_name=f"backup-{timestamp}"
backup_path=os.path.join(backup_dir,backup_fil_name)
shutil.make_archive(backup_path,'zip',source_dir)
print("Backup created successfully")
