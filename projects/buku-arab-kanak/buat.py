# Jana buku A5: python3 buat.py <folder node_modules> -> buku.html + PDF
import re,sys,base64,pathlib,subprocess
NM=pathlib.Path(sys.argv[1])
def font(fam,pkg,sub,w):
    d=base64.b64encode((NM/f'@fontsource/{pkg}/files/{pkg}-{sub}-{w}-normal.woff2').read_bytes()).decode()
    return f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/woff2;base64,{d})}}"
FONTS=''.join(font('B','baloo-2','latin',w)+font('A','noto-naskh-arabic','arabic',w) for w in (500,700))
AR=lambda n:''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] for c in str(n))

lines=open('kandungan.txt').read().split('\n')
tables=[];talks=[];cur=None
for l in lines:
    if l=='TABLE': cur=[];tables.append(cur)
    elif l.startswith('P:'): cur=None;talks.append((len(tables),l[3:].strip()))
    elif l.strip() and cur is not None: cur.append([x.strip() for x in l.split('|')])
tables=tables[1:]   # buang isi kandungan asal
def rows(t): return [(r[0],r[-2],r[-1]) for r in t[1:] if len(r)>=3]

def S(b,vb='0 0 100 100'): return f'<svg viewBox="{vb}">{b}</svg>'
def C(x,y,r,f): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>'
def person(dot): 
    return S('<circle cx="50" cy="20" r="14" fill="#f6c29b"/><path d="M28 38h44l6 40H66l-3-22v40H37V56l-3 22H22z" fill="#4dabf7"/>'+dot)
def ring(x,y): return f'<circle cx="{x}" cy="{y}" r="12" fill="#ff6b6b" fill-opacity=".35" stroke="#e03131" stroke-width="4"/>'
SV={
'dada':person(ring(50,48)),'perut':person(ring(50,66)),
'siku':S('<path d="M15 25L42 72L85 45" fill="none" stroke="#f6c29b" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>'+ring(42,72)),
'durian':S('<path d="M50 8l8 11 13-3 2 13 13 5-5 12 9 10-11 8 3 13-14 2-5 13-13-7-13 7-5-13-14-2 3-13-11-8 9-10-5-12 13-5 2-13 13 3z" fill="#94a832" stroke="#6b7f1e" stroke-width="3"/><path d="M36 35l6 8 6-8M55 40l6 8 6-8M40 58l6 8 6-8M57 62l6 8 6-8" stroke="#dce775" stroke-width="3" fill="none"/>'),
'betik':S('<path d="M50 8C62 20 84 45 84 66a34 28 0 01-68 0C16 45 38 20 50 8z" fill="#ffa94d" stroke="#66a80f" stroke-width="6"/><ellipse cx="50" cy="62" rx="14" ry="22" fill="#e8590c"/>'+''.join(C(x,y,3.5,'#212529') for x,y in [(46,52),(54,58),(47,66),(54,74),(46,76)])),
'delima':S(C(50,58,34,'#e03131')+'<path d="M36 28l2-20 7 11 5-13 5 13 7-11 2 20z" fill="#c92a2a"/>'+''.join(C(x,y,5,'#ffc9c9') for x,y in [(42,52),(56,50),(50,64),(38,68),(62,66)])),
'kurma':S('<g fill="#8d5524" stroke="#5c3310" stroke-width="3"><ellipse cx="35" cy="55" rx="17" ry="30" transform="rotate(30 35 55)"/><ellipse cx="66" cy="60" rx="17" ry="30" transform="rotate(-25 66 60)"/></g><path d="M50 8q5 15 -3 25" stroke="#66a80f" stroke-width="6" fill="none"/>'),
'bendi':S('<path d="M22 82Q50 70 70 30l12 8Q68 82 22 82z" fill="#69db7c" stroke="#2b8a3e" stroke-width="4"/><path d="M68 32l6-18 10 6-2 18z" fill="#2b8a3e"/><path d="M26 80Q55 68 75 36" stroke="#2b8a3e" stroke-width="3" fill="none"/>'),
'meja':S('<rect x="8" y="34" width="84" height="12" rx="4" fill="#d9822b"/><path d="M18 46v42M82 46v42" stroke="#a35d1a" stroke-width="9"/><rect x="52" y="46" width="26" height="18" fill="#e8a056"/>'),
'almari':S('<rect x="18" y="8" width="64" height="78" rx="5" fill="#c98a4b"/><path d="M50 12v70" stroke="#7c4a1e" stroke-width="3"/>'+C(43,48,4,'#ffe066')+C(57,48,4,'#ffe066')+'<path d="M26 86v8M74 86v8" stroke="#7c4a1e" stroke-width="8"/>'),
'langsir':S('<rect x="14" y="16" width="72" height="72" fill="#a5d8ff"/><path d="M14 16h34Q44 55 20 88h-6zM86 16H52q4 39 28 72h6z" fill="#f06595"/><rect x="8" y="9" width="84" height="8" rx="4" fill="#8d5524"/>'),
}
# satu ikon bagi setiap perkataan, ikut susunan jadual; @nama = lukisan sendiri, #warna = percikan cat
ICONS=[
 '#e53935 #1e88e5 #fdd835 #43a047 #ffffff #212121 #fb8c00 #f48fb1 #8e24aa #795548 #9e9e9e',
 ' '.join(f'n{i}' for i in range(1,11)),
 '🧑 💇 🙂 👁️ 👂 👃 👄 🦷 👅 @dada @perut ✋ @siku ☝️ 💅 🦵 🦶 🦴 🫀',
 '🍚 🍞 🍰 🍪 🍫 🍦 🍬 🍯 🥛 🍵 ☕ 🧃',
 '🍎 🍊 🍌 🍇 🍉 🥭 🍍 @betik 🍓 @kurma @delima @durian 🍅 🥔 🥦 🌽 @bendi 🌶️',
 '🐈 🐕 🐔 🐇 🐦 🐟 🐄 🐪 🐒 🐅 🦒 🐊 🐍 🐘 🐎 🦁 🐁 🕷️ 🐝 🐜',
 '🏠 🚪 🪟 🛌 🛋️ 🍳 🛁 🚽 🛏️ 🪑 @meja @almari @langsir 🪞 💡 🌀 📺 🧹 🔑 🧊',
 '🏫 📋 👨‍🏫 👩‍🏫 👦 👧 👬 👭 📘 📓 🖊️ 🧽 📏 🎒 ✂️ 📚 ⚽ 💻 🔬 🍱 🕌 ☕ 🎤',
 '🚗 🏍️ 🚲 🚌 🚚 🚆 ✈️ 🚁 🚢 🚤 ⛴️ 🚑 🚓 🚒',
 '🏥 🩺 💊 🏨 🚓 🚒 📮 🏦 🏫 🎓 🕌 📚 🍽️ 🛒 ⛽ 🚏 🚉 🛫 🦓 🏺 ⚖️ 🏭 🪦',
 '👨‍⚕️ 👩‍⚕️ 🦷 👨‍🏫 👮 👨‍🚒 💂 🛡️ 👷 👨‍✈️ 🚖 🎣 👨‍🌾 🌷 👨‍🍳 🧵 👨‍🔧 🏪 💼 📜 👨‍⚖️ 👨‍🚀 💰',
 '⚽ 🏀 🏐 🥅 🤾 🏸 🎾 🏓 🤸 👟 🏃 🪢 🚴 🏹 🏉 ⛳ 🎳 🏊',
 '🌤️ 🌍 ☀️ 🌙 ⭐ ☁️ 🌧️ 💨 🌪️ ⚡ 🌩️ ❄️ 🌈 🌊 🏜️ 🏞️ 🌊 🛶 🏖️ 🏔️ ⛰️ 🐫 🌳 💧 🔥 🟫 🪨',
 '⏰ 😴 🚿 🧼 🪥 💇 👕 🍽️ 🥤 🍳 🚶 🏃 🤸 🪑 🧍 ➡️ 🏡 📥 📤 📖 ✍️ 📚 👩‍🏫 🧠 🎨 🧸 🗣️ 👀 🙋 💬 😂 😢 😊 🧳 🛍️ 🏪 🧹 🧽 🔍 💦 🕌 🤲 🌙 🛌',
 '1️⃣ 2️⃣ 3️⃣ 4️⃣ 5️⃣ 6️⃣ 7️⃣',
 '🎆 💝 🌱 🌦️ 🌼 ☀️ 🏖️ 🇲🇾 🍂 🎃 🍁 🎉',
]
HIJ=[('Muharam','Muharram','مُحَرَّمٌ','🌙'),('Safar','Shafar','صَفَرٌ','🧭'),('Rabiulawal',"Rabii‘ul-awwal",'رَبِيعُ الْأَوَّلِ','🕌'),('Rabiulakhir',"Rabii‘ul-aakhir",'رَبِيعُ الْآخِرِ','🌿'),('Jamadilawal','Jumaadal-uulaa','جُمَادَى الْأُولَى','⛅'),('Jamadilakhir','Jumaadal-aakhirah','جُمَادَى الْآخِرَةُ','🌤️'),('Rejab','Rajab','رَجَبٌ','✨'),('Syaaban',"Sya‘baan",'شَعْبَانُ','🌟'),('Ramadan','Ramadhaan','رَمَضَانُ','🏮'),('Syawal','Syawwaal','شَوَّالٌ','🎉'),('Zulkaedah',"Dzul-qa‘dah",'ذُو الْقَعْدَةِ','🧳'),('Zulhijah','Dzul-hijjah','ذُو الْحِجَّةِ','🕋')]
TH=[('Warna','#e8505b'),('Nombor','#f08c00'),('Anggota Badan','#d6336c'),('Makanan & Minuman','#e8590c'),('Buah & Sayur','#2f9e44'),('Haiwan','#a0612a'),('Di Rumah','#1c7ed6'),('Di Sekolah','#7048e8'),('Kenderaan','#0c8599'),('Tempat Awam','#4263eb'),('Pekerjaan','#c2255c'),('Sukan','#5c940d'),('Alam Semula Jadi','#099268'),('Perbuatan Harian','#ae3ec9'),('Hari','#1971c2'),('Bulan','#5f3dc4')]
MAIN=['🎨','🔢','🖐️','🍽️','🍉','🦁','🏠','🎒','🚗','🏙️','👷','⚽','🌈','🤸','📅','🌙']
CNT=['⭐','🍎','🎈','🐟','🌸','🚗','🍓','🦋','🍪','🐥']

def icon(k):
    if k[0]=='@': return SV[k[1:]]
    if k[0]=='#': return S(f'<path d="M50 8c14-4 20 12 30 16s16 16 8 28 6 28-10 34-22-8-36 2-32-2-28-18-12-24 0-36 2-22 16-22 10 0 20-4z" fill="{k}" stroke="#495057" stroke-width="{2.5 if k=="#ffffff" else 0}"/><ellipse cx="34" cy="32" rx="9" ry="5" fill="#fff" opacity=".55" transform="rotate(-35 34 32)"/>')
    if k[0]=='n':
        n=int(k[1:]); return f'<div class="cnt c{min(n,5) if n<6 else 6}">'+f'<i>{CNT[n-1]}</i>'*n+'</div>'
    return f'<b class="em">{k}</b>'

def kid(girl,w=30):
    face='<circle cx="60" cy="62" r="32" fill="#f7c9a0"/>'
    eyes=C(49,62,4,'#3b2a20')+C(71,62,4,'#3b2a20')+C(42,72,5,'#ff8787')+C(78,72,5,'#ff8787')+'<path d="M50 76q10 10 20 0" stroke="#3b2a20" stroke-width="3" fill="none" stroke-linecap="round"/>'
    if girl: b='<path d="M60 14C25 14 17 44 20 72L8 140h104L100 72c3-28-5-58-40-58z" fill="#f06595"/>'+face.replace('r="32"','r="29"')+eyes+'<path d="M33 52q27-30 54 0q-6-26-27-27t-27 27z" fill="#d6336c"/>'
    else: b='<path d="M22 140q2-46 38-46t38 46z" fill="#20c997"/>'+face+'<path d="M28 52q-2-34 32-34t32 34q-32-12-64 0z" fill="#212529"/><path d="M29 42q31-10 62 0l-1 6q-30-9-60 0z" fill="#fcc419"/>'+eyes
    return f'<svg class="kid" style="width:{w}mm" viewBox="0 0 120 140">{b}</svg>'

def kiki(w=40):
    return f'<svg class="kiki" style="width:{w}mm" viewBox="0 0 120 130"><path d="M88 110q30 0 24-34" stroke="#ff9f43" stroke-width="11" fill="none" stroke-linecap="round"/><ellipse cx="60" cy="100" rx="34" ry="28" fill="#ff9f43"/><ellipse cx="60" cy="106" rx="19" ry="20" fill="#fff3e0"/><path d="M18 40L22 4l28 18zM102 40L98 4 70 22z" fill="#ff9f43"/><path d="M25 26l2-13 12 8zM95 26l-2-13-12 8z" fill="#ff8fab"/><ellipse cx="60" cy="50" rx="44" ry="36" fill="#ffaf55"/><path d="M50 16l4 12M60 14v14M70 16l-4 12" stroke="#e8710a" stroke-width="4" stroke-linecap="round"/>'+C(43,48,8,'#2b2d42')+C(77,48,8,'#2b2d42')+C(46,45,3,'#fff')+C(80,45,3,'#fff')+C(30,62,6,'#ff8fab')+C(90,62,6,'#ff8fab')+'<path d="M55 58h10l-5 6z" fill="#e64980"/><path d="M48 66q6 8 12 0 6 8 12 0" stroke="#2b2d42" stroke-width="2.5" fill="none" stroke-linecap="round"/><path d="M8 54l20 4M8 68l20-3M112 54l-20 4M112 68l-20-3" stroke="#8d5524" stroke-width="2"/><ellipse cx="42" cy="124" rx="13" ry="6" fill="#fff3e0"/><ellipse cx="78" cy="124" rx="13" ry="6" fill="#fff3e0"/></svg>'

P=[];toc=[]
def page(body,cls='',c='#4263eb',num=True):
    n=len(P)+1
    P.append(f'<section class="{cls}" style="--c:{c}">{body}'+(f'<div class="pn">{n} · {AR(n)}</div>' if num else '')+'</section>')
def deco(es):
    pos=[(8,10),(78,6),(1,90),(86,89),(44,4),(84,44),(3,46)]
    return ''.join(f'<span class="deco" style="left:{x}%;top:{y}%;transform:rotate({(i*37)%40-20}deg)">{e}</span>' for i,(e,(x,y)) in enumerate(zip(es,pos)))

page(deco('⭐🌙🎈🌈✨📚🦋')+f'<div class="cv"><h2>اللُّغَةُ الْعَرَبِيَّةُ لِلْأَطْفَالِ</h2><h1>Jom Belajar<br><span>Bahasa Arab!</span></h1><p>Jom kenal 300+ perkataan bersama Ali, Maryam &amp; Kiki!</p><div class="kids">{kid(False,42)}{kiki(34)}{kid(True,42)}</div><div class="pill">🙈 Buku Tutup &amp; Teka · 300+ perkataan</div></div>','cover',num=False)
page(deco('🌟🎨🚀🍉🐘✏️🌸')+'<div class="own"><h1>Buku Ini Milik</h1><h2>هٰذَا كِتَابِي</h2><div class="frame">Tampal gambar awak di sini 📸</div><p>Nama: <u></u></p><p>Kelas: <u></u></p><p>Sekolah: <u></u></p></div>','soft',num=False)
tocpage=len(P); page('TOC','soft')

MESRA={'Siapakah nama kamu?':'Siapa nama awak?','Nama saya Maryam. Siapakah nama kamu?':'Nama saya Maryam. Awak pula?',
'Berapakah umur kamu?':'Umur awak berapa?','Umur saya sepuluh tahun. Berapakah umur kamu?':'Umur saya 10 tahun. Awak pula?','Umur saya sembilan tahun.':'Saya 9 tahun.',
'Di manakah kamu tinggal?':'Awak tinggal di mana?','Saya tinggal di Shah Alam. Kamu pula?':'Saya tinggal di Shah Alam. Awak pula?',
'Ali, saya mahu belajar Bahasa Arab.':'Ali, saya nak belajar Bahasa Arab!','Apakah yang kita akan belajar?':'Kita nak belajar apa?',
'Kita akan belajar warna, nombor, buah-buahan, haiwan dan banyak lagi!':'Kita belajar warna, nombor, buah, haiwan dan macam-macam lagi!',
'Seronoknya! Saya sudah bersedia!':'Wah, seronoknya! Saya dah sedia!','Saya juga sudah bersedia!':'Saya pun dah sedia!',
'Mari kita belajar bersama-sama!':'Jom kita belajar sama-sama!','Ayuh!':'Jom!','Apakah warna ini?':'Ini warna apa?','Dan apakah warna ini?':'Yang ini pula?',
'Dan apakah warna ini, Ali?':'Yang ini pula, Ali?','Ya, kuning!':'Betul, kuning!','Dan saya suka warna merah jambu.':'Saya pula suka merah jambu!',
'Warna biru cantik!':'Biru cantik!','Warna merah jambu juga cantik!':'Merah jambu pun cantik!'}
def talk(title,arab,ls,c):
    out=[]
    for l in ls:
        m=re.match(r'(عَلِيّ|مَرْيَم)\s*:\s*(.*)',l)
        if not m: continue
        a=re.match(r'([^A-Za-z]+)(.*)',m[2]); t=a[2].strip(); out.append((m[1].startswith('مَ'),a[1].strip(),MESRA.get(t,t)))
    for i in range(0,len(out),5):
        b=''.join(f'<div class="say {"g" if g else ""}">{kid(g,13)}<div class="bub"><small>{"Maryam · مَرْيَمُ" if g else "Ali · عَلِيٌّ"}</small><p dir="rtl">{a}</p><em>{ms}</em></div></div>' for g,a,ms in out[i:i+5])
        page(f'<header><div><h1>{title}</h1><h2>{arab}</h2></div><b class="em">💬</b></header>{b}','talk',c)
toc.append(('👋','Jom Berkenalan','هَيَّا نَتَعَارَفْ',len(P)+1,'#e64980'))
talk('Jom Berkenalan!','هَيَّا نَتَعَارَفْ',[l for k,l in talks if k==1],'#e64980')

# (kata Kiki, misi 1, misi 2, misi 3)
INTRO=[
('Wah, cantiknya warna-warni! Warna apa kesukaan awak?','Cari 3 benda warna merah','Sebut warna baju awak dalam Arab','Warnakan bintang kesukaan awak'),
('Jom kira sama-sama! Waahidun, itsnaani, tsalaasatun…','Kira jari awak dari 1 hingga 10','Sebut umur awak dalam Arab','Kira berapa pintu di rumah'),
('Pegang hidung! Sekarang pegang telinga! Hihi…','Tunjuk mata, hidung dan mulut','Main “Sebut & Sentuh” dengan kawan','Hafal 5 anggota badan'),
('Nyum nyum! Kiki dah lapar ni. Awak suka makan apa?','Sebut sarapan awak pagi tadi','Olok-olok jadi penjual kedai','Ucap “Bismillah” sebelum makan'),
('Buah dan sayur buat kita sihat dan kuat!','Cari 2 buah di dapur','Sebut buah kesukaan awak','Lukis satu sayur'),
('Meow! Itu Kiki! Jom jumpa kawan-kawan Kiki!','Tiru bunyi 3 haiwan','Teka haiwan dengan kawan','Hafal nama kucing: Qitthun'),
('Selamat datang ke rumah Kiki! Masuklah!','Sentuh 5 benda dan sebut namanya','Tampal label Arab pada pintu','Ajar mak atau ayah 1 perkataan'),
('Yeay, masa sekolah! Beg awak dah siap?','Sebut 3 benda dalam beg awak','Sebut “cikgu” dalam Arab','Cari perpustakaan sekolah'),
('Brum brum! Jom kita jalan-jalan!','Kira kereta warna putih','Tiru bunyi ambulans','Lukis kenderaan impian awak'),
('Kita nak pergi mana hari ni? Jom teroka!','Sebut 3 tempat dekat rumah','Olok-olok jadi pemandu pelancong','Hafal “masjid” dan “sekolah”'),
('Besar nanti awak nak jadi apa? Kiki nak jadi doktor!','Sebut cita-cita awak dalam Arab','Lakonkan satu pekerjaan, kawan teka','Tanya cita-cita kawan'),
('Lari, lompat, sepak! Jom bergerak!','Lompat 5 kali sambil kira dalam Arab','Sebut sukan kesukaan awak','Ajak kawan bermain'),
('Cantiknya alam ciptaan Allah. Subhanallah!','Pandang langit, sebut apa yang nampak','Cari pokok, batu dan air','Ucap “Alhamdulillah”'),
('Dari bangun sampai tidur, awak buat apa?','Buat aksi 5 perbuatan, kawan teka','Sebut apa awak buat pagi tadi','Tolong mak atau ayah hari ini'),
('Hari ni hari apa ya? Kiki pun nak tahu!','Sebut hari ini dalam Arab','Nyanyikan 7 nama hari','Sebut hari kesukaan awak'),
('Bulan apa awak lahir? Jom cari!','Bulatkan bulan lahir awak','Sebut bulan puasa dalam Arab','Kira bulan sampai Hari Raya')]

def opener(i):
    name,c=TH[i]; k,*m=INTRO[i]
    page(deco(['⭐',MAIN[i],'✨','🎈','🌟'])+f'<div class="op"><div class="badge">Misi {i+1}</div><h1>{"Bulan" if i==15 else name}</h1><div class="big em">{MAIN[i]}</div><div class="talkrow"><div class="speech">{k}</div>{kiki(34)}</div><div class="mission"><h3>🎯 Misi Awak</h3>'+''.join(f'<p><i></i>{x}</p>' for x in m)+'</div></div>','opener',c)

def lipat(i,items,title,arab):
    name,c=TH[i]; pick=items[::max(1,len(items)//6)][:6]
    rows_=''.join(f'<div class="lr"><div class="q"><s>☆</s><div class="pic">{icon(k)}</div><p class="ar" dir="rtl">{a}</p></div><div class="ans"><b>{ms}</b><small>{r}</small></div></div>' for ms,r,a,k in pick)
    page(f'<div class="main"><h1>🙈 Tutup &amp; Teka</h1><p class="how">Tutup ruang kuning dengan kad Kiki. Teka maksudnya, alih &amp; semak. Betul? Warnakan ☆!</p>{rows_}<div class="score">{title}: saya dapat ___ / 6 ⭐</div></div>','fold',c)

def chapter(i,items,title=None,arab=None):
    name,c=TH[i]; title=title or name; arab=arab or tables_h[i]
    toc.append((MAIN[i],title,arab,len(P)+1,c))
    if title!='Bulan Hijrah': opener(i)
    for s in range(0,len(items),9):
        chunk=items[s:s+9]
        g=''.join(f'<div class="card"><s>☆</s><div class="pic">{icon(k)}</div><p class="ar" dir="rtl">{a}</p><p class="ru">{r}</p><p class="ms">{ms}{" <span>"+AR(s+j+1)+"</span>" if i==1 else ""}</p></div>' for j,(ms,r,a,k) in enumerate(chunk))
        left=9-len(chunk)
        if left:
            span=3-len(chunk)%3 if len(chunk)%3 else 0
            if span: g+=f'<div class="yay" style="grid-column:span {span}"><b class="em">🏆</b>Hebat! · أَحْسَنْتَ</div>'
            rest=(left-span)//3
            if rest: g+=f'<div class="yay big" style="grid-column:span 3;grid-row:span {rest}">{kiki(20)}Jom lukis! Lukis benda kesukaan awak di sini ✏️</div>'
        page(f'<header><div><h1>{title}{" (lagi!)" if s else ""}</h1><h2>{arab}</h2></div><b class="em">{MAIN[i]}</b></header><div class="grid">{g}</div>','ch',c)

    if title!='Bulan Hijrah': lipat(i,items,title,arab)

tables_h=[t[0][0].split(' / ')[0].strip() for t in tables[:14]]+['أَيَّامُ الْأُسْبُوعِ','الشُّهُورُ']
for i,t in enumerate(tables[:16]):
    R=rows(t); ic=ICONS[i].split()
    assert len(R)==len(ic),(i,len(R),len(ic),[r[0] for r in R])
    if i==1: R=[(r[0],r[2],r[3]) for r in [x for x in t[1:]]]
    R=[(m,r,a.replace('صَحْرَاءٌ','صَحْرَاءُ'),k) for (m,r,a),k in zip(R,ic)]
    if i<15: chapter(i,R)
    else:
        chapter(15,R,'Bulan Masihi','الشُّهُورُ الْمِيلَادِيَّةُ')
        chapter(15,[(a,b,c,d) for a,b,c,d in HIJ],'Bulan Hijrah','الشُّهُورُ الْهِجْرِيَّةُ')
    if i==0: talk('Jom Berbual: Warna','هَيَّا نَتَحَدَّثْ',[l for k,l in talks if k>1],TH[0][1])

def match(title,pairs):
    order=[2,4,0,5,1,3]
    l=''.join(f'<div class="m"><b class="em">{e}</b><i></i></div>' for e,_ in pairs)
    r=''.join(f'<div class="m w"><i></i><span dir="rtl">{pairs[j][1]}</span></div>' for j in order)
    page(f'<header><div><h1>{title}</h1><h2>صِلْ بِخَطٍّ</h2></div><b class="em">✏️</b></header><p class="tip">Jom sambungkan gambar dengan perkataan yang betul!</p><div class="match"><div>{l}</div><div>{r}</div></div>','game','#f76707')
toc.append(('🧩','Jom Main!','هَيَّا نَلْعَبْ',len(P)+1,'#f76707'))
match('Padankan Haiwan',[('🐈','قِطٌّ'),('🐘','فِيلٌ'),('🐟','سَمَكَةٌ'),('🦁','أَسَدٌ'),('🐝','نَحْلَةٌ'),('🐇','أَرْنَبٌ')])
match('Padankan Buah',[('🍎','تُفَّاحٌ'),('🍌','مَوْزٌ'),('🍇','عِنَبٌ'),('🍉','بِطِّيخٌ'),('🍊','بُرْتُقَالٌ'),('🍍','أَنَانَاسٌ')])
page(deco('🎉⭐🎈🏆✨🌟🎊')+f'<div class="cert"><b class="em">🏅</b><h1>Sijil Tahniah</h1><h2>مَبْرُوكٌ</h2><p>Tahniah diucapkan kepada</p><u></u><p>kerana dah habis belajar<br><b>Jom Belajar Bahasa Arab!</b></p><div class="kids">{kid(False,28)}{kid(True,28)}</div><div class="sign"><span>Tarikh</span><span>Tandatangan Guru / Ibu Bapa</span></div></div>','soft',num=False)

P[tocpage]=P[tocpage].replace('TOC','<header><div><h1>Jom Pilih!</h1><h2>الْمُحْتَوِيَاتُ</h2></div><b class="em">🗺️</b></header><div class="toc">'+''.join(f'<div style="--t:{c}"><b class="em">{e}</b><span>{t}</span><em dir="rtl">{a}</em><i>{n}</i></div>' for e,t,a,n,c in toc)+'</div>')

KAD=f'<section class="kad" style="--c:#e64980">'+''.join(f'<div style="background:{c}"><b>Ssst…<br>teka dulu!</b>{kiki(36)}<span>🙈</span><p>Jom Belajar<br>Bahasa Arab!</p></div>' for c in ('#e64980','#1c7ed6','#2f9e44'))+'</section>'
CSS='''
.kad{display:flex;justify-content:center;align-items:center;background:#fff;padding:0}.kad>div{width:46mm;height:185mm;border:.3mm dashed #495057;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:space-around;text-align:center;font-size:14pt}.kad span{font-family:'Noto Color Emoji';font-size:44pt}.kad p{font-size:11pt;font-weight:700}
@page{size:148mm 210mm;margin:0}*{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:B,A,'Noto Color Emoji';color:#2b2d42}h2,.ar,[dir=rtl]{font-family:A,B}
.em{font-family:'Noto Color Emoji';font-style:normal;font-weight:400}
section{width:148mm;height:210mm;position:relative;overflow:hidden;page-break-after:always;background:color-mix(in srgb,var(--c) 13%,#fffdf7);
 background-image:radial-gradient(color-mix(in srgb,var(--c) 22%,transparent) 1mm,transparent 1.1mm);background-size:9mm 9mm;padding:0 6mm}
header{margin:0 -6mm 3mm;height:29mm;background:var(--c);color:#fff;border-radius:0 0 12mm 12mm;display:flex;justify-content:space-between;align-items:center;padding:0 8mm;box-shadow:0 1.5mm 0 color-mix(in srgb,var(--c) 45%,#fff)}
header h1{font-size:19pt;line-height:1.1}header h2{font-size:17pt;line-height:1.6;color:#fff3bf}
header>b{font-size:30pt;background:#fff;border-radius:50%;width:20mm;height:20mm;display:flex;align-items:center;justify-content:center}
.grid{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,53.5mm);gap:2.8mm;margin-top:4mm}
.card{position:relative;background:#fff;border:.9mm solid var(--c);border-radius:6mm;text-align:center;display:flex;flex-direction:column;align-items:center;padding:1mm;box-shadow:0 1.2mm 0 color-mix(in srgb,var(--c) 40%,#fff)}
.pic{height:22mm;width:100%;display:flex;align-items:center;justify-content:center}.pic svg{height:20mm;width:24mm}.pic>b{font-size:40pt;line-height:1}
.ar{font-weight:700;font-size:17pt;line-height:1.65;color:var(--c);white-space:nowrap}
.ru{font-size:9.5pt;font-weight:700;color:#6c757d;line-height:1.2;white-space:nowrap}
.ms{font-weight:700;font-size:10pt;line-height:1.1;margin-top:auto;margin-bottom:auto}.ms span{font-family:A;color:var(--c);font-size:13pt}
.cnt{display:flex;flex-wrap:wrap;justify-content:center;align-content:center;gap:.6mm;width:30mm}.cnt i{font-family:'Noto Color Emoji';font-style:normal;font-size:11pt}
.cnt.c1 i{font-size:40pt}.cnt.c2 i{font-size:28pt}.cnt.c3 i{font-size:20pt}.cnt.c4 i{font-size:20pt;width:11mm}.cnt.c5 i{font-size:17pt;width:9mm}
.yay{border:.9mm dashed var(--c);border-radius:6mm;background:#ffffffcc;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:700;color:var(--c);font-size:11pt;text-align:center}
.yay b{font-size:30pt}.yay.big{justify-content:flex-start;padding-top:2mm}
.pn{position:absolute;bottom:2.5mm;left:50%;transform:translateX(-50%);font-family:B,A;font-weight:700;font-size:9pt;background:var(--c);color:#fff;border-radius:5mm;padding:0 4mm}
.say{display:flex;gap:2.5mm;align-items:flex-end;margin-top:3mm}.say.g{flex-direction:row-reverse}.kid{flex:none}
.card s{position:absolute;top:0;right:2mm;text-decoration:none;font-size:14pt;color:#f59f00;line-height:1.3}
.card:nth-child(odd){transform:rotate(-1deg)}.card:nth-child(even){transform:rotate(1deg);background:#fffbeb}
.opener{background:var(--c)}.op{position:relative;z-index:2;height:100%;display:flex;flex-direction:column;align-items:center;text-align:center}
.badge{margin-top:8mm;background:#ffe066;border-radius:8mm;padding:0 7mm;font-weight:700;font-size:14pt;color:#2b2d42;transform:rotate(-3deg)}
.op h1{color:#fff;font-size:28pt;line-height:1.15;margin-top:2mm;text-shadow:0 1mm 0 #0004}
.op .big{width:52mm;height:52mm;background:#fff;border-radius:50%;border:2.5mm solid #ffe066;display:flex;align-items:center;justify-content:center;font-size:76pt;margin-top:3mm}
.talkrow{display:flex;align-items:center;gap:2mm;margin-top:5mm;text-align:left}.speech{background:#fff;border-radius:7mm 7mm 1mm 7mm;padding:3mm 4mm;font-weight:700;font-size:12pt;line-height:1.25;width:88mm}
.mission{margin-top:5mm;width:130mm;background:#fffdf0;border:1mm dashed #f59f00;border-radius:7mm;padding:2mm 6mm 3mm;text-align:left}.mission h3{font-size:14pt;color:#e8590c;text-align:center}
.mission p{display:flex;align-items:center;gap:3mm;font-weight:700;font-size:11pt;margin-top:1.5mm}.mission i{width:6mm;height:6mm;border:.7mm solid #f59f00;border-radius:2mm;background:#fff;flex:none}
.bub{flex:1;background:#fff;border-radius:6mm 6mm 6mm 1mm;border:.8mm solid #38d9a9;padding:1mm 4mm 1.5mm;min-height:27mm}.say.g .bub{border-color:#f783ac;border-radius:6mm 6mm 1mm 6mm}
.bub small{font-family:B,A;font-weight:700;color:var(--c);font-size:8pt}.bub p{font-weight:700;font-size:14pt;line-height:1.65;text-align:right}.bub em{display:block;font-style:normal;font-size:9.5pt;line-height:1.2}
.toc{margin-top:4mm}.toc>div{display:flex;align-items:center;gap:2mm;background:#fff;border-left:2.5mm solid var(--t);border-radius:3mm;height:8mm;margin-bottom:.8mm;padding:0 2.5mm}
.toc b{font-size:11pt}.toc span{font-weight:700;font-size:10pt;flex:1}.toc em{font-style:normal;font-size:10pt;color:var(--t);white-space:nowrap}.toc i{font-style:normal;font-weight:700;width:7mm;text-align:right;color:var(--t)}
.cover{background:linear-gradient(#74c0fc,#a5d8ff 45%,#fff3bf);padding:0}.cover:after{content:"";position:absolute;bottom:-28mm;left:-15%;width:130%;height:62mm;background:#8ce99a;border-radius:50% 50% 0 0}
.deco{position:absolute;font-family:'Noto Color Emoji';font-size:26pt;z-index:1}
.cv,.own,.cert{position:relative;z-index:2;text-align:center;height:100%;display:flex;flex-direction:column;align-items:center}
.cv h2{margin-top:19mm;font-size:22pt;color:#862e9c}.cv h1{font-size:36pt;line-height:1.05;color:#d6336c;text-shadow:1mm 1mm 0 #fff,-.6mm -.6mm 0 #fff,.6mm -.6mm 0 #fff,-.6mm .6mm 0 #fff}
.cv h1 span{color:#5f3dc4}.cv p{font-weight:700;font-size:13pt;margin-top:3mm}.cv .kids{margin-top:auto;display:flex;gap:6mm}
.pill{background:#fff;border-radius:8mm;padding:1.5mm 6mm;font-weight:700;color:#2b8a3e;margin:4mm 0 8mm;font-size:11pt}
.own h1{margin-top:20mm;font-size:28pt;color:var(--c)}.own h2,.cert h2{font-size:20pt;color:#d6336c}
.frame{width:80mm;height:80mm;border-radius:50%;border:2mm dashed #ffa94d;background:#fff;display:flex;align-items:center;justify-content:center;margin:6mm 0;color:#868e96}
.own p{font-weight:700;font-size:14pt;margin-top:5mm;width:110mm;text-align:left;display:flex}u{flex:1;border-bottom:.6mm dotted #495057;text-decoration:none;margin-left:2mm}
.cert>b{font-size:64pt;margin-top:12mm}.cert h1{font-size:32pt;color:#e8590c;line-height:1.1}.cert p{font-size:12pt;margin-top:3mm}.cert u{flex:none;width:100mm;height:14mm}
.cert .kids{display:flex;gap:10mm;margin-top:6mm}.sign{display:flex;gap:14mm;margin-top:13mm}.sign span{border-top:.5mm solid #495057;width:50mm;font-size:9pt;padding-top:1mm}
.main{padding-top:5mm}.main h1{color:var(--c);font-size:19pt;text-align:center}.how{font-size:9pt;font-weight:700;text-align:center;line-height:1.25;margin-bottom:2mm}
.lr{display:flex;height:26mm;margin-bottom:1.6mm;background:#fff;border:.8mm solid var(--c);border-radius:5mm;overflow:hidden}
.q{width:92mm;display:flex;align-items:center;position:relative;padding:0 1mm}.q s{text-decoration:none;color:#f59f00;font-size:17pt;width:6mm}
.q .pic{width:18mm;height:100%}.q .pic svg{width:16mm;height:16mm}.q .pic>b{font-size:28pt}.q .cnt{width:18mm}.q .cnt i{font-size:8pt;width:auto}.q .cnt.c1 i{font-size:28pt}.q .cnt.c2 i{font-size:17pt}
.q .ar{flex:1;text-align:center;font-size:15pt;white-space:normal;line-height:1.5}
.ans{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:#fff3bf;line-height:1.2;padding:0 1mm}.ans b{font-size:11pt}.ans small{font-size:8pt;color:#6c757d}
.score{text-align:center;font-weight:700;color:var(--c);margin-top:1mm;font-size:10.5pt}
.tip{text-align:center;font-weight:700;margin-top:3mm}.match{display:flex;justify-content:space-between;margin-top:4mm}.match>div{width:52mm}
.m{height:23mm;margin-bottom:2.5mm;background:#fff;border:.9mm solid var(--c);border-radius:6mm;display:flex;align-items:center;justify-content:space-between;padding:0 4mm}
.m b{font-size:34pt;margin:auto}.m i{width:4mm;height:4mm;border-radius:50%;background:var(--c)}.m span{font-family:A;font-weight:700;font-size:22pt;margin:auto}
'''
pathlib.Path('buku.html').write_text(f'<!doctype html><meta charset="utf-8"><style>{FONTS}{CSS}</style>{"".join(P)}')
subprocess.run(['node','render.js','buku.html','Buku-Bahasa-Arab-Kanak-kanak-A5.pdf'],check=True)
pathlib.Path('kad.html').write_text(f'<!doctype html><meta charset="utf-8"><style>{FONTS}{CSS}</style>{KAD}')
subprocess.run(['node','render.js','kad.html','Kad-Penutup-Kiki.pdf'],check=True)
print(len(P),'muka')
