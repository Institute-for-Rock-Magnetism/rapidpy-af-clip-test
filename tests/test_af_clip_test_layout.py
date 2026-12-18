import unittest
from unittest.mock import patch
from pathlib import Path
import sys

from PySide6 import QtWidgets

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from af_clip_test import app
from rapidpy_common.glass import apply_glassmorphism_theme


class LayoutTests(unittest.TestCase):
    def test_minimum_size(self):
        qt = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        apply_glassmorphism_theme(qt)
        self.enterContext(patch.object(app, "AdwinAFController"))
        self.enterContext(patch.object(app.AfSafety, "startup"))
        window = app.MainWindow()
        self.addCleanup(window.deleteLater)
        self.addCleanup(window.hide)
        window.show()
        qt.processEvents()
        window.resize(window.minimumSize())
        qt.processEvents()
        for button in (window.run_clip_btn, window.relays_off_btn):
            self.assertTrue(button.parentWidget().rect().contains(button.geometry()))
