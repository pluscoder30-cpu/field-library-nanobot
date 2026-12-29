import json, nanotopology as S
print(json.dumps({"total":S.topo_total([100,200]),"neighbours":S.topo_neighbours([1,0,1]),"joined":S.topo_join(700,300),"cut":S.topo_cut(1000,300),"seal":S.topo_form([1,2,3])},sort_keys=True))
