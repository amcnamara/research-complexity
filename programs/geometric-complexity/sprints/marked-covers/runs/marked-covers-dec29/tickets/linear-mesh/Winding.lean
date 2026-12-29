import Std

/-! Integer local lifts and nonabelian transport in the layered cap.
Grid coordinates have width m along the provisional parallel and 4 along
the meridian. All potentials here use Euclidean division, including at
negative writhe and negative local coordinates. -/

namespace MeshWinding

def potential (a b m x y : Int) : Int := (4*a*x + b*y*m) / (4*m)

theorem shift (a b m x y i j : Int) (hm : 0 < m) :
    potential a b m (x+m*i) (y+4*j) = potential a b m x y + (a*i+b*j) := by
  have h : 4*a*(x+m*i) + b*(y+4*j)*m =
      (4*a*x + b*y*m) + (a*i+b*j)*(4*m) := by
    simp only [Int.mul_add, Int.add_mul]
    ac_rfl
  unfold potential
  rw [h, Int.add_mul_ediv_right _ _ (by omega)]

/-- A common deck translation preserves even a mixed-level edge. -/
theorem seam (a b m n x y u v i j : Int) (hm : 0 < m) (hn : 0 < n) :
    potential a b n (u+n*i) (v+4*j) - potential a b m (x+m*i) (y+4*j) =
      potential a b n u v - potential a b m x y := by
  rw [shift _ _ _ _ _ _ _ hn, shift _ _ _ _ _ _ _ hm]
  omega

theorem equal_width (a b x y : Int) : potential a b 4 x y = (a*x+b*y)/4 := by
  have h : 4*a*x + b*y*4 = 4*(a*x+b*y) := by
    rw [Int.mul_add]
    ac_rfl
  unfold potential
  rw [h, Int.mul_ediv_mul_of_pos _ _ (by decide)]

/-- Pulling the physical potential back by either signed shear gives the
updated covector on the marked grid. -/
theorem shear (a b x y t : Int) :
    potential a b 4 (x+t*y) y = potential a (a*t+b) 4 x y ∧
    potential a b 4 x (y+t*x) = potential (a+b*t) b 4 x y := by
  simp only [equal_width, Int.mul_add, Int.add_mul]
  constructor <;> congr 1 <;> ac_rfl

theorem core_row (w : Int) :
    (1-15*w) + (-15)*(-w) = 1 ∧ (1 : Int)*15 + (-15) = 0 := by
  omega

/-- A group together with the powers of one chosen element. -/
structure Axis (G : Type) [Mul G] where
  unit : G
  inv : G → G
  assoc : ∀ a b c : G, a * b * c = a * (b * c)
  unit_mul : ∀ a : G, unit * a = a
  mul_unit : ∀ a : G, a * unit = a
  mul_inv : ∀ a : G, a * inv a = unit
  inv_mul : ∀ a : G, inv a * a = unit
  hol : Int → G
  zero : hol 0 = unit
  add : ∀ i j : Int, hol (i+j) = hol i * hol j

namespace Axis
variable {G : Type} [Mul G] (d : Axis G)

def edge (x y : G) (e : Int) := d.inv x * (d.hol e * y)

theorem compose (x y z : G) (i j : Int) :
    d.edge x y i * d.edge y z j = d.edge x z (i+j) := by
  unfold edge
  rw [d.assoc, d.assoc, ← d.assoc y, d.mul_inv, d.unit_mul, d.add, d.assoc (d.hol i)]

include d in
theorem left_cancel (a : G) {x y : G} (h : a*x = a*y) : x = y := by
  have hh := congrArg (fun t => d.inv a * t) h
  simpa only [← d.assoc, d.inv_mul, d.unit_mul] using hh

/-- Subtract the exterior path sums before multiplying by the endpoint words.
Taking differences of those potentials gives exactly the corrected edge map. -/
theorem corrected (x y : G) (p q s t : Int) :
    d.inv (d.hol (p-s) * x) * (d.hol (q-t) * y) =
      d.edge x y (s+(q-p)-t) := by
  apply d.left_cancel (d.hol (p-s) * x)
  unfold edge
  rw [← d.assoc, d.mul_inv, d.unit_mul, d.assoc, ← d.assoc x, d.mul_inv, d.unit_mul,
      ← d.assoc, ← d.add, show p-s+(s+(q-p)-t) = q-t by omega]

/-- In particular triangles can use unrelated local lifts. -/
theorem triangle (x y z : G) (p q r s t u a b c : Int) :
    (d.inv (d.hol (p+a-s) * x) * (d.hol (q+a-t) * y)) *
    (d.inv (d.hol (q+b-t) * y) * (d.hol (r+b-u) * z)) =
    d.inv (d.hol (p+c-s) * x) * (d.hol (r+c-u) * z) := by
  rw [d.corrected, d.corrected, d.corrected, d.compose]
  congr 1
  omega

/-- A step records the next endpoint correction, the next exterior
path sum and the integral winding assigned to the edge. -/
structure Step (V : Type) where
  next : V
  base : Int
  winding : Int

def walk (x : G) (s : Int) : List (Step G) → G
  | [] => d.unit
  | e :: es => d.edge x e.next (s+e.winding-e.base) * walk e.next e.base es

def finishAt (x : G) (s : Int) : List (Step G) → G × Int
  | [] => (x, s)
  | e :: es => finishAt e.next e.base es

def total : List (Step G) → Int
  | [] => 0
  | e :: es => e.winding + total es

theorem path_formula (x : G) (s : Int) (es : List (Step G)) :
    d.walk x s es = d.edge x (finishAt x s es).1 (s+total es-(finishAt x s es).2) := by
  induction es generalizing x s with
  | nil => simp [walk, finishAt, total, edge, d.zero, d.unit_mul, d.inv_mul]
  | cons e es ih =>
    rw [walk, ih, d.compose, finishAt, total]
    congr 1
    omega

theorem based_loop (es : List (Step G))
    (h : finishAt d.unit 0 es = (d.unit, 0)) :
    d.walk d.unit 0 es = d.hol (total es) := by
  have hh : d.inv d.unit = d.unit := (d.unit_mul _).symm.trans (d.mul_inv d.unit)
  rw [d.path_formula, h]
  simp [edge, hh, d.unit_mul, d.mul_unit]

end Axis

#print axioms MeshWinding.seam
#print axioms MeshWinding.shear
#print axioms MeshWinding.core_row
#print axioms MeshWinding.Axis.corrected
#print axioms MeshWinding.Axis.triangle
#print axioms MeshWinding.Axis.based_loop

end MeshWinding
