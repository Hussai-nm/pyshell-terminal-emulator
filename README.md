# PyShell – Python Terminal Emulator

PyShell is a Python-based terminal emulator that simulates a simplified Unix-like filesystem.
It allows users to create directories and files, navigate the filesystem, and persist state between sessions.

## Features
- Tree-based filesystem structure
- Directory navigation (`cd`, `pwd`)
- File and directory creation (`touch`, `mkdir`)
- Safe deletion (`rm`, `rmdir`)
- Recursive directory visualization (`tree`)
- Persistent storage using serialization

## Supported Commands
- `ls`
- `pwd`
- `cd <directory>`
- `mkdir <directory>`
- `touch <file>`
- `rm <file>`
- `rmdir <directory>`
- `tree`

## Technical Design
- Implemented using object-oriented programming
- Filesystem represented as a tree of nodes
- Parent-child relationships for traversal
- Recursive algorithms for tree display and path resolution

## How to Run
```bash
python pyshell.py
# or
python3 pyshell.py

