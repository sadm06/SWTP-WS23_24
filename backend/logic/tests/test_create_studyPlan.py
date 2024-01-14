import pytest

import backend.logic.module.create_study_plan as cSP

# studyPlan creation test
def test_create_studyPlan():
    result = cSP.create_study_plan(15,0)

    assert result == 10
