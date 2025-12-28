import os
import subprocess

FREECAD_CMD = r"C:\Program Files\FreeCAD 1.0\bin\freecad.exe" # Replace with path to your freecad.exe file
BASE_FOLDER = r"C:\Users\...\AppData\Roaming\FreeCAD\Mod\parts_library" # Replace with path to folder containing the CAD files
MACRO_PATH = r"C:\Users\...\Data\Roaming\FreeCAD\Macro\sketchandpic.FCMacro" # Replace with path to your macro

# Function to run macro on a file using FreeCADCmd
def run_macro_on_file(fcstd_path):
    print(f"\n>>> Processing: {fcstd_path}")

    # Create a temporary Python snippet to be executed by FreeCADCmd
    temp_script = f"""
import FreeCAD as App
import FreeCADGui as Gui

doc = App.openDocument(r"{fcstd_path}")
App.setActiveDocument(doc.Name)
Gui.ActiveDocument = Gui.getDocument(doc.Name)

exec(open(r"{MACRO_PATH}").read())

doc.save()
App.closeDocument(doc.Name)
"""

    temp_path = os.path.join(os.getcwd(), "_temp_run_macro.py")
    with open(temp_path, "w", encoding="utf-8") as f:
        f.write(temp_script)

    # Run it through FreeCADCmd
    result = subprocess.run(
        [FREECAD_CMD, temp_path],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print(f"Finished: {fcstd_path}")
    else:
        print(f"Error processing {fcstd_path}:")
        print(result.stderr)

    # Clean up temporary file
    try:
        os.remove(temp_path)
    except OSError:
        pass

# Walk through folder containing CAD files
for root, _, files in os.walk(BASE_FOLDER):
    for filename in files:
        if filename.lower().endswith(".fcstd"):
            fcstd_file = os.path.join(root, filename)
            try:
                run_macro_on_file(fcstd_file)
            except Exception as e:
                print(f"❌ Exception with {fcstd_file}: {e}")

print("\nAll files processed.")
