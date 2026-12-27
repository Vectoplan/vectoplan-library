// Single adapter for the browser CAD model and the server-side CAD reader in Schall.
(() => {
  const roles={party:"Wohnungstrennwand",stair:"Treppenraumwand",shaft:"Schachtwand",
    exterior:"Außenwand",interior:"Innenwand",base:"Bodenplatte",plate:"Geschossdecke",cap:"Abschlussdecke"};
  function type(item){
    const wall=item.kind==="wall",role=wall?item.wallRole:item.kind;
    if(!Object.hasOwn(roles,role)||!item.material||!(item.thickness>0))return null;
    return {role,family:item.material,width:item.thickness,bearing:wall?!!item.bearing:null,finishMm:item.finishMm??0};
  }
  const key=t=>JSON.stringify([t.role,t.family,t.width,t.bearing,t.finishMm]);
  const gamma=l=>l.weight_kn_m3??(l.density_kg_m3?l.density_kg_m3*9.81/1000:null);
  function wallSlot(plan,item){
    if(item?.kind!=="wall"||!/^wall\d+$/.test(item.part))return null;
    const level=item.level,index=Number(item.part.slice(4));
    const floor=plan?.overrides?.find(o=>o.levels.includes(level))?.value||plan;
    const main=floor?.walls||[],secondary=index>=main.length&&!floor?.expandedRooms;
    const wall=secondary?floor?.roomWalls?.[index-main.length]:main[index];
    return {level,index,wall,ordinal:level+"/"+index};
  }
  function wallKey(item,plan){
    const slot=wallSlot(plan,item);
    if(!slot)return null;
    const id=slot.wall?.vpElement;
    return /^[a-f0-9]{32}$/.test(id)?slot.level+"/@"+id:slot.ordinal;
  }
  function assignWall(plan,item,assembly){
    const next=structuredClone(plan);
    const slot=wallSlot(next,item);
    if(!slot?.wall)throw Error("Wand im Grundriss nicht gefunden.");
    next.wallBindings={...plan.wallBindings};
    delete next.wallBindings[slot.ordinal];
    if(assembly){
      if(!/^[a-f0-9]{32}$/.test(slot.wall.vpElement))
        slot.wall.vpElement=crypto.randomUUID().replaceAll("-","");
      next.wallBindings[wallKey(item,next)]=structuredClone(assembly);
    }else delete next.wallBindings[wallKey(item,next)];
    return next;
  }
  function resolve(plan,t,item){
    const local=wallKey(item,plan);
    const a=(local?plan.wallBindings?.[local]:null)??plan.assemblyBindings?.[key(t)];
    if(!a||key(a)!==key(t)||!Array.isArray(a.layers)||!a.layers.length||a.layers.length>24||
       !a.layers.every(l=>l&&Number.isFinite(l.mm)&&l.mm>0)||typeof a.name!=="string"||
       !Number.isInteger(a.version)||!/^[a-f0-9]{32}$/.test(a.id))return null;
    const core=a.layers.filter(l=>l.role==="core"),finish=a.layers.filter(l=>l.role!=="core");
    const total=rows=>rows.reduce((s,l)=>s+l.mm,0);
    if(!core.length||Math.abs(total(core)-t.width)>.01||Math.abs(total(finish)-t.finishMm)>.01)return null;
    return {a,core,finish};
  }
  function bind(plan,item){
    const t=type(item);
    if(!t)return;
    // Classification is local editor metadata. It must not change the serialized
    // structural snapshot of an untouched project (book export checks equality).
    Object.defineProperty(item,"assemblyType",{value:t,configurable:true});
    // Explicit CAD layers take precedence over a type-wide assignment.
    if(item.thermalLayers?.length||item.floorLayers?.length||item.localSystem){
      Object.defineProperty(item,"assemblyLocal",{value:true,configurable:true});
      return;
    }
    const match=resolve(plan,t,item);
    if(!match)return;
    const {a,core,finish}=match;
    item.assembly={id:a.id,version:a.version,name:a.name};
    if(a.system){
      item.assembly.system=a.system;
      if(a.productRevision)item.assembly.productRevision=a.productRevision;
      if(a.designRevision)item.assembly.designRevision=a.designRevision;
    }
    item.thermalLayers=core;
    if(finish.length)item.floorLayers=finish.map(l=>({...l,...(gamma(l)?{density:gamma(l)}:{})}));
    // A planning density is not the design weight of reinforced concrete.
    if(core.every(l=>l.weight_kn_m3>0))
      item.assemblyWeight=core.reduce((s,l)=>s+gamma(l)*l.mm,0)/t.width;
  }
  function floorProposal(t,recipe,materials,insulations){
    if(!recipe||!["base","plate"].includes(t.role)||t.family!=="concrete")return null;
    const rest=t.finishMm-recipe.layers.reduce((n,l)=>n+(l.mm||0),0);
    const fill=recipe.layers.find(l=>l.role==="insulation");
    if(!fill||rest<fill.minMm||rest>fill.maxMm)return null;
    const layers=recipe.layers.map(l=>{
      const m=materials.get(l.material)||insulations.get(l.material);
      const mm=l.role==="core"?t.width:l.mm??rest;
      return {...l,mm,name:m.name,density_kg_m3:m.density_kg_m3??l.density_kg_m3,
        thermal_conductivity_w_mk:m.thermal_conductivity_w_mk??l.thermal_conductivity_w_mk,
        dynamic_stiffness_mn_m3:m.stiffness?.[mm]};
    });
    return {...t,name:recipe.name+" · "+t.finishMm+" mm",layers,source:recipe.source,floating:true};
  }
  globalThis.VPAssemblies={roles,type,key,wallKey,assignWall,resolve,bind,gamma,floorProposal};
})();
