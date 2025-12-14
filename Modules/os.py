import os 

cwd=os.getcwd()
lst=os.listdir()

print ("Current working directory :", cwd)
print("Print list dir", lst)

#check new_dir is created or not if not create it

new_dir="demo.dir"
if not os.path.exists(new_dir):
    os.makedirs(new_dir)
    print(f"Created directory :", new_dir)

#Rename the diectory
rename=r"rename.dir"
os.rename(new_dir, rename)
print(f"Directory {new_dir} renamed as {rename}")

#Remove 
os.removedirs(rename)
print(rename, "Directory is removed")


# Home directory Envs
print(f"Home Directory: {os.getenv('HOME')}")