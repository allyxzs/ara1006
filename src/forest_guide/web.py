"""Trilingual field-notebook page (EN default, PT, ES). No external assets."""
import json

I18N = {
"en": {
 "title":"Forest Guide","kicker":"ARA 1006 · FIELD NOTEBOOK","slogan":"A step-by-step trail for forest decisions.",
 "goal":"Goal","area":"Area (hectares)","soil":"Soil","water":"Water","climate":"Climate",
 "slope":"Slope (%)","canopy":"Canopy cover (%)","native":"Native species only",
 "run":"Walk the trail","demo":"Load demo","trail":"Decision trail","checklist":"Checklist",
 "calendar":"Seasonal calendar","risks":"Risk alerts","recommendations":"Recommendations",
 "score":"Readiness","seedlings":"Seedlings (estimate)","density":"Per hectare","spacing":"Spacing (m)",
 "effort":"Total effort (days)","days":"days","intensity":"intensity",
 "goal_management":"Management","goal_planting":"Planting","goal_pruning":"Pruning","goal_restoration":"Restoration",
 "soil_sandy":"Sandy","soil_loam":"Loam","soil_clay":"Clay","soil_rocky":"Rocky",
 "water_dry":"Dry","water_seasonal":"Seasonal","water_abundant":"Abundant",
 "climate_tropical":"Tropical","climate_temperate":"Temperate","climate_arid":"Arid","climate_montane":"Montane",
 "phase_diagnose":"Diagnose","phase_plan":"Plan","phase_act":"Act","phase_monitor":"Monitor",
 "step_survey_stand":"Survey the stand and map what is already growing",
 "step_soil_test":"Test the soil (texture, pH, organic matter)",
 "step_licensing_check":"Check permits and official rules before cutting or planting",
 "step_species_choice":"Choose species suited to soil, water and climate",
 "step_site_prep":"Prepare the site with minimal soil disturbance",
 "step_plant_in_window":"Plant in the rainy window, in contour lines on slopes",
 "step_water_first_season":"Water and mulch through the first dry season",
 "step_thin_selectively":"Thin selectively, keeping the strongest trees",
 "step_protect_regeneration":"Protect natural regeneration from grazing and fire",
 "step_mark_branches":"Mark branches to remove (dead, crossing, diseased)",
 "step_prune_clean_cuts":"Prune with clean cuts just outside the branch collar",
 "step_treat_wounds_watch":"Watch wounds for fungi and pests after pruning",
 "step_remove_invasives":"Remove invasive species before planting natives",
 "step_monitor_growth":"Monitor survival and growth every season",
 "check_inventory_done":"Tree inventory done","check_permits_checked":"Permits checked",
 "check_tools_ready":"Tools ready","check_safety_gear":"Safety gear on",
 "check_regeneration_mapped":"Regeneration mapped","check_review_date_set":"Review date set",
 "check_soil_result":"Soil result in hand","check_seedlings_reserved":"Seedlings reserved",
 "check_water_source":"Water source confirmed","check_branches_marked":"Branches marked",
 "check_tools_sharp_clean":"Tools sharp and disinfected","check_waste_plan":"Branch waste plan",
 "check_baseline_photos":"Baseline photos taken","check_native_seedlings":"Native seedlings sourced",
 "check_invasives_mapped":"Invasives mapped",
 "risk_erosion_steep":"Steep slope: high erosion risk — work on contour, keep ground cover",
 "risk_erosion_moderate":"Moderate slope: watch erosion after heavy rain",
 "risk_drought_sandy":"Dry sandy soil: seedlings may die without watering and mulch",
 "risk_drought":"Dry site: plan watering for the first seasons",
 "risk_waterlogging_clay":"Clay with abundant water: roots may suffocate — avoid compaction",
 "risk_shallow_roots":"Rocky soil: shallow roots, pick tolerant species",
 "risk_heat_stress":"Arid climate: heat stress — shade young seedlings",
 "risk_exposed_soil":"Little canopy left: exposed soil loses moisture fast",
 "risk_nesting_season":"Check for nesting birds before pruning",
 "risk_routine_watch":"No major flags: keep routine monitoring",
 "level_high":"high","level_medium":"medium","level_low":"low",
 "rec_prefer_native_species":"Prefer native species from local seed sources",
 "rec_mulch_and_shade":"Mulch and shade young seedlings in dry spells",
 "rec_plant_on_contour":"Plant along contour lines to slow runoff",
 "rec_avoid_compaction":"Keep machinery off wet clay to avoid compaction",
 "rec_keep_deadwood":"Keep some deadwood: it shelters wildlife and fungi",
 "rec_never_top_trees":"Never top trees — it invites disease and weak regrowth",
 "rec_photograph_baseline":"Photograph fixed points each season to see progress",
 "season_spring":"Spring","season_summer":"Summer","season_autumn":"Autumn","season_winter":"Winter",
 "action_measure_growth":"Measure growth","action_fire_watch":"Fire watch",
 "action_thin_selectively":"Thin selectively","action_plan_next_year":"Plan next year",
 "action_plant_in_window":"Plant in the window","action_water_first_season":"Water young plants",
 "action_replace_losses":"Replace losses","action_order_seedlings":"Order seedlings",
 "action_inspect_canopy":"Inspect canopy","action_avoid_nesting":"Avoid nesting season",
 "action_prune_clean_cuts":"Prune with clean cuts","action_remove_invasives":"Remove invasives",
 "disclaimer":"Educational guidance only. It does not replace a licensed forester, official agencies or environmental licensing.",
 "error":"Could not build the trail. Check the values and try again.",
 "footer":"Local and private: runs only on 127.0.0.1:10060, no data leaves this machine."
},
"pt": {
 "title":"Guia de Florestas","kicker":"ARA 1006 · CADERNO DE CAMPO","slogan":"Uma trilha passo a passo para decisões sobre florestas.",
 "goal":"Objetivo","area":"Área (hectares)","soil":"Solo","water":"Água","climate":"Clima",
 "slope":"Declividade (%)","canopy":"Cobertura de copa (%)","native":"Somente espécies nativas",
 "run":"Percorrer a trilha","demo":"Carregar demonstração","trail":"Trilha de decisão","checklist":"Lista de conferência",
 "calendar":"Calendário sazonal","risks":"Alertas de risco","recommendations":"Recomendações",
 "score":"Prontidão","seedlings":"Mudas (estimativa)","density":"Por hectare","spacing":"Espaçamento (m)",
 "effort":"Esforço total (dias)","days":"dias","intensity":"intensidade",
 "goal_management":"Manejo","goal_planting":"Plantio","goal_pruning":"Poda","goal_restoration":"Restauração",
 "soil_sandy":"Arenoso","soil_loam":"Franco","soil_clay":"Argiloso","soil_rocky":"Pedregoso",
 "water_dry":"Seco","water_seasonal":"Sazonal","water_abundant":"Abundante",
 "climate_tropical":"Tropical","climate_temperate":"Temperado","climate_arid":"Árido","climate_montane":"Montano",
 "phase_diagnose":"Diagnosticar","phase_plan":"Planejar","phase_act":"Agir","phase_monitor":"Monitorar",
 "step_survey_stand":"Levante a área e mapeie o que já está crescendo",
 "step_soil_test":"Analise o solo (textura, pH, matéria orgânica)",
 "step_licensing_check":"Confira licenças e regras oficiais antes de cortar ou plantar",
 "step_species_choice":"Escolha espécies adequadas ao solo, à água e ao clima",
 "step_site_prep":"Prepare a área com o mínimo de revolvimento do solo",
 "step_plant_in_window":"Plante na janela chuvosa, em curvas de nível nas encostas",
 "step_water_first_season":"Regue e cubra com palhada na primeira estação seca",
 "step_thin_selectively":"Desbaste seletivamente, mantendo as árvores mais fortes",
 "step_protect_regeneration":"Proteja a regeneração natural de pastejo e fogo",
 "step_mark_branches":"Marque os galhos a remover (mortos, cruzados, doentes)",
 "step_prune_clean_cuts":"Pode com cortes limpos logo fora do colar do galho",
 "step_treat_wounds_watch":"Observe as feridas quanto a fungos e pragas após a poda",
 "step_remove_invasives":"Remova espécies invasoras antes de plantar nativas",
 "step_monitor_growth":"Monitore sobrevivência e crescimento a cada estação",
 "check_inventory_done":"Inventário das árvores feito","check_permits_checked":"Licenças conferidas",
 "check_tools_ready":"Ferramentas prontas","check_safety_gear":"Equipamento de segurança posto",
 "check_regeneration_mapped":"Regeneração mapeada","check_review_date_set":"Data de revisão marcada",
 "check_soil_result":"Resultado do solo em mãos","check_seedlings_reserved":"Mudas reservadas",
 "check_water_source":"Fonte de água confirmada","check_branches_marked":"Galhos marcados",
 "check_tools_sharp_clean":"Ferramentas afiadas e desinfetadas","check_waste_plan":"Destino dos galhos definido",
 "check_baseline_photos":"Fotos de referência tiradas","check_native_seedlings":"Mudas nativas garantidas",
 "check_invasives_mapped":"Invasoras mapeadas",
 "risk_erosion_steep":"Encosta íngreme: alto risco de erosão — trabalhe em curvas de nível e mantenha cobertura",
 "risk_erosion_moderate":"Declividade moderada: observe erosão após chuvas fortes",
 "risk_drought_sandy":"Solo arenoso e seco: mudas podem morrer sem rega e palhada",
 "risk_drought":"Local seco: planeje rega nas primeiras estações",
 "risk_waterlogging_clay":"Argila com água abundante: raízes podem sufocar — evite compactação",
 "risk_shallow_roots":"Solo pedregoso: raízes rasas, escolha espécies tolerantes",
 "risk_heat_stress":"Clima árido: estresse por calor — sombreie as mudas jovens",
 "risk_exposed_soil":"Pouca copa restante: solo exposto perde umidade rápido",
 "risk_nesting_season":"Verifique ninhos de aves antes de podar",
 "risk_routine_watch":"Sem alertas maiores: mantenha o monitoramento de rotina",
 "level_high":"alto","level_medium":"médio","level_low":"baixo",
 "rec_prefer_native_species":"Prefira espécies nativas de sementes locais",
 "rec_mulch_and_shade":"Cubra com palhada e sombreie mudas jovens na seca",
 "rec_plant_on_contour":"Plante em curvas de nível para frear o escoamento",
 "rec_avoid_compaction":"Mantenha máquinas fora da argila molhada para não compactar",
 "rec_keep_deadwood":"Mantenha alguma madeira morta: abriga fauna e fungos",
 "rec_never_top_trees":"Nunca faça poda de topo — convida doenças e rebrota fraca",
 "rec_photograph_baseline":"Fotografe pontos fixos a cada estação para ver o progresso",
 "season_spring":"Primavera","season_summer":"Verão","season_autumn":"Outono","season_winter":"Inverno",
 "action_measure_growth":"Medir crescimento","action_fire_watch":"Vigia de fogo",
 "action_thin_selectively":"Desbaste seletivo","action_plan_next_year":"Planejar o próximo ano",
 "action_plant_in_window":"Plantar na janela","action_water_first_season":"Regar plantas jovens",
 "action_replace_losses":"Repor perdas","action_order_seedlings":"Encomendar mudas",
 "action_inspect_canopy":"Inspecionar a copa","action_avoid_nesting":"Evitar época de ninhos",
 "action_prune_clean_cuts":"Podar com cortes limpos","action_remove_invasives":"Remover invasoras",
 "disclaimer":"Orientação apenas educacional. Não substitui engenheiro florestal, órgãos oficiais ou licenciamento ambiental.",
 "error":"Não foi possível montar a trilha. Confira os valores e tente de novo.",
 "footer":"Local e privado: roda só em 127.0.0.1:10060, nenhum dado sai desta máquina."
},
"es": {
 "title":"Guía de Bosques","kicker":"ARA 1006 · CUADERNO DE CAMPO","slogan":"Un sendero paso a paso para decisiones sobre bosques.",
 "goal":"Objetivo","area":"Área (hectáreas)","soil":"Suelo","water":"Agua","climate":"Clima",
 "slope":"Pendiente (%)","canopy":"Cobertura de copa (%)","native":"Solo especies nativas",
 "run":"Recorrer el sendero","demo":"Cargar demostración","trail":"Sendero de decisión","checklist":"Lista de verificación",
 "calendar":"Calendario estacional","risks":"Alertas de riesgo","recommendations":"Recomendaciones",
 "score":"Preparación","seedlings":"Plantones (estimación)","density":"Por hectárea","spacing":"Espaciamiento (m)",
 "effort":"Esfuerzo total (días)","days":"días","intensity":"intensidad",
 "goal_management":"Manejo","goal_planting":"Plantación","goal_pruning":"Poda","goal_restoration":"Restauración",
 "soil_sandy":"Arenoso","soil_loam":"Franco","soil_clay":"Arcilloso","soil_rocky":"Pedregoso",
 "water_dry":"Seco","water_seasonal":"Estacional","water_abundant":"Abundante",
 "climate_tropical":"Tropical","climate_temperate":"Templado","climate_arid":"Árido","climate_montane":"Montano",
 "phase_diagnose":"Diagnosticar","phase_plan":"Planificar","phase_act":"Actuar","phase_monitor":"Monitorear",
 "step_survey_stand":"Recorre el área y mapea lo que ya está creciendo",
 "step_soil_test":"Analiza el suelo (textura, pH, materia orgánica)",
 "step_licensing_check":"Verifica permisos y normas oficiales antes de cortar o plantar",
 "step_species_choice":"Elige especies adecuadas al suelo, el agua y el clima",
 "step_site_prep":"Prepara el sitio con mínima alteración del suelo",
 "step_plant_in_window":"Planta en la ventana lluviosa, en curvas de nivel en laderas",
 "step_water_first_season":"Riega y cubre con mantillo en la primera estación seca",
 "step_thin_selectively":"Aclara selectivamente, conservando los árboles más fuertes",
 "step_protect_regeneration":"Protege la regeneración natural del pastoreo y el fuego",
 "step_mark_branches":"Marca las ramas a retirar (muertas, cruzadas, enfermas)",
 "step_prune_clean_cuts":"Poda con cortes limpios justo fuera del collar de la rama",
 "step_treat_wounds_watch":"Vigila las heridas por hongos y plagas tras la poda",
 "step_remove_invasives":"Retira especies invasoras antes de plantar nativas",
 "step_monitor_growth":"Monitorea supervivencia y crecimiento cada estación",
 "check_inventory_done":"Inventario de árboles hecho","check_permits_checked":"Permisos verificados",
 "check_tools_ready":"Herramientas listas","check_safety_gear":"Equipo de seguridad puesto",
 "check_regeneration_mapped":"Regeneración mapeada","check_review_date_set":"Fecha de revisión fijada",
 "check_soil_result":"Resultado del suelo en mano","check_seedlings_reserved":"Plantones reservados",
 "check_water_source":"Fuente de agua confirmada","check_branches_marked":"Ramas marcadas",
 "check_tools_sharp_clean":"Herramientas afiladas y desinfectadas","check_waste_plan":"Destino de ramas definido",
 "check_baseline_photos":"Fotos de referencia tomadas","check_native_seedlings":"Plantones nativos asegurados",
 "check_invasives_mapped":"Invasoras mapeadas",
 "risk_erosion_steep":"Ladera empinada: alto riesgo de erosión — trabaja en curvas de nivel y mantén cobertura",
 "risk_erosion_moderate":"Pendiente moderada: vigila la erosión tras lluvias fuertes",
 "risk_drought_sandy":"Suelo arenoso y seco: los plantones pueden morir sin riego y mantillo",
 "risk_drought":"Sitio seco: planifica riego en las primeras estaciones",
 "risk_waterlogging_clay":"Arcilla con agua abundante: las raíces pueden asfixiarse — evita compactación",
 "risk_shallow_roots":"Suelo pedregoso: raíces superficiales, elige especies tolerantes",
 "risk_heat_stress":"Clima árido: estrés por calor — da sombra a los plantones jóvenes",
 "risk_exposed_soil":"Poca copa restante: el suelo expuesto pierde humedad rápido",
 "risk_nesting_season":"Busca nidos de aves antes de podar",
 "risk_routine_watch":"Sin alertas mayores: mantén el monitoreo de rutina",
 "level_high":"alto","level_medium":"medio","level_low":"bajo",
 "rec_prefer_native_species":"Prefiere especies nativas de semillas locales",
 "rec_mulch_and_shade":"Cubre con mantillo y da sombra a plantones jóvenes en sequía",
 "rec_plant_on_contour":"Planta en curvas de nivel para frenar la escorrentía",
 "rec_avoid_compaction":"Mantén maquinaria fuera de la arcilla mojada para no compactar",
 "rec_keep_deadwood":"Conserva algo de madera muerta: alberga fauna y hongos",
 "rec_never_top_trees":"Nunca despuntes árboles — invita enfermedades y rebrote débil",
 "rec_photograph_baseline":"Fotografía puntos fijos cada estación para ver el progreso",
 "season_spring":"Primavera","season_summer":"Verano","season_autumn":"Otoño","season_winter":"Invierno",
 "action_measure_growth":"Medir crecimiento","action_fire_watch":"Vigilancia de fuego",
 "action_thin_selectively":"Aclareo selectivo","action_plan_next_year":"Planificar el próximo año",
 "action_plant_in_window":"Plantar en la ventana","action_water_first_season":"Regar plantas jóvenes",
 "action_replace_losses":"Reponer pérdidas","action_order_seedlings":"Encargar plantones",
 "action_inspect_canopy":"Inspeccionar la copa","action_avoid_nesting":"Evitar época de nidos",
 "action_prune_clean_cuts":"Podar con cortes limpios","action_remove_invasives":"Retirar invasoras",
 "disclaimer":"Orientación solo educativa. No reemplaza a un ingeniero forestal, organismos oficiales ni licencias ambientales.",
 "error":"No se pudo armar el sendero. Revisa los valores e inténtalo de nuevo.",
 "footer":"Local y privado: corre solo en 127.0.0.1:10060, ningún dato sale de esta máquina."
}}

PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Forest Guide · ara1006</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:Georgia,'Times New Roman',serif;color:#f2e8d5;
background:radial-gradient(900px 500px at 85% -10%,#2c3d22 0,transparent 60%),#10150e;min-height:100vh}
.wrap{max-width:1120px;margin:0 auto;padding:28px 18px 48px}
header{display:flex;flex-wrap:wrap;gap:16px;align-items:flex-start;justify-content:space-between}
.kicker{letter-spacing:.22em;font-size:12px;color:#a8c686;font-family:ui-monospace,monospace}
h1{font-size:clamp(34px,6vw,58px);margin:6px 0 4px;line-height:1.02}
.slogan{color:#cfe0b8;font-size:18px;margin:0}
.langs{display:flex;gap:6px;flex-wrap:wrap}
.langs button{background:#1b2416;color:#cfe0b8;border:1px solid #3d4a33;border-radius:999px;
padding:8px 16px;cursor:pointer;font:inherit}
.langs button.on{background:#8fbc6a;color:#14200f;font-weight:bold;border-color:#8fbc6a}
.grid{display:grid;grid-template-columns:minmax(280px,380px) 1fr;gap:18px;margin-top:24px}
@media(max-width:820px){.grid{grid-template-columns:1fr}}
.card{background:linear-gradient(160deg,rgba(242,232,213,.06),rgba(143,188,106,.05));
border:1px solid #33402a;border-radius:20px;padding:20px;backdrop-filter:blur(6px)}
.card h2{margin:0 0 14px;font-size:20px;color:#e8dcbf}
label{display:block;font-size:13px;color:#a8c686;margin:12px 0 5px;font-family:ui-monospace,monospace}
select,input[type=number]{width:100%;background:#141c10;color:#f2e8d5;border:1px solid #3d4a33;
border-radius:12px;padding:10px 12px;font:inherit}
.row{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.check{display:flex;gap:10px;align-items:center;margin-top:16px;color:#e8dcbf}
.actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
.actions button{border-radius:999px;padding:12px 20px;font:inherit;cursor:pointer;border:1px solid #3d4a33}
#run{background:#8fbc6a;color:#14200f;font-weight:bold;border-color:#8fbc6a}
#demo{background:transparent;color:#cfe0b8}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:12px;margin-bottom:18px}
.stat{background:#16200f;border:1px solid #33402a;border-radius:16px;padding:14px}
.stat b{display:block;font-size:34px;color:#a8c686;line-height:1}
.stat span{font-size:12px;color:#c9bfa5;font-family:ui-monospace,monospace}
.trail{list-style:none;margin:0;padding:0;position:relative}
.trail:before{content:"";position:absolute;left:17px;top:8px;bottom:8px;width:2px;
background:repeating-linear-gradient(#8fbc6a 0 6px,transparent 6px 12px)}
.trail li{display:flex;gap:14px;padding:10px 0;align-items:flex-start}
.dot{flex:0 0 36px;height:36px;border-radius:50%;background:#223018;border:2px solid #8fbc6a;
display:grid;place-items:center;font-family:ui-monospace,monospace;color:#e8dcbf;z-index:1}
.trail p{margin:2px 0;color:#e8dcbf}.trail small{color:#9db38a;font-family:ui-monospace,monospace}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;margin-top:18px}
ul.plain{margin:0;padding-left:18px;color:#e8dcbf;line-height:1.55}
.pill{display:inline-block;border-radius:999px;padding:2px 10px;font-size:12px;
font-family:ui-monospace,monospace;margin-left:8px;background:#3a2c14;color:#e8c98a}
.pill.high{background:#4a1f16;color:#f0b49a}.pill.low{background:#223018;color:#a8c686}
.cal{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:10px}
.cal div{background:#16200f;border:1px solid #33402a;border-radius:14px;padding:12px}
.cal b{color:#a8c686;display:block}.cal .bar{height:8px;border-radius:99px;background:#223018;margin-top:8px}
.cal .bar i{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,#5d8a4a,#a8c686)}
.note{color:#c9bfa5;font-size:14px;line-height:1.5;margin-top:18px}
footer{color:#7d8f6d;font-size:13px;margin-top:26px;font-family:ui-monospace,monospace}
</style></head><body><div class="wrap">
<header><div><div class="kicker" data-i18n="kicker"></div><h1 data-i18n="title"></h1>
<p class="slogan" data-i18n="slogan"></p></div>
<nav class="langs" aria-label="Language">
<button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button>
</nav></header>
<div class="grid">
<section class="card"><h2 data-i18n="goal"></h2>
<label data-i18n="goal"></label><select id="goal">
<option value="management"></option><option value="planting"></option>
<option value="pruning"></option><option value="restoration" selected></option></select>
<label data-i18n="area"></label><input id="area" type="number" step="0.1" min="0.01" value="2.4">
<div class="row"><div><label data-i18n="soil"></label><select id="soil">
<option value="sandy"></option><option value="loam" selected></option>
<option value="clay"></option><option value="rocky"></option></select></div>
<div><label data-i18n="water"></label><select id="water">
<option value="dry"></option><option value="seasonal" selected></option>
<option value="abundant"></option></select></div></div>
<label data-i18n="climate"></label><select id="climate">
<option value="tropical" selected></option><option value="temperate"></option>
<option value="arid"></option><option value="montane"></option></select>
<div class="row"><div><label data-i18n="slope"></label>
<input id="slope" type="number" min="0" max="100" value="12"></div>
<div><label data-i18n="canopy"></label>
<input id="canopy" type="number" min="0" max="100" value="35"></div></div>
<label class="check"><input id="native" type="checkbox" checked>
<span data-i18n="native"></span></label>
<div class="actions"><button id="run" data-i18n="run"></button>
<button id="demo" data-i18n="demo"></button></div>
<p class="note" data-i18n="disclaimer"></p></section>
<main>
<div class="stats" id="stats"></div>
<section class="card"><h2 data-i18n="trail"></h2><ol class="trail" id="trail"></ol></section>
<div class="cols">
<section class="card"><h2 data-i18n="checklist"></h2><ul class="plain" id="checklist"></ul></section>
<section class="card"><h2 data-i18n="risks"></h2><ul class="plain" id="risks"></ul></section>
<section class="card"><h2 data-i18n="recommendations"></h2><ul class="plain" id="recs"></ul></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="calendar"></h2>
<div class="cal" id="calendar"></div></section>
</main></div>
<footer data-i18n="footer"></footer></div>
<script>
const I18N = __I18N__;
let lang = localStorage.getItem("ara1006-lang") || "en";
if(!I18N[lang]) lang = "en";
let last = null;
const t = k => (I18N[lang][k] || k);
const $ = id => document.getElementById(id);
function applyLang(){
  document.documentElement.lang = lang === "pt" ? "pt-BR" : lang;
  document.title = t("title") + " · ara1006";
  document.querySelectorAll("[data-i18n]").forEach(e => e.textContent = t(e.dataset.i18n));
  document.querySelectorAll(".langs button").forEach(b =>
    b.classList.toggle("on", b.dataset.lang === lang));
  for(const id of ["goal","soil","water","climate"])
    [...$(id).options].forEach(o => o.textContent = t(id + "_" + o.value));
  if(last) render(last);
}
function render(r){
  last = r;
  $("stats").innerHTML = [
    [r.readiness_score + "/100", t("score")],
    [r.seedlings_estimate, t("seedlings")],
    [r.density_per_ha, t("density")],
    [r.spacing_m.row + "×" + r.spacing_m.plant, t("spacing")],
    [r.total_effort_days, t("effort")]
  ].map(([v,l]) => `<div class="stat"><b>${v}</b><span>${l}</span></div>`).join("");
  $("trail").innerHTML = r.trail.map(s =>
    `<li><div class="dot">${s.order}</div><div><p>${t("step_"+s.id)}</p>
     <small>${t("phase_"+s.phase)} · ${s.effort_days} ${t("days")}</small></div></li>`).join("");
  $("checklist").innerHTML = r.checklist.map(c => `<li>${t("check_"+c)}</li>`).join("");
  $("risks").innerHTML = r.risks.map(x =>
    `<li>${t("risk_"+x.id)}<span class="pill ${x.level}">${t("level_"+x.level)}</span></li>`).join("");
  $("recs").innerHTML = r.recommendations.map(x => `<li>${t("rec_"+x)}</li>`).join("");
  $("calendar").innerHTML = r.seasonal_calendar.map(c =>
    `<div><b>${t("season_"+c.season)}</b>${t("action_"+c.action)}
     <div class="bar"><i style="width:${c.intensity*20}%"></i></div>
     <small>${t("intensity")} ${c.intensity}/5</small></div>`).join("");
}
async function run(){
  const body = {goal:$("goal").value, area_ha:+$("area").value, soil:$("soil").value,
    water:$("water").value, climate:$("climate").value, slope_pct:+$("slope").value,
    canopy_pct:+$("canopy").value, native_only:$("native").checked};
  try{
    const res = await fetch("/api/guide",{method:"POST",
      headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});
    if(!res.ok) throw new Error();
    render(await res.json());
  }catch(e){ alert(t("error")); }
}
document.querySelectorAll(".langs button").forEach(b => b.onclick = () => {
  lang = b.dataset.lang; localStorage.setItem("ara1006-lang", lang); applyLang();
});
$("run").onclick = run;
$("demo").onclick = async () => { const d = await (await fetch("/api/demo")).json(); render(d.result); };
applyLang(); run();
</script></body></html>
"""

def page_html():
    return PAGE.replace("__I18N__", json.dumps(I18N, ensure_ascii=False))
