import os
from app import init_dock_repository

if __name__ == '__main__':
    os.environ['DOCK_REPOSITORY'] = 'in_memory'
    print(type(init_dock_repository()))  # OK

    os.environ['DOCK_REPOSITORY'] = 'incorrect'
    try:
        init_dock_repository()
    except ValueError as e:
        print("Caught expected exception:", e)
