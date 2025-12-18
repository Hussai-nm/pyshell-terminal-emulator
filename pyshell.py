
import pickle

#class treenode
class TreeNode:
    def __init__(self, name, parent, is_directory):
        self.name = name 
        self.parent = parent 
        self.is_directory = is_directory
        if is_directory == True:
            self.children = []
        else:
            self.children = None
            
    def append_child(self, name, is_directory):
        if self.is_directory == True:
            self.children.append(TreeNode(name, self, is_directory))
    
    def is_root(self):
        if self.parent is None:
            return True
        else:
            return False


    def __str__(self):
        if self.is_directory:
            return f"{self.name} <directory>"
        else:
            return self.name

#creates the filesystem
class FileSystem:
    def __init__(self):
        self.root = TreeNode("", None, is_directory=True)
        self.current_directory = self.root

    def check_make_file(self, name):
        if self._has_child_with_name(name):
            raise ValueError(f"A child with the name '{name}' already exists.")
        
    def ls(self):
        for child in self.current_directory.children:
            print(child)

    def mkdir(self, dirname):
        self.check_make_file(dirname)
        self.current_directory.append_child(dirname, is_directory=True)

    def touch(self, name):
        self.check_make_file(name)
        self.current_directory.append_child(name, is_directory=False)

    def cd(self, name):
        if name == "..":
            if self.current_directory.is_root():
                raise ValueError("Cannot navigate above the root directory.")
            self.current_directory = self.current_directory.parent
        else:
            child = self._get_child_directory(name)
            if child is None:
                raise ValueError(f"No child directory with the name '{name}' exists.")
            self.current_directory = child

    def rm(self, filename):
        child = self._get_child_file(filename)
        if child is None:
            raise ValueError(f"No file with the name '{filename}' exists in the current directory.")
        if child.is_directory:
            raise ValueError(f"The item '{filename}' is a directory and cannot be removed.")
        self.current_directory.children.remove(child)

    def rmdir(self, dirname):
        child = self._get_child_directory(dirname)
        if child is None:
            raise ValueError(f"No directory with the name '{dirname}' exists in the current directory.")
        if not child.is_directory:
            raise ValueError(f"The item '{dirname}' is not a directory and cannot be removed using rmdir.")
        if child.children:
            raise ValueError(f"The directory '{dirname}' is not empty and cannot be removed using rmdir.")
        self.current_directory.children.remove(child)

    def tree(self):
        self._print_tree_recursive(self.current_directory, level=0)

    def pwd(self):
        path = self._build_path_backward(self.current_directory)
        print(f"Current Directory: /{path}")

    def _has_child_with_name(self, name):
        return any(child.name == name for child in self.current_directory.children)

    def _get_child_file(self, name):
        for child in self.current_directory.children:
            if child.name == name and not child.is_directory:
                return child
        return None

    def _get_child_directory(self, name):
        for child in self.current_directory.children:
            if child.name == name and child.is_directory:
                return child
        return None

    def _print_tree_recursive(self, node, level):
        print("\t" * level + str(node))
        if node.is_directory:
            for child in node.children:
                self._print_tree_recursive(child, level + 1)

    def _build_path_backward(self, node):
        if node.is_root():
            return ""
        return self._build_path_backward(node.parent) + node.name + "/"


#uses pickle to save the files
try:
    with open("file_system.bin", "rb") as file_source:
        file_system = pickle.load(file_source)
        print("File System loaded")
except:
    print("Creating a new file system: file doesn't exist or data file is out of date because FileSystem class changed")
    file_system = FileSystem()

#gives access to the commands and is the driver code
usr = ""
while usr != "quit":
    usr = input("$ ")
    if usr == "ls":
        file_system.ls()
    elif usr == "cd":
        file_system.cd()
    elif usr == "pwd":
        file_system.pwd()
    elif usr == "tree":
        file_system.tree()
    else:
        user_parts = usr.split()
        try:
            if user_parts[0] == "touch":
                file_system.touch(user_parts[1])
            elif user_parts[0] == "mkdir":
                file_system.mkdir(user_parts[1])
            elif user_parts[0] == "rm":
                file_system.rm(user_parts[1])
            elif user_parts[0] == "rmdir":
                file_system.rmdir(user_parts[1])
            else:
                print("unknown command")
        except:
            print("invalid syntax")