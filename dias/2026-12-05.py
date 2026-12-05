# 05-dic-2026 · Modelo acv-v3, enfoque soluciones.
# 07:30 [MITO] «Echa la cabeza para atrás, que se te corta.» Tunkel DE, et al. Clinical Practice Guideline: Nosebleed (Epistaxis). Otolaryngol Head Neck Surg 2020;162(1_suppl):S1-S38. doi:10.1177/0194599819890327 (guía AAO-HNSF: al menos 60 % de las personas tendrá un sangrado de nariz; ~6 % de ellas busca atención médica; compresión firme y sostenida del tercio inferior de la nariz, 5 min o más). NHS (Nosebleed): sentarse, inclinarse hacia adelante, apretar la parte blanda 10-15 min; urgencias si dura más de 10-15 min. St John Ambulance: no echar la cabeza atrás (la sangre baja a la garganta).
# 12:30 [COMPRADOR] «Papá dejó la pastilla del colesterol porque le dolían las piernas.» Cholesterol Treatment Trialists' Collaboration. Lancet 2022;400(10355):832-845. doi:10.1016/S0140-6736(22)01545-8 (metaanálisis con datos individuales de 19 ensayos doble ciego estatina vs placebo, n=123.940, mediana 4,3 años; dolor o debilidad muscular 27,1 vs 26,6 % (RR 1,03; 1,01-1,06); 1.er año RR 1,07, después RR 0,99; más del 90 % de los reportes en el grupo estatina no se debieron a la estatina).
# 19:00 [ALCANCE] «Sentí que me moría… y en emergencia todo salió normal.» de Jonge P, et al. Depress Anxiety 2016;33(12):1155-1177. doi:10.1002/da.22572 (Encuestas Mundiales de Salud Mental, 142.949 adultos, 25 países; ataque de pánico en la vida 13,2 %; trastorno de pánico 1,7 %; 66,5 % de quienes tuvieron uno tuvieron más).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d03', str(pathlib.Path(__file__).with_name('2026-12-03.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def nariz(av):
    return f"""{S}<div class="wrap">{head(av,'MITO vs REALIDAD')}
<div class="mir">«Echa la cabeza para atrás, que así se corta.»</div>
<h1 class="k">Si sangra la nariz:<br><em>cabeza hacia adelante,</em><br>nunca hacia atrás.</h1>
<div class="src" style="margin-top:22px"><span class="chip">Guía de otorrinos de EE. UU. 2020</span><span class="chip">NHS Reino Unido</span><span class="chip r">6 de cada 10 lo vivirán</span></div>
<div class="est"><h4>Sangrado de nariz, de cada 100 personas:</h4>
{row('Alguna vez','en la vida','60',100,'--g2','de 100')}{row('De ellos,','necesitan médico','6',10,'--red','de 100')}
<div class="cur"><b>Hacia atrás no lo para:</b> la sangre baja a la garganta y puede atorar o dar vómito. Casi siempre se corta en casa, si lo haces bien.</div></div>
<div class="sh">Haz esto, con reloj en mano:</div>
<div class="yn"><div><i>1</i>Siéntate, inclínate hacia adelante y respira por la boca</div><div><i>2</i>Aprieta la parte blanda de la nariz 10 minutos, sin soltar</div><div><i>3</i>Después, no te suenes ni te agaches fuerte por unas horas</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">¿No para en 15 minutos, fue tras un golpe o falta el aire? Emergencia.</b> <b class="y">Mándaselo al grupo de la familia: casi todos lo hacíamos al revés.</b></p></div>
<div class="foot"><div class="warn"><b>Guía clínica</b> (evidencia y consenso de expertos). Si toma medicina para «adelgazar la sangre» o le pasa seguido, que lo revise un médico. Emergencias: 911.</div>
<div class="ref">Tunkel DE, et al. Otolaryngol<br>Head Neck Surg 2020;162:S1-S38<br>doi:10.1177/0194599819890327<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def estatina(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Papá dejó la pastilla del colesterol porque le dolían las piernas.»</div>
<h1 class="k">De cada 10 dolores musculares,<br><em>más de 9 no eran</em> por la<br>pastilla del colesterol.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Lancet</i> 2022</span><span class="chip">123.940 personas</span><span class="chip r">19 ensayos, ni ellos sabían qué tomaban</span></div>
<div class="est"><h4>Tuvieron dolor o debilidad muscular (4 años):</h4>
{row('Pastilla','falsa','26,6',98,'--g2','de 100')}{row('Pastilla del','colesterol','27,1',100,'--red','de 100')}
<div class="cur"><b>Casi igual. En un bus con 200 personas que la toman, solo a 1 le dolería por la pastilla.</b></div></div>
<div class="sh">Si a tu papá o tu mamá le duelen los músculos:</div>
<div class="yn"><div><i>1</i>Que no la deje por su cuenta: que lo cuente en el control</div><div><i>2</i>Anoten cuándo empezó el dolor y si hizo más esfuerzo</div><div><i>3</i>Si es la pastilla, el médico puede cambiarla o ajustarla</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Esa pastilla protege del infarto y del derrame cerebral.</b> <b class="y">¿Tu papá dejó alguna pastilla «porque le caía mal»? Pregúntale hoy.</b></p></div>
<div class="foot"><div class="warn"><b>Metaanálisis de ensayos al azar.</b> La diferencia fue leve y sobre todo el 1.er año. Dolor fuerte, orina oscura o mucha debilidad: consulta pronto. No cambies medicinas por tu cuenta.</div>
<div class="ref">Cholesterol Treatment Trialists'.<br>Lancet 2022;400:832-845<br>doi:10.1016/S0140-6736(22)01545-8<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def panico(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL','r')}
<div class="mir">«Sentí que me moría… y en emergencia todo salió normal.»</div>
<h1 class="k">Pudo ser un <em>ataque de pánico.</em><br>Le pasa a 13 de cada 100<br>personas en su vida.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Depression and Anxiety</i> 2016</span><span class="chip">142.949 adultos</span><span class="chip r">25 países</span></div>
<div class="est"><h4>De cada 100 adultos, en algún momento de su vida:</h4>
{row('Tuvieron un','ataque de pánico','13',100,'--red','de 100')}{row('Se volvió','un trastorno','1,7',13,'--g2','de 100')}
<div class="cur"><b>En tu grupo de 30 compañeros del colegio, unos 4 ya lo vivieron.</b> Sube en minutos y luego baja.</div></div>
<div class="sh">Si te pasa:</div>
<div class="yn"><div><i>1</i>¿Primera vez y con dolor de pecho? A emergencia, a revisar el corazón</div><div><i>2</i>Si ya sabes que es pánico: bota el aire más lento de lo que entra</div><div><i>3</i>Si se repite, busca ayuda: la terapia psicológica funciona</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">No es exageración ni debilidad: tiene nombre y tratamiento.</b> <b class="y">Mándaselo al amigo que «sintió que se moría» en plena fiesta.</b></p></div>
<div class="foot"><div class="warn"><b>Encuesta en 25 países</b> (lo que la gente recuerda). Dolor de pecho, falta de aire o desmayo: 911. Apoyo emocional en Ecuador: línea 171, opción 6.</div>
<div class="ref">de Jonge P, et al. Depress<br>Anxiety 2016;33(12):1155-1177<br>doi:10.1002/da.22572<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-0730-sangrado-nariz-cabeza-adelante': nariz,
    'dr-viera-1230-pastilla-colesterol-dolor-muscular': estatina,
    'dr-viera-1900-ataque-de-panico-13-de-100': panico,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-05')
