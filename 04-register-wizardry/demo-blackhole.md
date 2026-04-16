# Register Wizardry — Blackhole Register Demo

## Scenario: Move a function while deleting helpers you don't need

```python
import logging
from datetime import datetime, timedelta
from typing import Optional

logger = logging.getLogger(__name__)


def validate_token(token: str) -> bool:
    """Check if a JWT token is still valid."""
    if not token or len(token) < 20:
        return False
    parts = token.split(".")
    if len(parts) != 3:
        return False
    return True


def _deprecated_hash_password(password: str) -> str:
    """Old hashing method — DELETE THIS, it's insecure."""
    import hashlib
    return hashlib.md5(password.encode()).hexdigest()


def create_session(user_id: int, ttl: int = 3600) -> dict:
    """Create a new session with expiry."""
    now = datetime.utcnow()
    return {
        "user_id": user_id,
        "created_at": now.isoformat(),
        "expires_at": (now + timedelta(seconds=ttl)).isoformat(),
        "active": True,
    }


def _debug_dump_sessions(sessions: list) -> None:
    """Temporary debug helper — DELETE THIS before release."""
    for s in sessions:
        print(f"  session: user={s['user_id']} active={s['active']}")
    print(f"  total: {len(sessions)}")


def revoke_session(session: dict) -> dict:
    """Mark a session as revoked."""
    session["active"] = False
    session["revoked_at"] = datetime.utcnow().isoformat()
    logger.info("Session revoked for user %s", session["user_id"])
    return session
```

---

## Exercise

Goal: Move `create_session` above `validate_token`, and DELETE the two
deprecated/debug functions without losing your yank.

1. Yank `create_session` (the function you want to move):
   Position on `def create_session`, then: `"ay8j`  (yank 9 lines into a)

2. Delete `_deprecated_hash_password` with the blackhole register:
   Position on `def _deprecated_hash_password`, then: `"_d4j`

3. Delete `_debug_dump_sessions` the same way:
   Position on `def _debug_dump_sessions`, then: `"_d5j`

4. Now paste `create_session` where you want it:
   `"aP`

If you had used plain `dd` in steps 2–3, register `"` would hold the
debug function instead of `create_session`. The blackhole register
keeps your yank safe.
