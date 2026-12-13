import importlib.util
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('millennium_lbk_query', Path(__file__).resolve().parents[1] / 'millennium-plugin/backend/lbk_query.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class LbkStatusTests(unittest.TestCase):
    def test_linux_protocol_status_distinguishes_missing_and_unknown(self):
        with patch.object(module.sys, 'platform', 'linux'), patch.object(module.shutil, 'which', return_value='/usr/bin/xdg-mime'), patch.object(module.subprocess, 'run') as run:
            run.return_value = SimpleNamespace(returncode=0, stdout='lbk.desktop\n')
            self.assertIs(module._registered_lbk_handler(), True)
            run.return_value.stdout = ''
            self.assertIs(module._registered_lbk_handler(), False)
            run.return_value.returncode = 1
            self.assertIsNone(module._registered_lbk_handler())

    def test_missing_handler_stops_launch_before_catalog_lookup(self):
        with patch.object(module, '_registered_lbk_handler', return_value=False):
            self.assertEqual(module.launch_translation('123', 'test')['error'], 'not_installed')
