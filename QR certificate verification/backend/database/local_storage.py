import os

class LocalStorage:
    def save_file(self, file_path, content):
        # Ensure directory exists
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'wb') as f:
            f.write(content)
    
    def load_file(self, file_path):
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"{file_path} does not exist")
        with open(file_path, 'rb') as f:
            return f.read()
