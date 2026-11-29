# Extension pass (Pilot 2): wider windows only where a promising chapter/segment was cut short.
import sys, json, time; sys.path.insert(0, '/home/user/beetingapp')
from tools.discovery.mdcat import db, transcripts as TX, moments as MO
c = db.connect('/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad/mdcat/catalog.sqlite')
EXT = {14723: (640, 1080), 30448: (240, 900), 31186: (3420, 3900), 12198: (750, 1260)}   # Dish owl, JVN floater, DOAC arrest, Wolf&Owl prank
for iid, (a, b) in EXT.items():
    t0 = time.time(); old = json.loads(c.execute("SELECT segments FROM transcripts WHERE item_id=?", (iid,)).fetchone()[0])
    oldcurve = json.loads((c.execute("SELECT curve FROM audio_curves WHERE item_id=?", (iid,)).fetchone() or ['[]'])[0])
    r, audio = TX.whisper_item(c, iid, max_min=(b - a) / 60, start_min=a / 60)
    new = json.loads(c.execute("SELECT segments FROM transcripts WHERE item_id=?", (iid,)).fetchone()[0])
    merged = sorted([s for s in old if not (a <= s[0] < b)] + new, key=lambda s: s[0])
    curve = sorted([x for x in oldcurve if not (a <= x[0] < b)] + [[x[0] + a] + x[1:] for x in MO.audio_curve(audio)])
    TX.store(c, iid, 'whisper', 'segments', merged, 'en')
    c.execute("INSERT OR REPLACE INTO audio_curves VALUES(?,?,?,?,?)", (iid, 10.0, 5.0, json.dumps(curve), db.now())); c.commit()
    m = MO.analyse(c, iid, None, segs=merged)
    db.log_run(c, 'pilot2_extend', str(iid), 1, 1, time.time() - t0, True, json.dumps({'win': [a, b], 'moments': m['moments']}))
    print(iid, [a, b], m['moments'], round(time.time() - t0), flush=True)
