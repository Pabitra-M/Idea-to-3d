import * as T from "three";
import {OrbitControls} from "three/addons/controls/OrbitControls.js";
import {GLTFLoader} from "three/addons/loaders/GLTFLoader.js";
import {RoomEnvironment} from "three/addons/environments/RoomEnvironment.js";
import data from "./output/model.json";
import glb from "./output/model.glb";

const $=id=>document.getElementById(id);
const v=([x,y,z],scale=.001)=>new T.Vector3(x,z,-y).multiplyScalar(scale);
async function main(){
  const canvas=$("model"),renderer=new T.WebGLRenderer({canvas,alpha:true,antialias:true});
  renderer.setPixelRatio(Math.min(2,devicePixelRatio));
  renderer.toneMapping=T.ACESFilmicToneMapping;
  const scene=new T.Scene(),camera=new T.PerspectiveCamera(32,1,.001,100);
  const controls=new OrbitControls(camera,canvas);
  const env=new RoomEnvironment(),pm=new T.PMREMGenerator(renderer);
  scene.environment=pm.fromScene(env,.025).texture;pm.dispose();env.dispose();
  const light=new T.DirectionalLight("#fff7e8",2.2);light.position.set(2,5,3);
  scene.add(light,new T.HemisphereLight("#edf6ff","#b6c5ce",1.4));
  const asset=await new GLTFLoader().parseAsync(glb.slice().buffer,"");
  scene.add(asset.scene);
  let u=0,direction=1,playing=false,cut=false,separate=false,selected=null,t0=0,frame=0;
  const parts=data.parts.map(item=>{
    const mesh=asset.scene.getObjectByName(item.key);
    if(!mesh?.isMesh)throw Error("Unresolved component "+item.key);
    if(!mesh.geometry.attributes.normal)mesh.geometry.computeVertexNormals();
    const [metalness,roughness]=({rubber:[.04,.9],paint:[.25,.46],steel:[.72,.31]})[item.material]||[.15,.52];
    const base=new T.MeshStandardMaterial({color:item.color,metalness,roughness});
    mesh.material=base;
    const b=document.createElement("button"),mark=document.createElement("i");
    mark.style.background=item.color;b.append(mark,item.name);$("list").append(b);
    b.onclick=()=>pick(selected===item.key?null:item.key);
    return {item,mesh,b,base,delta:v(item.delta),axis:v(item.axis,1).normalize(),pivot:v(item.pivot),offset:v(item.explode)};
  });
  const faded=new T.MeshBasicMaterial({color:"#95a8ad",transparent:true,opacity:.145,depthWrite:false});
  const focus=new T.MeshStandardMaterial({color:"#ffa72d",roughness:.3,metalness:.38});
  function pose(t){
    for(const {mesh,item,pivot,axis,delta,offset} of parts){
      mesh.quaternion.setFromAxisAngle(axis,t*item.turns*2*Math.PI);
      mesh.position.copy(pivot).applyQuaternion(mesh.quaternion).negate().add(pivot)
        .addScaledVector(delta,t).addScaledVector(offset,separate?1:0);
    }
  }
  function fit(){
    const box=new T.Box3();
    for(const t of [0,.25,.5,.75,1]){pose(t);box.expandByObject(asset.scene)}
    pose(u);
    const {center,radius}=box.getBoundingSphere(new T.Sphere());
    const r=Math.max(radius,.0001);
    const half=Math.atan(Math.tan(camera.fov*Math.PI/360)*Math.min(1,camera.aspect));
    const d=1.04*r/Math.sin(half);
    camera.position.copy(center).addScaledVector(new T.Vector3(1.15,.82,2.15).normalize(),d);
    camera.near=r/500;camera.far=d+40*r;controls.maxDistance=d*4;controls.minDistance=r*.04;
    controls.target.copy(center);camera.updateProjectionMatrix();controls.update();request();
  }
  function request(){if(!frame)frame=requestAnimationFrame(render)}
  function render(now){
    frame=0;
    if(playing){
      u+=direction*Math.min(.1,(now-t0)/1000)/data.duration;
      if((u>=1&&direction>0)||(u<=0&&direction<0)){u=T.MathUtils.clamp(u,0,1);direction*=-1}
      request();
    }
    t0=now;pose(u);renderer.render(scene,camera);
    $("time").value=u*1000;$("progress").textContent=data.cycle+" "+Math.round(u*100)+"%";
    const p=parts.find(p=>p.item.key===selected);
    $("readout").textContent=p?p.item.size.join(" × ")+" mm"+(p.item.turns?" · "+(p.item.turns*u).toFixed(2)+" rev":"")+
      (p.delta.length()?" · "+(p.delta.length()*1000*u).toFixed(1)+" mm moved":""):"";
  }
  function pick(key){
    selected=key;
    for(const p of parts){
      const on=p.item.key===key;
      p.mesh.material=on?focus:selected?faded:p.base;p.b.setAttribute("aria-pressed",on);
      p.mesh.visible=on||!(cut&&p.item.cover);
    }
    const item=parts.find(p=>p.item.key===key)?.item;
    $("label").textContent=item?.name||"Assembly";
    $("job").textContent=item?.job||data.caption;request();
  }
  function pause(){playing=false;$("play").textContent="Play"}
  $("play").onclick=()=>{
    if(playing)return pause();
    if(separate)$("explode").click();
    if(u===1)direction=-1;if(u===0)direction=1;
    playing=true;t0=performance.now();$("play").textContent="Pause";request();
  };
  $("home").onclick=()=>{pause();u=0;direction=1;request()};
  $("time").oninput=e=>{pause();if(separate)$("explode").click();u=+e.target.value/1000;request()};
  $("reset").onclick=()=>{pick(null);fit()};
  $("cover").onclick=()=>{cut=!cut;$("cover").setAttribute("aria-pressed",cut);pick(null)};
  $("explode").onclick=()=>{pause();separate=!separate;$("explode").setAttribute("aria-pressed",separate);pick(null);fit()};
  $("cover").hidden=!parts.some(p=>p.item.cover);
  $("explode").hidden=!parts.some(p=>p.offset.length());
  if(!parts.some(p=>p.item.turns||p.delta.length()))document.querySelector("footer").hidden=true;
  $("counter").textContent=parts.length+" PARTS";
  $("search").oninput=e=>{for(const {item,b} of parts)b.style.display=(item.name+" "+item.key+" "+item.job).toLowerCase().includes(e.target.value.trim().toLowerCase())?"":"none"};
  let down;
  canvas.onpointerdown=e=>{down=[e.clientX,e.clientY]};
  canvas.onpointerup=e=>{
    if(!down||Math.hypot(e.clientX-down[0],e.clientY-down[1])>4)return;
    const rect=canvas.getBoundingClientRect(),ray=new T.Raycaster();
    ray.setFromCamera(new T.Vector2((e.clientX-rect.left)/rect.width*2-1,1-(e.clientY-rect.top)/rect.height*2),camera);
    const hit=ray.intersectObjects(parts.map(p=>p.mesh).filter(m=>m.visible),false)[0];
    pick(hit?.object.name===selected?null:hit?.object.name||null);
  };
  controls.addEventListener("change",request);
  function resize(){
    const w=canvas.clientWidth,h=canvas.clientHeight;
    if(!w||!h)return;
    renderer.setSize(w,h,false);camera.aspect=w/h;fit();
  }
  $("title").textContent=document.title=data.title;
  pick(null);resize();new ResizeObserver(resize).observe($("stage"));$("busy").hidden=true;
}
main().catch(error=>{console.error(error);$("busy").textContent="Could not display this model. Check WebGL 2 and the build log."});
