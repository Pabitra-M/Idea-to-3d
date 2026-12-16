"""Reference build. Replace this camera slider with the requested subject."""
import cadquery as cq
from export_model import Design

travel=160
lead=8
z=37
start=-travel/2
rail_half=130
design=Design("Macro camera rail",f"One screw turn moves the camera {lead} mm.","Camera travel",24)
ink="#223244"
silver="#d6e2e9"
bronze="#efae57"
teal="#198980"
dark="#111923"

def block(x,y,h,w,d,t,r=0):
    b=cq.Workplane("XY").box(w,d,t)
    if r:
        b=b.edges("|Z").fillet(r)
    return b.val().translate((x,y,h))

def rod(p,axis,r,length):
    return cq.Solid.makeCylinder(r,length,p,axis)

def along(x,y,h,r,length):
    return rod((x,y,h),(1,0,0),r,length)

def add(*args,**kw):
    design.add(*args,**kw)

def moving(*args,**kw):
    add(*args,delta=(travel,0,0),**kw)

def spin(*args,**kw):
    add(*args,axis=(1,0,0),pivot=(0,0,z),turns=-travel/lead,**kw)

foot=block(16,0,7,338,108,14,9)
for x in [-138,169]:
    for y in [-43,43]:
        foot=foot.cut(rod((x,y,-1),(0,0,1),3.4,16))
add("Base",foot,"Mounting plate","Four through holes anchor the rail.",ink,explode=(0,0,-35))
for i,x in enumerate([-137,137]):
    end=block(x,0,34,14,90,40,3)
    for y,r in [(0,9.2),(-32,6.1),(32,6.1)]:
        end=end.cut(along(x-9,y,z,r,18))
    add(f"Support{i}",end,["Left support","Right support"][i],"Locates both guides and the screw bearing.",teal,explode=((i*2-1)*18,0,2))
    bearing=along(x-7,0,z,9,14).cut(along(x-8,0,z,6.15,16))
    add(f"Bearing{i}",bearing,["Left bearing","Right bearing"][i],"Supports the rotating shaft.",bronze,explode=((i*2-1)*34,0,6))
for i,y in enumerate((-32,32)):
    add(f"Guide{i}",along(-144,y,z,6,288),["Front guide","Rear guide"][i],"Constrains the carriage to linear travel.",silver,explode=(0,(i*2-1)*36,0))
spin("Spindle",along(-144,0,z,6,315),"Spindle","Carries rotation through the bearings.",ink)
# A swept thread is an illustration of lead, not a production thread specification.
path=cq.Wire.makeHelix(lead,252,6.8)
rib=cq.Workplane("XZ").center(6.8,0).circle(.8).sweep(path,isFrenet=True).val()
rib=rib.rotate((0,0,0),(0,1,0),90).translate((-126,0,z))
spin("Thread",rib,"Screw thread","The angled surface converts rotation into travel.",silver)
spin("Rotor",along(148,0,z,14,29).cut(along(147,0,z,6,31)),"Motor rotor","Spins with the spindle inside the housing.",bronze)
spin("Marker",block(163,0,z+14.6,22,4,1.2),"Rotor index","Tracks the rotor angle.",teal,material="paint")
shell=block(163,0,36,36,42,44,4).cut(along(144,0,z,16,34))
add("Motor",shell,"Drive cover","Reveal the rotor with Cutaway.",teal,cover=True,explode=(42,0,0))
bed=block(start,0,40,54,86,34,3)
for y,r in [(0,11.2),(-32,6.35),(32,6.35)]:
    bed=bed.cut(along(start-28,y,z,r,56))
moving("Slide",bed,"Carriage","Runs along both rods with the captive nut.",teal,explode=(0,0,25))
moving("Nut",along(start-27,0,z,11,54).cut(along(start-28,0,z,7.8,56)),
       "Drive nut","Idealized internal thread follows the screw lead.",bronze,explode=(0,-30,8))
moving("Plate",block(start,0,61,74,45,8,4),"Quick plate","Carries the camera body.",ink,explode=(0,0,40))
moving("Camera",block(start,0,95,89,37,60,6),"Camera","Moves with the carriage.",dark,material="paint",explode=(0,0,74))
moving("Top",block(start,0,128,89,37,6,5),"Camera top","Holds shutter and exposure controls.",silver,explode=(0,0,86))
moving("Grip",block(start+31,-22,94,22,15,56,5),"Grip","Provides a textured handhold.",ink,material="rubber",explode=(15,0,74))
for i,(y,r,d,c) in enumerate([(-26,25,7.5,silver),(-48,23,22,dark),(-51,24.5,3,teal),(-63,23.5,12,ink),(-66,20,3,dark),(-67,16,1,"#256076")]):
    moving(f"Lens{i}",rod((start-10,y,96),(0,1,0),r,d),"Lens element "+str(i+1),
           "Aligned to the camera optical axis.",c,explode=(0,-(i+1)*8,74))
for i,x in enumerate([-31,26]):
    moving(f"Dial{i}",rod((start+x,0,131),(0,0,1),9,5),["Mode dial","Shutter dial"][i],"Camera controls.",ink,explode=(0,0,94))
moving("Button",rod((start+26,0,136),(0,0,1),5,2.5),"Shutter","Triggers the exposure.","#eb7345",explode=(0,0,99))
for i,x in enumerate([-114,114]):
    add(f"Switch{i}",block(x,-46,20,13,10,12,1),["Left limit","Right limit"][i],"End position reference only.",bronze,explode=(0,-22,0))
design.clearance("Camera","Support0",5)
design.clearance("Slide","Support1",5)
design.clearance("Slide","Base",6)
design.clearance("Slide","Guide0",.25,5)
design.export()
