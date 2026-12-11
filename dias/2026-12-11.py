# 11-dic-2026 · Modelo acv-v3, enfoque soluciones.
# 07:30 [MITO] «Me corté con un clavo oxidado: ¿me va a dar tétanos?» CDC. Tetanus Surveillance — United States, 2009–2023. MMWR Surveill Summ 2026;75(SS-1) (402 casos, 37 muertes; letalidad 12,4 % (37/299 con dato); 45,0 % con herida importante buscó atención antes de los síntomas; casi la mitad con dato de vacuna nunca se había vacunado). OMS: esporas en tierra, polvo, saliva y estiércol. CDC/ACIP: refuerzo cada 10 años; herida sucia o profunda: refuerzo si pasaron más de 5 años.
# 12:30 [COMPRADOR · ¿Normal o lo reviso?] «Se me sale la pipí al toser o reírme.» Dumoulin C, Cacciari LP, Hay-Smith EJC. Pelvic floor muscle training versus no treatment, or inactive control treatments, for urinary incontinence in women. Cochrane Database Syst Rev 2018;10:CD005654. doi:10.1002/14651858.CD005654.pub4 (31 ensayos, 1.817 mujeres; incontinencia de esfuerzo: curación 56 % vs 6 %, RR 8,38; cura o mejoría 74 vs 11 %; evidencia moderada). Milsom I, Gyhagen M. Climacteric 2019;22(3):217-222. doi:10.1080/13697137.2018.1543263 (25-45 % de mujeres).
# 19:00 [ALCANCE] «La shisha es más suave, es de sabores.» Primack BA, et al. Systematic Review and Meta-Analysis of Inhaled Toxicants from Waterpipe and Cigarette Smoking. Public Health Rep 2016;131(1):76-85. doi:10.1177/003335491613100114 (17 estudios; humo por sesión 74,1 L (38,2-110,0) vs 0,6 L por cigarrillo; ~125 veces el humo, 25 el alquitrán, 2,5 la nicotina, 10 el monóxido).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d06', str(pathlib.Path(__file__).with_name('2026-12-06.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def tetanos(av):
    return f"""{S}<div class="wrap">{head(av,'MITO vs REALIDAD')}
<div class="mir">«Me corté con un clavo oxidado: ¿me dará tétanos?»</div>
<h1 class="k">El tétanos no viene del óxido:<br><em>viene de la tierra.</em><br>Y tu vacuna dura 10 años.</h1>
<div class="src" style="margin-top:22px"><span class="chip">CDC · <i>MMWR</i> 2026</span><span class="chip">402 casos, EE. UU.</span><span class="chip r">1 de cada 8 murió</span></div>
<div class="est"><h4>En los casos de tétanos, de cada 100:</h4>
{row('Murieron','con dato conocido','12',12,'--red','de 100')}{row('Fueron al médico','antes de los síntomas','45',45,'--g2','de 100')}
<div class="cur"><b>Casi la mitad nunca se había vacunado.</b> Una espina del jardín, una astilla o una herida con tierra también cuentan.</div></div>
<div class="sh">Si te cortas o te pinchas:</div>
<div class="yn"><div><i>1</i>Lava con agua y jabón y saca toda la tierra</div><div><i>2</i>Herida sucia o profunda y tu vacuna tiene más de 5 años: ve hoy al centro de salud</div><div><i>3</i>¿No recuerdas tu última vacuna? Pide tu refuerzo: es cada 10 años</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">El tétanos no se contagia, se previene con la vacuna.</b> <b class="y">Mándaselo a quien trabaja en el jardín, la obra o el campo.</b></p></div>
<div class="foot"><div class="warn"><b>Vigilancia de casos de EE. UU.</b> y guías de CDC y OMS. Mandíbula trabada o cuello rígido tras una herida: 911.</div>
<div class="ref">CDC. Tetanus Surveillance,<br>2009–2023. MMWR Surveill<br>Summ 2026;75(SS-1)<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def pipi(av):
    return f"""{S}<div class="wrap">{head(av,'¿NORMAL O LO REVISO?')}
<div class="mir">«Se me sale la pipí al toser o reírme: es por los partos.»</div>
<h1 class="k">Es común, pero <em>no es normal</em>:<br>con ejercicios, se curaron<br>más de la mitad.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Cochrane</i> 2018</span><span class="chip">31 ensayos, 1.817 mujeres</span><span class="chip r">25 a 45 de cada 100 mujeres</span></div>
<div class="est"><h4>Se curaron, de cada 100 mujeres con escape al toser o reír:</h4>
{row('Sin ejercicios','esperar','6',11,'--g2','de 100')}{row('Ejercicios del','piso pélvico','56',100,'--grn','de 100')}
<div class="cur"><b>En un grupo de 10 amigas, entre 2 y 4 lo viven en silencio.</b> Y 74 de 100 se curaron o mejoraron.</div></div>
<div class="sh">Lo que sí funciona:</div>
<div class="yn"><div><i>1</i>Aprieta como si aguantaras la pipí o un gas, 10 segundos, y suelta</div><div><i>2</i>Repite varias veces al día, todos los días, por 3 meses</div><div><i>3</i>Pide que te enseñe un médico o fisioterapeuta: hacerlo bien cambia todo</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">No es la edad ni «lo normal después de los hijos».</b> <b class="y">¿Tu mamá dejó de reírse fuerte por miedo? Mándaselo.</b></p></div>
<div class="foot"><div class="warn"><b>Revisión de ensayos</b> (evidencia moderada; seguimiento menor a 1 año). Ardor, sangre en la orina o fiebre: consulta pronto.</div>
<div class="ref">Dumoulin C, et al. Cochrane<br>2018;CD005654 · Milsom I,<br>et al. Climacteric 2019<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def shisha(av):
    return f"""{S}<div class="wrap">{head(av,'DATO QUE SORPRENDE','r')}
<div class="mir">«La shisha es más suave: es solo de sabores.»</div>
<h1 class="k">Una sesión de shisha:<br><em>el humo de 125 cigarrillos.</em><br>El sabor no la hace suave.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Public Health Rep</i> 2016</span><span class="chip">17 estudios</span><span class="chip r">1 sesión vs 1 cigarrillo</span></div>
<div class="est"><h4>Humo que entra a tus pulmones, en litros:</h4>
{row('1 cigarrillo','','0,6',2,'--g2','litros')}{row('1 sesión','de shisha','74',100,'--red','litros')}
<div class="cur"><b>74 litros: como llenar 37 botellas de cola de 2 litros.</b> Y 25 veces el alquitrán y 10 veces el monóxido de un cigarrillo.</div></div>
<div class="sh">Si sales a la shisha con tus amigos:</div>
<div class="yn"><div><i>1</i>Cuéntala como tabaco, no como «vapor de sabor»: lleva nicotina</div><div><i>2</i>¿Es cada finde? Ponte una meta: menos sesiones este mes</div><div><i>3</i>Para dejarla, pide apoyo en tu centro de salud: con ayuda es más fácil</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Cambia la forma de fumar; el tabaco es el mismo.</b> <b class="y">Etiqueta al amigo que dice «es solo sabor».</b></p></div>
<div class="foot"><div class="warn"><b>Metaanálisis de mediciones de humo:</b> mide lo que se inhala, no enfermedades; se fuma distinto. Dolor de pecho o falta de aire: 911.</div>
<div class="ref">Primack BA, et al. Public Health<br>Rep 2016;131(1):76-85<br>doi:10.1177/003335491613100114<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-0730-tetanos-clavo-oxidado': tetanos,
    'dr-viera-1230-escape-de-orina-mama': pipi,
    'dr-viera-1900-shisha-125-cigarrillos': shisha,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-11')
