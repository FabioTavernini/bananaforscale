# BananaForScale

A FreeCAD addon that inserts real-world reference objects into your document so you always have something to compare against.

![readme-screenshot](Resources/Media/readmescreenshot.png)


## Installation

Install via the FreeCAD Addon Manager, then **restart FreeCAD**. The toolbar buttons are added by a workbench manipulator, which only registers on startup, and the Addon Manager won't prompt you to restart automatically for this type of addon.

## Usage

Use the **Add Object for Scale** dropdown toolbar button to pick a reference object:

- **Add Banana for Scale** — inserts a banana (~180 mm long)
- **Add Can for Scale** — inserts a classic soda can (440 ml)
- **Add Benchy for Scale** — inserts a 3DBenchy

The object will be inserted and the transform tool will open immediately so you can position it in your scene.
