from enum import StrEnum
from typing import assert_never


class Status(StrEnum):
    """Define the possible status for a rule or a principle."""

    DRAFT = "DRAFT"
    PROPOSED = "PROPOSED"
    ACTIVE = "ACTIVE"
    REJECTED = "REJECTED"
    SUPERSEDED = "SUPERSEDED"
    WITHDRAWN = "WITHDRAWN"

    @classmethod
    def from_str(cls, s: str):
        if not isinstance(s, str):
            raise TypeError(f"input should be string. Got {type(s)} instead.")
        return cls(s.strip().upper())


class Decision(StrEnum):
    """Define the possible decisions for a rule."""

    STALL = "stall"
    PROPOSE = "propose"
    ACCEPT = "accept"
    REJECT = "reject"
    SUPERSEDE = "supersede"
    WITHDRAW = "withdraw"



def update_status(status: Status, decision: Decision):
    match (status, decision):
        case (Status.DRAFT, Decision.STALL):
            return Status.DRAFT
        case (Status.DRAFT, Decision.PROPOSE):
            return Status.PROPOSED
        case (Status.PROPOSED, Decision.ACCEPT):
            return Status.ACTIVE
        case (Status.PROPOSED, Decision.REJECT):
            return Status.REJECTED
        case (Status.ACTIVE, Decision.SUPERSEDE):
            return Status.SUPERSEDED
        case (Status.ACTIVE, Decision.WITHDRAW):
            return Status.WITHDRAWN
        case _ as unreachable:
            assert_never(unreachable)

