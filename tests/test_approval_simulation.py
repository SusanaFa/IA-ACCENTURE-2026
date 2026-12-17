import pytest

from src.approval_simulation import ReviewSimulation, Status


def test_approved_simulation_runs_once_and_records_events():
    request = ReviewSimulation("demo-1")
    request.decide(True)
    assert "ficticia" in request.execute()
    assert request.status == Status.COMPLETED
    assert request.events == ("created", "approved", "completed")
    with pytest.raises(ValueError):
        request.execute()


@pytest.mark.parametrize("decision", [None, False])
def test_unapproved_or_rejected_cannot_execute(decision):
    request = ReviewSimulation("demo-2")
    if decision is False:
        request.decide(False)
    with pytest.raises(ValueError):
        request.execute()
    assert request.status == (Status.PENDING if decision is None else Status.REJECTED)
    assert "completed" not in request.events


def test_decisions_are_explicit_and_cannot_be_replaced():
    request = ReviewSimulation("demo-3")
    with pytest.raises(ValueError):
        request.decide("yes")
    assert request.status == Status.PENDING
    request.decide(False)
    with pytest.raises(ValueError):
        request.decide(True)
