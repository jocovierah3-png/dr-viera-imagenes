# 01-ene-2027 · modelo v2 (25-dic): una idea central, dibujo que se entiende sin leer, 1 cifra, 2 acciones.
# 12:30 Cho ER, Brill IK, Gram IT, Brown PE, Jha P. NEJM Evid 2024;3(3):EVIDoa2300272. doi:10.1056/EVIDoa2300272
#       (4 cohortes, ~1,5 M adultos; <3 anos sin fumar, 50-59 anos: exceso de riesgo de morir 63 % menor en mujeres y 54 % en hombres; observacional)
#       Stead LF, et al. Cochrane 2016 CD008286.pub3 (medicina + apoyo RR 1,83; 157 vs 86 por 1.000) · MSP: linea 171 opcion 6, gratuita
# 19:00 Ochsner J 2018;18(3):215 (Brisbane 2005-2016: 89 casos por ejercicio, 53,9 % de gimnasio; 70 de 89 menores de 40) doi:10.31486/toj.17.0112 · CDC/NIOSH sintomas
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


def papa(x, cara, cig):
    boca = '<path d="M-13 18q13 12 26 0" stroke="#102D50" stroke-width="5" fill="none" stroke-linecap="round"/>' if cara else '<path d="M-11 21h22" stroke="#102D50" stroke-width="5" stroke-linecap="round"/>'
    c = '<path d="M8 21l34 7" stroke="#fff" stroke-width="9" stroke-linecap="round"/><path d="M40 27.6l6 1.4" stroke="#E92724" stroke-width="10" stroke-linecap="round"/>' if cig else ''
    return f"""<g transform="translate({x} 208)"><path d="M-78 92q4 -50 78 -50t78 50z" fill="{'#2E8B57' if cara else '#5C6B80'}"/><circle r="45" fill="#E3AD82"/>
<path d="M-45 -3q-4 -48 45 -48t45 48q-12 -26 -45 -26t-45 26z" fill="#8A8F98"/><circle cx="-16" cy="-2" r="5.5" fill="#102D50"/><circle cx="16" cy="-2" r="5.5" fill="#102D50"/>{boca}{c}</g>"""

def nube(x, y, k, t, s):
    return f"""<g transform="translate({x} {y}) scale({k})" fill="#7D8794"><circle cx="-105" cy="14" r="46"/><circle cx="-50" cy="-10" r="60"/><circle cx="18" cy="-18" r="66"/><circle cx="82" cy="-2" r="54"/><circle cx="122" cy="20" r="38"/><rect x="-110" y="6" width="236" height="52" rx="26"/></g>{t}"""

FUMAR = f"""<svg viewBox="0 0 900 360" style="width:80%;margin:0 auto;display:block">
<rect width="436" height="300" rx="20" fill="#FBD9D8"/><rect x="464" width="436" height="300" rx="20" fill="#DDF3E4"/>
{nube(218,88,1,tx(222,86,'RIESGO','#fff',34)+tx(222,122,'EXTRA','#fff',34),1)}
{nube(682,112,.62,tx(685,120,'RIESGO','#fff',23),1)}
{papa(218,0,1)}{papa(682,1,0)}
{no(48,48)}{si(512,48)}
{tx(218,344,'SIGUE FUMANDO','#E92724',32)}{tx(682,344,'LO DEJÓ','#157A41',32)}
</svg>"""

def fumar(av):
    return f"""{S}<div class="wrap">{head(av,'CUIDA A LOS TUYOS')}
<div class="mir">«Ya fumé 30 años. ¿Ya para qué lo dejo?»</div>
<h1 class="k" style="font-size:80px">Papá, no es tarde.<br><em>Hoy todavía cuenta.</em></h1>
<div class="viz" style="padding:20px 24px 12px">{FUMAR}</div>
<div class="big" style="font-size:56px">Menos de la mitad <span>del riesgo extra de morir: gente de 50 a 59 que lo dejó hace menos de 3 años.</span></div>
<div class="sh">Para que esta vez sí:</div>
<div class="st"><div><i>1</i>Llamen juntos al 171, opción 6: ayuda gratis del MSP</div><div><i>2</i>Pregunten a su médico qué tratamiento le sirve</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Dile: «Quiero tenerte muchos años más».</b><br><b class="y">Mándaselo a quien más quieres que lo deje.</b></p></div>
<div class="foot"><div class="warn">Comparado con seguir fumando. 1,5 millones de adultos, 4 países. Observacional: asociación, no prueba de causa.</div>
<div class="ref">Cho ER, et al. NEJM Evid 2024;3(3)<br>doi:10.1056/EVIDoa2300272<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def vaso(x, c, c2):
    return f"""<g transform="translate({x} 0)"><path d="M-82 92h164l-16 178q-1 12 -14 12h-104q-13 0 -14 -12z" fill="#fff" stroke="#9FB0C6" stroke-width="7"/><path d="M-74 146h148l-11 120q-1 9 -11 9h-104q-10 0 -11 -9z" fill="{c}"/><ellipse cy="146" rx="74" ry="11" fill="{c2}"/><rect x="-96" y="56" width="192" height="40" rx="10" fill="#2F6FB5"/><rect x="-46" y="186" width="92" height="50" rx="6" fill="#fff"/><path d="M-32 203h64M-32 219h42" stroke="#9FB0C6" stroke-width="6" stroke-linecap="round"/></g>"""

ORINA = f"""<svg viewBox="0 0 900 360" style="width:74%;margin:0 auto;display:block">
<rect width="436" height="300" rx="20" fill="#DDF3E4"/><rect x="464" width="436" height="300" rx="20" fill="#FBD9D8"/>
{vaso(218,'#FFE27A','#FFEFAE')}{vaso(682,'#4A2413','#6B3A22')}
{si(48,48)}{no(512,48)}
{tx(218,344,'AMARILLA CLARA','#157A41',32)}{tx(682,344,'COLOR COLA O TÉ','#E92724',32)}
</svg>"""

def orina(av):
    return f"""{S}<div class="wrap">{head(av,'¿NORMAL O LO REVISO?')}
<div class="mir">«Volví al gym con todo y quedé molido. Es normal.»</div>
<h1 class="k" style="font-size:76px">El dolor del gym, normal.<br><em>La orina oscura, no.</em></h1>
<div class="viz" style="padding:20px 24px 12px">{ORINA}</div>
<div class="sub" style="font-size:33px;margin-top:20px">Puede ser <b>músculo roto que daña el riñón.</b> Es poco común y avisa horas o días después. <b>Casi 8 de cada 10 casos tenían menos de 40 años.</b></div>
<div class="sh">Este enero, en el gym:</div>
<div class="st"><div><i>1</i>Empieza suave y sube poco a poco, semana a semana</div><div><i>2</i>¿Orina oscura, dolor exagerado o debilidad? Emergencias</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Volver despacio también es volver.</b><br><b class="y">Mándaselo al que mañana arranca «con todo».</b></p></div>
<div class="foot"><div class="warn"><b>Pide que te hagan un examen de sangre.</b> 89 casos por ejercicio en un hospital de Australia; más de la mitad, en el gym.</div>
<div class="ref">Ochsner J 2018;18(3):215 · CDC/NIOSH<br>doi:10.31486/toj.17.0112<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-papa-no-es-tarde': fumar,
    'dr-viera-1900-orina-oscura-gym': orina,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2027-01-01')
