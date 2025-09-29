# 2205436 Bug Reproduction

Datadog support ticket: https://help.datadoghq.com/hc/en-us/requests/2205436

## Steps to Reproduce

Install dependencies in a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Run the Django server with AppSec enabled:

```bash
DD_APPSEC_ENABLED=True ddtrace-run daphne bug_repro.asgi:application
```

Hit the stream endpoint:

```bash
curl http://localhost:8000/stream/
```

Notice the response hangs and the following error in the server logs:

```
2025-09-21 22:13:33,968 ERROR    Exception in callback TaskGroup._spawn.<locals>.task_done(<Task finishe...> result=None>) at /Users/johnnymetz/Documents/bug_repro/venv/lib/python3.11/site-packages/anyio/_backends/_asyncio.py:794
handle: <Handle TaskGroup._spawn.<locals>.task_done(<Task finishe...> result=None>) at /Users/johnnymetz/Documents/bug_repro/venv/lib/python3.11/site-packages/anyio/_backends/_asyncio.py:794>
Traceback (most recent call last):
  File "/opt/homebrew/Cellar/python@3.11/3.11.13/Frameworks/Python.framework/Versions/3.11/lib/python3.11/asyncio/events.py", line 84, in _run
    self._context.run(self._callback, *self._args)
  File "/Users/johnnymetz/Documents/bug_repro/venv/lib/python3.11/site-packages/anyio/_backends/_asyncio.py", line 804, in task_done
    self._on_completed_fut.set_result(None)
asyncio.exceptions.InvalidStateError: invalid state
```

## Mitigation

This bug starts happening in ddtrace 3.11.0. Notice the bug doesn't happen in ddtrace to 3.10.4.

```bash
pip install ddtrace==3.10.4
```

Now restart the server and hit the stream endpoint again. The response should complete successfully.

```bash
$ curl http://localhost:8000/stream/
event: message
data: Message at time 2025-09-21T14:43:14+00:00
id: 1

event: notification
data: Update request received
id: 2

event: message
data: Message at time 2025-09-21T14:43:14+00:00
id: 3
```
