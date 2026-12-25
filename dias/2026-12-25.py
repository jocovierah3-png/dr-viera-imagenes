# 25-dic-2026 · Regla vigente: 2 imágenes (12:30 y 19:00). Modelo acv-v3, enfoque soluciones.
# 12:30 [COMPRADOR] Corazón después del cáncer de mama. Zhu F, et al. Cardiovascular Risk Prediction in Patients With Breast Cancer: Performance of the PREVENT Equations. Ann Intern Med 2026 (en línea 22-dic-2026). doi:10.7326/ANNALS-26-00297 (cohorte NCI-Kaiser Permanente, EE. UU., 12.408 mujeres con diagnóstico a los 30-79 años que vivieron ≥1 año sin segundo cáncer ni enfermedad cardiovascular; riesgo a 10 años calculado 8,3 % vs observado 16,4 %; mayor diferencia en más jóvenes y tratadas con antraciclinas y/o trastuzumab). OJO: compara calculado vs observado, NO mujeres con y sin cáncer. Verificado por buscador (resumen, nota de los NIH y prensa); desenlace: enfermedad coronaria, derrame o insuficiencia cardíaca; artículo completo bloqueado por la red.
# 19:00 [ALCANCE] La silla vacía. Cacciatore J, et al. What is good grief support? PLoS One 2021;16(5):e0252324. doi:10.1371/journal.pone.0252324 (encuesta, 372 adultos con duelo traumático; apoyo excelente/bueno 35,7 %, regular 26,5 %, malo/muy malo 37,9 %; ayudó: acercarse, dejar expresar el dolor sin juzgar, recordar activamente a quien murió). Lundorff M, et al. J Affect Disord 2017;212:138-149. doi:10.1016/j.jad.2017.01.030 (14 estudios; duelo prolongado 9,8 % (6,8-14,0)). Verificado por buscador; n=372 y los tres porcentajes vienen de fuentes secundarias.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d05', str(pathlib.Path(__file__).with_name('2026-12-05.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def mama(av):
    return f"""{S}<div class="wrap">{head(av,'ESTUDIO NUEVO','r')}
<div class="mir">«Mi mamá ya le ganó al cáncer de mama. Ya pasó lo peor.»</div>
<h1 class="k">Ahora cuídale el corazón:<br>se enferman <em>el doble<br>de lo que se calculaba.</em></h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Annals of Internal Medicine</i></span><span class="chip">22 dic 2026</span><span class="chip r">12.408 mujeres</span></div>
<div class="est"><h4>De 100 mujeres que tuvieron cáncer de mama, en 10 años:</h4>
{row('La calculadora','esperaba','8',8,'--g2','enferman')}{row('En la vida','real fueron','16',16,'--red','enferman')}
<div class="cur"><b>Infarto, derrame cerebral o falla del corazón.</b> La calculadora que usamos los médicos no cuenta el cáncer ni su tratamiento.</div></div>
<div class="sh">Tu lista para enero:</div>
<div class="yn"><div><i>1</i>Mídanle la presión, el azúcar y el colesterol</div><div><i>2</i>Lleva anotado qué tratamiento recibió y en qué año</div><div><i>3</i>Pregunta: «¿su corazón necesita algún control especial?»</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">El tratamiento salva vidas: nunca lo dejes por miedo.</b> <b class="y">Mándaselo a la hija o al hijo de una mujer que ya le ganó al cáncer.</b></p></div>
<div class="foot"><div class="warn"><b>Estudio observacional en EE. UU.</b> No prueba la causa ni compara con mujeres sin cáncer. ¿Dolor de pecho o falta de aire de golpe? <b>911.</b></div>
<div class="ref">Zhu F, et al. Ann Intern Med<br>2026 (en línea, 22 dic)<br>doi:10.7326/ANNALS-26-00297<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def silla(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Mejor no lo nombro, para que no se ponga triste.»</div>
<h1 class="k">Hoy hubo una silla vacía.<br><em>Nombrar a quien falta</em><br>también es acompañar.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>PLOS ONE</i> 2021</span><span class="chip">372 personas con una pérdida traumática</span></div>
<div class="est"><h4>¿Cómo fue el apoyo que recibieron? De cada 100:</h4>
{row('Bueno o','excelente','36',36,'--grn','personas')}{row('Malo o','muy malo','38',38,'--red','personas')}
<div class="cur"><b>¿Qué les ayudó?</b> Que alguien se acercara, que los dejaran llorar sin juzgarlos y que recordaran con ellos a quien murió.</div></div>
<div class="sh">Esta noche puedes hacer esto:</div>
<div class="yn"><div><i>1</i>Escribe: «Hoy me acordé de tu papá. ¿Cómo estás?»</div><div><i>2</i>Cuenta una anécdota suya. Di su nombre</div><div><i>3</i>Si llora, quédate. No digas «ya supéralo»</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">No tienes que quitarle la tristeza. Basta con acompañar.</b> <b class="y">Mándale un abrazo a quien hoy extrañó a alguien.</b></p></div>
<div class="foot"><div class="warn"><b>Encuesta sobre pérdidas traumáticas:</b> no representa a todos los duelos. A 1 de cada 10 el dolor intenso le dura mucho más: ahí ayuda un profesional. <b>171, opción 6.</b></div>
<div class="ref">Cacciatore J, et al. PLoS One 2021;16:<br>e0252324 · Lundorff M, et al. J Affect<br>Disord 2017;212:138-149<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-corazon-despues-cancer-mama': mama,
    'dr-viera-1900-silla-vacia-duelo': silla,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-25')
