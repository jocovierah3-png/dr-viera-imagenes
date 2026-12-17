# 17-dic-2026 · Regla vigente: 2 imágenes (12:30 y 19:00). Modelo acv-v3, enfoque soluciones.
# 12:30 [COMPRADOR] «Es la gastritis de siempre, me tomo algo y se me pasa.» Ford AC, Yuan Y, Forman D, Hunt R, Moayyedi P. Helicobacter pylori eradication for the prevention of gastric neoplasia. Cochrane Database Syst Rev 2020;7:CD005583. doi:10.1002/14651858.CD005583.pub3 (7 ensayos al azar, 8.323 adultos sanos con la bacteria; cáncer de estómago 68/4.206 = 1,6 % con tratamiento vs 125/4.117 = 3,0 % sin tratamiento; RR 0,54 (0,40-0,72), certeza moderada; muertes por cáncer de estómago RR 0,61 (0,40-0,92); 6 de 7 ensayos en Asia). Ecuador: cáncer de estómago, el de más muertes sumando hombres y mujeres (GLOBOCAN 2022, vía Vistazo).
# 19:00 [ALCANCE · DATO ÚTIL] «Tranqui, es solo una chispita / yo prendo el volador.» U.S. CPSC. Fireworks-related deaths and injuries 2025 (comunicado jun-2026): ≥15 muertes, ~13.000 atendidos en emergencias; manos y dedos 35 %, cabeza, cara y oídos 22 %; quemaduras 38 %; grupo de 15-24 años el de más lesiones; chispitas (bengalas) ~1.300 lesiones, arden a ~2.000 °F (~1.100 °C).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d05', str(pathlib.Path(__file__).with_name('2026-12-05.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def pylori(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Es la gastritis de siempre. Me tomo algo y se me pasa.»</div>
<h1 class="k">Esa «gastritis» puede ser<br><em>una bacteria que se cura.</em></h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Cochrane</i> 2020</span><span class="chip">7 ensayos al azar</span><span class="chip r">8.323 adultos</span></div>
<div class="est"><h4>De cada 100 personas con la bacteria, cáncer de estómago en los años siguientes:</h4>
{row('Sin','tratamiento','3',100,'--red','de 100')}{row('Con','tratamiento','1,6',53,'--grn','de 100')}
<div class="cur"><b>Curar la bacteria casi partió el riesgo a la mitad.</b> En Ecuador es de los cánceres que más vidas cobra.</div></div>
<div class="sh">Si tú o papá viven con el estómago así:</div>
<div class="yn"><div><i>1</i>Ardor o dolor que vuelve una y otra vez: pide la prueba de la bacteria (aliento o heces)</div><div><i>2</i>Si sale positiva, completa todo el tratamiento que te dé tu médico, sin cortarlo</div><div><i>3</i>Heces negras, vómito con sangre o bajar de peso sin querer: ve al médico ya</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Una prueba sencilla puede cambiar la historia de la familia.</b> <b class="y">Mándaselo a quien vive con «gastritis».</b></p></div>
<div class="foot"><div class="warn"><b>Ensayos al azar</b> en adultos sin síntomas, 6 de 7 en Asia; certeza moderada. No te automediques: la prueba y el tratamiento los indica tu médico.</div>
<div class="ref">Ford AC, et al. Cochrane<br>2020;7:CD005583<br>doi:10.1002/14651858.CD005583.pub3<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def pirotecnia(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Tranqui, es solo una chispita. Pásame que yo prendo el volador.»</div>
<h1 class="k">La pirotecnia se lleva<br><em>dedos, manos y caras.</em></h1>
<div class="src" style="margin-top:22px"><span class="chip">CPSC EE. UU. 2025</span><span class="chip">13.000 en emergencias</span><span class="chip r">15 muertes</span></div>
<div class="est"><h4>De cada 100 heridos por pirotecnia, ¿dónde fue la lesión?</h4>
{row('Manos','y dedos','35',100,'--red','de 100')}{row('Cabeza,','cara y oídos','22',63,'--red','de 100')}
<div class="cur"><b>Los de 15 a 24 años son los que más terminan en emergencias.</b> Una chispita arde a unos 1.100 °C.</div></div>
<div class="sh">Para recibir el año con las manos completas:</div>
<div class="yn"><div><i>1</i>Nunca la prendas en la mano ni te agaches encima: prende y aléjate</div><div><i>2</i>Si no explotó, no la recojas ni la vuelvas a prender: échale agua</div><div><i>3</i>Quemadura: agua corriente fresca 20 min. Golpe en el ojo: no lo frotes y ve a emergencias</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Ten un balde de agua cerca y nada de pirotecnia si tomaste.</b> <b class="y">Mándaselo al amigo que siempre prende el volador.</b></p></div>
<div class="foot"><div class="warn"><b>Datos de vigilancia</b> de salas de emergencia de EE. UU. (estimación). La pirotecnia más segura es la de un espectáculo profesional. Emergencia: 911.</div>
<div class="ref">U.S. Consumer Product<br>Safety Commission.<br>Fireworks Report 2025<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-gastritis-bacteria-estomago': pylori,
    'dr-viera-1900-pirotecnia-manos-ojos': pirotecnia,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-17')
