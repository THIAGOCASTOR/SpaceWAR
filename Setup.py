from cx_Freeze import setup, Executable

build_exe_options = {
    'packages': ['pygame', 'sqlite3', 'code'],

    'include_files': [
        ('asset', 'asset')
    ],

    'excludes': ['tkinter'],

    'include_msvcr': True
}

setup(
    name='SpaceWAR',
    version='1.0.0',
    author='Thiago Castor',
    description='A 2D space shooter arcade game',

    options={
        'build_exe': build_exe_options
    },

    executables=[
        Executable(
            script='main.py',
            base='gui',
            target_name='SpaceWAR.exe',
            icon='asset/Icon.ico'
        )
    ]
)
