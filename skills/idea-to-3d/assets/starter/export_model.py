"""Small rigid-assembly exporter. CAD is Z-up in mm, GLB is Y-up in metres."""
import csv
import json
import math
import re
from pathlib import Path

import cadquery as cq
import numpy as np
import trimesh
from OCP.STEPControl import STEPControl_Reader
from OCP.IFSelect import IFSelect_RetDone

def gl_axis(v):
    x,y,z = v
    return [x,z,-y]

def xyz(v):
    v = tuple(float(x) for x in v)
    if len(v)!=3 or not all(math.isfinite(x) for x in v):
        raise ValueError("Expected a finite XYZ triple")
    return v

class Design:
    def __init__(self, title, caption, cycle="Travel", duration=12):
        if not math.isfinite(duration) or duration<=0:
            raise ValueError("One-way duration must be positive")
        self.info = dict(title=title, caption=caption, cycle=cycle, duration=duration, parts=[])
        self.shapes = {}
        self.checks = []

    def add(self, key, shape, name, job, color, *, material="steel", cover=False,
            delta=(0,0,0), axis=(0,0,1), pivot=(0,0,0), turns=0, explode=(0,0,0)):
        if key in self.shapes or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{0,55}",key):
            raise ValueError("Use a unique portable part ID: "+key)
        if not re.fullmatch(r"#[a-fA-F0-9]{6}",color):
            raise ValueError(key+" needs a six-digit hex color")
        if isinstance(shape,cq.Workplane):
            solids=shape.solids().vals()
            if not solids:
                raise ValueError(key+" has no solid")
            shape=solids[0] if len(solids)==1 else cq.Compound.makeCompound(solids)
        if not shape.isValid() or not shape.Solids() or shape.Volume()<=0:
            raise ValueError("Invalid solid: "+key)
        delta,axis,pivot,explode=map(xyz,(delta,axis,pivot,explode))
        if not math.isfinite(turns) or math.hypot(*axis)<1e-10:
            raise ValueError("Invalid motion: "+key)
        b=shape.BoundingBox()
        row=dict(key=key,name=name,job=job,color=color,material=material,cover=cover,
                 size=[round(t,3) for t in (b.xlen,b.ylen,b.zlen)],
                 delta=delta,axis=axis,pivot=pivot,turns=turns,explode=explode)
        self.shapes[key]=(shape,row)
        self.info["parts"].append(row)

    def pose(self,key,u):
        shape,row=self.shapes[key]
        p=row["pivot"]
        if row["turns"]:
            shape=shape.rotate(p,tuple(a+b for a,b in zip(p,row["axis"])),360*row["turns"]*u)
        return shape.translate(tuple(x*u for x in row["delta"]))

    def clearance(self,a,b,minimum,samples=11):
        """Check a selected disjoint pair. No claims about unsampled poses."""
        if minimum<=0 or not math.isfinite(minimum) or samples<2:
            raise ValueError("Specify a positive clearance and at least two samples")
        best=float("inf")
        for u in np.linspace(0,1,samples):
            A,B=self.pose(a,u),self.pose(b,u)
            distance=A.distance(B)
            # Boundary distance alone can miss one solid entirely inside another.
            if not math.isfinite(distance) or distance<minimum or A.intersect(B).Volume()>1e-6:
                raise ValueError(f"{a} / {b}, pose {u:.4f}, gap {distance:.4f} mm or overlap")
            best=min(best,distance)
        self.checks.append(dict(pair=[a,b],sample_count=samples,minimum_mm=minimum,observed_mm=round(best,5)))

    def export(self, folder="output", individual=True):
        out=Path(folder)
        out.mkdir(parents=True,exist_ok=True)
        if individual:
            (out/"parts").mkdir(exist_ok=True)
        assembly=cq.Assembly(name="Assembly")
        scene=trimesh.Scene()
        if not self.shapes:
            raise ValueError("No parts registered")
        for key,(solid,row) in self.shapes.items():
            assembly.add(solid,name=key,color=cq.Color(row["color"]))
            if individual:
                cq.exporters.export(solid,str(out/"parts"/(key+".step")))
            verts,faces=solid.tessellate(.12,.15)
            mesh=trimesh.Trimesh(vertices=np.array([gl_axis(v.toTuple()) for v in verts])/1000,
                                 faces=faces,process=False)
            if not len(mesh.faces) or not np.isfinite(mesh.vertices).all():
                raise ValueError("Invalid mesh: "+key)
            mesh.visual.face_colors=list(bytes.fromhex(row["color"][1:]))+[255]
            scene.add_geometry(mesh,node_name=key,geom_name=key)
        assembly.export(str(out/"assembly.step"))
        scene.export(out/"model.glb")
        reader=STEPControl_Reader()
        if reader.ReadFile(str(out/"assembly.step"))!=IFSelect_RetDone or reader.TransferRoots()<1:
            raise ValueError("STEP did not reopen")
        glb=trimesh.load(out/"model.glb",force="scene")
        if set(glb.graph.nodes_geometry)!=set(self.shapes):
            raise ValueError("Round-trip GLB identifiers differ")
        for key,(_,row) in self.shapes.items():
            matrix,gid=glb.graph[key]
            vertices=trimesh.transform_points(glb.geometry[gid].vertices,matrix)
            spans=np.ptp(vertices,axis=0)[[0,2,1]]*1000
            if not np.allclose(spans,row["size"],atol=.2,rtol=.003):
                raise ValueError(f"Round-trip scale or shape mismatch: {key}, {spans}")
        (out/"model.json").write_text(json.dumps(self.info,indent=2,allow_nan=False),encoding="utf8")
        (out/"checks.json").write_text(json.dumps(dict(reopened=["assembly.step","model.glb"],
            parts=len(self.shapes),selected_pairs=self.checks),indent=2),encoding="utf8")
        with (out/"parts.csv").open("w",encoding="utf-8-sig",newline="") as f:
            writer=csv.writer(f)
            writer.writerow(["ID","Name","Function","Finish cue","X mm","Y mm","Z mm","Status"])
            for row in self.info["parts"]:
                writer.writerow([row["key"],row["name"],row["job"],row["material"],*row["size"],"Concept"])
        print(f"{len(self.shapes)} parts, {len(self.checks)} sampled pairs. STEP and GLB reopened.")
