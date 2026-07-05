import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            raise Exception(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        
        if not os.path.isdir(target_dir):
            raise Exception(f'Error: "{directory}" is not a directory')
        
        dir_items = []
        for item in os.listdir(target_dir):
            item_dir = target_dir + '/' + item
            dir_items.append(
                f" - {item}: file_size={os.path.getsize(item_dir)}, is_dir={os.path.isdir(item_dir)}"
            )
        
        return "\n".join(dir_items)
    except Exception as e:
        return f"Error: {e}"