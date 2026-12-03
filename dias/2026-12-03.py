# 03-dic-2026 · Modelo acv-v3, enfoque soluciones.
# 07:30 [DATO ÚTIL · MITO] «Se me cae el pelo a puñados: me estoy quedando calvo.» AAD (Do you have hair loss or hair shedding?): 50-100 pelos/día es normal; efluvio telógeno tras parto, fiebre, baja de peso grande o estrés fuerte; en 6-9 meses vuelve el volumen. Bergfeld WF, Mendez D. Cleve Clin J Med 2026;93(10):616-622. doi:10.3949/ccjm.93a.26008 (revisión: caída ~3 meses después del desencadenante; suele ser reversible).
# 12:30 [COMPRADOR] «Hoy me salió 110 de azúcar: estoy controlado.» Stratton IM, et al. UKPDS 35. BMJ 2000;321:405-412. doi:10.1136/bmj.321.7258.405 (observacional prospectivo, 3.642 personas con diabetes tipo 2; por cada 1 punto menos de HbA1c: microvasculares 37 % menos (33-41), muertes por diabetes 21 % menos (15-27), infarto 14 % menos (8-21)). ADA Standards of Care 2026: HbA1c al menos 2 veces al año, cada 3 meses si no está en meta; meta general <7 %.
# 19:00 [ALCANCE · ¿Normal o lo reviso?] «Salí de la fiesta con un pitido en los oídos.» Jarach CM, et al. JAMA Neurol 2022;79(9):888-900. doi:10.1001/jamaneurol.2022.2189 (revisión sistemática y metaanálisis, 113 artículos; cualquier zumbido 14,4 % (12,6-16,5); grave 2,3 %; 18-44 años 9,7 %, 45-64 13,7 %, 65+ 23,6 %). Señales de alarma: AAO-HNS (Tunkel 2014; red flags): de un solo oído, pulsátil, pérdida de audición de golpe, síntomas neurológicos.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d30', str(pathlib.Path(__file__).with_name('2026-11-30.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def pelo(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Se me cae el pelo a puñados. ¿Me estoy quedando calvo?»</div>
<h1 class="k">Perder <em>hasta 100 pelos</em> al día<br>es normal. Y la caída fuerte<br>casi siempre vuelve sola.</h1>
<div class="src" style="margin-top:22px"><span class="chip">Academia Americana de Dermatología</span><span class="chip"><i>Cleve Clin J Med</i> 2026</span></div>
<div class="est"><h4>Cómo funciona la caída «por susto»</h4>
{row('Lo normal','cada día','50-100',100,'--g2','pelos')}{row('Empieza','después del susto','~3',40,'--red','meses')}{row('Vuelve el','volumen','6-9',85,'--grn','meses')}
<div class="cur"><b>Parto, fiebre fuerte, dieta brusca o mucho estrés:</b> el pelo se cae 3 meses después.</div></div>
<div class="sh">Qué hacer:</div>
<div class="yn"><div><i>1</i>Piensa qué te pasó hace 3 meses: ahí suele estar la causa</div><div><i>2</i>Come proteína cada día y evita las dietas extremas</div><div><i>3</i>Al médico si hay parches sin pelo o dura más de 6 meses</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Caída no es calvicie: casi siempre el pelo vuelve.</b> <b class="y">Mándaselo a quien cuenta los pelos de la almohada.</b></p></div>
<div class="foot"><div class="warn"><b>Guía de dermatología y revisión médica 2026.</b> Las entradas que avanzan poco a poco son otra cosa: consúltalas.</div>
<div class="ref">Bergfeld WF, Mendez D. Cleve Clin J Med<br>2026;93(10):616-622<br>doi:10.3949/ccjm.93a.26008 · AAD<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def hba1c(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Hoy me salió 110 de azúcar: estoy controlado», dice papá.</div>
<h1 class="k">El azúcar de hoy es una foto.<br>La <em>hemoglobina glicosilada</em><br>es la película de 3 meses.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>BMJ</i> 2000</span><span class="chip">3.642 personas con diabetes</span><span class="chip r">seguidas ~10 años</span></div>
<div class="est"><h4>Por cada punto que bajó ese examen, hubo:</h4>
{row('Daño en ojos,','riñones y nervios','37 %',100,'--grn','menos')}{row('Muertes por','la diabetes','21 %',57,'--grn','menos')}{row('Infartos','','14 %',38,'--grn','menos')}
<div class="cur"><b>No hubo un número «seguro»:</b> cada punto menos se asoció a menos complicaciones.</div></div>
<div class="sh">Si tu papá o tu mamá tiene diabetes:</div>
<div class="yn"><div><i>1</i>Que se haga la hemoglobina glicosilada cada 3 a 6 meses</div><div><i>2</i>Pregúntale a su médico cuál es su meta (para muchos, menos de 7 %)</div><div><i>3</i>Anota cada resultado en el celular y llévalo a cada control</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Un 110 suelto no dice si está controlado; ese examen sí.</b> <b class="y">¿Cuándo fue el último de tus papás? Pregúntales hoy.</b></p></div>
<div class="foot"><div class="warn"><b>Estudio observacional</b> (Reino Unido): asociación, no causa. Metas según la Asociación Americana de Diabetes 2026; en mayores puede ser otra. No cambies medicinas por tu cuenta.</div>
<div class="ref">Stratton IM, et al. BMJ<br>2000;321:405-412 (UKPDS 35)<br>doi:10.1136/bmj.321.7258.405<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def zumbido(av):
    return f"""{S}<div class="wrap">{head(av,'¿NORMAL O LO REVISO?','r')}
<div class="mir">«Salí de la fiesta y me quedó un pitido en los oídos.»</div>
<h1 class="k">Ese zumbido lo tiene <em>1 de cada 10</em><br>adultos jóvenes. Casi siempre<br>es leve, pero tiene señales.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>JAMA Neurology</i> 2022</span><span class="chip">113 estudios</span><span class="chip r">en tu grupo de 30 amigos: 3</span></div>
<div class="est"><h4>Adultos con zumbido en los oídos, por edad</h4>
{row('18 a 44','años','10',41,'--red','de 100')}{row('45 a 64','años','14',58,'--red','de 100')}{row('65 años','o más','24',100,'--red','de 100')}
<div class="cur"><b>Fuerte, que molesta el sueño o el día: 2 de cada 100.</b></div></div>
<div class="sh">Revísalo pronto si:</div>
<div class="yn"><div><i>1</i>Es de un solo oído o late al ritmo del corazón</div><div><i>2</i>Oyes menos de golpe, o hay mareo: consulta ese mismo día</div><div><i>3</i>Dura más de unas semanas o no te deja dormir</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">En la fiesta: lejos del parlante y pausas sin ruido.</b> <b class="y">Mándaselo a quien siempre baila pegado al parlante.</b></p></div>
<div class="foot"><div class="warn"><b>Revisión de 113 estudios</b> y señales de alarma de la guía de otorrinolaringología (EE. UU.). Cifras redondeadas: 9,7, 13,7 y 23,6 de 100.</div>
<div class="ref">Jarach CM, et al. JAMA Neurol<br>2022;79(9):888-900<br>doi:10.1001/jamaneurol.2022.2189<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-0730-caida-de-pelo-normal': pelo,
    'dr-viera-1230-hemoglobina-glicosilada-papa': hba1c,
    'dr-viera-1900-zumbido-oidos-fiesta': zumbido,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-03')
