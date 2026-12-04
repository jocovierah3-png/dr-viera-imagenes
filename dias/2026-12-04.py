# 04-dic-2026 · Modelo acv-v3, enfoque soluciones.
# 07:30 [MITO] «El café te deshidrata: por cada taza, un vaso de agua.» Killer SC, Blannin AK, Jeukendrup AE. PLoS One 2014;9(1):e84154. doi:10.1371/journal.pone.0084154 (ensayo cruzado contrabalanceado, 50 hombres que ya tomaban 3-6 tazas/día; 3 días con 4 tazas de café vs 3 días con agua; agua corporal total 51,5 ± 1,4 vs 51,4 ± 1,3 kg; marcadores de orina y sangre sin diferencia).
# 12:30 [COMPRADOR] «A papá le hormiguean los pies: es la diabetes.» de Jager J, et al. BMJ 2010;340:c2181. doi:10.1136/bmj.c2181 (ensayo al azar con placebo HOME, 390 personas con diabetes tipo 2 en insulina, 4,3 años; B12 bajó 19 % (14-24); falta de B12 9,9 vs 2,7 % (diferencia 7,2 puntos; 1 de cada 14). ADA Standards of Care: medir B12 periódicamente con metformina a largo plazo, sobre todo con anemia o neuropatía.
# 19:00 [ALCANCE] «Una cervecita no le hace daño a nadie.» U.S. Surgeon General. Alcohol and Cancer Risk 2025 (PMID 40367254): 7 cánceres; riesgo de por vida de cáncer relacionado con alcohol, mujeres 16,5 / 19,0 / 21,8 % (<1 por semana / 1 al día / 2 al día), hombres 10,0 / 11,4 / 13,1 % (estimación por modelos). IARC: alcohol grupo 1.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d03', str(pathlib.Path(__file__).with_name('2026-12-03.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def cafe(av):
    return f"""{S}<div class="wrap">{head(av,'MITO vs REALIDAD')}
<div class="mir">«El café te deshidrata: por cada taza, tómate un vaso de agua.»</div>
<h1 class="k">4 tazas de café al día<br><em>hidrataron igual</em> que<br>4 vasos de agua.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>PLoS One</i> 2014</span><span class="chip">50 hombres que ya tomaban café</span><span class="chip r">ensayo, 3 días con cada uno</span></div>
<div class="est"><h4>Agua total en el cuerpo al final de cada prueba</h4>
{row('3 días','con agua','51,4',100,'--g2','kilos')}{row('3 días','con café','51,5',100,'--grn','kilos')}
<div class="cur"><b>Orina y sangre: sin diferencia.</b> Para quien ya lo toma, el café cuenta como líquido del día.</div></div>
<div class="sh">Lo que sí importa del café:</div>
<div class="yn"><div><i>1</i>Toma agua por sed, no por «castigo» por cada taza</div><div><i>2</i>El último café antes de media tarde, para dormir bien</div><div><i>3</i>Menos azúcar: ahí está el problema, no en el café</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Tu cafecito de la mañana también te hidrata.</b> <b class="y">Mándaselo a quien te regaña por cada taza.</b></p></div>
<div class="foot"><div class="warn"><b>Ensayo pequeño</b> en hombres que ya tomaban café, en cantidad moderada. En embarazo o con palpitaciones, pregunta a tu médico cuánto café.</div>
<div class="ref">Killer SC, et al. PLoS One<br>2014;9(1):e84154<br>doi:10.1371/journal.pone.0084154<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def b12(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Me hormiguean los pies, pero es la diabetes», dice papá.</div>
<h1 class="k">Si toma <em>metformina</em> hace años,<br>puede ser la vitamina B12.<br>Y eso tiene arreglo.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>BMJ</i> 2010</span><span class="chip">390 personas con diabetes</span><span class="chip r">ensayo de 4 años</span></div>
<div class="est"><h4>Al final, con la vitamina B12 baja:</h4>
{row('Sin','metformina','3',27,'--g2','de 100')}{row('Con','metformina','10',100,'--red','de 100')}
<div class="cur"><b>En una sala de espera con 14 personas que la toman, 1 tendrá la B12 baja por la pastilla.</b></div></div>
<div class="sh">Si tu papá o tu mamá la toma:</div>
<div class="yn"><div><i>1</i>¿Hormigueo, ardor o pies dormidos? Que lo cuente en el control</div><div><i>2</i>Pide que le midan la vitamina B12 en sangre</div><div><i>3</i>No dejes la pastilla: si sale baja, el médico la repone</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">La metformina es muy buena; solo hay que vigilar la B12.</b> <b class="y">¿Cuántos años lleva tu papá con ella? Pregúntale hoy.</b></p></div>
<div class="foot"><div class="warn"><b>Ensayo al azar</b> (Países Bajos) en personas con insulina. La Asociación Americana de Diabetes pide medir la B12 cada cierto tiempo con uso largo. No cambies medicinas por tu cuenta.</div>
<div class="ref">de Jager J, et al. BMJ<br>2010;340:c2181<br>doi:10.1136/bmj.c2181 · ADA<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def alcohol(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL','r')}
<div class="mir">«Una cervecita no le hace daño a nadie.»</div>
<h1 class="k">El alcohol se relaciona con<br><em>7 tipos de cáncer.</em> Y cada<br>trago al día suma un poco.</h1>
<div class="src" style="margin-top:22px"><span class="chip">Cirujano General de EE. UU. 2025</span><span class="chip">mama, colon, hígado, boca…</span><span class="chip r">en 100 amigas: 5 más</span></div>
<div class="est"><h4>Mujeres que tendrán un cáncer ligado al alcohol</h4>
{row('Casi','no toman','16,5',76,'--g2','de 100')}{row('1 trago','al día','19',87,'--red','de 100')}{row('2 tragos','al día','22',100,'--red','de 100')}
<div class="cur"><b>En hombres: 10 → 11 → 13 de cada 100.</b> Menos trago, menos riesgo.</div></div>
<div class="sh">En las fiestas de diciembre:</div>
<div class="yn"><div><i>1</i>Decide antes de salir cuántos vas a tomar</div><div><i>2</i>Un vaso de agua entre trago y trago</div><div><i>3</i>Brinda también con algo sin alcohol: nadie lo nota</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">No es todo o nada: cada trago menos cuenta.</b> <b class="y">Mándaselo al amigo de «¡una más y nos vamos!».</b></p></div>
<div class="foot"><div class="warn"><b>Estimación por modelos</b> del riesgo de por vida (hasta los 80 años). La OMS clasifica el alcohol como causa de cáncer.</div>
<div class="ref">U.S. Surgeon General.<br>Alcohol and Cancer Risk 2025<br>PMID 40367254<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-0730-cafe-no-deshidrata': cafe,
    'dr-viera-1230-metformina-vitamina-b12-papa': b12,
    'dr-viera-1900-alcohol-7-canceres-fiestas': alcohol,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-04')
