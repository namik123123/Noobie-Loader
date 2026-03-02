import os

workspace = os.path.join(os.path.expanduser("~"), "Desktop", "Noobie-Loader")
os.makedirs(workspace, exist_ok=True)
print(workspace)

current_dir = workspace

while True:
    cmd = input("noobie> ").strip()



    if cmd == "exit":
        break
    elif cmd.startswith("say "):
        massage = cmd[4:].strip()
        if massage.startswith('"') and massage.endswith('"'):
            massage = massage[1:-1]
            print(massage.strip('"'))
        else:
             print("Invalid command. Usage: say \"text to print\"")
    elif cmd == "help":
        print("Available commands:")
        print("say = prints text to cmd text must be in quotes")
        print("help = shows this message")
        print("exit = exits noobie-loader")
        print("clear = clears the console")
        print("list = lists files in Noobie-Loader")
        print("create [filename] = creates a new file in Noobie-Loader")
        print("delete [filename] = deletes a file in Noobie-Loader")
        print("edit [filename] = edits a file in Noobie-Loader")
        print("view [filename] = views the content of a file in Noobie-Loader")
        print("version = shows the version of Noobie-Loader")
        print("cd [foldername] = changes the current directory to the specified folder in Noobie-Loader")
        print("mkdir [foldername] = creates a new folder in Noobie-Loader")
        print("move [filename] [destination_folder] = moves a file to a specified folder in Noobie-Loader")
        print("rename [old_filename] [new_filename] = renames a file in Noobie-Loader")
    elif cmd.startswith("cd "):
        folder = cmd[3:].strip()

        if folder == "..":
            parent = os.path.abspath(os.path.join(current_dir, ".."))
            if parent.startswith(workspace):
                current_dir = parent
            else:
                print("Cannot navigate above the workspace directory.")
        else:
            new_path = os.path.join(current_dir, folder)
            if os.path.isdir(new_path) and new_path.startswith(workspace):
                current_dir = new_path
            else:
                pass            
    elif cmd.startswith("create "):
        filename = cmd[7:].strip()
        filepath = os.path.join(workspace, filename)
        if os.path.exists(filepath):
            print(f"File '{filename}' already exists.")
        else:
            with open(filepath, 'w') as f:
                f.write("")
            print(f"File '{filename}' created successfully.")
    elif cmd.startswith("mkdir "):
        folder_name = cmd[6:].strip()

        if folder_name == "":
            print("Invalid command. Usage: mkdir [foldername]")
        else:
            folder_path = os.path.join(workspace, folder_name)
            if os.path.exists(folder_path):
                print(f"Folder '{folder_name}' already exists.")
            else:
                os.makedirs(folder_path)
                print(f"Folder '{folder_name}' created successfully.")
    elif cmd.startswith("move "):
        parts = cmd.split()
        if len(parts) != 3:
            print("Invalid command. Usage: move [filename] [destination_folder]")
        else:
            src = parts[1]
            dst = parts[2]

            src_path = os.path.join(workspace, src)
            dst_path = os.path.join(workspace, dst)

            if os.path.isdir(dst_path):
                dst_path = os.path.join(dst_path,os.path.basename(src))
            
            try:
                os.rename(src_path, dst_path)
                print(f"'{src}' moved to '{dst}' successfully.")
            
            except FileNotFoundError:
                print(f"File '{src}' does not exist.")

            except Exception as e:
                    print(f"Error moving file: {e}")
    elif cmd.startswith("delete "):
        filename = cmd[7:].strip()
        filepath = os.path.join(workspace, filename)
        if os.path.exists(filepath):
            os.remove(filepath)
            print(f"File '{filename}' deleted successfully.")
        else:
            print(f"File '{filename}' does not exist.")
    elif cmd.startswith("rename "):
        parts = cmd[7:].strip().split()
        if len(parts) != 2:
            print("Invalid command. Usage: rename [old_filename] [new_filename]")
            continue
        old_filename, new_filename = parts
        old_filepath = os.path.join(workspace, old_filename)
        new_filepath = os.path.join(workspace, new_filename)
        if not os.path.exists(old_filepath):
            print(f"File '{old_filename}' does not exist.")
        elif os.path.exists(new_filepath):
            print(f"File '{new_filename}' already exists.")
        else:
            os.rename(old_filepath, new_filepath)
            print(f"File '{old_filename}' renamed to '{new_filename}' successfully.")
    elif cmd.startswith("edit "):
        filename = cmd[5:].strip()
        filepath = os.path.join(workspace, filename)
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                content = f.read()
            print(f"Current content of '{filename}':")
            print(content)
            print("Enter new content (type ':end' on a new line to finish):")   
            new_content = []
            while True:
                line = input()
                if line.strip() == ":end":
                    break
                new_content.append(line)
            with open(filepath, 'w') as f:
                f.write('\n'.join(new_content))
            print(f"File '{filename}' updated successfully.")
        else:
            print(f"File '{filename}' does not exist.")
    elif cmd == "version":
        print("Noobie-Loader version 1.0")
    elif cmd.startswith("copy "):
        parts = cmd[5:].strip().split()
        if len(parts) != 2:
            print("Invalid command. Usage: copy [source_filename] [destination_filename]")
            continue
        source_filename, destination_filename = parts
        source_filepath = os.path.join(workspace, source_filename)
        destination_filepath = os.path.join(workspace, destination_filename)
        if not os.path.exists(source_filepath):
            print(f"File '{source_filename}' does not exist.")
        elif os.path.exists(destination_filepath):
            print(f"File '{destination_filename}' already exists.")
        else:
            with open(source_filepath, 'r') as src_file:
                content = src_file.read()
            with open(destination_filepath, 'w') as dest_file:
                dest_file.write(content)
            print(f"File '{source_filename}' copied to '{destination_filename}' successfully.")
    elif cmd.startswith("run "):
        filename = cmd[4:].strip()
        filepath = os.path.join(workspace, filename)
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                code = f.read()
            try:
                exec(code)
            except Exception as e:
                print(f"Error executing '{filename}': {e}")
        else:
            print(f"File '{filename}' does not exist.")
    elif cmd.startswith("view "):
        filename = cmd[5:].strip()
        filepath = os.path.join(workspace, filename)
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                content = f.read()
            print(f"Content of '{filename}':")
            print(content)
        else:
            print(f"File '{filename}' does not exist.")
    elif cmd == "clear":
        os.system('cls' if os.name == 'nt' else 'clear')
    elif cmd == "list":
        try:
            for item in os.listdir(current_dir):
                print(item)
        except FileNotFoundError:
            print("Current directory does not exist.")
    pass    
else:
    print(f"Unknown command: {cmd} ")

