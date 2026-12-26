# 26-dic-2026 · modelo v2 (25-dic): una idea central, dibujo que se entiende sin leer, 1 cifra, 2 acciones.
# 12:30 Hussain SM, et al. JAMA Netw Open 2023;6(4):e237482. doi:10.1001/jamanetworkopen.2023.7482 (observacional, adultos mayores sanos)
#       Umbral 5 % en 6-12 meses: Gaddey HL, Holder KK. Am Fam Physician 2021;104(1):34-40. 5 % de 70 kg = 3,5 kg.
# 19:00 Oscarsson M, et al. PLoS One 2020;15(12):e0234097 (58,9 % vs 47,1 %; autorreporte a 1 año; el tipo de meta no se sorteó)
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *

S = """<style>
.mir{font:700 34px/1.3 Manrope;color:var(--g2);margin-top:28px}
h1.k{font:800 78px/1.04 Manrope;letter-spacing:-.035em;margin-top:10px}
.sub{font:700 33px/1.3 Manrope;margin-top:22px}.sub b{color:var(--red);font-weight:800}
.viz{margin-top:26px;background:var(--g1);border-radius:20px;padding:24px 30px}
.big{font:800 60px/1.1 Manrope;letter-spacing:-.03em;color:var(--red);margin-top:22px}.big span{font:800 34px/1.25 Manrope;letter-spacing:0;color:var(--navy)}
.ref{flex:none;white-space:nowrap}
.sh{font:800 31px Manrope;margin-top:24px}
.st{display:grid;gap:14px;margin-top:16px}.st div{display:flex;gap:18px;align-items:center;font:700 31px/1.2 Manrope}
.st i{flex:none;width:48px;height:48px;border-radius:12px;background:var(--navy);color:#fff;font:800 26px Manrope;display:flex;align-items:center;justify-content:center}
.help p{font:700 31px/1.3 Manrope}
.hoja{margin-top:28px;background:#FFFDF3;border:3px solid #E6DFC4;border-radius:20px;padding:24px 34px 28px 96px;position:relative}
.hoja:before{content:"";position:absolute;left:68px;top:0;bottom:0;border-left:3px solid #F3B5B3}
.hoja h5{font:800 30px Manrope;color:var(--g2);margin-bottom:4px}
.ln{border-bottom:2px solid #DCE3EC;padding:15px 0 13px;font:700 32px/1.2 Manrope;color:var(--g2)}
.ln s{text-decoration-color:var(--red);text-decoration-thickness:2px;color:#475467}
.ln b{display:block;color:#15803D;font:800 37px/1.2 Manrope;margin-top:6px}
.ln:last-child{border:0;padding-bottom:0}
</style>"""

def cinto(y, hx, c, lab):
    # misma correa (30-870); la hebilla más a la izquierda = cintura más chica, sobra más correa
    holes = ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff"/>' for x in range(hx + 62, 850, 42))
    return (f'<text x="30" y="{y-46}" font-family="Manrope" font-weight="800" font-size="29" fill="{c}">{lab}</text>'
            f'<rect x="30" y="{y-25}" width="840" height="50" rx="22" fill="#8A5A3B"/><rect x="{hx+20}" y="{y-25}" width="{850-hx}" height="50" rx="22" fill="#B98A66"/>{holes}'
            f'<rect x="{hx-34}" y="{y-41}" width="68" height="82" rx="13" fill="none" stroke="{c}" stroke-width="12"/><path d="M{hx-30} {y}h58" stroke="{c}" stroke-width="10" stroke-linecap="round"/>')

def papa(av):
    return f"""{S}<div class="wrap">{head(av,'¿NORMAL O LO REVISO?')}
<div class="mir">«Vi a papá en Navidad. Está más flaquito.»</div>
<h1 class="k" style="font-size:74px">No digas «son los años».<br><em>Pésalo.</em></h1>
<div class="viz"><svg viewBox="0 0 900 262" style="width:100%;display:block">{cinto(84,730,'#102D50','La Navidad pasada')}{cinto(214,630,'#E92724','Esta Navidad')}</svg></div>
<div class="big">3 kilos y medio menos <span>sin hacer dieta, en un año o menos, merecen una consulta (si pesaba 70).</span></div>
<div class="sh">Esta semana:</div>
<div class="st"><div><i>1</i>Pésalo y compara con su último control</div><div><i>2</i>Si bajó sin querer, pide cita y lleva sus pastillas</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Muchas veces la causa se puede tratar.</b><br><b class="y">Mándaselo al hermano que vive con ellos.</b></p></div>
<div class="foot"><div class="warn">Puede ser tristeza, una pastilla u otra enfermedad. En mayores sanos, bajar de peso se asoció con más riesgo de morir; el estudio <b>no prueba la causa.</b></div>
<div class="ref">Hussain SM, et al. JAMA Netw Open 2023<br>doi:10.1001/jamanetworkopen.2023.7482<br>Gaddey HL, et al. Am Fam Physician 2021<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def lista(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Este año sí voy a dejar de…»</div>
<h1 class="k" style="font-size:74px">Otra vez la misma lista.<br><em>Cámbiale una palabra.</em></h1>
<div class="hoja"><h5>Mi 2027</h5>
<div class="ln"><s>Dejar de comer mal</s><b>Empezar a comer una fruta al día</b></div>
<div class="ln"><s>Dejar de pasar en el sofá</s><b>Empezar a caminar 10 minutos</b></div>
<div class="ln"><s>Dejar de ser tan ingrato</s><b>Empezar a llamar a mamá los domingos</b></div></div>
<div class="big">6 de cada 10 <span>que se propusieron empezar algo sentían, un año después, que lo lograron.</span></div>
<div class="sub">Con «dejar» o «evitar»: <b>menos de la mitad.</b></div>
<div class="help"><div class="ic">✓</div><p><b class="g">No empieces el año regañándote.</b><br><b class="y">Mándaselo a quien ya está haciendo su lista.</b></p></div>
<div class="foot"><div class="warn">1.066 personas, Suecia. Ellas mismas contaron su resultado y eligieron su meta: es una asociación, <b>no una garantía.</b></div>
<div class="ref">Oscarsson M, et al. PLoS One 2020<br>doi:10.1371/journal.pone.0234097<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-papa-mas-flaquito': papa,
    'dr-viera-1900-lista-ano-nuevo-empezar': lista,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-26')
