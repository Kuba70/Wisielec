from pathlib import Path
#Od groka

# Współrzędne wspólne dla wszystkich etapów
W, H = 400, 400
STROKE = 'stroke="#f8fafc" stroke-width="8" stroke-linecap="round" fill="none"'

PARTS = [
    # 1 podstawa
    f'<line x1="80" y1="340" x2="320" y2="340" {STROKE}/>',
    # 2 słup
    f'<line x1="120" y1="340" x2="120" y2="60" {STROKE}/>',
    # 3 belka + zastrzał
    f'<line x1="120" y1="60" x2="260" y2="60" {STROKE}/>',
    f'<line x1="120" y1="100" x2="160" y2="60" {STROKE}/>',
    # 4 lina
    f'<line x1="260" y1="60" x2="260" y2="110" {STROKE}/>',
    # 5 głowa
    f'<circle cx="260" cy="140" r="30" {STROKE}/>',
    # 6 tułów + ręce
    f'<line x1="260" y1="170" x2="260" y2="250" {STROKE}/>',
    f'<line x1="260" y1="200" x2="220" y2="230" {STROKE}/>',
    f'<line x1="260" y1="200" x2="300" y2="230" {STROKE}/>',
    # 7 nogi
    f'<line x1="260" y1="250" x2="230" y2="300" {STROKE}/>',
    f'<line x1="260" y1="250" x2="290" y2="300" {STROKE}/>',
]

# Ile elementów dodać na każdym etapie (suma = 11 linii/kół)
COUNTS = [1]

out = Path("wisielec_etapy")
out.mkdir(exist_ok=True)

for i, n in enumerate(COUNTS):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  
  <body>
  </body>
</svg>
'''
    (out / f"etap_{i}.svg").write_text(svg, encoding="utf-8")
    print(f"zapisano etap_{i}.svg")