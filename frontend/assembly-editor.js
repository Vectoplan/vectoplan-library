// The editor is Library-owned. The host supplies only the active CAD model and the App bridge.
(() => {
  const {roles,key,gamma}=VPAssemblies;
  const kinds={cover:"Belag",cement_screed:"Zementestrich",calcium_sulphate_screed:"Calciumsulfatestrich",
    impact:"Trittschalldämmung",insulation:"Dämmung",fill:"Ausgleich",core:"Rohbau"};
  const properties=[["mm","Dicke","mm"],["density_kg_m3","Rohdichte","kg/m³"],["thermal_conductivity_w_mk","λ","W/(m·K)"],
    ["weight_kn_m3","Wichte","kN/m³"],["dynamic_stiffness_mn_m3","s′","MN/m³"]];
  const fmt=n=>n.toLocaleString("de-DE",{maximumFractionDigits:3});
  const el=(tag,cls="",value="")=>{
    const n=document.createElement(tag);n.className=cls;n.textContent=value;return n;
  };
  function button(label,fn,cls=""){
    const b=el("button",cls,label);b.type="button";b.onclick=fn;return b;
  }
  function select(label,values,value,change){
    const s=el("select");s.setAttribute("aria-label",label);
    for(const [id,title] of values)s.add(new Option(title,id));
    s.value=value;s.onchange=()=>change(s.value);return s;
  }
  function field(label,control){
    const n=el("label","va-field",label);n.append(control);return n;
  }
  function input(label,value,onInput,numeric=false,limit=72){
    const n=el("input");n.setAttribute("aria-label",label);
    if(numeric){n.type="number";n.step="any";n.min="0";n.placeholder="–";}else n.maxLength=limit;
    n.value=value??"";
    n.oninput=()=>onInput(numeric?(Number.isFinite(n.valueAsNumber)?n.valueAsNumber:null):n.value);
    return n;
  }
  function groups(elements,ref){
    const map=new Map();
    for(const e of elements){
      const t=e.assemblyType;
      if(!t)continue;
      const id=JSON.parse(e.id)[0];
      if(ref&&id!==ref)continue;
      const k=key(t);
      if(!map.has(k))map.set(k,{t,refs:new Set(),current:new Map(),members:[],count:0,local:0});
      const g=map.get(k);
      if(e.assemblyLocal){g.local++;continue;}
      g.members.push(e);
      g.refs.add(id);g.count++;
      const a=e.assembly;
      g.current.set(a?a.id+":"+a.version:"",a);
    }
    return [...map.values()].sort((a,b)=>Object.keys(roles).indexOf(a.t.role)-Object.keys(roles).indexOf(b.t.role));
  }
  async function open({host,command}){
    const model=host.revision();
    if(!model)throw Error("CAD-Abgleich abwarten.");
    const elements=host.geometry().filter(e=>e.assemblyType);
    if(!elements.length)throw Error("Keine automatisch geplanten Wände oder Decken im CAD-Modell.");
    const buildings=[...new Set(elements.map(e=>JSON.parse(e.id)[0]))];
    const {items,thermal,acoustic,design,edit}=await command("assemblylist",{});
    const materials=new Map(thermal.materials.map(m=>[m.id,m]));
    const insulations=new Map(acoustic.floorInsulation.map(m=>[m.id,m]));
    const systems=new Map(acoustic.systems.map(m=>[m.id,m]));
    const dialog=el("dialog","va-editor");
    dialog.setAttribute("aria-label","Bauteilaufbauten");
    const header=el("header"),brand=el("div"),main=el("div","va-main"),side=el("aside"),body=el("div","va-body"),
      footer=el("footer"),notice=el("div","va-notice"),buttons=el("div","va-buttons");
    notice.setAttribute("role","status");
    let singleId="",ref="",list=groups(elements,ref),group,draft,dirty=false,saving=false,preview,save,apply,unlink;
    const discard=()=>!saving&&(!dirty||confirm("Ungespeicherte Eingaben verwerfen?"));
    const close=()=>{if(discard())dialog.close();};
    const quit=button("×",close,"va-close");quit.setAttribute("aria-label","Editor schließen");
    brand.append(el("small","","VECTOPLAN LIBRARY   /   CAD "+model.split("|")[0]),el("h2","","Bauteilaufbauten"));
    header.append(brand,quit);main.append(side,body);footer.append(notice,buttons);
    dialog.append(header,main,footer);
    dialog.oncancel=e=>{e.preventDefault();close();};
    const finished=new Promise(resolve=>dialog.onclose=()=>{dialog.remove();resolve();});
    function status(message,error=false){
      notice.textContent=message;notice.classList.toggle("va-error",error);
    }
    function choose(g,requested){
      if(group!==g)singleId="";
      group=g;
      const t=g.t,active=g.current.size===1?[...g.current.values()][0]:null;
      const selected=requested===undefined?items.find(a=>a.id===active?.id):requested;
      const label=roles[t.role]+" · "+fmt(t.width)+" mm";
      draft=selected?structuredClone(selected):{...t,name:label,system:"",source:"",
        layers:[...(t.finishMm?[{name:"",role:"cover",mm:t.finishMm,material:""}]:[]),
          {name:acoustic.families[t.family]?.name||t.family,mm:t.width,role:"core",material:""}]};
      dirty=false;status(edit?"":"Lesezugriff");render();
    }
    function sidebar(){
      side.replaceChildren();
      if(buildings.length>1){
        const scope=select("Geltungsbereich",[["","Alle Gebäude"],...buildings.map((b,i)=>[b,"Gebäude "+(i+1)])],ref,v=>{
          if(!discard()){scope.value=ref;return;}
          ref=v;list=groups(elements,ref);choose(list.find(g=>key(g.t)===key(group.t))||list[0]);
        });
        side.append(scope);
      }
      side.append(el("h3","","Bauteiltypen aus CAD"));
      for(const g of list){
        const t=g.t,n=button("",()=>{if(g!==group&&discard())choose(g);});
        n.setAttribute("aria-pressed",String(g===group));
        const active=g.current.size===1?[...g.current.values()][0]:null;
        n.append(el("strong","",roles[t.role]),el("span","",fmt(t.width)+(t.finishMm?" + "+fmt(t.finishMm):"")+" mm · "+g.count+"×"),
          el("small",active?"va-assigned":"",active?"● V"+active.version+" · "+active.name:g.current.size>1?"Verschiedene Zuordnungen":"Keine Zuordnung"));
        side.append(n);
      }
    }
    function change(rebuild=false){
      dirty=true;status("Ungespeicherte Änderungen");
      if(rebuild)render();else update();
    }
    async function run(fn){
      if(saving||!edit)return;
      saving=true;dialog.setAttribute("aria-busy","true");main.inert=footer.inert=true;
      try{await fn();}catch(e){status(e.message,true);}
      finally{saving=false;main.inert=footer.inert=false;dialog.removeAttribute("aria-busy");}
    }
    function persist(){
      return run(async()=>{
        status("Speichert in der Library …");
        const {item}=await command("assemblysave",draft);
        const i=items.findIndex(v=>v.id===item.id);
        if(i>=0)items.splice(i,1);
        items.unshift(item);choose(group,item);status("V"+item.version+" gespeichert. CAD unverändert.");
      });
    }
    function assign(a){
      return run(async()=>{
        if(dirty||(!a&&!group.current.size))return;
        if(!singleId&&group.current.size>1&&!confirm("Verschiedene Zuordnungen in "+group.refs.size+" Gebäuden gemeinsam ändern?"))return;
        status("Überträgt in CAD …");
        await host.applyAssembly(model,group.t,singleId?[JSON.parse(singleId)[0]]:[...group.refs],a,singleId||null);
        dialog.close();
      });
    }
    function update(){
      const rows=draft.layers,t=group.t,core=rows.filter(l=>l.role==="core"),finish=rows.filter(l=>l.role!=="core");
      const sum=ls=>ls.reduce((s,l)=>s+(l.mm||0),0),valid=rows.every(l=>l.mm>0);
      const fit=valid&&Math.abs(sum(core)-t.width)<=.01&&Math.abs(sum(finish)-t.finishMm)<=.01;
      preview.replaceChildren();
      const section=el("div","va-section"),info=el("div","va-stats");
      for(const [i,l] of rows.entries()){
        const block=el("span","va-"+l.role);
        block.style.flexGrow=String(Math.max(.01,l.mm||0));
        block.title=(i+1)+" · "+(l.name||kinds[l.role])+" · "+fmt(l.mm||0)+" mm";
        if(l.mm>sum(rows)*.08)block.textContent=fmt(l.mm);
        section.append(block);
      }
      const stat=(label,value,error)=>{const tile=el("div",error?"va-error":"");tile.append(el("small","",label),el("strong","",value));info.append(tile);};
      stat("Rohbau",fmt(sum(core))+" / "+fmt(t.width)+" mm",Math.abs(sum(core)-t.width)>.01);
      if(t.finishMm)stat("Bodenaufbau",fmt(sum(finish))+" / "+fmt(t.finishMm)+" mm",Math.abs(sum(finish)-t.finishMm)>.01);
      const r=valid&&rows.every(l=>l.thermal_conductivity_w_mk>0)?rows.reduce((s,l)=>s+l.mm/1000/l.thermal_conductivity_w_mk,0):null;
      const g=valid&&core.every(l=>l.weight_kn_m3>0)&&finish.every(l=>gamma(l)>0)?rows.reduce((s,l)=>s+l.mm/1000*gamma(l),0):null;
      stat("Widerstand der Schichten",r?fmt(r)+" m²K/W":"λ offen");
      stat("Eigenlast der Schichten",g?fmt(g)+" kN/m²":"Wichte offen");
      const product=systems.get(draft.system);
      if(product)stat("Direktschall · Rw",(product.rw_db==null?"offen":fmt(product.rw_db)+" dB"));
      else if(draft.rw>0)stat("Direktschall · Rw",fmt(draft.rw)+" dB");
      preview.append(section,info);
      if(finish.length){
        const missing=[];
        if(finish.some(l=>!l.thermal_conductivity_w_mk))missing.push("Wärmeleitfähigkeit");
        if(finish.some(l=>!gamma(l)))missing.push("Schichtgewicht");
        const start=finish.findIndex(l=>l.role!=="cover"),s=finish[start],d=finish[start+1];
        const mass=s?.mm*s?.density_kg_m3/1000,stiff=d?.dynamic_stiffness_mn_m3;
        if(draft.impactDelta!=null)stat("ΔLw · Projekt",fmt(draft.impactDelta)+" dB");
        else if(valid&&(draft.floating||finish.length===2)&&s?.role.endsWith("_screed")&&d?.role==="impact"&&
           finish.slice(start+2).every(l=>["insulation","fill"].includes(l.role))&&
           mass>=60&&mass<=160&&stiff>=6&&stiff<=50){
          const delta=13*Math.log10(mass)-14.2*Math.log10(stiff)+20.8;
          stat("ΔLw · Prognose",fmt(Math.round(delta*10)/10)+" dB");
          stat("Estrichmasse",fmt(mass)+" kg/m²");
        }else missing.push("Trittschallverbesserung");
        if(missing.length)preview.append(el("small","va-gap","Bodenaufbau offen · "+missing.join(" · ")));
      }
      if(!fit)preview.append(el("small","va-error","Schichtdicken an die CAD-Maße anpassen."));
      const affected=group.members.filter(e=>!singleId||e.id===singleId);
      const bound=affected.length>0&&affected.every(e=>e.assembly?.id===draft.id&&e.assembly?.version===draft.version);
      if(product){
        const changed=affected.filter(e=>e.assembly?.system!==draft.system||
          (draft.productRevision&&e.assembly?.productRevision!==draft.productRevision));
        const detail=el("small","va-gap");
        const names=[...new Set(changed.map(e=>e.assembly?.name||"ohne Aufbau"))];
        if(changed.length)detail.append(el("div","",changed.length+" Wandzuordnung(en) · "+
          names.slice(0,3).join(", ")+(names.length>3?" …":"")+" → "+product.name));
        const flags=["Statik · "+(product.nonBearing?"nichttragend":design?.masonry?.[product.id]?"Druckwerte hinterlegt":"offen"),
          "Energie · "+(core[0]?.thermal_conductivity_w_mk?"λ hinterlegt":"λ offen"),
          "Schall · "+(product.rw_db==null?"Direktwert fehlt":"Anschlüsse gesondert prüfen"),
          "LV · nach dem Speichern Mengen und Preisstand vergleichen"];
        detail.append(el("div","",flags.join(" | ")));
        if(!dirty&&draft.productRevision)detail.append(el("div","","Produktstand "+draft.productRevision));
        if(product.edition)detail.append(el("div","","Beleg "+product.edition));
        preview.append(detail);
      }
      save.disabled=!fit||!dirty||!edit||!draft.name.trim();
      apply.disabled=!edit||dirty||!draft.id||!group.count||bound;
      unlink.disabled=dirty||!edit||!affected.some(e=>e.assembly);
    }

    function render(){
      const top=body.scrollTop;
      sidebar();body.replaceChildren();buttons.replaceChildren();
      const t=group.t,rows=draft.layers,product=systems.get(draft.system);
      const title=el("div","va-title");
      title.append(el("h3","",roles[t.role]),el("span","",[
        acoustic.families[t.family]?.name||t.family,t.bearing==null?"":t.bearing?"tragend":"nicht tragend",
        group.count+" Bauteile",group.local?group.local+" lokale Aufbauten ausgenommen":""
      ].filter(Boolean).join(" · ")));
      const variants=items.filter(a=>key(a)===key(t));
      const pick=select("Projektbibliothek",[["","Neuer Aufbau"],...variants.map(a=>[a.id,a.name+" · V"+a.version])],draft.id||"",id=>{
        if(!discard()){pick.value=draft.id||"";return;}
        choose(group,variants.find(a=>a.id===id)||null);
      });
      const chooseRow=el("div","va-choice");
      chooseRow.append(field("Projektbibliothek",pick));
      if(edit&&draft.id)chooseRow.append(button("Als Variante",()=>{
        delete draft.id;delete draft.version;draft.name=(draft.name.slice(0,60)+" · Variante");change(true);
      }));
      body.append(title,chooseRow);
      if(t.bearing!=null&&group.members.length){
        const scope=select("Wandauswahl",[["","Gesamter Typ · "+group.count+" Wände"],...group.members.map(e=>[
          e.id,"Gebäude "+(buildings.indexOf(JSON.parse(e.id)[0])+1)+" · "+e.floor+" · "+e.name+
            (e.assembly?" · "+e.assembly.name:"")])],singleId,id=>{
          if(!discard()){scope.value=singleId;return;}
          singleId=id;
          const active=group.members.find(e=>e.id===id)?.assembly;
          choose(group,id?(items.find(a=>a.id===active?.id)||null):undefined);
        });
        body.append(field(singleId?"Einzelwand · Lösen stellt den Typ wieder her":"Zuordnung im CAD",scope));
      }
      const form=el("fieldset");
      form.disabled=!edit;
      const head=el("div","va-head");
      head.append(field("Bezeichnung",input("Bezeichnung",draft.name,v=>{draft.name=v;change();})));
      const choices=acoustic.systems.filter(p=>p.family===t.family&&p.width_mm===t.width&&(!p.role||p.role===t.role)&&(!p.nonBearing||!t.bearing));
      if(choices.length){
        const system=select("Wandsystem",[["","Eigene Schichten"],...choices.map(p=>[p.id,p.name])],draft.system||"",id=>{
          if(rows.length>1&&!confirm("Schichten durch das Wandsystem ersetzen?")){system.value=draft.system||"";return;}
          const p=systems.get(id);
          draft.system=id;
          delete draft.product;
          delete draft.productRevision;
          delete draft.productUid;
          delete draft.designRevision;
          delete draft.junctionValues;
          delete draft.junctionRevision;
          delete draft.rw;
          draft.layers=[{role:"core",material:"",name:p?.name||acoustic.families[t.family].name,mm:t.width,
            thermal_conductivity_w_mk:p?.thermal_conductivity_w_mk,weight_kn_m3:p?.weight_kn_m3}];
          if(p)draft.name=p.name;
          change(true);
        });
        head.append(field("Wandsystem",system));
      }
      form.append(head);
      const proposal=VPAssemblies.floorProposal(t,design?.floor,materials,insulations);
      if(proposal){
        const note=el("div","va-product");
        note.append(el("strong","","Planungsvorschlag · "+proposal.name),
          el("span","",proposal.source),
          button("Aus CAD-Höhe aufbauen",()=>{
            if((dirty||draft.id)&&!confirm("Entwurf durch eine neue Variante aus der CAD-Höhe ersetzen?"))return;
            draft=proposal;change(true);
          }));
        form.append(note);
      }
      if(t.finishMm){
        const box=el("input"),label=el("label","va-floating");
        box.type="checkbox";box.checked=!!draft.floating;
        box.onchange=()=>{draft.floating=box.checked;change();};
        label.append(box,"Schwimmender Estrich · nur die Trittschalldämmung wirkt als durchgehende Feder");
        form.append(label);
      }
      if(product){
        const note=el("div","va-product");
        note.append(el("strong","","RDK "+product.rdk+" · Rw "+(product.rw_db==null?"offen":fmt(product.rw_db)+" dB")),el("span","",product.conditions));
        const ref=design?.masonry?.[product.id];
        if(ref)note.append(el("span","","Festigkeitsklasse "+ref.strengthClass+" · fₖ "+fmt(ref.fk)+
          " N/mm² · Wichte "+fmt(product.weight_kn_m3)+" kN/m³"+(product.family==="spz"?" · ohne Traganteil des Füllbetons":"")));
        else if(product.nonBearing)note.append(el("span","","Nur für nichttragende Wände"));
        const link=el("a","","Herstellerdaten ↗");link.href=product.source;link.target="_blank";link.rel="noopener noreferrer";note.append(link);
        form.append(note);
        const rules=design?.junctions,system=rules?.systems[product.id];
        if(system&&t.role==="exterior"){
          const panel=el("section","va-product");
          panel.append(el("strong","","Schallübertragung · Anschlussdetails"),
            el("span","","CAD erkennt die Anschlussform. Ohne Prüfbericht gilt die Vorberechnung mit Putzansatz und starrem Stoß."));
          const guide=el("a","","Rechenansatz und Ausführungen ↗");
          guide.href=rules.source+"#page=67";guide.target="_blank";guide.rel="noopener noreferrer";panel.append(guide);
          for(const [key,detail] of Object.entries(system.details)){
            const row=draft.junctionValues?.[key],title=detail.label;
            panel.append(field(title,select(title,[["",detail.requiresEvidence?"Offen · Prüfbericht erforderlich":"Automatisch aus CAD"],["test","Symmetrische Prüfwerte"]],row?"test":"",v=>{
              if(v){
                (draft.junctionValues??={})[key]={};
                draft.junctionRevision=rules.revision;
              }else delete draft.junctionValues[key];
              change(true);
            })));
            if(!row)continue;
            for(const [k,name] of [["Ff","K Ff · dB"],["corner","K Fd = K Df · dB"],["source","Prüfbericht, Stand und Seite"],["conditions","Ausführung und Geltungsbereich"]]){
              const numeric=k==="Ff"||k==="corner";
              const control=input(title+" · "+name,row[k],v=>{row[k]=v;row.applicable=false;confirmBox.checked=false;change();},numeric,300);
              if(numeric){control.min="-20";control.max="80";}
              panel.append(field(name,control));
            }
            const confirmBox=el("input");confirmBox.type="checkbox";confirmBox.checked=row.applicable===true;
            confirmBox.onchange=()=>{row.applicable=confirmBox.checked;change();};
            panel.append(field("Für alle passenden Anschlüsse dieses Aufbaus in beiden Richtungen belegt",confirmBox));
          }
          form.append(panel);
        }
      }
      preview=el("div","va-preview");form.append(preview);
      const tools=el("div","va-title");
      tools.append(el("h3","","Schichten"),el("span","",t.bearing==null?"von oben nach unten":"von innen nach außen"));
      if(!product){
        const add=button("+ Schicht",()=>{
          rows.push({role:"core",material:"",name:"",mm:null});change(true);
        });
        add.disabled=rows.length>=24;tools.append(add);
      }
      form.append(tools);
      const scroll=el("div","va-scroll"),table=el("table"),tr=el("tr");
      const cols=properties.filter(([k])=>k!=="dynamic_stiffness_mn_m3"||rows.some(l=>l.role==="impact"));
      for(const label of ["Schicht","Baustoff",...cols.map(c=>c[1]),""]){
        const cell=el("th","",label);
        const unit=cols.find(c=>c[1]===label)?.[2];
        if(unit)cell.append(el("small","",unit));
        tr.append(cell);
      }
      table.append(tr);
      rows.forEach((l,i)=>{
        const row=el("tr"),role=el("td"),mat=el("td"),ops=el("td"),m=materials.get(l.material),ins=insulations.get(l.material);
        if(t.finishMm)role.append(select("Schicht "+(i+1),Object.entries(kinds),l.role,value=>{
          l.role=value;
          if(value!=="impact"){
            delete l.dynamic_stiffness_mn_m3;
            if(ins){l.material="";l.name="";}
          }
          change(true);
        }));
        else role.textContent=kinds[l.role];
        if(product)mat.textContent=product.name;
        else{
          const options=[...materials.values(),...(l.role==="impact"?insulations.values():[])];
          mat.append(select("Baustoff "+(i+1),[["","Eigener Baustoff"],...options.map(p=>[p.id,p.name])],l.material||"",v=>{
            const p=materials.get(v)||insulations.get(v);
            rows[i]={role:l.role,mm:l.mm,material:v,name:p?.name||"",
              density_kg_m3:p?.density_kg_m3,thermal_conductivity_w_mk:p?.thermal_conductivity_w_mk,
              dynamic_stiffness_mn_m3:p?.stiffness?.[l.mm]};
            change(true);
          }));
          if(!m&&!ins){
            const name=input("Baustoffname "+(i+1),l.name,v=>{l.name=v;change();});
            name.placeholder="Baustoffname";mat.append(name);
          }else{
            const info=el("small","",ins?"Lieferdicken "+Object.keys(ins.stiffness).join(" / "):m.status==="planning"?"Planungswert":"Library");
            info.title=(ins||m).source;mat.append(info);
          }
        }
        row.append(role,mat);
        for(const [k,label] of cols){
          const td=el("td"),n=input(label+" "+(i+1),l[k],v=>{
            l[k]=v;
            if(ins&&k==="mm"){
              l.dynamic_stiffness_mn_m3=ins.stiffness[v]??null;
              row.querySelector("[data-key=dynamic_stiffness_mn_m3]").value=l.dynamic_stiffness_mn_m3??"";
            }
            change();
          },true);
          n.dataset.key=k;
          n.disabled=!!(product&&(k==="mm"||product[k]!=null))||!!(m&&m[k]!=null)||
            (k==="dynamic_stiffness_mn_m3"&&(l.role!=="impact"||!!ins));
          td.append(n);row.append(td);
        }
        const move=(j,icon,label)=>{
          const b=button(icon,()=>{[rows[i],rows[j]]=[rows[j],rows[i]];change(true);});
          b.title=label;b.setAttribute("aria-label",label);b.disabled=j<0||j>=rows.length;ops.append(b);
        };
        if(rows.length>1){
          move(i-1,"↑","Nach oben");move(i+1,"↓","Nach unten");
          const del=button("×",()=>{rows.splice(i,1);change(true);});
          del.title="Schicht entfernen";del.setAttribute("aria-label",del.title);ops.append(del);
        }
        row.append(ops);table.append(row);
      });
      scroll.append(table);form.append(scroll);
      if(!product){
        const sound=el("details","va-sound"),params=el("div","va-head");
        sound.append(el("summary","","Akustische Projektwerte · optional"));
        const fields=[["rw","Rw · dB"]];
        if(t.finishMm)fields.push(["bare","Rohdecke Ln,eq,0,w · dB"],["impactDelta","Auflage ΔLw · dB"]);
        for(const [k,label] of fields)
          params.append(field(label,input(label,draft[k],v=>{draft[k]=v;change();},true)));
        sound.open=fields.some(([k])=>draft[k]!=null);
        sound.append(params,el("small","","Nur belegte Werte des gesamten Aufbaus einsetzen. Diese Werte haben Vorrang vor Schichtprognosen."));
        form.append(sound);
      }
      const src=input("Beleg",draft.source,v=>{draft.source=v;change();},false,300);
      src.placeholder="Dokument, Stand und Seite";
      form.append(field("Beleg für eigene Kennwerte",src),
        el("small","va-hint","Die Library speichert jede Version separat. CAD übernimmt nur die gewählte Version. Fachvorgaben bleiben erhalten. Für die Eigenlast im Rohbau ist eine Wichte erforderlich."));
      body.append(form);
      save=button("Version speichern",persist);
      apply=button("In CAD übernehmen",()=>assign(draft),"va-primary");
      unlink=button("Zuordnung lösen",()=>assign(null));
      if(edit){
        if([...group.current.values()].some(Boolean))buttons.append(unlink);
        buttons.append(save,apply);
      }
      update();body.scrollTop=top;
    }
    choose(list[0]);
    document.body.append(dialog);dialog.showModal();
    return finished;
  }
  window.VPAssemblyEditor={open};
})();
