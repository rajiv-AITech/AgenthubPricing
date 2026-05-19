# PyInstaller spec — AgentHub Pricing Server
# Run: pyinstaller agenthub.spec

import sys
import os
from PyInstaller.utils.hooks import collect_data_files, collect_all

block_cipher = None

# ── Collect Streamlit static assets ──────────────────────────────────────────
streamlit_datas, streamlit_binaries, streamlit_hiddenimports = collect_all('streamlit')
plotly_datas, _, plotly_hiddenimports = collect_all('plotly')
pydantic_datas, _, pydantic_hiddenimports = collect_all('pydantic')

# ── App source files ──────────────────────────────────────────────────────────
app_datas = [
    ('config',         'config'),
    ('pricing_engine', 'pricing_engine'),
    ('export',         'export'),
    ('app',            'app'),
]

all_datas    = app_datas + streamlit_datas + plotly_datas + pydantic_datas
all_binaries = streamlit_binaries
all_hidden   = (
    streamlit_hiddenimports
    + plotly_hiddenimports
    + pydantic_hiddenimports
    + [
        'streamlit.runtime.scriptrunner.magic_funcs',
        'streamlit.web.cli',
        'pydantic.v1',
        'openpyxl',
        'yaml',
        'pandas',
        'plotly.express',
        'plotly.graph_objects',
    ]
)

a = Analysis(
    ['app/main.py'],
    pathex=['.'],
    binaries=all_binaries,
    datas=all_datas,
    hiddenimports=all_hidden,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['tkinter', 'matplotlib', 'scipy', 'numpy.testing'],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='agenthub-server',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,   # no terminal window on Windows
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='agenthub-server',
)
