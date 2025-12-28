# FreeCAD Sketch Parser

Convert FreeCAD sketches to Python scripts and screenshots for AI training in CAD applications.

## Overview

This project provides FreeCAD macros and Python utilities to automatically extract sketches from FreeCAD parts and generate:
- **Python scripts** that recreate the sketches programmatically
- **Screenshots** of the sketches for visual reference
- **Batch processing** capabilities for large-scale sketch extraction

The generated outputs are designed to be used as training data for machine learning models in CAD/CAM applications.

## Features

✨ **Sketch-to-Python Conversion**: Automatically converts FreeCAD sketch geometry and constraints into executable Python code

📸 **Sketch Screenshots**: Captures high-quality screenshots of sketches with proper visibility and viewport settings


🎯 **Constraint Preservation**: Maintains all sketch constraints (coincident, distance, angle, tangent, etc.)

🏗️ **Geometry Support**: Handles lines, circles, arcs, ellipses, B-splines, and other geometric elements

## Components

### FreeCAD Macros

1. **sketch_parser.FCMacro** - Core sketch parsing functionality
   - Exports sketch geometry and constraints
   - Generates Python scripts to recreate sketches
   - Can be run on individual sketches or batch process

2. **sketch_parser_with photos.FCMacro** - Enhanced version with screenshots
   - All features of sketch_parser.FCMacro
   - Automatically captures screenshots of each sketch
   - Optimizes viewport and visibility for proper image capture
   - Includes screenshot filename management

3. **new_ObjectsToPython.FCMacro** - Additional object export utilities
   - Extended object property preservation
   - Support for various FreeCAD object types

### Python Scripts

- **batch_run_macro.py** - Batch processing script
  - Automates running macros on multiple FreeCAD documents
  - Processes entire directories of .FCStd files
  - Generates organized output folders

## Installation

### Requirements

- FreeCAD 0.19 or later
- Python 3.9+
- Operating System: Windows, macOS, or Linux

### Setup

1. Clone or download this repository
2. Copy the `.FCMacro` files to your FreeCAD macros folder (usually at-):
   - Windows: `C:\Users\<YourUsername>\AppData\Roaming\FreeCAD\Macro`
   - macOS: `~/Library/Application Support/FreeCAD/Macro`
   - Linux: `~/.FreeCAD/Macro`

3. Ensure Python runner scripts have proper permissions (Windows: no additional steps needed)

## Usage

### Using Batch Processing (Preferred)

```bash
python batch_run_macro.py
```

The batch script processes all FreeCAD documents in a specified directory and generates:
- Python files for each sketch
- Screenshot images (optional)
- Processing logs

### Using FreeCAD GUI

1. Open a FreeCAD document containing sketches
2. Go to **Macro** > **Macros** in the FreeCAD menu
3. Select the desired macro:
   - `sketch_parser.FCMacro` - for Python script only
   - `sketch_parser_with photos.FCMacro` - for Python scripts + screenshots
4. Click **Execute**
5. Output files will be saved to the configured output folder

## Output

### Python Scripts

Generated Python scripts follow this structure:

```python
import FreeCAD as app
import Sketcher, Part
from FreeCAD import Vector, Placement

def createSketch_SketchName(doc):
    # Geometry definitions
    geo0 = Sketch.addGeometry(...)
    geo1 = Sketch.addGeometry(...)
    
    # Constraints
    Sketch.addConstraint(Sketcher.Constraint('Coincident', ...))
    Sketch.addConstraint(Sketcher.Constraint('Distance', ...))
    
    return Sketch

def make_doc():
    doc = app.newDocument('DocumentName')
    sketch = createSketch_SketchName(doc)
    doc.recompute()

make_doc()
```

These scripts can be executed independently to programmatically recreate sketches.

### Screenshots

High-resolution screenshots (1920x1080) are captured with:
- Proper viewport fitting
- All other objects hidden for focus
- White background
- PNG format

## Dataset

The generated sketches and training data are available on  my Hugging Face page:

**[FreeCAD_Sketches Dataset](https://huggingface.co/datasets/Yas1n/FreeCAD_Sketches)**

This dataset contains more than 3000 FreeCAD sketches with corresponding Python generation scripts

Perfect for training AI models for CAD/CAM applications, sketch recognition, and design automation.

## Supported Sketch Elements

### Geometry Types
- Lines and polylines
- Circles and arcs
- Ellipses and elliptical arcs
- B-spline curves
- Parabolas and hyperbolas
- Points

### Constraints
- Coincident
- Point-on-object
- Vertical/Horizontal
- Parallel/Perpendicular
- Tangent
- Equal
- Symmetric
- Block (fixed)
- Distance/DistanceX/DistanceY
- Angle
- Radius/Diameter
- Weight
- Internal alignment

## File Structure

```
freecad_sketch_parser/
├── sketch_parser.FCMacro              # Core macro
├── sketch_parser_with photos.FCMacro  # Macro with screenshots
├── batch_run_macro.py                 # Batch processing script
├── README.md                          # This file
├── generated_code_n_pics/             # Example outputs
    ├── *.py                           # Generated Python scripts
    └── *.png                          # Screenshot images
```

## Contributing

Contributions are welcome! Please feel free to:
- Report bugs or issues
- Suggest improvements
- Submit pull requests
- Contribute additional macro features

## Use Cases

- 🤖 **AI Training**: Generate training datasets for CAD recognition models
- 📚 **Sketch Documentation**: Automatically document sketch designs with code and images
- 🔧 **Design Automation**: Programmatically recreate and modify sketches
- 📊 **Batch Processing**: Export large numbers of sketches efficiently
- 🎓 **Educational**: Learn FreeCAD sketch structure through generated Python code

## Citation

Please refer to the HuggingFace page of the datasets for the citations

Dataset: [FreeCAD_Sketches on Hugging Face](https://huggingface.co/datasets/Yas1n/FreeCAD_Sketches)

