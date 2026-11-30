"""Comment classifier (30/11): timestamped comment -> label + moment score. Rules, no model, no network.
Labels:
  owner       — written by the channel itself (pinned chapter list / promo). Treated separately, never a moment signal.
  numerology  — "11:11", "12:34", angel numbers… a time pattern that is not a timestamp.
  index       — lists of 3+ timestamps (chapter lists written by fans): navigation, not a moment.
  complaint   — negative ("need those minutes back", "boring", "skip", ad complaints).
  discussion  — opinion/argument about the topic (long, argumentative, no reaction markers).
  moment      — describes something that HAPPENS at that time (reaction, laugh, quote, face, voice, bit).
  neutral     — a timestamp with no editorial content ("4:35 🥹" is still moment-ish via emoji; plain "1:26" is neutral).
The timestamp is a clue to investigate, never proof of a good clip."""
import re

TS = re.compile(r'(?<![\d:])(?:\d{1,2}:)?\d{1,2}:\d{2}(?![\d:])')
NUMEROLOGY = re.compile(r'(?<![\d:])(11:11|1:11|2:22|3:33|4:44|5:55|12:34|10:10|12:12)(?![\d:])')
NUMERO_WORDS = re.compile(r'\b(angel|portal|spiritual|awaken|manifest|wish|sign from|numerolog|synchronic)', re.I)
COMPLAINT = re.compile(r"(minutes? back|waste of|boring|cringe|unwatchable|skip(ped)? (?:to|ahead)|lame|annoying|hate (?:this|when|how)|"
                       r"ruined|terrible|worst (?:guest|episode|interview)|why (?:is|does) (?:he|she|this) keep|so many ads|ad read|"
                       r"sponsor|background looked|audio is|mic (?:is|was)|out of sync)", re.I)
REACTION = re.compile(r"(😂|🤣|💀|😭|😆|😹|☠|lmao+|lmfao|lol+\b|haha+|dying|i'?m dead|died|crying|in tears|"
                      r"killed me|lost it|can'?t breathe|cracks? up|cracked up|broke character|belly laugh|laugh(?:ed|ing)? so hard|"
                      r"rewatch|replay|again and again|every time|gets me|iconic|legend(ary)?|gold\b|comedy gold|peak\b|clip (?:this|it)|"
                      r"^\W*clip\W*$|\bclip!|soundbite|best part|funniest|favou?rite part|genius|hilarious|unhinged|"
                      r"new voice|the voice|impression|accent|face\b|reaction|his face|her face|the way \w+ (?:yell|said|says|look|react|laugh|goes|went|just|did|say)\w*|the way (?:he|she|they)|"
                      r"when (?:he|she|they) (?:said|says|goes|went)|out of nowhere|caught off guard|speechless|wild\b|chaos|"
                      r"\blaugh\w*|funny|highlight|murk(?:ed)?|roast(?:ed)?|savage|on point|not prepared|most emotion|"
                      r"what does that mean|^\W*pause\W*$|\bpause\b|ayo\b|nearly shat|shat (?:his|her)|mistakenly|connected .+ with|"
                      r"amazing!|good stuff|killa|🏆|👏)", re.I)
AD = re.compile(r"\b(ad|add|ads|advert|sponsor(?:ed)?|promo code)\b", re.I)
PROMO = re.compile(r"(https?://|www\.|subscribe|patreon|merch|tickets|here'?s the timestamps|timestamps:)", re.I)
PERSONAL = re.compile(r"\b(my (?:mom|mother|mum|dad|father|grand\w+|kids?|son|daughter|wife|husband|relationship|life)|as an? \w+ (?:parent|mom|dad)|"
                      r"i'?ve been|i got sober|saved my life|when i was (?:a|young)|i remember when i|i'?m \d\d)\b", re.I)
QUOTE = re.compile(r'["“”‘’]([^"“”]{3,80})["“”]|\'([^\']{6,80})\'')
DISCUSSION = re.compile(r"\b(i think|i believe|i disagree|i agree|actually|in my opinion|imo\b|the point|argument|because|however|"
                        r"literally wrong|not true|facts?\b|evidence|research|studies|politic|democrat|republican|"
                        r"the problem (?:is|with)|people (?:need|should)|we need)\b", re.I)

VISUAL = re.compile(r"\b(face|faces|staring|stare|looking (?:at|to)|look on|zoom|hair|eyes|outfit|background|camera|"
                    r"running (?:his|her) hands|in (?:his|her) hair|cut here|the edit|shoves?|throw(?:s|ing)?|holding|danc(?:e|es|ing)|goofy|wearing|costume|prop)\b", re.I)

def needs_video(text):
    """True when the comment points at something SEEN (a face, a zoom, hair): audio alone cannot confirm it."""
    return bool(VISUAL.search(text or ''))

def classify(text, likes=0, by_owner=False):
    """-> (label, score). score is a moment-likelihood in [0, ~3], only >0 for 'moment'."""
    t = text or ''
    if by_owner: return 'owner', 0.0
    stamps = TS.findall(t)
    if NUMEROLOGY.search(t) and (NUMERO_WORDS.search(t) or len(stamps) == 1 and not REACTION.search(t)): return 'numerology', 0.0
    if len(stamps) >= 3: return 'index', 0.0
    if PROMO.search(t): return 'promo', 0.0
    if COMPLAINT.search(t): return 'complaint', 0.0
    if AD.search(t): return 'ad', 0.0
    react, quote = bool(REACTION.search(t)), bool(QUOTE.search(t))
    body = TS.sub('', t).strip()
    if PERSONAL.search(t) and not quote: return 'personal', 0.0
    disc = len(DISCUSSION.findall(t))
    if not react and not quote:
        if disc or len(body) > 160: return 'discussion', 0.0
        if len(re.findall(r"[A-Za-z]{3,}", body)) >= 4: return 'neutral_text', 0.2   # describes something, unknown tone
        return 'neutral', 0.1
    if disc >= 2 and len(body) > 220: return 'discussion', 0.0
    strong = re.search(REACTION.pattern.replace('😂|🤣|💀|😭|😆|😹|☠|lmao+|lmfao|lol+\\b|haha+|', ''), t, re.I)
    if disc and not strong: return 'discussion', 0.0           # "I think he meant Gen X 😂" = a correction, not a moment
    if quote and not react and len(body) > 110: return 'discussion', 0.0   # long quote + opinion
    score = 1.0 + 0.6 * react + 0.5 * quote + min(1.0, (likes or 0) ** 0.5 / 10)
    return 'moment', round(score, 2)

def quote_words(texts, stop=frozenset()):
    """Words the commenters QUOTE or name: used to confirm the moment in the audio transcript (no guessing by hand)."""
    out = []
    for t in texts:
        for m in QUOTE.finditer(t):
            q = m.group(1) or m.group(2)
            out += [w for w in re.findall(r"[a-z']{4,}", q.lower()) if w not in stop]
        body = TS.sub('', t)
        out += [w for w in re.findall(r"\b[a-z]{5,}\b", body.lower()) if w not in stop]
    seen, res = set(), []
    for w in out:
        if w not in seen: seen.add(w); res.append(w)
    return res[:15]
