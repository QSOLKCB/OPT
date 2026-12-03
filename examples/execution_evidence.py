"""Finite first-party references for OPT-ID/ENV/LIFE/OBS/TRUST-001.

These are evidence bookkeeping primitives, not a sandbox, authenticated
collector, process supervisor, oracle, or execution-path promotion service.
Caller-supplied manifests and outcomes must come from a trusted producer.
"""
from contextlib import contextmanager
from dataclasses import dataclass, fields, replace
from hashlib import sha256
from hmac import compare_digest
import re
from time import monotonic_ns, process_time_ns

MAX_TASKS = 256
MAX_ATTEMPTS = 256
MAX_PAYLOAD_BYTES = 1048576
BOUNDARY = "execution-evidence-v1"


def _digest(value):
    if type(value) is not str or not re.fullmatch(r"[0-9a-f]{64}", value):
        raise ValueError("expected a SHA-256 identity")


@dataclass(frozen=True)
class Binding:
    # Digests of COMPLETE immutable caller manifests, not display labels.
    source: str
    workload: str
    runtime: str
    dependencies: str
    configuration: str
    capabilities: str
    generation: str
    strategy: str


def execution_identity(binding):
    """Bind a coherent generation, including actual execution capabilities.

    Merely hashing capabilities does not discover, authenticate or freeze them.
    The caller owns capture and full-interval immutability. Not interchangeable
    with OPT-HYBRID-001's differently scoped full-work-v1 identity format.
    """
    if type(binding) is not Binding:
        raise ValueError("expected an immutable Binding")
    values = tuple(getattr(binding, field.name) for field in fields(Binding))
    for value in values:
        _digest(value)
    return sha256((BOUNDARY + ":" + ":".join(values)).encode("ascii")).hexdigest()


def _task_ids(values):
    if type(values) is not tuple or len(values) > MAX_TASKS:
        raise ValueError("expected bounded immutable task IDs")
    if any(type(v) is not str or not re.fullmatch(r"[A-Za-z0-9_.-]{1,64}", v)
           for v in values) or len(set(values)) != len(values):
        raise ValueError("invalid or duplicate task IDs")


@dataclass(frozen=True)
class Outcome:
    task_id: str
    state: str
    result_digest: str | None = None


@dataclass(frozen=True)
class Completion:
    state: str
    missing: tuple[str, ...]
    unsuccessful: tuple[str, ...]


def assess_completion(expected, outcomes, *, exit_code, teardown_complete,
                      allowed_skips=()):
    """Join process exit, declared task coverage and teardown observations.

    A passed outcome is a producer assertion, not an independent oracle. Skip
    permission must be predeclared; completion alone never proves correctness.
    """
    _task_ids(expected)
    _task_ids(allowed_skips)
    if not set(allowed_skips) <= set(expected):
        raise ValueError("skip permission outside expected tasks")
    if (exit_code is not None and (type(exit_code) is not int or
                                  not -255 <= exit_code <= 255)):
        raise ValueError("invalid process exit observation")
    if type(teardown_complete) is not bool:
        raise ValueError("teardown observation must be boolean")
    if type(outcomes) is not tuple or len(outcomes) > MAX_TASKS:
        raise ValueError("expected bounded immutable outcomes")
    seen = {}
    for outcome in outcomes:
        if type(outcome) is not Outcome:
            raise ValueError("invalid outcome")
        _task_ids((outcome.task_id,))
        if outcome.task_id not in expected or outcome.task_id in seen:
            raise ValueError("unknown or duplicate outcome")
        if type(outcome.state) is not str or outcome.state not in (
                "passed", "skipped", "failed", "cancelled"):
            raise ValueError("invalid outcome state")
        if outcome.result_digest is not None:
            _digest(outcome.result_digest)
        if outcome.state == "passed" and outcome.result_digest is None:
            raise ValueError("passed outcome requires a result identity")
        seen[outcome.task_id] = outcome.state
    missing = tuple(task for task in expected if task not in seen)
    unsuccessful = tuple(task for task in expected if seen.get(task) in (
        "failed", "cancelled") or (seen.get(task) == "skipped" and task not in allowed_skips))
    failed = (exit_code is not None and exit_code != 0) or any(
        seen.get(task) == "failed" or (seen.get(task) == "skipped" and task not in allowed_skips)
        for task in expected)
    state = ("failed" if failed else "incomplete" if missing or unsuccessful or
             exit_code is None or not teardown_complete else "complete")
    return Completion(state, missing, unsuccessful)


@dataclass(frozen=True)
class Attempt:
    sequence: int
    identity: str
    status: str
    wall_ns: int | None = None
    cpu_ns: int | None = None
    error_type: str | None = None


class AttemptLedger:
    """Sequential, bounded in-memory diagnostic ledger; never drops attempts.

    Export snapshot() in the caller's finally block for durable reporting.
    Abrupt process death/power loss requires an external journal/supervisor.
    finished means measurement scope returned, NOT verified work completion.
    """

    def __init__(self, max_attempts=MAX_ATTEMPTS):
        if type(max_attempts) is not int or not 1 <= max_attempts <= MAX_ATTEMPTS:
            raise ValueError("invalid attempt budget")
        self._max_attempts = max_attempts
        self._attempts = []

    def snapshot(self):
        return tuple(self._attempts)

    @contextmanager
    def measure(self, identity):
        _digest(identity)
        if len(self._attempts) >= self._max_attempts:
            raise ValueError("attempt budget exhausted; history retained")
        index = len(self._attempts)
        attempt = Attempt(index + 1, identity, "running")
        self._attempts.append(attempt)
        start, cpu_start = monotonic_ns(), process_time_ns()
        status, error_type = "finished", None
        try:
            yield
        except BaseException as error:
            status = "failed" if isinstance(error, Exception) else "interrupted"
            error_type = type(error).__name__
            raise
        finally:
            self._attempts[index] = replace(
                attempt, status=status, error_type=error_type,
                wall_ns=monotonic_ns() - start, cpu_ns=process_time_ns() - cpu_start)


@dataclass(frozen=True)
class Integrity:
    bytes_match: bool
    authenticity: str = "not_established"


def assess_integrity(payload, claimed_sha256):
    """An attacker can replace BOTH payload and checksum; this is not trust."""
    if type(payload) is not bytes or len(payload) > MAX_PAYLOAD_BYTES:
        raise ValueError("expected bounded exact bytes")
    _digest(claimed_sha256)
    return Integrity(compare_digest(sha256(payload).hexdigest(), claimed_sha256))
