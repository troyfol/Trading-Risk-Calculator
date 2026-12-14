# -*- mode: python ; coding: utf-8 -*-
import os
import sys

# A venv on a conda Python: conda keeps the DLLs that _ctypes, ssl, lzma and
# others need in Library/bin, where PyInstaller doesn't look. Without this the
# build succeeds and the exe fails. No effect on a python.org base.
_conda_bin = os.path.join(sys.base_prefix, 'Library', 'bin')
if os.path.isdir(_conda_bin):
    os.environ['PATH'] = _conda_bin + os.pathsep + os.environ.get('PATH', '')


a = Analysis(
    ['price_calc_III.py'],
    pathex=[],
    binaries=[],
    datas=[('C:\\Program Files\\Tesseract-OCR', 'Tesseract-OCR')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='price_calc_III',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['icon3.ico'],
)
