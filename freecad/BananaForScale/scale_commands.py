import os
from dataclasses import dataclass

import FreeCAD as App
import FreeCADGui as Gui
import Mesh as MeshModule

_ADDON_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_MODELS_DIR = os.path.join(_ADDON_DIR, "Resources", "Models")
_ICONS_DIR = os.path.join(_ADDON_DIR, "Resources", "Icons")


@dataclass(frozen=True)
class ScaleModel:
    command: str
    menu_text: str
    tooltip: str
    model_file: str
    icon_file: str
    object_name: str
    shape_color: tuple


MODELS = (
    ScaleModel(
        command="Add_BananaForScale",
        menu_text="Add Banana for Scale",
        tooltip="Adds a banana for scale to the document",
        model_file="banana.stl",
        icon_file="banana.svg",
        object_name="Banana_for_scale",
        shape_color=(1.0, 0.82, 0.05),
    ),
    ScaleModel(
        command="Add_CanForScale",
        menu_text="Add Can for Scale",
        tooltip="Adds a soda can for scale to the document",
        model_file="can.stl",
        icon_file="can.svg",
        object_name="Can_for_scale",
        shape_color=(0.85, 0.05, 0.1),
    ),
    ScaleModel(
        command="Add_BenchyForScale",
        menu_text="Add Benchy for Scale",
        tooltip="Adds a benchy for scale to the document",
        model_file="3DBenchy.stl",
        icon_file="banana.svg",  # TODO: replace with a dedicated benchy icon
        object_name="Benchy_for_scale",
        shape_color=(1.0, 0.82, 0.05),
    ),
)


class AddScaleModelCommand:
    def __init__(self, model: ScaleModel):
        self._model = model

    def GetResources(self):
        return {
            "MenuText": self._model.menu_text,
            "ToolTip": self._model.tooltip,
            "Pixmap": os.path.join(_ICONS_DIR, self._model.icon_file),
        }

    def Activated(self):
        doc = App.ActiveDocument
        if doc is None:
            doc = App.newDocument("Banana_For_Scale")

        obj = doc.addObject("Mesh::Feature", self._model.object_name)
        obj.Mesh = MeshModule.Mesh(os.path.join(_MODELS_DIR, self._model.model_file))
        obj.ViewObject.ShapeColor = self._model.shape_color

        doc.recompute()
        Gui.SendMsgToActiveView("ViewFit")

        Gui.Selection.clearSelection()
        Gui.Selection.addSelection(doc.Name, obj.Name)
        Gui.runCommand("Std_TransformManip")

    def IsActive(self):
        return True


class AddScaleGroupCommand:
    def GetCommands(self):
        return tuple(model.command for model in MODELS)

    def GetDefaultCommand(self):
        return 0

    def GetResources(self):
        return {
            "MenuText": "Add Object for Scale",
            "ToolTip": "Adds a reference object for scale to the document",
            "Pixmap": os.path.join(_ICONS_DIR, "banana.svg"),
        }

    def IsActive(self):
        return True


def register():
    for model in MODELS:
        Gui.addCommand(model.command, AddScaleModelCommand(model))
    Gui.addCommand("Banana_AddScaleGroup", AddScaleGroupCommand())


register()
