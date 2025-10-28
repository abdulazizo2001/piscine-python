import os
import pytest
from app import init_dock_repository
from dock_repositories import SpaceDockInMemoryRepository, SpaceDockFileRepository

def test_init_dock_repository_in_memory():
    os.environ['DOCK_REPOSITORY'] = 'in_memory'
    repo = init_dock_repository()
    assert isinstance(repo, SpaceDockInMemoryRepository)

def test_init_dock_repository_file():
    os.environ['DOCK_REPOSITORY'] = 'file'
    repo = init_dock_repository()
    assert isinstance(repo, SpaceDockFileRepository)

def test_init_dock_repository_incorrect():
    os.environ['DOCK_REPOSITORY'] = 'incorrect'
    with pytest.raises(ValueError) as excinfo:
        init_dock_repository()
    assert "does not exist" in str(excinfo.value)
