"""Thu sẵn giọng đọc tự nhiên (Kokoro TTS, giọng af_heart) cho từ + câu ví dụ có sẵn trong app.

Chạy:  python3 tools/make_voice.py [--part i/n]   (cần: pip install kokoro-onnx soundfile; ffmpeg;
       model kokoro-v1.0.onnx + voices-v1.0.bin từ github.com/thewh1teagle/kokoro-onnx/releases)
Kết quả: voice/<khoá>.mp3 và voice/keys.json. Khoá = cyrb53(văn bản đã chuẩn hoá), giống voiceKey() trong EnglishEZ.html.
Chạy lại thì chỉ tạo file còn thiếu.
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'voice')
MODEL = os.environ.get('KOKORO_DIR', '/tmp/kk')
VOICE, SPEED = 'af_heart', 0.9   # app phát ở tốc độ rate/0.9 nên tốc độ thường = như cũ

def norm(t): return re.sub(r'\s+', ' ', str(t)).strip()

def cyrb53(s, seed=0):
    M = 0xFFFFFFFF
    def imul(a, b): return ((a & M) * (b & M)) & M
    h1, h2 = 0xdeadbeef ^ seed, 0x41c6ce57 ^ seed
    b = s.encode('utf-16-le')
    for i in range(0, len(b), 2):
        ch = b[i] | (b[i + 1] << 8)
        h1 = imul(h1 ^ ch, 2654435761); h2 = imul(h2 ^ ch, 1597334677)
    h1 = imul(h1 ^ (h1 >> 16), 2246822507) ^ imul(h2 ^ (h2 >> 13), 3266489909)
    h2 = imul(h2 ^ (h2 >> 16), 2246822507) ^ imul(h1 ^ (h1 >> 13), 3266489909)
    n = 4294967296 * (2097151 & h2) + (h1 & M)
    d = '0123456789abcdefghijklmnopqrstuvwxyz'; r = ''
    while True:
        n, k = divmod(n, 36); r = d[k] + r
        if not n: return r

def texts():
    s = open(os.path.join(ROOT, 'EnglishEZ.html'), encoding='utf-8').read()
    j = lambda i: json.loads(re.search(r'id="%s">(.*?)</script>' % i, s, re.S).group(1))
    out = {}   # giữ thứ tự ưu tiên: sách Global Success, động từ bất quy tắc, rồi các bộ lớn
    add = lambda t: out.setdefault(norm(t), len(out)) if t else None
    mods = sorted(j('builtin-mods'), key=lambda m: (0 if 'global-success' in m['id'] else 2 if 'mochi' in m['id'] else 3))
    for md in mods[:sum('global-success' in m['id'] for m in mods)]:
        for u in md['units']:
            for w in u.get('words', []):
                add(w.get('w')); add(w.get('ex'))
    alts = lambda f: [x.strip() for x in str(f or '').split('/') if x.strip()]
    for u in j('builtin-verbs')['units']:
        for v in u.get('verbs', []):
            add(', '.join(', '.join(alts(v.get(f))) for f in ('v1', 'v2', 'v3')))
            for f in ('v1', 'v2', 'v3'):
                for a in alts(v.get(f)): add(a)
            for e in v.get('examples', []): add(e)
    for t in ['Hello', 'Hello, nice to meet you.', 'My sister likes reading books.']: add(t)
    for md in mods[sum('global-success' in m['id'] for m in mods):]:
        for u in md['units']:
            for w in u.get('words', []): add(w.get('w')); add(w.get('ex'))
    return [t for t in out if re.search('[A-Za-z]', t)]

def main():
    os.makedirs(OUT, exist_ok=True)
    all_t = texts(); keys = {}
    for t in all_t: keys.setdefault(cyrb53(t), t)
    if len(keys) != len(all_t): print('trùng khoá:', len(all_t) - len(keys))
    part = sys.argv[sys.argv.index('--part') + 1] if '--part' in sys.argv else '0/1'
    i, n = map(int, part.split('/'))
    todo = [(k, t) for idx, (k, t) in enumerate(keys.items())
            if idx % n == i and not os.path.exists(os.path.join(OUT, k + '.mp3'))]
    print(f'{len(keys)} câu/từ, phần {part} còn {len(todo)}', flush=True)
    if todo:
        import onnxruntime as ort
        from kokoro_onnx import Kokoro
        so = ort.SessionOptions(); so.intra_op_num_threads = int(os.environ.get('THREADS', '4'))
        sess = ort.InferenceSession(os.path.join(MODEL, 'kokoro-v1.0.onnx'), so, providers=['CPUExecutionProvider'])
        tts = Kokoro.from_session(sess, os.path.join(MODEL, 'voices-v1.0.bin'))
        for c, (k, t) in enumerate(todo):
            a, sr = tts.create(t, voice=VOICE, speed=SPEED, lang='en-us')
            pcm = (a.clip(-1, 1) * 32767).astype('<i2').tobytes()
            tmp = os.path.join(OUT, k + '.tmp.mp3')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(sr), '-ac', '1', '-i', '-',
                            '-af', 'silenceremove=start_periods=1:start_threshold=-50dB', '-b:a', '32k', tmp],
                           input=pcm, check=True)
            os.replace(tmp, os.path.join(OUT, k + '.mp3'))
            if c % 200 == 0: print(c, flush=True)
    have = sorted(k for k in keys if os.path.exists(os.path.join(OUT, k + '.mp3')))
    json.dump(have, open(os.path.join(OUT, 'keys.json'), 'w'), separators=(',', ':'))
    print('keys.json:', len(have))

if __name__ == '__main__': main()
