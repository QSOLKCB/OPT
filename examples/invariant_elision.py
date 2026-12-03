"""OPT-INV-002: eliminate identity construction under a necessary condition.

Original, finite synthetic reference, not a media-format adapter. Records are
validated at construction and remain immutable for the entire call. Neither
presentation labels nor a matching discriminator establish semantic equality.
"""
from collections import Counter
from dataclasses import dataclass

MAX_RECORDS = 256
MAX_UNITS_PER_RECORD = 4096
MAX_TOTAL_UNITS = 262144
MAX_TEXT = 256


def _text(value):
    if type(value) is not str or len(value) > MAX_TEXT:
        raise ValueError("expected a bounded exact string")


@dataclass(frozen=True)
class Record:
    label: str
    namespace: str | None
    kind: str | None
    metadata: tuple[tuple[str, str], ...]
    units: tuple[int, ...]

    def __post_init__(self):
        _text(self.label)
        for value in (self.namespace, self.kind):
            if value is not None:
                _text(value)
        if type(self.metadata) is not tuple or len(self.metadata) > 32:
            raise ValueError("expected bounded immutable metadata")
        for pair in self.metadata:
            if type(pair) is not tuple or len(pair) != 2:
                raise ValueError("expected metadata pairs")
            for value in pair:
                _text(value)
        if type(self.units) is not tuple or len(self.units) > MAX_UNITS_PER_RECORD:
            raise ValueError("expected bounded immutable units")
        if any(type(n) is not int or not -(2**63) <= n < 2**63 for n in self.units):
            raise ValueError("expected signed 64-bit integer units")


@dataclass(frozen=True)
class Operations:
    discriminator_checks: int
    full_keys: int
    payload_values: int


@dataclass(frozen=True)
class Result:
    records: tuple[Record, ...]
    operations: Operations


def _admit(records):
    if type(records) is not tuple or len(records) > MAX_RECORDS:
        raise ValueError("expected a bounded immutable record tuple")
    if any(type(record) is not Record for record in records):
        raise ValueError("expected prevalidated exact Record objects")
    if sum(len(record.units) for record in records) > MAX_TOTAL_UNITS:
        raise ValueError("total unit budget exceeded")


def discriminator(record):
    """FULL_IDENTITY_EQUAL_IMPLIES_DISCRIMINATOR_EQUAL, on admitted Records.

    Both exact strings are fields of full identity. Optional/unknown fields
    share one fallback bucket; they are never assigned unique shortcut keys.
    A discriminator collision is only permission to compare full identities.
    """
    if type(record.namespace) is str and type(record.kind) is str:
        return record.namespace, record.kind
    return None


def full_identity(record):
    # Ordered occurrences, including repeats, are semantically significant.
    # Deliberately materialize the traversal to expose avoided construction.
    return (record.namespace, record.kind, record.metadata,
            tuple(value for value in record.units))


def deduplicate(records, *, eliminate=True):
    """Retain first semantic occurrences, their object identity and ordering.

    eliminate=False is the full-construction baseline. All call-local storage
    is discarded on return; there is no persistent memo or probabilistic key.
    Input capture/Record construction is outside BOTH paths, not free work.
    """
    _admit(records)
    if type(eliminate) is not bool:
        raise ValueError("expected a boolean mode")
    keys = tuple(discriminator(record) for record in records) if eliminate else ()
    counts = Counter(keys)
    seen = set()
    kept = []
    full_keys = payload_values = 0
    for index, record in enumerate(records):
        if eliminate and counts[keys[index]] == 1:
            kept.append(record)
            continue
        full_keys += 1
        payload_values += len(record.units)
        identity = full_identity(record)
        if identity not in seen:
            seen.add(identity)
            kept.append(record)
    output = records if len(kept) == len(records) else tuple(kept)
    return Result(output, Operations(len(keys), full_keys, payload_values))
