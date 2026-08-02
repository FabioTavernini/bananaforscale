from contextlib import suppress
from typing import ClassVar

import FreeCAD as App

from . import scale_commands  # noqa: F401 — registers Banana_Add*ForScale commands and the Banana_AddScaleGroup dropdown


class WorkbenchManipulator:
    _instance: ClassVar["WorkbenchManipulator | None"] = None

    def modifyMenuBar(self):
        return []

    def modifyContextMenu(self, recipient):
        return []

    def modifyToolBars(self):
        return [
            {"append": "Banana_AddScaleGroup", "toolBar": "View"},
        ]

    @classmethod
    def install(cls):
        if App.GuiUp and cls._instance is None:
            cls._instance = WorkbenchManipulator()
            App.Gui.addWorkbenchManipulator(cls._instance)
            with suppress(Exception):
                App.Gui.activeWorkbench().reloadActive()


WorkbenchManipulator.install()
