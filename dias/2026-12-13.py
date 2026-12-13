# 13-dic-2026 · Modelo acv-v3, enfoque soluciones.
# 07:30 [MITO/DATO ÚTIL] «¡Ponle una cuchara en la boca para que no se trague la lengua!» OMS, Epilepsia: nota descriptiva (hasta 10 % de las personas tendrá una convulsión en su vida; ~50 M con epilepsia; hasta 70 % podría vivir sin crisis con tratamiento). CDC, First Aid for Seizures (nada en la boca, no se traga la lengua, de lado, cronometrar; más de 5 min → emergencia). Trinka E, et al. A definition and classification of status epilepticus. Epilepsia 2015;56(10):1515-1523. doi:10.1111/epi.13121 (5 min = tratar como emergencia).
# 12:30 [COMPRADOR] «Son los calores de la edad, ya se le pasarán.» Avis NE, Crawford SL, Greendale G, et al. Duration of menopausal vasomotor symptoms over the menopause transition. JAMA Intern Med 2015;175(4):531-539. doi:10.1001/jamainternmed.2014.8063 (SWAN, 1.449 mujeres con bochornos frecuentes; mediana total 7,4 años; 4,5 años después de la última regla). MacLennan AH, et al. Cochrane 2004;CD002978. doi:10.1002/14651858.CD002978.pub2 (24 ensayos, 3.329 mujeres; terapia hormonal 75 % menos bochornos vs placebo (64-82 %)).
# 19:00 [ALCANCE] «Me siento bien, no tengo nada.» OMS 2024 (informe de progreso VIH, hepatitis e ITS): sífilis nueva en adultos 15-49 de 7,1 M (2020) a 8,0 M (2022); más de 1 millón de ITS curables al día, la mayoría sin síntomas. OPS 22-5-2024: Américas +30 % 2020-2022, 3,37 M casos, 6,5 por 1.000, 42 % de los casos del mundo.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d05', str(pathlib.Path(__file__).with_name('2026-12-05.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def convulsion(av):
    return f"""{S}<div class="wrap">{head(av,'MITO vs REALIDAD')}
<div class="mir">«¡Ponle una cuchara en la boca, que se traga la lengua!»</div>
<h1 class="k">Nadie se traga la lengua.<br><em>La cuchara rompe dientes.</em><br>Lo que salva: ponerlo de lado.</h1>
<div class="src" style="margin-top:22px"><span class="chip">OMS</span><span class="chip">CDC · primeros auxilios</span><span class="chip r">Le puede pasar a cualquiera</span></div>
<div class="est"><h4>Personas que tendrán una convulsión en su vida:</h4>
{row('Hasta','10 de cada 100','10',10,'--red','de 100')}
<div class="cur"><b>En una reunión familiar de 30 personas, hasta 3 tendrán una en su vida.</b> La mayoría pasa sola en menos de 2 minutos.</div></div>
<div class="sh">Si alguien convulsiona frente a ti:</div>
<div class="yn"><div><i>1</i>Acuéstalo de lado y protege su cabeza con algo suave</div><div><i>2</i>Nada en la boca: ni cuchara, ni dedos, ni agua. No lo sujetes</div><div><i>3</i>Mira el reloj: ¿más de 5 minutos o no despierta? Llama al 911</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Quédate a su lado hasta que despierte y háblale con calma.</b> <b class="y">Mándaselo a quien todavía cree lo de la cuchara.</b></p></div>
<div class="foot"><div class="warn"><b>Guía de primeros auxilios</b> (OMS, CDC). Primera convulsión, embarazo, golpe o convulsión en el agua: 911.</div>
<div class="ref">OMS · Epilepsia (nota descriptiva)<br>CDC · First Aid for Seizures<br>Trinka E, et al. Epilepsia 2015<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def bochornos(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Son los calores de la edad, ya se le pasarán.»</div>
<h1 class="k">Los bochornos de la menopausia<br>duran <em>7 años</em> en promedio.<br>No hay que aguantarlos.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>JAMA Intern Med</i> 2015</span><span class="chip">1.449 mujeres, seguidas años</span><span class="chip r">+ Cochrane: 24 ensayos</span></div>
<div class="est"><h4>Si tenía 100 bochornos, en los ensayos le quedaron:</h4>
{row('Con pastilla','sin efecto (placebo)','100',100,'--red','bochornos')}{row('Con terapia','hormonal','25',25,'--grn','bochornos')}
<div class="cur"><b>Es como pasar toda la escuela de tu hija con calores y sudores de noche.</b> Y siguen 4 años y medio después de la última regla.</div></div>
<div class="sh">Si a tu mamá (o a ti) le pasa:</div>
<div class="yn"><div><i>1</i>¿Calores y sudor de noche que la despiertan? Que lo hable con su médico</div><div><i>2</i>Hay opciones con y sin hormonas: se eligen según su salud</div><div><i>3</i>Ropa ligera, cuarto fresco y menos licor y picante en la noche</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">No es «cosa de la edad» que se aguanta: tiene tratamiento.</b> <b class="y">¿Tu mamá lleva años con calores? Mándaselo hoy.</b></p></div>
<div class="foot"><div class="warn"><b>Estudio de seguimiento</b> (EE. UU.) + revisión de ensayos al azar. El tratamiento lo decide el médico: no te automediques.</div>
<div class="ref">Avis NE, et al. JAMA Intern Med<br>2015;175(4):531-539<br>doi:10.1001/jamainternmed.2014.8063<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def sifilis(av):
    return f"""{S}<div class="wrap">{head(av,'DATO QUE SORPRENDE','r')}
<div class="mir">«Me siento bien, no tengo nada.»</div>
<h1 class="k">La sífilis subió <em>30 %</em><br>en las Américas en 2 años.<br>Y muchas veces no da síntomas.</h1>
<div class="src" style="margin-top:22px"><span class="chip">OMS 2024</span><span class="chip">OPS 2024</span><span class="chip r">Adultos de 15 a 49 años</span></div>
<div class="est"><h4>Casos nuevos de sífilis en el mundo, por año:</h4>
{row('Año','2020','7,1',89,'--g2','millones')}{row('Año','2022','8,0',100,'--red','millones')}
<div class="cur"><b>Imagina un estadio con 35.000 personas de tu edad: unas 230 se contagian en un año.</b> Las Américas tienen 42 de cada 100 casos del mundo.</div></div>
<div class="sh">Si tienes vida sexual, cuídate así:</div>
<div class="yn"><div><i>1</i>Condón en cada relación, también la oral</div><div><i>2</i>Pareja nueva: prueba rápida de sífilis y VIH en tu centro de salud</div><div><i>3</i>¿Llaga sin dolor o ronchas en palmas? Consulta: se cura</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">La sífilis se cura si se detecta a tiempo. Hacerte la prueba es cuidarte.</b> <b class="y">Mándaselo a tu amigo que dice «a mí no me pasa».</b></p></div>
<div class="foot"><div class="warn"><b>Estimaciones de la OMS</b> (modelos con datos de cada país). En embarazo, la prueba protege al bebé.</div>
<div class="ref">OMS. Informe de progreso<br>VIH, hepatitis e ITS, 2024<br>OPS, 22-may-2024<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-0730-convulsion-cuchara': convulsion,
    'dr-viera-1230-bochornos-menopausia': bochornos,
    'dr-viera-1900-sifilis-sin-sintomas': sifilis,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-13')
