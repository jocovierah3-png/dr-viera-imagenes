# 18-dic-2026 · Regla vigente: 2 imágenes (12:30 y 19:00). Modelo acv-v3, enfoque soluciones.
# 12:30 [COMPRADOR] «Mamá toma una pastilla para cada cosa.» Prevalence of polypharmacy in elderly population worldwide: systematic review and meta-analysis. Pharmacoepidemiol Drug Saf 2024;33(8):e5880. doi:10.1002/pds.5880 (122 estudios observacionales, 57,3 M personas de 60+; 5 o más medicinas 39,1 % (35,5-42,7); 10 o más 13,3 % (10,4-16,5)). Oscanoa TJ, et al. Hospital admissions due to adverse drug reactions in the elderly. A meta-analysis. Eur J Clin Pharmacol 2017;73(6):759-770. doi:10.1007/s00228-017-2225-3 (42 estudios, mayores de 60: 8,7 % (7,6-9,8) de hospitalizaciones por reacciones a medicinas, la mayoría conocidas y probablemente prevenibles; antiinflamatorios a la cabeza).
# 19:00 [ALCANCE] «Otra vez me arde al orinar.» Hooton TM, et al. Effect of increased daily water intake in premenopausal women with recurrent urinary tract infections: a randomized clinical trial. JAMA Intern Med 2018;178(11):1509-1515. doi:10.1001/jamainternmed.2018.4204 (ensayo al azar abierto, 12 meses, 140 mujeres antes de la menopausia con 3+ cistitis/año que tomaban menos de 1,5 L; +1,5 L de agua al día: 1,7 vs 3,2 infecciones al año; antibióticos 1,9 vs 3,6; financiado por Danone).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d05', str(pathlib.Path(__file__).with_name('2026-12-05.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def pastillas(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Mamá toma una pastilla para cada cosa… y otra para el estómago, por si acaso.»</div>
<h1 class="k">4 de cada 10 mayores<br>toman <em>5 o más medicinas</em><br>a la vez.</h1>
<div class="src" style="margin-top:22px"><span class="chip">122 estudios</span><span class="chip">57 millones de personas</span><span class="chip r">60 años o más</span></div>
<div class="est"><h4>De cada 100 personas de 60 años o más:</h4>
{row('Toman 5','o más medicinas','39',100,'--red','de 100')}{row('Toman 10','o más medicinas','13',34,'--red','de 100')}
<div class="cur"><b>Casi 9 de cada 100 hospitalizaciones de mayores son por efectos de alguna medicina.</b> La mayoría se pudo prevenir.</div></div>
<div class="sh">Lo que puedes hacer por tus papás:</div>
<div class="yn"><div><i>1</i>Junta todas sus pastillas en una funda, también vitaminas y «naturales», y llévala a la consulta</div><div><i>2</i>Pregunta: «¿Todavía necesita esta? ¿Alguna se repite?»</div><div><i>3</i>No quites ni agregues ninguna por tu cuenta: anota cuál toma y a qué hora</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Una funda con todas sus pastillas, una vez al año.</b> <b class="y">Mándaselo al hermano que acompaña a mamá al médico.</b></p></div>
<div class="foot"><div class="warn"><b>Revisiones de estudios observacionales</b>; las cifras cambian según el país. No suspendas ninguna medicina sin hablar con su médico.</div>
<div class="ref">Pharmacoepidemiol Drug Saf<br>2024;33:e5880 · Oscanoa TJ,<br>et al. Eur J Clin Pharmacol 2017<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def orina(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Otra vez me arde al orinar. Ya ni sé qué estoy haciendo mal.»</div>
<h1 class="k">Más agua casi partió<br><em>a la mitad</em> las<br>infecciones urinarias.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>JAMA Intern Med</i> 2018</span><span class="chip">Ensayo al azar</span><span class="chip r">140 mujeres, 1 año</span></div>
<div class="est"><h4>Infecciones urinarias en un año, en mujeres que tomaban poca agua:</h4>
{row('Siguieron','igual','3,2',100,'--red','al año')}{row('1,5 litros','más de agua al día','1,7',53,'--grn','al año')}
<div class="cur"><b>También necesitaron casi la mitad de tratamientos con antibiótico</b> (1,9 vs 3,6 al año).</div></div>
<div class="sh">Si te pasa seguido, empieza hoy:</div>
<div class="yn"><div><i>1</i>Llena una botella de 1,5 litros en la mañana y termínala antes de dormir, además de lo que ya tomas</div><div><i>2</i>¿3 o más infecciones al año? Consulta: hay formas de prevenirlas según tu caso</div><div><i>3</i>Fiebre, dolor en la espalda baja o sangre en la orina: ve al médico ya</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">El agua no reemplaza el tratamiento: si arde, consulta.</b> <b class="y">Mándaselo a tu amiga que siempre anda con infección urinaria.</b></p></div>
<div class="foot"><div class="warn"><b>Un ensayo al azar</b> en mujeres antes de la menopausia con 3 o más infecciones al año; lo financió una empresa de agua. No te automediques antibióticos.</div>
<div class="ref">Hooton TM, et al.<br>JAMA Intern Med 2018;178:1509<br>doi:10.1001/jamainternmed.2018.4204<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-pastillas-papas-mayores': pastillas,
    'dr-viera-1900-agua-infeccion-urinaria': orina,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-18')
