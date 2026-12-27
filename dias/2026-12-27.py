# 27-dic-2026 · modelo v2 (25-dic): una idea central, dibujo que se entiende sin leer, 1 cifra, 2 acciones.
# 12:30 Clemson L, et al. Cochrane Database Syst Rev 2023;3:CD013258. doi:10.1002/14651858.CD013258.pub2
#       (mayores con más riesgo de caerse: tasa de caídas RaR 0,62; 0,56-0,70; 9 estudios, 1.513 personas; lesiones graves: evidencia escasa)
#       CDC, Facts About Falls: menos de la mitad de los mayores que se caen lo cuenta a su médico; una caída duplica la probabilidad de otra.
# 19:00 NIAAA (NIH), Understanding the Dangers of Alcohol Overdose; posición de lado: Hewett Brumberg EK, et al. Circulation 2024. doi:10.1161/CIR.0000000000001281
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *

S = """<style>
.mir{font:700 34px/1.3 Manrope;color:var(--g2);margin-top:28px}
h1.k{font:800 78px/1.04 Manrope;letter-spacing:-.035em;margin-top:10px}
.sub{font:700 33px/1.3 Manrope;margin-top:22px}.sub b{color:var(--red);font-weight:800}
.viz{margin-top:26px;background:var(--g1);border-radius:20px;padding:24px 30px}
.big{font:800 60px/1.1 Manrope;letter-spacing:-.03em;color:var(--red);margin-top:22px}.big span{font:800 34px/1.25 Manrope;letter-spacing:0;color:var(--navy)}
.foot{margin-top:16px}
.ref{flex:none;white-space:nowrap}
.sh{font:800 31px Manrope;margin-top:24px}
.st{display:grid;gap:14px;margin-top:16px}.st div{display:flex;gap:18px;align-items:center;font:700 31px/1.2 Manrope}
.st i{flex:none;width:48px;height:48px;border-radius:12px;background:var(--navy);color:#fff;font:800 26px Manrope;display:flex;align-items:center;justify-content:center}
.help p{font:700 31px/1.3 Manrope}
</style>"""

def tx(x, y, t, c='#102D50', s=27, a='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Manrope" font-weight="800" font-size="{s}" fill="{c}">{t}</text>'

CASA = f"""<svg viewBox="0 0 900 306" style="width:94%;margin:0 auto;display:block">
<rect x="0" y="0" width="900" height="250" rx="16" fill="#1B3A61"/>
<rect x="0" y="222" width="900" height="28" fill="#8A5A3B"/>
<rect x="28" y="96" width="14" height="126" rx="5" fill="#B98A66"/><rect x="40" y="166" width="190" height="34" rx="10" fill="#fff"/><rect x="46" y="142" width="58" height="28" rx="12" fill="#C9D4E3"/><path d="M110 166h120v34H110z" fill="#7FA3CF"/><rect x="214" y="196" width="12" height="28" fill="#B98A66"/><rect x="44" y="196" width="12" height="28" fill="#B98A66"/>
<path d="M300 224q14 -40 38 -20q16 14 32 4q14 -8 26 4h52v14H300z" fill="#E92724"/>
<circle cx="374" cy="180" r="74" fill="none" stroke="#FFD200" stroke-width="7" stroke-dasharray="14 10"/>
<circle cx="552" cy="96" r="30" fill="#40597B"/><rect x="540" y="122" width="24" height="18" rx="4" fill="#667F9F"/><path d="M526 70l52 54" stroke="#E92724" stroke-width="9" stroke-linecap="round"/>
<circle cx="552" cy="104" r="64" fill="none" stroke="#FFD200" stroke-width="7" stroke-dasharray="14 10"/>
<rect x="654" y="30" width="232" height="192" fill="#EAF1F8"/><rect x="664" y="96" width="46" height="66" rx="8" fill="#fff" stroke="#9FB3CB" stroke-width="4"/><path d="M664 162h88q0 36 -34 40v20h-40v-20q-14 -6 -14 -40z" fill="#fff" stroke="#9FB3CB" stroke-width="4"/>
<path d="M786 126h76" stroke="#E92724" stroke-width="11" stroke-linecap="round" stroke-dasharray="4 20"/>
<circle cx="824" cy="126" r="54" fill="none" stroke="#E92724" stroke-width="7" stroke-dasharray="14 10"/>
{tx(374,294,'Alfombra suelta')}{tx(572,294,'Sin luz')}{tx(780,294,'Baño sin barra')}{tx(130,294,'De la cama…')}
</svg>"""

def caida(av):
    return f"""{S}<div class="wrap">{head(av,'CUIDA A LOS TUYOS')}
<div class="mir">«No les digas a mis hijos que me caí.»</div>
<h1 class="k" style="font-size:74px">Mamá calla sus caídas.<br><em>Pregúntale hoy.</em></h1>
<div class="viz" style="padding:20px 24px 14px">{CASA}</div>
<div class="big">Casi 4 de cada 10 caídas menos <span>al arreglar la casa de mayores con más riesgo.</span></div>
<div class="sh">Hoy, en su casa:</div>
<div class="st"><div><i>1</i>Quita alfombras sueltas y pon luz de la cama al baño</div><div><i>2</i>Si ya se cayó, cuéntaselo a su médico</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">No la regañes. Dile: «Gracias por contarme».</b><br><b class="y">Mándaselo a tus hermanos.</b></p></div>
<div class="foot"><div class="warn">9 estudios, 1.513 personas. Falta saber si también evita lesiones graves. <b>Golpe en la cabeza: que la revisen ese mismo día.</b></div>
<div class="ref">Clemson L, et al. Cochrane 2023<br>doi:10.1002/14651858.CD013258.pub2<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

# Persona acostada de lado, vista desde arriba: cabeza sobre el brazo, rodilla de arriba doblada
LADO = f"""<svg viewBox="0 0 900 292" style="width:88%;margin:0 auto;display:block">
<rect x="20" y="14" width="860" height="264" rx="26" fill="#fff" stroke="#C9D4E3" stroke-width="5"/>
<rect x="44" y="56" width="150" height="180" rx="26" fill="#DCE6F2"/>
<g stroke-linecap="round" stroke-linejoin="round" fill="none">
<path d="M262 160L232 226L150 226" stroke="#D9A47C" stroke-width="30"/>
<path d="M520 132L650 128L800 124" stroke="#33547F" stroke-width="54"/>
<path d="M812 124v34" stroke="#102D50" stroke-width="32"/>
<path d="M270 128L520 134" stroke="#E92724" stroke-width="98"/>
<path d="M520 146L612 222L728 206" stroke="#46699A" stroke-width="52"/>
<path d="M738 206l10 28" stroke="#102D50" stroke-width="32"/>
<path d="M280 122L350 206L250 232" stroke="#C81E1B" stroke-width="34"/><path d="M256 231L226 236" stroke="#D9A47C" stroke-width="28"/>
</g>
<circle cx="164" cy="140" r="54" fill="#D9A47C"/><path d="M110 146a54 54 0 0 1 108 -10q-30 -26 -62 -16q-34 6 -46 26z" fill="#2B2118"/>
<path d="M146 166q8 6 16 0M176 166q8 6 16 0" stroke="#102D50" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M162 184h14" stroke="#102D50" stroke-width="5" stroke-linecap="round"/>
</svg>"""

def borrachera(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Déjalo, que duerma la borrachera.»</div>
<h1 class="k" style="font-size:74px">No lo dejes solo.<br><em>Ponlo de lado.</em></h1>
<div class="viz" style="padding:18px 24px">{LADO}</div>
<div class="sub" style="margin-top:20px">Aunque ya no tome, <b>el alcohol puede seguir subiendo</b> mientras duerme. Y si vomita, puede ahogarse.</div>
<div class="sh" style="color:var(--red);font-size:36px">Llama al 911 con UNA sola señal:</div>
<div class="st" style="grid-template-columns:1fr 1fr;gap:10px 16px;font-size:28px"><div><i style="background:var(--red)">!</i>No logras despertarlo</div><div><i style="background:var(--red)">!</i>Tarda 10 segundos en volver a respirar</div><div><i style="background:var(--red)">!</i>Piel azulada o muy fría</div><div><i style="background:var(--red)">!</i>Convulsiona</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Ni café ni ducha fría: quédate a su lado.</b><br><b class="y">Mándalo al grupo del 31.</b></p></div>
<div class="foot"><div class="warn">De lado solo si respira bien y no se golpeó. <b>Si no respira normal: 911 y masaje en el pecho.</b></div>
<div class="ref">NIAAA (NIH), Alcohol Overdose<br>Hewett Brumberg EK, et al. Circulation 2024<br>doi:10.1161/CIR.0000000000001281<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-mama-calla-sus-caidas': caida,
    'dr-viera-1900-duerma-la-borrachera': borrachera,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-27')
