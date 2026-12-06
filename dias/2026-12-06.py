# 06-dic-2026 · Modelo acv-v3, enfoque soluciones.
# 07:30 [MITO/DATO ÚTIL] «¡Levántale los brazos y dale agua!» Norii T, Igarashi Y, et al. The effects of bystander interventions for foreign body airway obstruction on survival and neurological outcomes: Findings of the MOCHI registry. Resuscitation 2024;199:110198. doi:10.1016/j.resuscitation.2024.110198 (registro multicéntrico, Japón, 407 personas atoradas, mediana 82 años; alguien intervino en 54,5 % de los casos presenciados; éxito 48,4 %; buen resultado neurológico aOR 2,18 (1,23-3,95); supervivencia HR 0,55 (0,39-0,77)). Guías Cruz Roja / AHA: 5 golpes en la espalda + 5 compresiones abdominales.
# 12:30 [COMPRADOR] «A papá le da la gota por el frío.» Zhang Y, et al. Purine-rich foods intake and recurrent gout attacks. Ann Rheum Dis 2012;71(9):1448-1453. doi:10.1136/annrheumdis-2011-201215 (case-crossover por internet, 633 personas con gota; purinas en 2 días, quintil más alto vs más bajo OR 4,76; origen animal 2,41; vegetal 1,39).
# 19:00 [ALCANCE] «Es natural, solo una plantita.» Jeffers AM, Glantz S, Byers AL, Keyhani S. Association of Cannabis Use With Cardiovascular Outcomes Among US Adults. J Am Heart Assoc 2024;13(5):e030178. doi:10.1161/JAHA.123.030178 (BRFSS 2016-2020, transversal, 434.104 adultos 18-74; uso diario: infarto aOR 1,25 (1,07-1,46), derrame 1,42 (1,20-1,68); nunca fumadores de tabaco: infarto 1,49 (1,03-2,15), derrame 2,16 (1,43-3,25)).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d05', str(pathlib.Path(__file__).with_name('2026-12-05.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def atoro(av):
    return f"""{S}<div class="wrap">{head(av,'MITO vs REALIDAD')}
<div class="mir">«¡Levántale los brazos y dale agua!»</div>
<h1 class="k">Si se atora y no puede hablar:<br><em>golpes en la espalda y apretón</em><br>en la barriga. Nada de agua.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Resuscitation</i> 2024</span><span class="chip">407 personas atoradas</span><span class="chip r">Edad típica: 82 años</span></div>
<div class="est"><h4>Cuando alguien se atoró, de cada 100 veces:</h4>
{row('Alguien cerca','intentó ayudar','55',55,'--g2','de 100')}{row('Lo lograron','de cada 100 intentos','48',48,'--grn','de 100')}
<div class="cur"><b>Con ayuda de quien estaba al lado, el doble de probabilidad de recuperarse bien.</b> La ambulancia tarda; los primeros minutos son de la familia.</div></div>
<div class="sh">En la cena, si alguien se atora:</div>
<div class="yn"><div><i>1</i>¿Tose fuerte o habla? Déjalo toser. Sin agua y sin golpes</div><div><i>2</i>¿No puede hablar ni toser? 5 golpes fuertes entre los omóplatos</div><div><i>3</i>Luego 5 apretones hacia adentro y arriba, sobre el ombligo. Alterna</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Si se desmaya: llama al 911 y empieza la RCP.</b> <b class="y">Mándaselo a quien cuida a los abuelos en la cena de Navidad.</b></p></div>
<div class="foot"><div class="warn"><b>Registro observacional</b> (se asoció) + guías de Cruz Roja y AHA. Embarazadas, personas muy obesas y bebés: técnica distinta. Emergencias: 911.</div>
<div class="ref">Norii T, et al. Resuscitation<br>2024;199:110198<br>doi:10.1016/j.resuscitation.2024.110198<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def gota(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«A papá le da la gota por el frío.»</div>
<h1 class="k">Atracón de carne y mariscos:<br><em>casi 5 veces más ataques</em><br>de gota en 2 días.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Ann Rheum Dis</i> 2012</span><span class="chip">633 personas con gota</span><span class="chip r">Cada uno comparado consigo mismo</span></div>
<div class="est"><h4>Riesgo de un nuevo ataque, según lo que comió en 2 días:</h4>
{row('Comer poco','de esto','1',21,'--g2','vez')}{row('Mucho, de','carnes y mariscos','2,4',51,'--red','veces')}{row('Lo más alto,','todo junto','4,8',100,'--red','veces')}
<div class="cur"><b>Granos y verduras pesaron poco (1,4).</b> Diciembre junta pavo, chancho y cerveza.</div></div>
<div class="sh">Si tu papá tiene gota, en estas fiestas:</div>
<div class="yn"><div><i>1</i>Un plato de carne, no tres; menos vísceras y mariscos</div><div><i>2</i>Agua a lo largo del día y menos cerveza y licor</div><div><i>3</i>Que no deje su tratamiento y se mida el ácido úrico</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">No es el frío: un ataque de gota se puede prevenir.</b> <b class="y">¿Tu papá tiene gota? Mándaselo antes de la cena navideña.</b></p></div>
<div class="foot"><div class="warn"><b>Observacional</b> (lo que recordaban comer; se asoció). Articulación roja y caliente con fiebre: consulta pronto.</div>
<div class="ref">Zhang Y, et al. Ann Rheum Dis<br>2012;71(9):1448-1453<br>doi:10.1136/annrheumdis-2011-201215<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def plantita(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL','r')}
<div class="mir">«Es natural, es solo una plantita, no hace daño.»</div>
<h1 class="k">Marihuana a diario se asoció con<br><em>el doble de derrames cerebrales,</em><br>aun sin fumar tabaco.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>J Am Heart Assoc</i> 2024</span><span class="chip">434.104 adultos de 18 a 74</span><span class="chip r">EE. UU.</span></div>
<div class="est"><h4>Quienes nunca fumaron tabaco, frente a quien no consume:</h4>
{row('No','consume','1',46,'--g2','vez')}{row('A diario:','infarto','1,5',69,'--red','veces')}{row('A diario:','derrame cerebral','2,2',100,'--red','veces')}
<div class="cur"><b>En todos los adultos: infarto 25 % y derrame 42 % más probable con uso diario.</b> Igual en hombres menores de 55 y mujeres menores de 65.</div></div>
<div class="sh">Si tú o tu pana consumen:</div>
<div class="yn"><div><i>1</i>Más días, más riesgo: el uso diario fue el que más pesó</div><div><i>2</i>¿Quieres dejarla y cuesta? Pide ayuda en tu centro de salud</div><div><i>3</i>¿Dolor de pecho, cara caída o brazo débil? 911, y di que consumiste</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Natural no significa inofensivo para el corazón.</b> <b class="y">Mándaselo al pana que dice «es solo una plantita».</b></p></div>
<div class="foot"><div class="warn"><b>Encuesta transversal</b> (se asoció; no prueba que la cause; consumo reportado). Se ajustó por tabaco, alcohol, edad y peso.</div>
<div class="ref">Jeffers AM, et al. J Am Heart<br>Assoc 2024;13(5):e030178<br>doi:10.1161/JAHA.123.030178<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-0730-atragantamiento-cena-navidad': atoro,
    'dr-viera-1230-gota-fiestas-carne-mariscos': gota,
    'dr-viera-1900-marihuana-diaria-corazon-derrame': plantita,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-06')
