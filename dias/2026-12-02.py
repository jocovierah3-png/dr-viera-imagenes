# 02-dic-2026 · Modelo acv-v3, enfoque soluciones.
# 07:30 [MITO] «Déjala que se enfríe afuera, si no se daña la refri.» USDA-FSIS: Leftovers and Food Safety; Danger Zone 40-140 °F (4-60 °C): bacterias pueden duplicarse en 20 min; refrigerar antes de 2 h (1 h si >32 °C); la comida caliente puede ir directo a la refri; recipientes bajos; sobras 3-4 días.
# 12:30 [COMPRADOR] «Me tomo la presión en el sofá, con la mano en las piernas.» Liu H, et al. ARMS. JAMA Intern Med 2024;184(12):1436-1442. doi:10.1001/jamainternmed.2024.5213 (ensayo al azar cruzado, 133 adultos; mano en el regazo +3,9 mmHg (2,5-5,2); brazo colgando +6,5 (5,1-7,9) vs brazo apoyado en mesa).
# 19:00 [ALCANCE] «Le cuento mis problemas a la IA.» Russell, Bergman, Donaldson, Allem. JAMA Netw Open 30-nov-2026. doi:10.1001/jamanetworkopen.2026.47599 (transversal, 1.499 jóvenes 18-24, EE. UU.; 34 % alguna vez, 27 % último mes; depresión AOR 2,29 (1,78-2,95); ansiedad AOR 1,88 (1,46-2,42); ayuda profesional AOR 1,01 (0,75-1,38); amigos 1,45, familia 1,40).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d30', str(pathlib.Path(__file__).with_name('2026-11-30.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def sobras(av):
    return f"""{S}<div class="wrap">{head(av,'MITO vs REALIDAD')}
<div class="mir">«Déjala que se enfríe afuera, si no se daña la refri.»</div>
<h1 class="k">Comida fuera de la refri:<br>en 2 horas, sus bacterias pueden<br>multiplicarse <em>hasta 64 veces</em>.</h1>
<div class="src" style="margin-top:22px"><span class="chip">Guía oficial USDA</span><span class="chip">se duplican cada 20 min</span><span class="chip r">con calor: solo 1 hora</span></div>
<div class="est"><h4>Bacterias en la comida que se queda en la mesa</h4>
{row('Al servir','','100',2,'--g2','bacterias')}{row('2 horas','después','6.400',100,'--red','bacterias')}
<div class="cur"><b>Meterla caliente a la refri es seguro, dice la guía.</b> Lo riesgoso es dejarla horas afuera «para que se enfríe».</div></div>
<div class="sh">Con las sobras de la cena navideña:</div>
<div class="yn"><div><i>1</i>A la refri antes de 2 horas (1 hora si hace mucho calor)</div><div><i>2</i>Repártela en recipientes bajos y pequeños: se enfría rápido</div><div><i>3</i>Cómela en 3 a 4 días y recaliéntala hasta que humee bien</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">La refri aguanta lo caliente; tu barriga no aguanta lo que se quedó afuera.</b> <b class="y">Mándaselo a quien guarda las sobras en tu casa.</b></p></div>
<div class="foot"><div class="warn"><b>Guía de seguridad de alimentos</b> (Departamento de Agricultura de EE. UU.). 64 veces es el caso más rápido. Vómito o diarrea con sangre o fiebre: al médico.</div>
<div class="ref">USDA-FSIS. Leftovers and Food Safety<br>«Danger Zone» 4-60 °C<br>fsis.usda.gov<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def brazo(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Me tomo la presión en el sofá, con la mano en las piernas.»</div>
<h1 class="k">Solo por dónde pones el brazo,<br>la presión salió hasta<br><em>6,5 puntos más alta</em>.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>JAMA Intern Med</i> 2024</span><span class="chip">133 adultos</span><span class="chip r">ensayo al azar</span></div>
<div class="est"><h4>Presión de arriba, comparada con el brazo en la mesa</h4>
{row('Mano en','las piernas','+3,9',60,'--red','puntos')}{row('Brazo','colgando','+6,5',100,'--red','puntos')}
<div class="cur"><b>Unos puntos de más bastan para cruzar la línea de «presión alta» sin tenerla.</b> O para que tu control parezca peor de lo que es.</div></div>
<div class="sh">Para que el número sea el real:</div>
<div class="yn"><div><i>1</i>Siéntate 5 minutos antes: espalda apoyada, pies en el piso</div><div><i>2</i>Brazo apoyado en la mesa, a la altura del pecho, sin hablar</div><div><i>3</i>Toma 2 medidas con 1 minuto de diferencia y anota ambas</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">El aparato puede estar bien; el brazo, mal puesto.</b> <b class="y">¿Cómo se la toman tus papás? Mándaselo hoy.</b></p></div>
<div class="foot"><div class="warn"><b>Ensayo al azar cruzado</b> en EE. UU. con aparato automático. Son promedios: en cada persona varía. No cambies tu tratamiento sin tu médico.</div>
<div class="ref">Liu H, et al. JAMA Intern Med<br>2024;184(12):1436-1442<br>doi:10.1001/jamainternmed.2024.5213<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def ia(av):
    return f"""{S}<div class="wrap">{head(av,'ESTUDIO NUEVO','r')}
<div class="mir">«Le cuento todo a la IA: no me juzga y está a las 3 a. m.»</div>
<h1 class="k"><em>1 de cada 3</em> jóvenes ya se<br>desahogó con la IA. Pero no<br>llegaron más al psicólogo.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>JAMA Netw Open</i> 2026</span><span class="chip">1.499 jóvenes de 18-24</span><span class="chip r">publicado hace 2 días</span></div>
<div class="est"><h4>Quienes la usaron el último mes para su ánimo, vs quienes no</h4>
{row('Síntomas de','depresión','2,3',100,'--red','veces más')}{row('Síntomas de','ansiedad','1,9',82,'--red','veces más')}{row('Buscaron a un','profesional','1,0',43,'--g2','igual')}
<div class="cur"><b>No se sabe qué fue primero:</b> quizá quien ya estaba mal buscó a la IA.</div></div>
<div class="sh">Si te desahogas con la IA, súmale esto:</div>
<div class="yn"><div><i>1</i>Escríbele también hoy a una persona de confianza</div><div><i>2</i>Dos semanas triste o sin disfrutar nada: pide cita</div><div><i>3</i>Usa la IA para ordenar ideas, no como único apoyo</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">La IA te escucha; una persona te acompaña.</b> <b class="y">Mándaselo a ese amigo que siempre dice «estoy bien».</b></p></div>
<div class="foot"><div class="warn"><b>Encuesta en un solo momento</b> (EE. UU.): asociación, no causa. Apoyo emocional en Ecuador: línea 171, opción 6. Emergencia: 911.</div>
<div class="ref">Russell, et al. JAMA Netw Open<br>2026 (30-nov)<br>doi:10.1001/jamanetworkopen.2026.47599<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-0730-sobras-navidad-refri-mito': sobras,
    'dr-viera-1230-presion-brazo-bien-puesto': brazo,
    'dr-viera-1900-ia-desahogo-jovenes': ia,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-02')
