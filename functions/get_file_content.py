import os

def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        # print(f"working_dir_abs: {working_dir_abs}")
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # print(f"target_dir: {target_dir}")
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        # print(f"valid_target_dir: {valid_target_dir}")
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        valid_directory = os.path.isfile(target_dir)
        if not valid_directory:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        item_info = ''
        for item in os.listdir(target_dir):
            item_path = f"{target_dir}/{item}"
            if item_info == '':
                item_info = f"- {item}: file_size={os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)}"
            else:
                 item_info += f"\n- {item}: file_size={os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)}"
        return item_info
    except Exception as e:
            return f"- {item}: file_size={os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)}"
    except Exception as e:
        print(f"Error: {e}")