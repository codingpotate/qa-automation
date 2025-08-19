# Placeholder for TestRail publishing. In a real project, you'd
# authenticate and push results by case_id. This keeps the skeleton small.
import pytest

def testrail(case_id: int):
    return pytest.mark.testrail(case_id=case_id)
