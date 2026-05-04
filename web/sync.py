"""Async subprocess wrapper for garmin_sync.py with SSE streaming.

A single global asyncio.Lock ensures only one sync runs at a time.
Active consumers receive lines via per-job asyncio.Queue instances.
"""

from __future__ import annotations

import asyncio
import uuid
from pathlib import Path
from typing import AsyncGenerator, Optional

PROJECT_ROOT = Path(__file__).parent.parent
VENV_PYTHON = PROJECT_ROOT / ".venv" / "bin" / "python3"
SYNC_SCRIPT = PROJECT_ROOT / "scripts" / "garmin_sync.py"
SYNC_CMD: list[str] = [str(VENV_PYTHON), str(SYNC_SCRIPT), "--enrich-strava"]

_sync_lock: asyncio.Lock = asyncio.Lock()
_active_queues: dict[str, asyncio.Queue] = {}

# Sentinel values put into the queue by _run_sync
_DONE_SENTINEL = None
_ERROR_PREFIX = "__error__:"


async def start_sync() -> Optional[str]:
    """Start a background sync if one is not already running.

    Returns a *job_id* string that callers can use to stream output via
    :func:`stream_sync_output`, or ``None`` if the lock is already held.
    """
    if _sync_lock.locked():
        return None

    job_id = str(uuid.uuid4())
    queue: asyncio.Queue = asyncio.Queue()
    _active_queues[job_id] = queue

    # Fire-and-forget — _run_sync acquires the lock and releases it when done
    asyncio.create_task(_run_sync(job_id))
    return job_id


async def stream_sync_output(job_id: str) -> AsyncGenerator[str, None]:
    """Async generator that yields SSE-formatted strings for *job_id*.

    Yields:
        ``"data: <text>\\n\\n"`` for each output line.
        ``": keepalive\\n\\n"`` every 30 s when the queue is idle.
        ``"data: __done__\\n\\n"`` on successful completion.
        ``"data: __error__:<code>\\n\\n"`` on failure.
    """
    queue = _active_queues.get(job_id)
    if queue is None:
        yield "data: __error__:job_not_found\n\n"
        return

    keepalive_interval = 30.0  # seconds

    try:
        while True:
            try:
                item = await asyncio.wait_for(queue.get(), timeout=keepalive_interval)
            except asyncio.TimeoutError:
                yield ": keepalive\n\n"
                continue

            if item is _DONE_SENTINEL:
                yield "data: __done__\n\n"
                break

            if isinstance(item, str) and item.startswith(_ERROR_PREFIX):
                yield f"data: {item}\n\n"
                break

            # Regular output line
            # Escape any bare newlines inside the line to keep SSE framing valid
            line = str(item).rstrip("\n").replace("\n", " ")
            yield f"data: {line}\n\n"
    finally:
        # Clean up regardless of how the generator exits
        _active_queues.pop(job_id, None)


async def _run_sync(job_id: str) -> None:
    """Background task: run garmin_sync.py and relay output to the job queue.

    Acquires ``_sync_lock`` for the duration of the subprocess. Always
    releases the lock and schedules queue cleanup on exit.
    """
    queue = _active_queues.get(job_id)
    if queue is None:
        return

    async with _sync_lock:
        proc: Optional[asyncio.subprocess.Process] = None
        try:
            proc = await asyncio.create_subprocess_exec(
                *SYNC_CMD,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.STDOUT,
                cwd=str(PROJECT_ROOT),
            )

            assert proc.stdout is not None  # guaranteed by PIPE
            async for raw_line in proc.stdout:
                line = raw_line.decode("utf-8", errors="replace")
                await queue.put(line)

            return_code = await proc.wait()
            if return_code == 0:
                await queue.put(_DONE_SENTINEL)
            else:
                await queue.put(f"{_ERROR_PREFIX}{return_code}")

        except Exception as exc:
            await queue.put(f"{_ERROR_PREFIX}exception:{exc!r}")
        finally:
            # Ensure the process is cleaned up if something went wrong
            if proc is not None and proc.returncode is None:
                try:
                    proc.kill()
                    await proc.wait()
                except Exception:
                    pass

            # Give the consumer a moment to drain the queue before we remove
            # the entry — stream_sync_output's finally block will also clean up
            await asyncio.sleep(5)
            _active_queues.pop(job_id, None)


def is_sync_running() -> bool:
    """Return ``True`` if a sync subprocess is currently active."""
    return _sync_lock.locked()
