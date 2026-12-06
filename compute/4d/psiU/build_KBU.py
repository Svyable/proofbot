"""Build K_B ∪ U where U is the meridian of the dual (fusion) band, i.e. a
crossing circle around the finger tip of K_B pushed along the fission band b*
and the strand where b* attaches.  Construction: copy spherogram's add_one_band,
but instead of the final saddle (upper->Z, lower->W) insert the local tangle:
cap1: upper -> lower (finger tip), cap2: Z -> W (original edge restored),
U: circle over both caps on one side, under both on the other (4 crossings).
Variant 'refl' wires the tangle in the reflected planar order."""
import warnings; warnings.filterwarnings('ignore')
import csv, ast, sys
from spherogram import Link
from spherogram.links.links_base import CrossingStrand, Crossing
from spherogram.links.bands.core import Band, normalize_crossing_labels

def add_band_with_U(link, band, refl=False):
    band = Band(band) if isinstance(band, str) else band
    cs_along_top, arc_is_under, num_twist = band.cs_along_top, band.arc_is_under, band.num_twist
    L = link.copy(); normalize_crossing_labels(L)
    positive_twist = num_twist >= 0; num_twist = abs(num_twist)
    along_top = [CrossingStrand(L.crossings[c], s) for c, s in cs_along_top]
    X, Z = along_top[0], along_top[-1]; Y, W = X.opposite(), Z.opposite()
    A = along_top[1:-1]; D = [a.opposite() for a in A]; num_arcs = len(A)
    B = [Crossing() for i in range(num_arcs)]; C = [Crossing() for i in range(num_arcs)]
    for i in range(num_arcs):
        if arc_is_under[i]:
            A[i][0].adjacent[A[i][1]] = (B[i], 2); D[i][0].adjacent[D[i][1]] = (C[i], 0)
            B[i].adjacent[2] = (A[i][0], A[i][1]); B[i].adjacent[0] = (C[i], 2)
            C[i].adjacent[0] = (D[i][0], D[i][1]); C[i].adjacent[2] = (B[i], 0)
        else:
            A[i][0].adjacent[A[i][1]] = (B[i], 3); D[i][0].adjacent[D[i][1]] = (C[i], 1)
            B[i].adjacent[3] = (A[i][0], A[i][1]); B[i].adjacent[1] = (C[i], 3)
            C[i].adjacent[1] = (D[i][0], D[i][1]); C[i].adjacent[3] = (B[i], 1)
    E = [Crossing() for i in range(num_twist)]
    if positive_twist:
        for i in range(num_twist - 1):
            E[i].adjacent[1] = (E[i+1], 0); E[i].adjacent[2] = (E[i+1], 3)
    else:
        for i in range(num_twist - 1):
            E[i].adjacent[1] = (E[i+1], 2); E[i].adjacent[0] = (E[i+1], 3)
    upper, lower = X, Y
    if positive_twist:
        for i in range(num_twist):
            upper[0].adjacent[upper[1]] = (E[i],3); lower[0].adjacent[lower[1]] = (E[i],0)
            E[i].adjacent[3] = (upper[0], upper[1]); E[i].adjacent[0] = (lower[0], lower[1])
            upper = (E[i],2); lower = (E[i],1)
    else:
        for i in range(num_twist):
            upper[0].adjacent[upper[1]] = (E[i],2); lower[0].adjacent[lower[1]] = (E[i],3)
            E[i].adjacent[2] = (upper[0], upper[1]); E[i].adjacent[3] = (lower[0], lower[1])
            upper = (E[i],1); lower = (E[i],0)
    for i in range(num_arcs):
        if arc_is_under[i]:
            upper[0].adjacent[upper[1]] = (B[i],3); lower[0].adjacent[lower[1]] = (C[i],3)
            B[i].adjacent[3] = (upper[0], upper[1]); C[i].adjacent[3] = (lower[0], lower[1])
            upper = (B[i],1); lower = (C[i],1)
        else:
            upper[0].adjacent[upper[1]] = (B[i],0); lower[0].adjacent[lower[1]] = (C[i],0)
            B[i].adjacent[0] = (upper[0], upper[1]); C[i].adjacent[0] = (lower[0], lower[1])
            upper = (B[i],2); lower = (C[i],2)
    # ---- local tangle replacing the final saddle ----
    P1, P2, P3, P4 = [Crossing() for _ in range(4)]
    def glue(a, b):
        a[0].adjacent[a[1]] = (b[0], b[1]); b[0].adjacent[b[1]] = (a[0], a[1])
    if refl:  # swap roles of (upper,Z) and (lower,W): reflected planar picture
        upper, lower, Z, W = lower, upper, W, Z
    # Geometry (see notes): P1=(1,.5) U over cap1; P2=(2,.5) U over cap2;
    # P3=(2,-.5) U under cap2; P4=(1,-.5) U under cap1.
    # P1,P2 slots: 0=S,1=E,2=N,3=W (under=vertical cap). P3,P4: 0=W,1=S,2=E,3=N (under=U).
    glue(upper, (P1, 2)); glue((P1, 0), (P4, 3)); glue((P4, 1), lower)   # cap1
    glue(Z, (P2, 2)); glue((P2, 0), (P3, 3)); glue((P3, 1), W)           # cap2
    glue((P1, 1), (P2, 3)); glue((P2, 1), (P3, 2)); glue((P3, 0), (P4, 2)); glue((P4, 0), (P1, 3))  # U
    L.crossings = L.crossings + B + C + E + [P1, P2, P3, P4]
    for i, c in enumerate(L.crossings): c.label = i
    L._rebuild()
    return L

def rows():
    return [r for r in csv.DictReader(open('data/unknown_with_0-friend_final.18nh_00000601_rows.csv')) if r['base_knot']=='18nh_00000601']

if __name__ == '__main__':
    import snappy
    for r in rows():
        PD = ast.literal_eval(r['PD_code']); cert = ast.literal_eval(r['ribbon_to'])['unknot']
        KB = Link(PD)
        for refl in (False, True):
            try:
                LU = add_band_with_U(KB, cert, refl)
                print(r['name'], cert, 'refl', refl, 'planar', LU.is_planar(), 'comps', len(LU.link_components), 'cr', len(LU.crossings), 'lk', LU.linking_matrix())
            except Exception as e:
                print(r['name'], 'refl', refl, 'ERR', repr(e))
