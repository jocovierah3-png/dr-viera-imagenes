# 02-ene-2027 · modelo v2 (25-dic): una idea central, dibujo que se entiende sin leer, 1 cifra, acciones.
# 12:30 OMS, proyecto WRIGHT (2007): >4 h sentado, riesgo ~x2 en bus, carro, tren o avion; absoluto ~1 de cada 6.000
#       Cannegieter SC, et al. PLoS Med 2006;3(8):e307 (MEGA, casos y controles, 1.906 pacientes; OR 2,1; 1,5-3,0) · CDC: caminar cada 2-3 h, mover talones · NHS: una pierna
# 19:00 Mehta G, et al. BMJ Open 2018;8(5):e020673 (1 mes sin alcohol, 94 personas, no aleatorizado: HOMA -25,9 %, presion sistolica -6,6 %, peso -1,5 %; control sin cambios)
#       Klein AV, Kiat H. J Hum Nutr Diet 2015;28(6):675-86. doi:10.1111/jhn.12286 (sin ensayos al azar de dietas detox comerciales) · NHS: dependencia, no dejar de golpe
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



def pierna(x, mala):
    piel = '#E3AD82'
    if mala:
        forma = 'M-52 0H56C60 60 92 92 84 150C78 196 48 214 46 250L50 262Q104 270 108 294H-44L-42 250C-50 214 -74 190 -76 146C-78 96 -56 60 -52 0z'
        extra = ('<path d="M-52 92q46 -20 118 -2q22 34 12 74q-14 38 -40 60q-34 10 -66 -4q-38 -30 -44 -72q0 -30 20 -56z" fill="#E92724" opacity=".55"/>'
                 '<path d="M4 64C-10 110 22 150 4 236" stroke="#8E1512" stroke-width="10" fill="none" stroke-linecap="round"/><ellipse cx="8" cy="146" rx="17" ry="25" fill="#8E1512"/>'
                 '<path d="M118 92l28 -14M122 138h32M118 184l28 14M-102 92l-28 -14M-106 138h-32M-102 184l-28 14" stroke="#E92724" stroke-width="9" stroke-linecap="round"/>')
    else:
        forma = 'M-46 0H46C48 60 58 92 52 140C46 190 32 214 32 250L36 262Q88 270 92 294H-34L-32 250C-34 214 -48 184 -50 140C-52 96 -46 60 -46 0z'
        extra = '<path d="M2 64C-8 110 12 150 0 236" stroke="#2F6FB5" stroke-width="7" fill="none" stroke-linecap="round" opacity=".55"/>'
    return f'<g transform="translate({x} 0)"><path d="{forma}" fill="{piel}"/>{extra}</g>'

PIERNAS = f"""<svg viewBox="0 0 900 360" style="width:74%;margin:0 auto;display:block">
<rect width="436" height="300" rx="20" fill="#DDF3E4"/><rect x="464" width="436" height="300" rx="20" fill="#FBD9D8"/>
{pierna(212,0)}{pierna(676,1)}
{si(48,48)}{no(512,48)}
{tx(218,344,'COMO SIEMPRE','#157A41',32)}{tx(682,344,'HINCHADA Y DUELE','#E92724',32)}
</svg>"""

def coagulo(av):
    return f"""{S}<div class="wrap">{head(av,'¿NORMAL O LO REVISO?')}
<div class="mir">«Se me hinchó la pierna, mijo. Es por el viaje.»</div>
<h1 class="k" style="font-size:74px">¿Una sola pierna hinchada?<br><em>Puede ser un coágulo.</em></h1>
<div class="viz" style="padding:20px 24px 12px">{PIERNAS}</div>
<div class="big" style="font-size:56px">El doble de riesgo <span>tras más de 4 horas sentado en bus, carro o avión. Es poco común, pero no espera.</span></div>
<div class="sh">De regreso del feriado:</div>
<div class="st"><div><i>1</i>Camina cada 2 o 3 horas; sentado, mueve los talones</div><div><i>2</i>¿Una pierna hinchada, caliente o con dolor? Al médico hoy</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">¿Falta el aire o duele el pecho? Llama al 911.</b><br><b class="y">Mándaselo a quien hoy o mañana viaja de regreso.</b></p></div>
<div class="foot"><div class="warn">En gente sana, cerca de 1 de cada 6.000 viajes largos.<br>El riesgo es más alto la primera semana.</div>
<div class="ref">OMS, proyecto WRIGHT 2007 · CDC · NHS<br>Cannegieter SC, et al. PLoS Med 2006;3(8):e307<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def higado(x, feliz):
    boca = '<path d="M-20 24q20 22 40 0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>' if feliz else '<path d="M-16 28h32" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>'
    c = '#B5473C' if feliz else '#8C6A5E'
    return f"""<g transform="translate({x} 168)"><path d="M-112 -14C-112 -70 -62 -84 -8 -76C46 -70 100 -72 112 -42C120 -14 78 8 46 30C16 54 -6 86 -50 84C-98 80 -112 34 -112 -14z" fill="{c}"/><path d="M14 -74C10 -46 18 -24 34 -8" stroke="#fff" stroke-width="5" opacity=".35" fill="none" stroke-linecap="round"/>
<g transform="translate(-28 -12)"><circle cx="-24" cy="-4" r="8" fill="#fff"/><circle cx="24" cy="-4" r="8" fill="#fff"/>{boca}</g></g>"""

JUGO = '<g transform="translate(346 176)"><path d="M14 -62l20 -52" stroke="#102D50" stroke-width="9" stroke-linecap="round"/><path d="M-44 -62h88l-12 138q-1 10 -11 10h-42q-10 0 -11 -10z" fill="#fff" stroke="#9FB0C6" stroke-width="6"/><path d="M-38 -34h76l-9 106q-1 8 -9 8h-40q-8 0 -9 -8z" fill="#5FB04A"/></g>'
CAL = '<g transform="translate(814 168)"><rect x="-62" y="-66" width="124" height="138" rx="14" fill="#fff" stroke="#9FB0C6" stroke-width="5"/><path d="M-62 -34v-18q0 -14 14 -14h96q14 0 14 14v18z" fill="#102D50"/><path d="M-30 -78v22M30 -78v22" stroke="#9FB0C6" stroke-width="9" stroke-linecap="round"/>' + tx(0,26,'30',s=58) + tx(0,56,'DÍAS',s=24) + '</g>'

HIGADO = f"""<svg viewBox="0 0 900 360" style="width:74%;margin:0 auto;display:block">
<rect width="436" height="300" rx="20" fill="#FBD9D8"/><rect x="464" width="436" height="300" rx="20" fill="#DDF3E4"/>
{higado(158,0)}{JUGO}{higado(622,1)}{CAL}
{no(48,48)}{si(512,48)}
{tx(218,344,'«DETOX»: SIN PRUEBAS','#E92724',32)}{tx(682,344,'UN MES SIN TRAGO','#157A41',32)}
</svg>"""

def jugo(av):
    return f"""{S}<div class="wrap">{head(av,'MITO vs REALIDAD')}
<div class="mir">«El lunes, jugo verde para limpiar el hígado.»</div>
<h1 class="k" style="font-size:78px">Tu hígado no pide jugo.<br><em>Pide un mes sin trago.</em></h1>
<div class="viz" style="padding:20px 24px 12px">{HIGADO}</div>
<div class="big" style="font-size:56px">En solo 1 mes <span>sin alcohol, 94 personas bajaron la presión y el peso, y su cuerpo manejó mejor el azúcar.</span></div>
<div class="sh">Tu reto de enero:</div>
<div class="st"><div><i>1</i>Marca 30 días en el calendario y cuéntaselo a alguien</div><div><i>2</i>En la salida, pide primero agua con gas y limón</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Tu hígado ya limpia solo. Dale un descanso.</b><br><b class="y">Etiqueta a quien haría el reto contigo.</b></p></div>
<div class="foot"><div class="warn"><b>¿Tomas a diario o tiemblas si no tomas? No lo dejes de golpe: pide ayuda médica.</b> Estudio sin sorteo; quienes siguieron tomando no mejoraron.</div>
<div class="ref">Mehta G, et al. BMJ Open 2018;8(5):e020673<br>Klein AV, Kiat H. J Hum Nutr Diet 2015;28:675<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-una-sola-pierna-hinchada': coagulo,
    'dr-viera-1900-higado-un-mes-sin-trago': jugo,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2027-01-02')
