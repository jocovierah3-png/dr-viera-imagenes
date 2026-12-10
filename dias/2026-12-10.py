# 10-dic-2026 · Modelo acv-v3, enfoque soluciones.
# 07:30 [DATO ÚTIL] «Fue un rasguñito del perro del vecino, no pasa nada.» OMS. Rabies: fact sheet (who.int/news-room/fact-sheets/detail/rabies): con síntomas, mortal en prácticamente el 100 %; perros hasta 99 % de las transmisiones a personas; ~59.000 muertes/año; lavar la herida con agua y jabón al menos 15 min y buscar atención; profilaxis posexposición a tiempo previene la enfermedad.
# 12:30 [COMPRADOR · ¿Normal o lo reviso?] «A papá le duele la pantorrilla al caminar; para y se le quita. Es la edad.» Song P, et al. Global, regional, and national prevalence and risk factors for peripheral artery disease in 2015. Lancet Glob Health 2019;7(8):e1020-e1030. doi:10.1016/S2214-109X(19)30255-4 (revisión sistemática, 118 artículos; 236,62 M de personas de 25+ años; 5,56 %). Lane R, Harwood A, Watson L, Leng GC. Exercise for intermittent claudication. Cochrane Database Syst Rev 2017;12:CD000990. doi:10.1002/14651858.CD000990.pub4 (32 ensayos, 1.835 adultos; distancia máxima +120,36 m (50,79-189,92), sin dolor +82,11 m (71,73-92,48); evidencia alta).
# 19:00 [ALCANCE] «Son solo nervios, a todos nos pasa.» Villodas ML, et al. Trends in Anxiety Among Young Adults Aged 18 to 25 Years in the United States, 2020-2024. Am J Public Health 2026. doi:10.2105/AJPH.2026.308632 (PMID 42623586; NHIS transversal, 10.953 jóvenes 18-25; ansiedad diaria ~15 % (2020) → casi 20 % (2024); ansiedad frecuente odds +28 %). Kroenke K, et al. Ann Intern Med 2007;146(5):317-325. doi:10.7326/0003-4819-146-5-200703060-00004 (GAD-2).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d06', str(pathlib.Path(__file__).with_name('2026-12-06.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def rabia(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Fue un rasguñito del perro del vecino, no pasa nada.»</div>
<h1 class="k">La rabia, cuando ya da síntomas,<br><em>mata a casi 100 de cada 100.</em><br>Antes de eso, se evita.</h1>
<div class="src" style="margin-top:22px"><span class="chip">OMS</span><span class="chip">Perros: hasta 99 de cada 100 contagios</span><span class="chip r">59.000 muertes al año</span></div>
<div class="est"><h4>De cada 100 personas con rabia:</h4>
{row('Ya con síntomas','sin atención a tiempo','≈100',100,'--red','mueren')}{row('Lavado + vacuna','el mismo día','≈0',3,'--grn','enferman')}
<div class="cur"><b>59.000 muertes al año: un estadio lleno, casi siempre por una mordida de perro.</b> El virus puede tardar semanas o meses en dar la cara.</div></div>
<div class="sh">Si te muerde o rasguña un perro, gato o murciélago:</div>
<div class="yn"><div><i>1</i>Lava la herida con agua y jabón 15 minutos: pon el reloj</div><div><i>2</i>Ve hoy al centro de salud: ahí deciden si necesitas vacuna</div><div><i>3</i>Ubica al animal: si es del vecino, que lo vigilen 10 días</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Una lamida sobre una herida también cuenta.</b> <b class="y">Mándaselo a quien tiene perro o gato en casa.</b></p></div>
<div class="foot"><div class="warn"><b>Guía de la OMS.</b> No esperes a ver síntomas: después ya no hay tratamiento. Herida profunda o que no para de sangrar: 911.</div>
<div class="ref">OMS. Rabia: nota<br>descriptiva<br>who.int/news-room/fact-sheets<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def piernas(av):
    return f"""{S}<div class="wrap">{head(av,'¿NORMAL O LO REVISO?')}
<div class="mir">«A papá le duele la pantorrilla al caminar: "es la edad".»</div>
<h1 class="k">Ese dolor que se quita al parar<br><em>puede ser la circulación</em><br>tapándose en las piernas.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Lancet Glob Health</i> 2019</span><span class="chip">236 millones de personas</span><span class="chip r">6 de cada 100 mayores de 25</span></div>
<div class="est"><h4>¿Le pasa a tu papá (o a ti)?</h4>
<div class="yn"><div><i>?</i>Duele la pierna al caminar y se calma a los minutos de parar</div><div><i>?</i>Fuma o fumó, o tiene diabetes, presión alta o colesterol</div><div><i>?</i>Pies fríos o heridas en los pies que tardan en sanar</div></div>
<div class="cur"><b>Si dijo SÍ a la primera: no es la edad, hay que revisarlo.</b> Es la misma grasa que tapa el corazón.</div></div>
<div class="sh">Lo que sí funciona:</div>
<div class="yn"><div><i>1</i>Que lo cuente en su control: miden la presión en tobillo y brazo, sin dolor</div><div><i>2</i>Caminar hasta que moleste, descansar y seguir: +120 metros</div><div><i>3</i>Dejar el cigarrillo y controlar azúcar, presión y colesterol</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Caminar es parte del tratamiento (32 ensayos, evidencia alta).</b> <b class="y">¿A tu papá le duelen las piernas al caminar? Mándaselo hoy.</b></p></div>
<div class="foot"><div class="warn"><b>Revisión sistemática + revisión Cochrane de ensayos.</b> Pierna fría, pálida y con dolor fuerte de repente: 911.</div>
<div class="ref">Song P, et al. Lancet Glob Health<br>2019;7:e1020 · Lane R, et al.<br>Cochrane 2017;CD000990<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def ansiedad(av):
    return f"""{S}<div class="wrap">{head(av,'ESTUDIO NUEVO','r')}
<div class="mir">«Son solo nervios. A todos nos pasa.»</div>
<h1 class="k">Casi <em>1 de cada 5 jóvenes</em><br>de 18 a 25 años siente<br>ansiedad todos los días.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Am J Public Health</i> 2026</span><span class="chip">10.953 jóvenes</span><span class="chip r">EE. UU., 2020 a 2024</span></div>
<div class="est"><h4>Sienten ansiedad a diario, de cada 100 jóvenes:</h4>
{row('Año','2020','15',75,'--g2','de 100')}{row('Año','2024','20',100,'--red','de 100')}
<div class="cur"><b>En tu grupo de 10 amigos, casi 2.</b> En las últimas 2 semanas:</div>
<div class="yn"><div><i>?</i>¿Más de la mitad de los días, nervioso o con los nervios de punta?</div><div><i>?</i>¿Más de la mitad de los días, sin poder parar de preocuparte?</div></div></div>
<div class="sh">Si dijiste SÍ a las dos:</div>
<div class="yn"><div><i>1</i>No es «ser débil»: cuéntaselo a un médico o psicólogo</div><div><i>2</i>La terapia psicológica funciona y se aprende a manejarla</div><div><i>3</i>Mueve el cuerpo y cuida el sueño: ayudan, no reemplazan</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Se trata.</b> <b class="y">Mándaselo al amigo de «son solo nervios».</b></p></div>
<div class="foot"><div class="warn"><b>Encuesta nacional</b> (datos de EE. UU.; no es diagnóstico). Ecuador: línea 171, opción 6. Crisis: 911.</div>
<div class="ref">Villodas ML, et al. Am J<br>Public Health 2026<br>doi:10.2105/AJPH.2026.308632<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-0730-rabia-mordida-rasguno': rabia,
    'dr-viera-1230-dolor-piernas-al-caminar-papa': piernas,
    'dr-viera-1900-ansiedad-diaria-jovenes': ansiedad,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-10')
