"""八十一难 | Eighty-one trials. Original, sample-free, circular stereo score.

uv run --no-project --with numpy --with scipy python tools/music.py [output.m4a]
Requires ffmpeg with AAC and loudnorm. No theme files are installed.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

SR = 44100
N = 4341 * 1024  # whole AAC frames
BEAT = N / SR / 168
TAU = 2 * np.pi
SEED = 8109


def ramp(x):
    return .5 - .5 * np.cos(np.pi * np.clip(x, 0, 1))


def noise(t, low, high):
    b = butter(2, [low, high], fs=SR, btype='bandpass', output='sos')
    x = sosfilt(b, rng.standard_normal(len(t)))
    return x / np.std(x)


def string(t, f, lute):
    """Harmonic string modes with pick-position nodes and bridge damping."""
    position = rng.uniform(.11, .18) if lute else rng.uniform(.18, .26)
    phase = TAU*f*t
    x = np.zeros_like(t)
    for k in range(1, min(23, int(7600/f))):
        freq = k*f
        bridge = 1 + .48*np.exp(-((freq-(690 if lute else 360))/165)**2)
        amp = bridge*np.sin(np.pi*k*position)/k**1.32
        decay = (4.7 if lute else 1.65) + freq*.001 + .045*k*k
        x += amp*np.sin(k*phase)*np.exp(-decay*t)
    pick = noise(t, 920, 4900)*np.exp(-96*t)
    return (x + .105*pick)*ramp(t/.003)*ramp((t[-1]-t)/.08)


def air(t, f, voice, scoop):
    choir = voice == 'choir'
    att = .55 if choir else .095
    rel = min(t[-1]*.4, .68 if choir else .135)
    vib = np.sin(TAU*rng.uniform(4.6,5.5)*t + .3*np.sin(11*t))
    cents = (3 if choir else 6)*vib*ramp((t-.11)/.27)
    cents += scoop*(1-ramp(t/.052))
    phase = TAU*f/SR*np.cumsum(2**(cents/1200))
    if choir:
        x = np.zeros_like(t)
        for k in range(1, 11):
            # Dark rounded vowel with two broad formants.
            a = (.34 + np.exp(-((k*f-480)/155)**2) + .47*np.exp(-((k*f-1040)/200)**2))/k
            x += a*np.sin(k*phase+rng.uniform(-3,3))
    else:
        weights = [1,.28,.106,.045,.012]
        x = sum(a*np.sin(k*phase+.07*k) for k,a in enumerate(weights,1))
        x += noise(t, 850, 4850)*(.006+.042*np.exp(-39*t))
    env = ramp(t/min(att,t[-1]*.37))*ramp((t[-1]-t)/rel)
    return x*env*(.91+.075*np.sin(5*t)+.035*vib)


# Each mode is (ratio to strike pitch, strength, decay rate).
MODES = {
    'temple': [(1,1,.57),(1.5,.18,1),(2,.29,1.4),(3,.13,1.8),(4,.067,3)],
    'chime': [(1,1,1.25),(2,.34,2.2),(3,.21,3.6),(6,.075,5)],
    'camel': [(1,1,6),(2,.5,7),(3,.22,10),(5,.045,13)],
    'bowl': [(1,1,.62),(2,.09,1.1),(3,.18,1.2),(4,.048,2)],
    'gong': [(1,1,1.3),(1.5,.32,1.7),(2,.4,2.1),(3,.26,2.6),(4,.18,3)],
    'wood': [(1,1,24),(2,.58,36),(3,.32,57),(4,.18,80)],
    'drum': [(1,1,5.6),(1.5,.30,9),(2,.26,13),(3,.12,17)],
}


def strike(t, f, voice):
    phase = TAU*f*t
    x = sum(a*np.sin(r*phase)*np.exp(-d*t) for r,a,d in MODES[voice])
    if voice in ('drum','wood'):
        x += .23*noise(t,220,2400)*np.exp(-74*t)
    attack = {'gong':.105,'temple':.034,'bowl':.05,'wood':.002}.get(voice,.009)
    return x*ramp(t/attack)*ramp((t[-1]-t)/.085)


def note(beat, voice, midi, length, level, pan=0, scoop=0):
    start = round((beat*BEAT+rng.normal(0,.009))*SR) % N
    t = np.arange(round(length*BEAT*SR))/SR
    f = 440*2**((midi-69)/12)
    if voice in ('lute','zheng'):
        x = string(t,f,voice=='lute')
    elif voice in MODES:
        x = strike(t,f,voice)
    else:
        x = air(t,f,voice,scoop)
    verify_pitch(beat, voice, midi, f, x)
    events.append((start/SR, len(x)/SR, midi, voice))
    # Peak-normalized notes keep their individual dynamics.
    x *= level*rng.uniform(.94,1.06)/(np.max(np.abs(x))+.00001)
    angle = np.pi*(1+pan)/4
    stereo = x[:,None]*[np.cos(angle),np.sin(angle)]
    m = min(N-start,len(x))
    bus[start:start+m] += stereo[:m]
    bus[:len(x)-m] += stereo[m:]


def verify_pitch(beat, voice, midi, f, x):
    """Estimate the isolated fundamental from phase advance across Hann windows."""
    # Analyze after the attack, before the release, including any vibrato.
    a = int(.060*SR)
    b = min(len(x)-int(.033*SR), a+int((.10 if voice=='wood' else .46)*SR))
    size = (b-a)*2//3
    lag = b-a-size
    t = np.arange(size)/SR
    kernel = np.hanning(size)*np.exp(-1j*TAU*f*t)
    left = np.sum(x[a:a+size]*kernel)
    right = np.sum(x[b-size:b]*kernel)
    delta = np.angle(right*left.conjugate()*np.exp(-1j*TAU*f*lag/SR))
    estimated = f + delta*SR/(TAU*lag)
    cents = 1200*np.log2(estimated/f)
    tuning.setdefault(voice, []).append(cents)
    if not abs(cents) <= 8:
        raise ValueError((beat, voice, midi, estimated, cents))


def verify_score():
    # Exact overlap check including wraparound, onset jitter and the full IR.
    cycle = N/SR
    for a,d,m,v in events:
        if 64*BEAT <= a < 100*BEAT:
            assert m%12 in (2,5,7,9,0), (a,m,v)
        for b,_,n,w in events:
            if (b-a)%cycle < d+3 and (m-n)%12 in (1,6,11):
                raise ValueError(('interval',a,m,v,b,n,w))
    for voice, values in sorted(tuning.items()):
        print(f'{voice:8} {len(values):3} {min(values):+.3f} {max(values):+.3f}')


# Eight bars. Each pair is a MIDI note and the distance to the next attack.
THEME = (
    ((62,1),(65,1),(67,1.5),(65,.5)),
    ((65,1),(62,2),(60,1)),
    ((62,1),(65,1),(67,1),(69,1)),
    ((67,2),(65,1.5),(67,.5)),
    ((69,1.5),(72,.5),(69,1),(67,1)),
    ((65,1),(67,1),(69,2)),
    ((67,1),(65,1),(62,1.5),(60,.5)),
    ((62,4),),
)
ROOTS = (50,48,50,53,45,53,48,50)


def phrase(at, bar, level, voice='xiao', scale=1, transpose=0, pan=.11):
    for i,(pitch,beats) in enumerate(bar):
        gap = beats*scale
        length = gap*rng.uniform(.89,.97)
        if voice=='lute':
            length = min(1.9,gap*1.29)
        note(at,voice,pitch+transpose,length,level*(1 if not i else .87),
             pan,-26 if i==0 else -7)
        at += gap


def support(at, root, level, length=4):
    # D, A, C and F pedals stay within the D minor pentatonic collection.
    fifth = 5 if root==45 else 7
    note(at,'zheng',root,length,level,-.29)
    note(at+length*.38,'zheng',root+fifth,length*.61,level*.74,.31)
    note(at+length*.75,'zheng',root+12,length*.24,level*.49,-.12)


def score():
    # Dawn. A single bell crosses the threshold of the loop.
    note(.25,'temple',50,8,.142,-.23)
    for i,bar in enumerate(THEME):
        b = 4*i
        support(b+.12,ROOTS[i],.117)
        phrase(b+.42,bar,.153)
        if i in (1,3,7):
            note(b+2.5,'zheng',57 if i!=3 else 60,2,.076,.38)

    # Caravan. The only flat second is sheltered by a C and G pedal.
    road = list(THEME)
    road[3] = ((67,1),(65,1),(62,2))
    road[4] = ((67,1.5),(72,.5),(67,1),(65,1))
    road[5] = ((60,1.5),(63,.5),(65,1),(67,1))
    road[6] = ((67,1),(65,1),(60,2))
    for i,bar in enumerate(road):
        b = 32+i*4
        safe = i in (4,5,6)
        support(b,48 if safe else ROOTS[i],.274)
        phrase(b,bar,.39,'lute',pan=.29)
        if i in (0,1,2,3,7):
            phrase(b,bar,.148,transpose=-12,pan=-.2)
        else:
            note(b,'xiao',55,3.72,.143,-.24,-12)
        for j in range(4):
            note(b+j,'wood',67 if j%2 else 60,.48,.083,-.28)
            if j != 1:
                note(b+j+.36,'wood',72,.4,.051,.28)
        note(b+1.5,'camel',79,1.35,.042,.5)
        note(b+1.74,'camel',84,1.12,.028,.39)

    # Cave. D F G A C in every layer. Each nine-beat group contains a
    # low question, a breath, then a high answering figure before the pickup.
    replies = (
        ((74,.5),(69,.5),(67,1),(65,.5),(62,1)),
        ((67,.5),(69,.5),(74,.5),(69,.5),(67,1.5)),
        ((77,.5),(74,.5),(69,1),(72,.5),(69,1)),
        ((67,.5),(65,.5),(62,1),(69,.5),(62,1)),
    )
    for i in range(4):
        b = 64+i*9
        for off,pitch in [(0,38),(2,45),(4,38),(6,45)]:
            note(b+off,'zheng',pitch,2.8,.31,-.22)
            note(b+off,'drum',38 if off!=2 else 45,1.6,.294 if off==0 else .216)
        note(b+8.5,'drum',38,1.12,.146)
        if i in (0,2):
            note(b,'gong',50,4,.103,.39)
        phrase(b,THEME[2*i],.223,transpose=-12,pan=-.16)
        phrase(b,THEME[2*i],.245,'lute',transpose=-12,pan=.08)
        phrase(b+5,replies[i],.355,'lute',pan=.35)
        for j in (0,2,4,6,7,8):
            note(b+j+.48,'wood',69 if j%2 else 62,.4,.076,-.38)
        note(b+6,'zheng',57,2.7,.222,-.35)

    # Solitude. Augment the opening two bars, then let the answer settle.
    note(101,'bowl',57,8,.091,.46)
    note(116,'bowl',62,8,.085,-.39)
    for i,j in enumerate((0,1,6,7)):
        b = 100+7*i
        support(b+.31,(50,48,48,50)[i],.148,6.8)
        phrase(b+.65,THEME[j],.139,scale=1.67,transpose=-12)
    # This shared F and C bridge sustains across the change of tonic.
    note(125,'choir',53,8,.073,-.38)
    note(125.6,'choir',60,7,.049,.35)
    note(126.6,'zheng',53,5,.118,.27)

    # Lingshan. F major pentatonic shares all five notes with D minor.
    arrival = list(THEME)
    arrival[1] = ((65,2),(60,1),(62,1))
    arrival[6] = ((72,1),(69,1),(67,1.5),(65,.5))
    arrival[7] = ((65,4),)
    for i,bar in enumerate(arrival):
        b = 128+4*i
        level = .53+.47*min(i/4.2,1)
        root = (53,48,50,53,45,53,48,53)[i]
        support(b,root,.237*level)
        phrase(b+.34,bar,.247*level)
        if i:
            note(b,'choir',root,5.1,.089*level,-.34)
            note(b+.2,'choir',60 if root!=50 else 57,4.95,.072*level,.46)
        if i>=2:
            note(b+.05,'chime',root+12,3.9,.107*level,.37)
        if i>=4:
            note(b+.36,'choir',65,4.34,.047,-.52)
    phrase(160,((65,2),(67,1),(65,1),(62,3.91)),.186)
    support(160,53,.211)
    support(164,50,.177)
    note(160,'choir',48,5,.064,-.32)
    note(163,'choir',57,7,.076,.36)
    note(166,'zheng',50,5,.199,-.25)


def room():
    out = np.zeros_like(bus)
    for ch in range(2):
        t = np.arange(3*SR)/SR
        ir = noise(t,140,4500)*ramp((t-.024)/.09)*np.exp(-2.45*t)
        ir *= .12/np.linalg.norm(ir)
        for delay,gain in [(.033,.12),(.058,.09),(.087,.066)]:
            ir[round((delay+.006*ch)*SR)] += gain
        wet = fftconvolve(bus[:,ch]*.8+bus[:,1-ch]*.2,ir)
        out[:,ch] = bus[:,ch]+wet[:N]
        out[:len(wet)-N,ch] += wet[N:]
    # Filter with pre-roll from the previous turn of the loop.
    filt = butter(2,[42,7650],fs=SR,btype='bandpass',output='sos')
    out = sosfilt(filt,np.vstack((out[-SR:],out)),axis=0)[SR:]
    out = .9*np.tanh(out/.9)
    # Short guard for decoders that reset the AAC overlap at track boundaries.
    edge = ramp((np.arange(560)-180)/380)[:,None]
    out[:560] *= edge
    out[-560:] *= edge[::-1]
    return out


def measure(args, data=None):
    cmd = ['ffmpeg','-hide_banner',*args,'-af','loudnorm=I=-19:TP=-2:LRA=14:print_format=json',
           '-f','null','-']
    log = subprocess.run(cmd,input=data,capture_output=True,check=True).stderr.decode()
    return json.loads(log[log.rindex('{'):log.rindex('}')+1])


def render(path):
    global rng, bus, events, tuning
    events, tuning = [], {}
    rng = np.random.default_rng(SEED)
    bus = np.zeros((N,2))
    score()
    verify_score()
    mix = room()
    raw = ['-f','f32le','-ar',str(SR),'-ac','2','-i','pipe:0']
    stats = measure(raw,mix.astype('<f4').tobytes())
    for _ in range(3):
        gain = min(-19-float(stats['input_i']),-2.45-float(stats['input_tp']))
        mix *= 10**(gain/20)
        subprocess.run(['ffmpeg','-v','error','-y',*raw,'-c:a','aac','-b:a','96k',
                        '-metadata','title=八十一难','-movflags','+faststart',str(path)],
                       input=mix.astype('<f4').tobytes(),check=True)
        stats = measure(['-i',str(path)])
        print(stats)
        if float(stats['input_tp']) <= -2 and abs(float(stats['input_i'])+19)<.2:
            return
    raise RuntimeError('Check decoded loudness and true peak')


if __name__ == '__main__':
    default = Path(__file__).resolve().parents[1] / 'mods/pilgrims-status/music/bashiyi.m4a'
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    output.parent.mkdir(parents=True, exist_ok=True)
    render(output)
