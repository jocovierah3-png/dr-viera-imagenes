# 31-dic-2026 · modelo v2 (25-dic): una idea central, dibujo que se entiende sin leer, 1 cifra, 2 acciones.
# 12:30 Parra R, Saud C, Espinoza C. Toxics 2022;10(5):264. doi:10.3390/toxics10050264
#       (Quito, 1 de enero de 2016-2020: media maxima de 24 h de PM2.5 entre 13,4 y 121,5 ug/m3; guia OMS 2021 = 15 -> 121,5/15 = 8,1 veces, calculo propio)
#       DeVries R, et al. COPD 2017 (metaanalisis PM2.5 y EPOC, +2,5 % por 10 ug/m3) · EPA/CDC: humo, asma, EPOC, corazon y mayores.
# 19:00 Ren H, Ramsey DJ. BMJ Case Rep 2026;19:e268982. doi:10.1136/bcr-2025-268982 (1 caso)
#       Waisberg E, et al. BMJ 2023;383:p2520. doi:10.1136/bmj.p2520 (hasta 80 km/h, <0,05 s) · AAO (45 grados, fria, no frotar ni apretar)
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

def no(x, y):
    return f'<circle cx="{x}" cy="{y}" r="34" fill="#E92724"/><path d="M{x-13} {y-13}l26 26M{x+13} {y-13}l-26 26" stroke="#fff" stroke-width="9" stroke-linecap="round"/>'
def si(x, y):
    return f'<circle cx="{x}" cy="{y}" r="34" fill="#1B9E55"/><path d="M{x-16} {y+1}l12 12l21 -24" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'

HUMO = f"""<svg viewBox="0 0 900 350" style="width:86%;margin:0 auto;display:block">
<rect width="900" height="290" rx="20" fill="#1B3557"/><rect y="262" width="900" height="28" fill="#0E2138"/>
<g fill="#8C97A6"><circle cx="205" cy="120" r="36"/><circle cx="250" cy="82" r="46"/><circle cx="312" cy="62" r="50"/><circle cx="380" cy="72" r="46"/><circle cx="440" cy="98" r="40"/><circle cx="488" cy="130" r="30"/></g>
<g fill="#A9B2BF"><circle cx="226" cy="106" r="26"/><circle cx="290" cy="74" r="32"/><circle cx="360" cy="80" r="30"/><circle cx="424" cy="106" r="24"/></g>
<g transform="translate(190 0)"><path d="M-74 264C-104 206 -58 186 -62 140C-30 160 -24 130 -4 104C6 138 42 136 40 172C62 176 86 220 66 264z" fill="#F28A1C"/>
<rect x="-34" y="190" width="68" height="74" rx="14" fill="#2F6FB5"/><path d="M-34 204l-34 22M34 204l34 22" stroke="#2F6FB5" stroke-width="18" stroke-linecap="round"/>
<circle cy="164" r="30" fill="#F0D9A8"/><path d="M-38 146h76l-14 -8v-22h-48v22z" fill="#7A3B1E"/><path d="M-14 158l10 10M-4 158l-10 10M5 158l10 10M15 158l-10 10M-10 180h20" stroke="#102D50" stroke-width="4" stroke-linecap="round"/>
<path d="M-60 264C-72 234 -46 228 -44 206C-24 222 -20 238 -8 226C4 244 20 218 34 210C34 234 62 238 54 264z" fill="#FFD200"/></g>
<path d="M540 106l170 -84l170 84z" fill="#C8452F"/><rect x="560" y="104" width="300" height="160" fill="#F4E6CF"/>
<rect x="612" y="124" width="196" height="122" rx="8" fill="#FFF3B8" stroke="#7A5A34" stroke-width="10"/>
<g><path d="M650 241q4 -44 60 -44t60 44z" fill="#2E8B57"/><circle cx="710" cy="172" r="31" fill="#E3AD82"/><path d="M679 170q-2 -36 31 -36t31 36q-8 -18 -31 -18t-31 18z" fill="#E6E9EE"/><circle cx="699" cy="172" r="4" fill="#102D50"/><circle cx="721" cy="172" r="4" fill="#102D50"/><path d="M699 185q11 9 22 0" stroke="#102D50" stroke-width="4" fill="none" stroke-linecap="round"/></g>
{si(858,48)}
{tx(190,334,'EL HUMO, AFUERA','#E92724',32)}{tx(690,334,'PAPÁ, ADENTRO','#157A41',32)}
</svg>"""

def humo(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Es solo un ratito de humo, papá. ¡Ven a ver!»</div>
<h1 class="k" style="font-size:76px">El año viejo arde afuera.<br><em>Su humo lo respira papá.</em></h1>
<div class="viz" style="padding:20px 24px 12px">{HUMO}</div>
<div class="big" style="font-size:56px">8 veces el límite <span>de humo fino que aconseja la OMS: así llegó a estar el aire de Quito un 1 de enero.</span></div>
<div class="sh">Si tiene asma, EPOC o mal del corazón, esta noche:</div>
<div class="st"><div><i>1</i>Que mire la quema desde adentro, con la ventana cerrada</div><div><i>2</i>Deja a la mano el inhalador que ya le recetaron</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">El abrazo de las 12, adentro y sin humo.</b><br><b class="y">Mándaselo al que arma el monigote en tu casa.</b></p></div>
<div class="foot"><div class="warn"><b>¿Le falta el aire al hablar, labios azulados o dolor de pecho? 911.</b> Peor 1 de enero medido entre 2016 y 2020; varía cada año.</div>
<div class="ref">Parra R, et al. Toxics 2022;10:264<br>doi:10.3390/toxics10050264 · OMS 2021<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def botella():
    # boca en (0,0), cuerpo hacia abajo
    return '<path d="M-15 0h30v62q0 26 24 48q11 12 11 32v92q0 14 -14 14h-72q-14 0 -14 -14v-92q0 -20 11 -32q24 -22 24 -48z" fill="#2C6E49"/><path d="M-15 0h30v54h-30z" fill="#E2B93B"/><rect x="-50" y="152" width="100" height="58" fill="#F4E6CF"/>'
def corcho(x, y, r):
    return f'<g transform="translate({x} {y}) rotate({r})"><rect x="-13" y="-4" width="26" height="30" rx="4" fill="#C79A62"/><path d="M-20 -4q0 -24 20 -24t20 24z" fill="#D9B07A"/></g>'

CORCHO = f"""<svg viewBox="0 0 900 360" style="width:78%;margin:0 auto;display:block">
<rect width="436" height="300" rx="20" fill="#FBD9D8"/><rect x="464" width="436" height="300" rx="20" fill="#DDF3E4"/>
<g transform="translate(168 150) rotate(48) scale(.72)">{botella()}</g>
<g stroke="#E92724" stroke-width="8" stroke-linecap="round"><path d="M196 140l42 -18M188 118l32 -30M204 164l42 -4"/></g>
{corcho(282,112,72)}
<g><path d="M316 112Q366 58 422 112Q366 166 316 112z" fill="#fff" stroke="#102D50" stroke-width="8" stroke-linejoin="round"/><circle cx="364" cy="112" r="25" fill="#7A4A22"/><circle cx="364" cy="112" r="12" fill="#102D50"/><path d="M326 72l-10 -18M366 60v-22M406 72l10 -18" stroke="#102D50" stroke-width="8" stroke-linecap="round"/></g>
{no(48,48)}
<g transform="translate(730 104) rotate(45) scale(.86)">{botella()}<path d="M-34 -26q34 -30 68 0l12 84q-14 14 -24 0q-12 16 -24 0q-12 16 -22 0q-12 12 -22 -2z" fill="#fff" stroke="#2F6FB5" stroke-width="6" stroke-linejoin="round"/><path d="M-36 14h74M-40 34h82" stroke="#2F6FB5" stroke-width="5"/></g>
{si(512,48)}
{tx(218,344,'HACIA LA CARA','#E92724',32)}{tx(682,344,'CON TRAPO E INCLINADA','#157A41',32)}
</svg>"""

def corchos(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«¡Ábrela ya, que son las 12!»</div>
<h1 class="k" style="font-size:78px">El corcho llega al ojo<br><em>antes de que parpadees.</em></h1>
<div class="viz" style="padding:22px 24px 12px">{CORCHO}</div>
<div class="sub" style="font-size:33px;margin-top:20px">Este mes se publicó el caso de un señor de más de 80 años: <b>un corcho le desprendió la retina.</b> No recuperó toda la vista.</div>
<div class="sh">Para brindar sin sustos:</div>
<div class="st"><div><i>1</i>Botella bien fría y sin agitarla</div><div><i>2</i>Trapo sobre el corcho, lejos de todos, y gira despacio</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Que el corcho suspire, no que dispare.</b><br><b class="y">Mándaselo al que siempre abre la botella.</b></p></div>
<div class="foot"><div class="warn"><b>¿Golpe en el ojo? No lo frotes ni lo aprietes: a emergencias,</b> aunque duela poco. Es 1 caso; su vista ya tenía otros problemas.</div>
<div class="ref">Ren H, Ramsey DJ. BMJ Case Rep 2026;19:e268982<br>doi:10.1136/bcr-2025-268982 · BMJ 2023;383:p2520<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-humo-ano-viejo': humo,
    'dr-viera-1900-corcho-en-el-ojo': corchos,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-31')
