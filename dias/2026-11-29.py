# 29-nov-2026 · Modelo acv-v3, enfoque soluciones.
# 07:30 [MITO] «No mezcles, que te va a dar más chuchaqui.» Köchling J, et al. Am J Clin Nutr 2019;109(2):345-352. doi:10.1093/ajcn/nqy309 (ensayo al azar cruzado de tripletes; 90 adultos de 19-40 años, Alemania; cerveza→vino, vino→cerveza o una sola bebida; ni el tipo ni el orden cambiaron la intensidad del chuchaqui, p>0,05; los mejores predictores: sentirse muy borracho y vomitar).
# 12:30 [COMPRADOR] «Mi papá tiene diabetes, pero ve bien.» Yau JWY, et al. Diabetes Care 2012;35(3):556-564. doi:10.2337/dc11-1909 (35 estudios de población, 22.896 personas con diabetes; retinopatía 34,6 %, que amenaza la vista 10,2 %). NEI: detección y tratamiento a tiempo bajan 95 % el riesgo de pérdida grave de visión; examen con pupila dilatada al menos 1 vez al año.
# 19:00 [ALCANCE] «Es Navidad, en enero lo bajo.» Yanovski JA, et al. N Engl J Med 2000;342:861-867. doi:10.1056/NEJM200003233421206 (195 adultos; +0,37 kg en fiestas; neto +0,48 kg a feb-mar). Mason F, et al. BMJ 2018;363:k4867. doi:10.1136/bmj.k4867 (ensayo al azar, 272 adultos, Reino Unido; pesarse seguido + consejos: 0,13 kg menos vs +0,37 kg control; diferencia 0,49 kg).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d28', str(pathlib.Path(__file__).with_name('2026-11-28.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def chuchaqui(av):
    return f"""{S}<div class="wrap">{head(av,'MITO vs REALIDAD')}
<div class="mir">«No mezcles, que te va a dar más chuchaqui.»</div>
<h1 class="k">Mezclar cerveza y vino <em>no cambió</em><br>el chuchaqui en un ensayo con<br>90 adultos de 19 a 40 años.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Am J Clin Nutr</i> 2019</span><span class="chip">ensayo al azar · 90 personas</span><span class="chip r">el orden no importó</span></div>
<div class="est"><h4>Chuchaqui al día siguiente <span>(misma cantidad de alcohol)</span></h4>
{row('Cerveza y','luego vino','igual',100,'--navy','')}{row('Vino y','luego cerveza','igual',100,'--navy','')}{row('Una sola','bebida','igual',100,'--g2','')}
<div class="cur"><b>Lo que sí predijo el chuchaqui: cuánto se emborracharon.</b> Sentirse muy borracho y vomitar fueron las mejores señales.</div></div>
<div class="sh">Lo que sí te cuida en las fiestas:</div>
<div class="yn"><div><i>1</i>Cuenta tragos, no el orden: decide cuántos antes de salir</div><div><i>2</i>Un vaso de agua entre trago y trago</div><div><i>3</i>Come antes y durante. Y si tomas, no manejes</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">El chuchaqui depende de cuánto tomas, no del orden.</b> <b class="y">Mándaselo al amigo que siempre dice «no mezcles».</b></p></div>
<div class="foot"><div class="warn"><b>Ensayo al azar pequeño</b> en Alemania, con niveles altos de alcohol. No es permiso para tomar más: menos alcohol, menos chuchaqui.</div>
<div class="ref">Köchling J, et al. Am J Clin Nutr<br>2019;109(2):345-352<br>doi:10.1093/ajcn/nqy309<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def retina(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Mi papá tiene diabetes, pero ve bien. No necesita oculista.»</div>
<h1 class="k"><em>1 de cada 3</em> con diabetes<br>ya tiene dañada la retina,<br>y al inicio casi no se siente.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Diabetes Care</i> 2012</span><span class="chip">22.896 personas con diabetes</span><span class="chip r">35 estudios</span></div>
<div class="est"><h4>De cada 100 personas con diabetes</h4>
{row('Retina dañada','cualquier grado','35',100,'--red','de 100')}{row('Daño que','amenaza la vista','10',29,'--navy','de 100')}
<div class="cur"><b>En una reunión de 30 familiares con diabetes, serían 10.</b> Detectarlo y tratarlo a tiempo baja 95 % el riesgo de perder mucha vista.</div></div>
<div class="sh">Lo que protege los ojos de los tuyos:</div>
<div class="yn"><div><i>1</i>Fondo de ojo con la pupila dilatada, al menos 1 vez al año</div><div><i>2</i>Azúcar y presión controladas: así se cuida la retina</div><div><i>3</i>Vista borrosa, manchas o «moscas» nuevas: consulta pronto</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Ver bien no significa que la retina esté bien.</b> <b class="y">¿Hace cuánto no le revisan los ojos a tu papá o a tu mamá?</b></p></div>
<div class="foot"><div class="warn"><b>Revisión de 35 estudios de población</b> (1980-2008) con métodos distintos. El 95 %: Instituto Nacional del Ojo de EE. UU.</div>
<div class="ref">Yau JWY, et al. Diabetes Care<br>2012;35(3):556-564<br>doi:10.2337/dc11-1909<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def navidad(av):
    return f"""{S}<div class="wrap">{head(av,'ESTUDIO','r')}
<div class="mir">«Es Navidad. En enero lo bajo.»</div>
<h1 class="k">Las fiestas sumaron <em>medio kilo</em><br>en 195 adultos… y en marzo<br>ese peso seguía ahí.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>N Engl J Med</i> 2000</span><span class="chip"><i>BMJ</i> 2018 · ensayo al azar</span><span class="chip r">272 adultos en Navidad</span></div>
<div class="est"><h4>Peso en Navidad <span>(ensayo al azar, BMJ 2018)</span></h4>
{row('Sin plan','solo un folleto','+0,37',100,'--red','kilos')}{row('Pesarse','y anotarlo','0',3,'--grn','no subió')}
<div class="cur"><b>Una sola costumbre hizo la diferencia: mirar la balanza.</b> Si cada diciembre el medio kilo se queda, se va sumando año tras año.</div></div>
<div class="sh">Lo que hizo el grupo que no subió:</div>
<div class="yn"><div><i>1</i>Pesarse 2 veces por semana o más, y anotarlo</div><div><i>2</i>Saber cuánto hay que caminar para gastar un antojo</div><div><i>3</i>Plato más pequeño, agua en vez de gaseosa y caminar tras la cena</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">No es dieta: es mirarse a tiempo.</b> <b class="y">Etiqueta a quien siempre dice «en enero lo bajo».</b></p></div>
<div class="foot"><div class="warn"><b>NEJM 2000:</b> grupo por conveniencia, EE. UU. <b>BMJ 2018:</b> ensayo al azar en Reino Unido, casi 8 de cada 10 mujeres.</div>
<div class="ref">Mason F, et al. BMJ 2018;363:k4867<br>doi:10.1136/bmj.k4867<br>Yanovski JA, et al. NEJM 2000<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-0730-mezclar-chuchaqui-mito': chuchaqui,
    'dr-viera-1230-diabetes-retina': retina,
    'dr-viera-1900-kilo-navideno': navidad,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-11-29')
