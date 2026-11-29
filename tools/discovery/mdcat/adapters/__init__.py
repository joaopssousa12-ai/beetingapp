"""Source adapters. Contract: each module defines NAME and run(c, **kw) -> dict(found=, new=).
Adding a source = a new module here + one line in REGISTRY. Nothing else changes."""
from . import apple_charts, itunes, rss, commons, dailymotion, youtube

REGISTRY = {m.NAME: m for m in (apple_charts, itunes, rss, commons, dailymotion, youtube)}
