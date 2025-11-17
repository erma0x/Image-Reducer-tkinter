import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image


def reduce_image_size(input_folder, output_folder, max_dimension=None, quality=85):
    """
    Reduces the file size in bytes and optionally the physical dimensions
    of all images in a folder, maintaining the original orientation.
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for filename in os.listdir(input_folder):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp')):
            input_filepath = os.path.join(input_folder, filename)
            output_filepath = os.path.join(output_folder, filename)

            try:
                img = Image.open(input_filepath)
                original_format = img.format.lower() if img.format else None
                width, height = img.size
                
                if max_dimension is not None:
                    if width > height:  # Horizontal image
                        new_width = max_dimension
                        new_height = int((height / width) * new_width)
                    else:  # Vertical image
                        new_height = max_dimension
                        new_width = int((width / height) * new_height)
                
                    img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)

                # Optimized saving
                if original_format in ('jpeg', 'jpg'):
                    img.save(output_filepath, optimize=True, quality=quality)
                elif original_format == 'png':
                    img.save(output_filepath, optimize=True, compress_level=9)
                elif original_format == 'webp':
                    img.save(output_filepath, quality=quality, method=6)
                else:
                    img.save(output_filepath, quality=quality)

                print(f"Reduced: {filename}")

            except Exception as e:
                print(f"Error processing {filename}: {e}")


def start_reduction():
    input_folder = input_dir_var.get()
    output_folder = output_dir_var.get()

    try:
        desired_quality = int(quality_entry.get())
        if not 0 <= desired_quality <= 100:
            messagebox.showerror("Error", "Quality must be a value between 0 and 100.")
            return
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid numeric value for quality.")
        return

    max_dimension_str = max_size_entry.get()
    if max_dimension_str:
        try:
            max_dimension = int(max_dimension_str)
            if max_dimension <= 0:
                messagebox.showerror("Error", "Maximum dimension must be a positive value.")
                return
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid numeric value for maximum dimension.")
            return
    else:
        max_dimension = None

    if not os.path.isdir(input_folder):
        messagebox.showerror("Error", "Input folder is not valid.")
        return
    if not output_folder:
        messagebox.showerror("Error", "Please select an output folder.")
        return

    reduce_image_size(input_folder, output_folder, max_dimension, desired_quality)
    messagebox.showinfo("Completed", "Processing completed!")


def choose_input_folder():
    folder = filedialog.askdirectory()
    input_dir_var.set(folder)


def choose_output_folder():
    folder = filedialog.askdirectory()
    output_dir_var.set(folder)


# Create main window
root = tk.Tk()
root.title("Image Reduction")

# Variables to store folder paths
input_dir_var = tk.StringVar()
output_dir_var = tk.StringVar()

# Frame for input folder
input_frame = tk.Frame(root)
input_frame.pack(pady=10)
input_label = tk.Label(input_frame, text="Input Folder:")
input_label.pack(side=tk.LEFT)
input_entry = tk.Entry(input_frame, textvariable=input_dir_var, width=50, state='readonly')
input_entry.pack(side=tk.LEFT, padx=5)
input_button = tk.Button(input_frame, text="Browse", command=choose_input_folder)
input_button.pack(side=tk.LEFT)

# Frame for output folder
output_frame = tk.Frame(root)
output_frame.pack(pady=10)
output_label = tk.Label(output_frame, text="Output Folder:")
output_label.pack(side=tk.LEFT)
output_entry = tk.Entry(output_frame, textvariable=output_dir_var, width=50, state='readonly')
output_entry.pack(side=tk.LEFT, padx=5)
output_button = tk.Button(output_frame, text="Browse", command=choose_output_folder)
output_button.pack(side=tk.LEFT)

# Frame for desired quality
quality_frame = tk.Frame(root)
quality_frame.pack(pady=5)
quality_label = tk.Label(quality_frame, text="Desired Quality (0-100):")
quality_label.pack(side=tk.LEFT)
quality_entry = tk.Entry(quality_frame, width=10)
quality_entry.insert(0, "85")  # Default value
quality_entry.pack(side=tk.LEFT, padx=5)

# Frame for maximum dimension
max_size_frame = tk.Frame(root)
max_size_frame.pack(pady=5)
max_size_label = tk.Label(max_size_frame, text="Maximum Dimension (pixels, long side, optional):")
max_size_label.pack(side=tk.LEFT)
max_size_entry = tk.Entry(max_size_frame, width=10)
max_size_entry.pack(side=tk.LEFT, padx=5)

# Button to start reduction
start_button = tk.Button(root, text="Start Reduction", command=start_reduction)
start_button.pack(pady=20)

root.mainloop()
