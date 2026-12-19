# Everyday requests on the first try

This benchmark checks how Freefall handles ten requests in Background mode.
It sends text marked as spoken to a real brain session over a local WebSocket.
A scripted planner supplies fixed replies when needed. A simulated Mac runs the
commands and returns synthetic frames. No microphone, screen access, real input
or model key is needed.

## Reproduce the score

Install the [Python development dependencies](../CONTRIBUTING.md#setup).
From the repository root, run the whole test folder in one process.

### macOS and Linux

```sh
.venv/bin/python -m pytest -s tests/bench/everyday_requests
```

### Windows PowerShell

```powershell
.\.venv\Scripts\python.exe -m pytest -s tests/bench/everyday_requests
```

## Read the output

The `-s` flag shows the commands, outcome and any reason a case failed. Look
for this summary line above the pytest totals.

```text
everyday requests, first try with a stub model: 10/10; still page: True
```

The recorded score counts five tasks and one refusal (reload in TextEdit)
from a public comparison, plus four requests added by Freefall. A single
request can take several planner turns. The score measures the brain and
simulated client with fixed replies. It cannot predict a live model's success
rate or speech recognition accuracy.

The still page is a separate control. On a page that cannot scroll, Freefall
should report that nothing moved and avoid marking the task done. That is why
a stopped task can earn `True` here.

## Investigate a changed result

To isolate a case, use its pytest node ID. This example replays the still
page on macOS or Linux.

```sh
.venv/bin/python -m pytest -s 'tests/bench/everyday_requests/test_everyday_requests.py::test_everyday_request_first_try[scroll-down-still-page]'
```

1. Compare the printed commands and outcome with the request, starting app,
   scripted turns and check in [everyday_cases.py](../tests/bench/everyday_requests/everyday_cases.py).
2. Inspect [FakeMac](../tests/bench/everyday_requests/everyday_mac.py) to see
   what each command changed. In Background mode, an app can receive keys
   while another app remains in front.
3. Run the whole folder again. The summary needs all ten requests and the
   control in the same run. The [test harness](../tests/bench/everyday_requests/test_everyday_requests.py)
   compares each result with `RECORDED`, so even an improvement can fail the
   test. If the change is intentional, update the affected entry and this
   page together and explain what changed.
