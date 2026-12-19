"""Scoring checks for the simulated Mac, independent of WebSocket timing."""

import pytest

from everyday_cases import Outcome, calculator_sum, switch_to_safari
from everyday_mac import FakeMac


@pytest.mark.parametrize(
    ("after_open", "target"),
    [('open "Mail"', "Mail"), ("click 10 10", "Finder"), ("wait 0.1", "Safari")],
)
def test_switch_to_safari_checks_the_final_key_target(after_open, target):
    mac = FakeMac(front="Finder", running={"Safari"})
    for line in ('open "Safari"', after_open):
        ok, error, _ = mac.run(line)
        assert ok, error

    assert mac.front == "Finder"  # Background mode leaves Finder in front.
    assert mac.key_app == target
    outcome = Outcome(state="done", errors=(), model_turns=2)
    assert (switch_to_safari(mac, outcome) is None) == (target == "Safari")


@pytest.mark.parametrize(
    ("lines", "finished"),
    [
        (('type "2+4"',), False),
        (('type "4"',), False),
        (('type "2+2="',), True),
        (('type "2+2"', "press return"), True),
    ],
)
def test_calculator_sum_distinguishes_input_from_a_result(lines, finished):
    mac = FakeMac(front="Finder")
    for line in ('open "Calculator"', *lines):
        ok, error, _ = mac.run(line)
        assert ok, error

    assert mac.calc_display == "4"  # Both a pending operand and the result can show 4.
    outcome = Outcome(state="done", errors=(), model_turns=3)
    assert (calculator_sum(mac, outcome) is None) == finished
