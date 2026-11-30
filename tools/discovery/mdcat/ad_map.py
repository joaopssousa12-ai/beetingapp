"""RSS audio time -> official video time by removing DYNAMIC AD BLOCKS found in the RSS transcript (30/11).
Podcast feeds of TV shows (Graham Norton/ITV) carry inserted ads the YouTube video does not have. The ads are
detectable as text (brands, URLs, 'terms and conditions', promo codes). Video time = audio time - ad seconds before it.
Validated by comparing the total ad time found with (RSS duration - video duration). Two transcripts + 6-word anchors
remain the reference method whenever the video file is available."""
import re

AD = re.compile(r"(\.com\b|dot com|slash|promo code|terms and conditions|t's and c's|subscribe now|download the app|"
                r"advertis|sponsor|learn more at|visit \w+|shop (?:now|gifts)|free trial|per month|"
                r"linkedin|walmart|ozempic|glp|amazon|prime video|audible|squarespace|betterhelp|hellofresh|"
                r"ad budget|campaign|credit|insurance|mortgage|apr\b|deals?\b|black friday|cyber|order now|"
                r"chatgpt|now streaming|streaming (?:now )?on|gift giving|let.s make a list|budget|limited time|available (?:now|at|on)|in (?:theaters|cinemas) (?:now|this)|rated|prescription|side effects)", re.I)

def ad_blocks(segs, gap=20.0, min_len=6.0, min_hits=2, spot=30.0):
    """-> [(start, end)] blocks of consecutive segments with ad vocabulary (>= min_hits ad segments, >= min_len s)."""
    hits = [s for s in segs if s[0] is not None and AD.search(s[3] or '')]
    blocks = []
    for s in hits:
        end = s[1] or s[0] + 3
        if blocks and s[0] - blocks[-1][1] <= gap: blocks[-1][1] = max(blocks[-1][1], end); blocks[-1][2] += 1
        else: blocks.append([s[0], end, 1])
    out = []
    for a, b, n in blocks:
        if n >= min_hits and b - a >= min_len:
            # extend to the surrounding non-show speech: ads are usually 30/60 s spots, pad to segment edges
            a = min(a, b - spot * max(1, round((b - a) / spot)))   # keyword lines sit at the END of a spot: pad to 30 s units
            if out and a < out[-1][1]: a = out[-1][1]
            out.append((round(a, 1), round(b, 1)))
    return out

def to_video(t_audio, blocks):
    """Audio time -> estimated video time (subtract complete ad blocks that end before t)."""
    return round(t_audio - sum(b - a for a, b in blocks if b <= t_audio) - sum(t_audio - a for a, b in blocks if a < t_audio < b), 1)
