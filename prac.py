num_files = int(input("Enter the number of files to create: "))
if num_files >= 15 :
    print("Too many files")
    print("can not make these  many files at onece")
elif num_files <= 0 :
    print("Invalid number of files")
else :
    print(f"Creating {num_files} files...")

print("File creation process completed.")

