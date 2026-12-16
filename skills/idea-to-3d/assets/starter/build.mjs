import {build} from "esbuild";
import {readFile,writeFile} from "node:fs/promises";
const result=await build({entryPoints:["viewer.js"],bundle:true,write:false,format:"iife",minify:true,
  legalComments:"eof",loader:{".glb":"binary"},
  banner:{js:"/*! "+await readFile("node_modules/three/LICENSE","utf8")+" */"}});
const js=result.outputFiles[0].text.replace(/<\/script/gi,"<\\/script");
const html=(await readFile("page.html","utf8")).replace("/*BUNDLE*/",()=>js);
await writeFile("output/viewer.html",html);
console.log("Offline viewer built in output/viewer.html");
