"""Shared process cleanup for the receiver smoke tests."""
import signal
import subprocess
import sys


def stop_receiver(child, run_seconds):
    timeout = 5
    if sys.platform == "win32":
        # Python maps SIGTERM to TerminateProcess on Windows. Let --run-seconds
        # trigger normal shutdown, then allow the same grace period as on Unix.
        timeout += run_seconds
    else:
        child.send_signal(signal.SIGTERM)
    try:
        child.wait(timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        child.kill()
        child.wait()
        raise RuntimeError("receiver did not shut down cleanly") from exc
