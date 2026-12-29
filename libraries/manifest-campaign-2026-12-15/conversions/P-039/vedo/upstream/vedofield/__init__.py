"""vedo documented surface — upstream-semantics side (plain form): scientific 3D visualisation and mesh analysis — mesh centroid, bounding box, surface area and signed volume over plain vertex/face values, and a point-cloud mean. Plain values throughout."""
import math
def _pts(v): return [(v[i],v[i+1],v[i+2]) for i in range(0,len(v),3)]
def centroid(vertices):
    p=_pts(vertices); n=len(p)
    return [sum(q[i] for q in p)/n for i in range(3)]
def bounding_box(vertices):
    p=_pts(vertices)
    return [min(q[i] for q in p) for i in range(3)]+[max(q[i] for q in p) for i in range(3)]
def surface_area(vertices, faces):
    p=_pts(vertices); total=0.0
    for i in range(0,len(faces),3):
        a,b,c=p[faces[i]],p[faces[i+1]],p[faces[i+2]]
        u=[b[j]-a[j] for j in range(3)]; w=[c[j]-a[j] for j in range(3)]
        cr=[u[1]*w[2]-u[2]*w[1], u[2]*w[0]-u[0]*w[2], u[0]*w[1]-u[1]*w[0]]
        total+=0.5*math.sqrt(sum(x*x for x in cr))
    return total
def signed_volume(vertices, faces):
    p=_pts(vertices); total=0.0
    for i in range(0,len(faces),3):
        a,b,c=p[faces[i]],p[faces[i+1]],p[faces[i+2]]
        total+= (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0]))/6.0
    return total
def point_cloud_mean(points): return centroid(points)
