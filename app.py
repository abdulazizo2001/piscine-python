import os
from dock_repositories import SpaceDockFileRepository, SpaceDockInMemoryRepository

def init_dock_repository():
    repo_type = os.getenv("DOCK_REPOSITORY", "file").lower()  # 👈 conversion en minuscule

    if repo_type == "file":
        return SpaceDockFileRepository("fleets.pickle")
    elif repo_type == "in_memory":
        return SpaceDockInMemoryRepository()
    else:
        raise ValueError(f"Repository {repo_type} does not exist")
