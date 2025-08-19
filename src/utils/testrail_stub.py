# Placeholder for TestRail publishing.
import pytest

def testrail(case_id: int):
    return pytest.mark.testrail(case_id=case_id)
