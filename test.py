from space_yard import SpaceYard
from spaceships import Interceptor
from dock import SpaceDock
from exceptions import ResourceError  # Make sure this is imported

if __name__ == '__main__':
    dock = SpaceDock()
    yard = SpaceYard(dock)

    # Build ships with enough resources
    try:
        yard.build_ship('default', Interceptor, 3, 4000, 600)
        print(dock)
    except ResourceError as e:
        print(f"❌ Error: {e}")

    # Build ships with insufficient resources
    try:
        yard.build_ship('default', Interceptor, 3, 2000, 600)
        print(dock)
    except ResourceError as e:
        print(f"❌ Error: {e}")
