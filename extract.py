import os
import zipfile

def extract_zips():
    files = [f for f in os.listdir('.') if f.endswith('.zip')]
    print(f"Found ZIP files: {files}")
    for file in files:
        folder_name = file[:-4]
        if not os.path.exists(folder_name):
            os.makedirs(folder_name)
            print(f"Extracting {file} to {folder_name}...")
            with zipfile.ZipFile(file, 'r') as zip_ref:
                zip_ref.extractall(folder_name)
            print(f"Finished extracting {file}")
        else:
            print(f"Folder {folder_name} already exists. Skipping extraction.")

def print_structure():
    print("\n--- Directory Structure ---")
    for root, dirs, files in os.walk('.'):
        # Skip zip archives and .git/__pycache__ 
        if any(skip in root for skip in ['.git', '__pycache__', '.ipynb_checkpoints']):
            continue
        level = root.replace('.', '').count(os.sep)
        indent = ' ' * 4 * level
        subfolder = os.path.basename(root)
        if subfolder:
            print(f"{indent}[Dir] {subfolder}/")
        sub_indent = ' ' * 4 * (level + 1)
        for f in files:
            if f.endswith('.zip') or f == 'extract.py':
                continue
            fpath = os.path.join(root, f)
            size = os.path.getsize(fpath)
            print(f"{sub_indent}- {f} ({size} bytes)")

if __name__ == '__main__':
    extract_zips()
    print_structure()
