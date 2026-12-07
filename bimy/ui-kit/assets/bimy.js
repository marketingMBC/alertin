// BIMY UI kit · interacción de referencia (no es código de producto).
(function(){
  const LEVELS=[
    ["Observa","Mira y registra. No avisa a nadie."],
    ["Sugiere","Avisa y propone. No hace nada por su cuenta."],
    ["Actúa con tu aprobación","Prepara la acción y espera el «sí» del jefe de terreno."],
    ["Nunca","Apagado para este dispositivo."]
  ];
  // Selector de autonomía: <div class="seg" data-seg data-level="1..4" [data-readonly]></div><p class="seg-explain"></p>
  document.querySelectorAll("[data-seg]").forEach(seg=>{
    const ro=seg.hasAttribute("data-readonly");
    const explain=seg.nextElementSibling;
    seg.setAttribute("role","radiogroup");
    seg.setAttribute("aria-label","Nivel de autonomía");
    const set=n=>{
      seg.querySelectorAll("button").forEach((b,i)=>{b.classList.toggle("on",i+1===n);b.setAttribute("aria-checked",i+1===n)});
      if(explain&&explain.classList.contains("seg-explain"))explain.textContent=LEVELS[n-1][1];
    };
    LEVELS.forEach(([name],i)=>{
      const b=document.createElement("button");
      b.type="button";b.textContent=name;b.setAttribute("role","radio");
      if(i===2)b.classList.add("lvl3");
      if(i===3)b.classList.add("never");
      if(ro&&(i===1||i===2))b.disabled=true;
      b.addEventListener("click",()=>set(i+1));
      seg.appendChild(b);
    });
    set(+seg.dataset.level||1);
  });
  // Pausar BIMY: cambia todas las apps de la página
  document.querySelectorAll("[data-pause]").forEach(btn=>btn.addEventListener("click",()=>{
    const on=btn.getAttribute("aria-pressed")!=="true";
    document.querySelectorAll("[data-pause]").forEach(b=>{b.setAttribute("aria-pressed",on);b.textContent=on?"Reanudar BIMY":"Pausar BIMY"});
    document.querySelectorAll(".app,.aj").forEach(a=>a.classList.toggle("is-paused",on));
    document.querySelectorAll("[data-status]").forEach(s=>s.textContent=on?"BIMY en pausa · solo observa":"BIMY activo");
  }));
  // Aprobar / Corregir
  document.querySelectorAll("[data-apr]").forEach(card=>{
    const ok=card.querySelector("[data-ok]"),corr=card.querySelector("[data-corr]");
    ok&&ok.addEventListener("click",()=>{card.classList.add("is-done");const p=card.querySelector("[data-pill]");if(p){p.textContent="Aprobado";p.className="chip chip-ok";p.innerHTML="<i></i>Aprobado"}});
    corr&&corr.addEventListener("click",()=>{const f=card.querySelector("[data-fix]");f&&(f.hidden=!f.hidden)});
  });
  // Filtros (catálogo de conectores, conversaciones, bitácora)
  document.querySelectorAll("[data-filter]").forEach(group=>{
    const target=document.querySelector(group.dataset.filter);
    const count=document.querySelector(group.dataset.count||"#_none");
    group.querySelectorAll("button").forEach(b=>b.addEventListener("click",()=>{
      group.querySelectorAll("button").forEach(x=>{x.classList.remove("on");x.setAttribute("aria-pressed","false")});
      b.classList.add("on");b.setAttribute("aria-pressed","true");
      const v=b.dataset.v;let n=0;
      target.querySelectorAll("[data-cats]").forEach(c=>{const show=v==="all"||c.dataset.cats.split(" ").includes(v);c.hidden=!show;if(show)n++});
      if(count)count.textContent=n;
    }));
  });
  // Opciones tipo radio
  document.querySelectorAll("[data-radios]").forEach(g=>g.querySelectorAll(".radio-opt").forEach(o=>o.addEventListener("click",()=>{
    g.querySelectorAll(".radio-opt").forEach(x=>{x.classList.remove("sel");x.setAttribute("aria-checked","false")});
    o.classList.add("sel");o.setAttribute("aria-checked","true");
  })));
  // Conectar: abre el diálogo con el nombre y el tipo de acceso del conector
  const dlg=document.getElementById("dlg-conectar");
  if(dlg){
    document.querySelectorAll("[data-connect]").forEach(b=>b.addEventListener("click",()=>{
      dlg.querySelector("[data-name]").textContent=b.dataset.connect;
      const oauth=b.dataset.auth==="oauth";
      dlg.querySelector("[data-key]").hidden=oauth;
      dlg.querySelector("[data-oauth]").hidden=!oauth;
      dlg.querySelector("[data-result]").hidden=true;
      dlg.showModal();
    }));
    dlg.querySelector("[data-close]").addEventListener("click",()=>dlg.close());
    dlg.querySelector("[data-test]").addEventListener("click",e=>{
      const btn=e.currentTarget;btn.classList.add("is-loading");
      setTimeout(()=>{btn.classList.remove("is-loading");dlg.querySelector("[data-result]").hidden=false},900);
    });
  }
  // Toggles (role=switch); los bloqueados (disabled) no cambian
  document.querySelectorAll(".tg").forEach(t=>t.addEventListener("click",()=>{if(!t.disabled)t.setAttribute("aria-checked",t.getAttribute("aria-checked")!=="true")}));
  // Píldoras de una sola opción (retención)
  document.querySelectorAll("[data-pills]").forEach(g=>g.querySelectorAll("button").forEach(b=>b.addEventListener("click",()=>{
    g.querySelectorAll("button").forEach(x=>{x.classList.remove("on");x.setAttribute("aria-checked","false")});
    b.classList.add("on");b.setAttribute("aria-checked","true");
  })));
  // Alto de la página (lo usa el script de capturas)
  document.documentElement.setAttribute("data-h",document.documentElement.scrollHeight);
  if(document.fonts)document.fonts.ready.then(()=>document.documentElement.setAttribute("data-h",document.documentElement.scrollHeight));
})();
