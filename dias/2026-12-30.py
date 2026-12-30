# 30-dic-2026 · modelo v2 (25-dic): una idea central, dibujo que se entiende sin leer, 1 cifra, 2 acciones.
# 12:30 Lumsden AJ, Cooper JG. Arch Dis Child 2017;102(5):473-474. doi:10.1136/archdischild-2016-311750
#       (serie de 3 casos; uva = 3.a causa de atragantamiento con comida en <5 anios; cortar en mitades e idealmente en cuartos hasta los 5)
#       AAP 2010 y HealthyChildren: uvas en cuartos. AHA/AAP 2025: 5 golpes en la espalda + 5 apretones en el abdomen (bebes: en el pecho).
# 19:00 Roberts E, et al. Addiction 2022;117(8):2157-2167. doi:10.1111/add.15786 (21 ensayos, 386 personas, evidencia muy baja; el encebollado NO se estudio)
#       Gunn C, et al. Addiction 2018;113(12):2182-2193. doi:10.1111/add.14404 (dia siguiente: peor atencion, memoria y rapidez)
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *

S = """<style>
.mir{font:700 34px/1.3 Manrope;color:var(--g2);margin-top:28px}
h1.k{font:800 78px/1.04 Manrope;letter-spacing:-.035em;margin-top:10px}
.sub{font:700 33px/1.3 Manrope;margin-top:22px}.sub b{color:var(--red);font-weight:800}
.viz{margin-top:26px;background:var(--g1);border-radius:20px;padding:24px 30px}
.big{font:800 60px/1.1 Manrope;letter-spacing:-.03em;color:var(--red);margin-top:22px}.big span{font:800 34px/1.25 Manrope;letter-spacing:0;color:var(--navy)}
.foot{margin-top:16px}
.ref{flex:none;white-space:nowrap}
.sh{font:800 31px Manrope;margin-top:24px}
.st{display:grid;gap:14px;margin-top:16px}.st div{display:flex;gap:18px;align-items:center;font:700 31px/1.2 Manrope}
.st i{flex:none;width:48px;height:48px;border-radius:12px;background:var(--navy);color:#fff;font:800 26px Manrope;display:flex;align-items:center;justify-content:center}
.help p{font:700 31px/1.3 Manrope}
</style>"""

def tx(x, y, t, c='#102D50', s=27, a='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Manrope" font-weight="800" font-size="{s}" fill="{c}">{t}</text>'

def uva(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="62" ry="78" fill="#7FB23F"/><ellipse cx="-22" cy="-30" rx="12" ry="22" fill="#B9DB82" transform="rotate(18 -22 -30)"/><path d="M0 -78v-20" stroke="#7A5A34" stroke-width="9" stroke-linecap="round"/></g>'

def gajo(x, y, r):
    return f'<g transform="translate({x} {y}) rotate({r})"><path d="M-14 -78C52 -66 52 66 -14 78z" fill="#7FB23F"/><path d="M-14 -78C26 -56 26 56 -14 78C-34 40 -34 -40 -14 -78z" fill="#E6F3C6" stroke="#A9CF6B" stroke-width="4"/><path d="M-10 -44Q2 0 -10 44" stroke="#A9CF6B" stroke-width="4" fill="none" stroke-linecap="round"/></g>'

UVAS = f"""<svg viewBox="0 0 900 340" style="width:84%;margin:0 auto;display:block">
<rect width="436" height="280" rx="20" fill="#FBD9D8"/><rect x="464" width="436" height="280" rx="20" fill="#DDF3E4"/>
{uva(218,150)}
<circle cx="382" cy="54" r="34" fill="#E92724"/><path d="M369 41l26 26M395 41l-26 26" stroke="#fff" stroke-width="9" stroke-linecap="round"/>
{gajo(536,158,-8)}{gajo(624,158,-3)}{gajo(712,158,3)}{gajo(800,158,8)}
<circle cx="852" cy="46" r="34" fill="#1B9E55"/><path d="M836 47l12 12l21 -24" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
{tx(218,326,'ENTERA','#E92724',34)}{tx(682,326,'EN CUATRO, A LO LARGO','#157A41',34)}
</svg>"""

def uvas(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Toma tu uvita, mi amor, pide un deseo.»</div>
<h1 class="k" style="font-size:74px">Entera puede ahogarlo.<br><em>Córtasela en cuatro.</em></h1>
<div class="viz" style="padding:22px 24px 14px">{UVAS}</div>
<div class="sub" style="font-size:34px;margin-top:20px">La uva es <b>la tercera comida que más atraganta</b> a los menores de 5 años. Es redonda y lisa: tapa la garganta.</div>
<div class="sh">Mañana, antes de las 12:</div>
<div class="st"><div><i>1</i>Deja sus uvas cortadas y sin pepas desde temprano</div><div><i>2</i>Que coma sentado y sin apuro, no al ritmo del reloj</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Sus deseos caben en pedacitos.</b><br><b class="y">Mándaselo a la abuela que compra las uvas.</b></p></div>
<div class="foot"><div class="warn"><b>¿No puede toser, llorar ni hablar? 911,</b> 5 golpes en la espalda y 5 apretones sobre el ombligo. Menor de 1 año: en el pecho.</div>
<div class="ref">Lumsden AJ, Cooper JG. Arch Dis Child 2017<br>doi:10.1136/archdischild-2016-311750<br>AHA/AAP 2025 · <b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

PLATO = f"""<svg viewBox="0 0 900 330" style="width:84%;margin:0 auto;display:block">
<g stroke="#B8C2CF" stroke-width="9" fill="none" stroke-linecap="round"><path d="M230 78q-18 -22 0 -40t0 -36"/><path d="M300 78q-18 -22 0 -40t0 -36"/><path d="M370 78q-18 -22 0 -40t0 -36"/></g>
<path d="M90 150h420q-8 150 -140 164h-140q-132 -14 -140 -164z" fill="#2F6FB5"/><path d="M104 206q200 44 392 0" stroke="#fff" stroke-width="8" fill="none" opacity=".55"/>
<ellipse cx="300" cy="150" rx="210" ry="54" fill="#1F548F"/><ellipse cx="300" cy="150" rx="190" ry="44" fill="#E39A3B"/>
<g fill="#F4E6CF"><rect x="180" y="128" width="74" height="32" rx="10" transform="rotate(-8 217 144)"/><rect x="330" y="142" width="78" height="32" rx="10" transform="rotate(10 369 158)"/></g>
<g fill="none" stroke="#B0327A" stroke-width="7"><ellipse cx="292" cy="136" rx="42" ry="13"/><ellipse cx="286" cy="164" rx="34" ry="10"/><ellipse cx="386" cy="128" rx="28" ry="9"/></g>
<g fill="#3C9A4B"><circle cx="262" cy="150" r="6"/><circle cx="336" cy="126" r="6"/><circle cx="326" cy="172" r="6"/><circle cx="222" cy="172" r="6"/></g>
<circle cx="716" cy="140" r="122" fill="#fff" stroke="#102D50" stroke-width="13"/>
<g stroke="#102D50" stroke-width="9" stroke-linecap="round"><path d="M716 36v16M716 228v16M612 140h16M804 140h16"/></g>
<path d="M716 140v-68M716 140l48 32" stroke="#E92724" stroke-width="13" stroke-linecap="round"/><circle cx="716" cy="140" r="11" fill="#E92724"/>
{tx(716,316,'Solo el tiempo','#E92724',36)}
</svg>"""

def chuchaqui(av):
    return f"""{S}<div class="wrap">{head(av,'MITO')}
<div class="mir">«Un encebolladito y quedo como nuevo.»</div>
<h1 class="k" style="font-size:80px">El encebollado<br><em>no cura el chuchaqui.</em></h1>
<div class="viz" style="padding:24px 24px 14px">{PLATO}</div>
<div class="big" style="font-size:56px">21 estudios <span>de remedios para el chuchaqui: ninguno dio una prueba convincente de que funcione.</span></div>
<div class="sh">Lo que sí te sirve:</div>
<div class="st"><div><i>1</i>El 31: come antes de brindar y toma menos</div><div><i>2</i>El 1: no manejes. Tu atención y tus reflejos siguen lentos</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Come tu encebollado, pero que maneje otro.</b><br><b class="y">Mándaselo al que siempre maneja el 1.</b></p></div>
<div class="foot"><div class="warn">El encebollado no se estudió. Ensayos pequeños: 386 personas. <b>No despierta o respira raro: 911.</b></div>
<div class="ref">Roberts E, et al. Addiction 2022 · doi:10.1111/add.15786<br>Gunn C, et al. Addiction 2018 · doi:10.1111/add.14404<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-uvas-en-cuatro': uvas,
    'dr-viera-1900-encebollado-y-chuchaqui': chuchaqui,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-30')
