from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / 'android' / 'app' / 'src' / 'main' / 'res'
SOURCE = ROOT / 'resources' / 'icon-source.png'

img = Image.open(SOURCE).convert('RGB')
w, h = img.size
side = min(w, h)
left, top = (w - side) // 2, (h - side) // 2
inset = int(side * 0.055)
img = img.crop((left + inset, top + inset, left + side - inset, top + side - inset))

for density, size in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)]:
    folder = RES / f'mipmap-{density}'
    folder.mkdir(parents=True, exist_ok=True)
    img.resize((size, size), Image.Resampling.LANCZOS).save(folder / 'ic_launcher.png', optimize=True)
    img.resize((size, size), Image.Resampling.LANCZOS).save(folder / 'ic_launcher_round.png', optimize=True)

(RES / 'drawable').mkdir(parents=True, exist_ok=True)
(RES / 'mipmap-anydpi-v26').mkdir(parents=True, exist_ok=True)
(RES / 'values').mkdir(parents=True, exist_ok=True)
vector = '''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
    <path android:fillColor="#FFFFFFFF" android:pathData="M54,18 C43,18 34,24 30,33 C20,34 14,42 14,52 C14,62 21,70 31,72 C34,83 44,90 55,88 C64,88 72,83 76,76 C87,74 94,66 94,56 C94,47 88,40 80,37 C77,26 67,18 54,18 Z"/>
    <path android:fillColor="#5B21E8" android:pathData="M51,27 C44,27 39,31 37,37 C29,37 24,43 24,50 C24,57 29,62 37,63 C39,72 46,78 54,78 C62,78 68,73 71,66 C79,65 84,59 84,52 C84,45 79,40 72,39 C70,32 62,27 51,27 Z"/>
    <path android:fillColor="#4EF2C2" android:pathData="M59,31 L42,56 L54,56 L47,78 L70,48 L57,48 Z"/>
    <path android:fillColor="#FFFFFFFF" android:pathData="M43,84 L50,84 L44,94 Z"/>
</vector>'''
(RES / 'drawable' / 'ic_launcher_foreground.xml').write_text(vector, encoding='utf-8')
mono = '''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
    <path android:fillColor="#FFFFFFFF" android:pathData="M54,18 C43,18 34,24 30,33 C20,34 14,42 14,52 C14,62 21,70 31,72 C34,83 44,90 55,88 C64,88 72,83 76,76 C87,74 94,66 94,56 C94,47 88,40 80,37 C77,26 67,18 54,18 Z"/>
    <path android:fillColor="#FF000000" android:pathData="M51,27 C44,27 39,31 37,37 C29,37 24,43 24,50 C24,57 29,62 37,63 C39,72 46,78 54,78 C62,78 68,73 71,66 C79,65 84,59 84,52 C84,45 79,40 72,39 C70,32 62,27 51,27 Z"/>
    <path android:fillColor="#FFFFFFFF" android:pathData="M59,31 L42,56 L54,56 L47,78 L70,48 L57,48 Z"/>
</vector>'''
(RES / 'drawable' / 'ic_launcher_monochrome.xml').write_text(mono, encoding='utf-8')
adaptive = '''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android"><background android:drawable="@color/ic_launcher_background"/><foreground android:drawable="@drawable/ic_launcher_foreground"/></adaptive-icon>'''
(RES / 'mipmap-anydpi-v26' / 'ic_launcher.xml').write_text(adaptive, encoding='utf-8')
(RES / 'mipmap-anydpi-v26' / 'ic_launcher_round.xml').write_text(adaptive, encoding='utf-8')
(RES / 'values' / 'ic_launcher_background.xml').write_text('<?xml version="1.0" encoding="utf-8"?>\n<resources><color name="ic_launcher_background">#5B21E8</color></resources>', encoding='utf-8')
(RES / 'mipmap-anydpi-v33').mkdir(parents=True, exist_ok=True)
(RES / 'mipmap-anydpi-v33' / 'ic_launcher.xml').write_text('''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android"><background android:drawable="@color/ic_launcher_background"/><foreground android:drawable="@drawable/ic_launcher_foreground"/><monochrome android:drawable="@drawable/ic_launcher_monochrome"/></adaptive-icon>''', encoding='utf-8')
print(f'Generated MindSprint launcher icons in {RES}')
