# 09-dic-2026 · Modelo acv-v3, enfoque soluciones.
# 07:30 [MITO] «Yo solo fumo uno al día / solo en las fiestas.» Hackshaw A, Morris JK, Boniface S, Tang JL, Milenković D. Low cigarette consumption and risk of coronary heart disease and stroke: meta-analysis of 141 cohort studies in 55 study reports. BMJ 2018;360:j5855. doi:10.1136/bmj.j5855 (1 cigarrillo/día carga 46 % (hombres) y 31 % (mujeres) del exceso de riesgo de enfermedad del corazón de 20/día; derrame 41 % y 34 %).
# 12:30 [COMPRADOR] «Papá dice: yo no tengo nada, ¿para qué la prueba de la próstata?» ERSPC. European Study of Prostate Cancer Screening — 23-Year Follow-up. N Engl J Med 2025;393(17):1669-1680. doi:10.1056/NEJMoa2503223 (ensayo al azar, 162.236 hombres de 55-69, 8 países; muerte por cáncer de próstata RR 0,87 (0,80-0,95); 1 muerte evitada por cada 456 invitados; 1 por cada 12 diagnosticados; diagnósticos RR 1,30).
# 19:00 [ALCANCE] «Estoy bien, yo manejo.» Tefft BC. Acute sleep deprivation and culpable motor vehicle crash involvement. Sleep 2018;41(10):zsy144. doi:10.1093/sleep/zsy144 (encuesta de causas de choques NMVCCS, EE. UU. 2005-2007; ser responsable del choque según horas dormidas en 24 h vs 7-9 h: 6 h OR 1,3; 5 h 1,9; 4 h 2,9; <4 h 15,1).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d06', str(pathlib.Path(__file__).with_name('2026-12-06.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def uno(av):
    return f"""{S}<div class="wrap">{head(av,'MITO vs REALIDAD')}
<div class="mir">«Yo solo fumo uno al día… o solo en las fiestas.»</div>
<h1 class="k">1 cigarrillo al día ya carga<br><em>casi la mitad del daño</em><br>al corazón que fumar 20.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>BMJ</i> 2018</span><span class="chip">141 estudios</span><span class="chip r">Millones de personas seguidas</span></div>
<div class="est"><h4>Del riesgo extra del corazón que trae fumar 20 al día:</h4>
{row('20 cigarrillos','al día','100',100,'--g2','de 100')}{row('Solo 1 al día','hombres','46',46,'--red','de 100')}{row('Solo 1 al día','mujeres','31',31,'--red','de 100')}
<div class="cur"><b>1 cigarrillo es apenas 5 de cada 100 del tabaco, pero no baja el daño en esa proporción.</b> Igual con el derrame cerebral: 41 y 34 de 100.</div></div>
<div class="sh">Si «solo fumas poquito»:</div>
<div class="yn"><div><i>1</i>Bajar ayuda poco al corazón: la meta es dejarlo del todo</div><div><i>2</i>Pon fecha: estas fiestas son un buen comienzo</div><div><i>3</i>Pide ayuda en tu centro de salud: con apoyo es más fácil</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Para el corazón, no hay cigarrillo seguro.</b> <b class="y">Mándaselo a quien dice «yo solo fumo en las fiestas».</b></p></div>
<div class="foot"><div class="warn"><b>Metaanálisis de estudios observacionales</b> (se asoció; riesgo relativo, no absoluto). Dolor de pecho o cara caída: 911.</div>
<div class="ref">Hackshaw A, et al. BMJ<br>2018;360:j5855<br>doi:10.1136/bmj.j5855<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def psa(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Yo no tengo nada, ¿para qué la prueba de la próstata?»</div>
<h1 class="k">Hacerse la prueba se asoció con<br><em>13 de cada 100 muertes menos</em><br>por cáncer de próstata.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>N Engl J Med</i> 2025</span><span class="chip">162.236 hombres de 55 a 69</span><span class="chip r">23 años, 8 países</span></div>
<div class="est"><h4>Muertes por cáncer de próstata, ensayo al azar:</h4>
{row('Sin invitación','a la prueba','100',100,'--g2','muertes')}{row('Invitados a','la prueba (PSA)','87',87,'--grn','muertes')}
<div class="cur"><b>Imagina 456 hombres de la edad de tu papá: con la prueba, 1 se salvó.</b> También encontró cánceres que nunca iban a dar problemas.</div></div>
<div class="sh">Si tu papá tiene de 55 a 69 años:</div>
<div class="yn"><div><i>1</i>Que pregunte en su control si le conviene la prueba de PSA</div><div><i>2</i>¿Papá o hermano con cáncer de próstata? Que lo hable antes</div><div><i>3</i>Si sale alta, no es cáncer seguro: el médico decide el siguiente paso</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Es un examen de sangre; la decisión se toma con el médico.</b> <b class="y">¿Tu papá ya habló de esto? Pregúntale en la cena de Navidad.</b></p></div>
<div class="foot"><div class="warn"><b>Ensayo al azar.</b> Beneficio real pero pequeño: por cada muerte evitada, 12 hombres fueron diagnosticados. Orina con sangre o dolor de huesos: consulta pronto.</div>
<div class="ref">ERSPC. N Engl J Med<br>2025;393(17):1669-1680<br>doi:10.1056/NEJMoa2503223<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def maneja(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL','r')}
<div class="mir">«Dormí poquito, pero estoy bien. Yo manejo.»</div>
<h1 class="k">Con menos de 4 horas de sueño,<br><em>15 veces más probable</em><br>causar un choque.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Sleep</i> 2018</span><span class="chip">Choques reales investigados</span><span class="chip r">EE. UU.</span></div>
<div class="est"><h4>Causar el choque, según lo que durmió en 24 horas:</h4>
{row('7 a 9','horas','1',7,'--g2','vez')}{row('4','horas','2,9',19,'--red','veces')}{row('Menos','de 4 horas','15',100,'--red','veces')}
<div class="cur"><b>Con 5 horas, casi el doble.</b> El sueño no avisa: te duermes segundos sin notarlo.</div></div>
<div class="sh">Si dormiste poco y toca manejar:</div>
<div class="yn"><div><i>1</i>Pasa las llaves a quien sí durmió</div><div><i>2</i>¿Se te cierran los ojos? Para en un sitio seguro y duerme 20 min</div><div><i>3</i>Viaje largo: sal descansado y para cada 2 horas</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Ventana abierta y música alta no reemplazan dormir.</b> <b class="y">Mándaselo al pana que maneja de regreso de la fiesta.</b></p></div>
<div class="foot"><div class="warn"><b>Estudio de casos</b> (se asoció; horas de sueño contadas por el chofer). Choque con heridos: 911.</div>
<div class="ref">Tefft BC. Sleep<br>2018;41(10):zsy144<br>doi:10.1093/sleep/zsy144<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-0730-un-cigarrillo-al-dia-corazon': uno,
    'dr-viera-1230-prueba-psa-prostata-papa': psa,
    'dr-viera-1900-manejar-con-sueno-choque': maneja,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-09')
