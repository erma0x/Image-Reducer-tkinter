# ImageReducer

<img src="./documentation/logo.png" width="300">

## Description

ImageReducer is a powerful tool for optimizing image quality and dimensions. This project enables web resource optimization by minimizing the size of graphic assets, particularly images that could slow down your website. With this tool, you can reduce image file sizes by up to 20 times without significantly affecting resolution or visual quality.

## Features

- **Batch Processing**: Process entire folders of images at once
- **Multiple Format Support**: Handles PNG, JPG, JPEG, GIF, BMP, TIFF, and WebP formats
- **Smart Compression**: Format-specific optimization for best results
- **Aspect Ratio Preservation**: Maintains original image orientation and proportions
- **Quality Control**: Adjustable compression levels (0-100%)
- **Size Control**: Optional maximum dimension limiting
- **Multiple Versions**: Terminal, GUI (Tkinter/PyQt6), and web versions available

## Configurable Parameters

The tool allows you to customize the following variables:

- **Maximum Dimension** (pixels): The maximum size for the longest side of an image. Typically set to 1920 pixels or less, as higher resolutions don't provide significant visual benefits for web use.

- **Desired Quality** (0-100%): The compression level to maintain good image quality. Values close to 100% preserve nearly identical quality with minimal file size reduction, while values near 0% provide substantial compression but may affect image resolution.

- **Input Folder**: The directory containing all images that need to be optimized.

- **Output Folder**: The destination directory for all processed images.

## Installation

### Requirements

```bash
pip install Pillow
pip install tkinter  # Usually included with Python
```

### **Tkinter Version**

This version features a minimal GUI built with the Tkinter library. The interface allows you to manually enter compression settings, maximum quality in pixels, and select input/output folders.

![Tkinter Version](./example.PNG)

**Usage:**
```bash
python image_reducer.py
```

The GUI provides:
- Input folder selection
- Output folder selection
- Quality slider (0-100)
- Maximum dimension input (optional)
- Start processing button

---

## Creating Executable Files

### Method 1: PyInstaller

You can create standalone executable files (.exe) from Python scripts using **PyInstaller**. This generates a complete executable that can be used more easily without requiring Python installation.

```bash
pyinstaller ./image_reducer.py --onefile
```

**Note:** Your antivirus software might flag or remove the generated .exe file as it may be detected as potentially dangerous. This is a common false positive with PyInstaller executables.

### Method 2: Auto-Py-To-Exe

For a more user-friendly approach, you can use a graphical tool to facilitate the conversion to an executable file.

```bash
pip install auto-py-to-exe
auto-py-to-exe
```

More information: [https://pypi.org/project/auto-py-to-exe/](https://pypi.org/project/auto-py-to-exe/)

## How It Works

The tool processes images by:

1. **Reading** all supported image files from the input folder
2. **Resizing** images based on the maximum dimension parameter (if specified)
   - Maintains aspect ratio
   - Resizes based on the longest side (width or height)
3. **Compressing** images using format-specific optimization:
   - **JPEG/JPG**: Uses quality parameter with optimization enabled
   - **PNG**: Uses maximum compression level (9) with optimization
   - **WebP**: Uses quality parameter with method 6 for best compression
   - **Other formats**: Uses quality parameter with standard compression
4. **Saving** optimized images to the output folder

## Use Cases

- **Web Development**: Optimize images for faster page load times
- **Mobile Applications**: Reduce app size by compressing image assets
- **Email Attachments**: Make images smaller for easier sharing
- **Storage Optimization**: Reduce disk space usage for image collections
- **Bandwidth Optimization**: Lower data transfer costs and improve user experience

## Supported Image Formats

- PNG (Portable Network Graphics)
- JPG/JPEG (Joint Photographic Experts Group)
- GIF (Graphics Interchange Format)
- BMP (Bitmap)
- TIFF (Tagged Image File Format)
- WebP (Web Picture format)

## Error Handling

The tool includes comprehensive error handling for:
- Invalid folder paths
- Corrupted image files
- Invalid quality or dimension values
- File access permissions issues

All errors are logged to the console with descriptive messages.

## Performance Tips

- **For web images**: Use quality 75-85 and max dimension 1920px
- **For thumbnails**: Use quality 70-80 and max dimension 500px
- **For high-quality prints**: Use quality 90-95 and no dimension limit
- **For maximum compression**: Use quality 60-70 and appropriate dimension limits

## License

This project is available for personal and commercial use.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.

## Author

Created for web optimization and image processing tasks.

---

**Note**: Always keep backups of your original images before processing, as the compression is irreversible.