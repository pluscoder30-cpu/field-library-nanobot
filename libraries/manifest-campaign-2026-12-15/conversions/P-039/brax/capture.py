import json, braxfield as bf
p,v=bf.gravity_step([0.,0.,10., 1.,1.,1.],[0.,0.,0., 1.,0.,0.],[1.0,2.0],0.5)
out={"p":[round(x,10) for x in p],"v":[round(x,10) for x in v],"ke":round(bf.kinetic_energy(v,[1.0,2.0]),10),"mom":[round(x,10) for x in bf.momentum(v,[1.0,2.0])]}
print(json.dumps(out,sort_keys=True))
