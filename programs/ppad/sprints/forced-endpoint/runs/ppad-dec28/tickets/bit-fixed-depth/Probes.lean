import Std

namespace FixedProbes
variable {n : Nat}
abbrev Word (n : Nat) := Fin n → Bool

/-- Unique noninitial sink. Use red=false for an always-blue graph. -/
structure Vertex (n : Nat) where
  colour : Bool
  u : Bool
  t : Bool
  data : Word n
  guards : Word n

def blank (n : Nat) : Vertex n := ⟨false,false,false,fun _ => false,fun _ => false⟩
def middle (n : Nat) : Vertex n := {blank n with u := true}
def last (red : Bool) (x : Word n) : Vertex n := ⟨red,false,true,x,fun _ => true⟩

def s (red : Bool) (x : Word n) (v : Vertex n) : Vertex n :=
  ⟨red && v.u, !v.u, v.u, fun i => v.u && x i, fun i => v.u && !(v.data i)⟩
def p (pi : Fin n → Fin n) (y : Word n) (v : Vertex n) : Vertex n :=
  ⟨false,v.t,false,fun i => v.guards i && (v.data (pi i) ^^ y i),fun _ => false⟩

variable (red : Bool) (pi : Fin n → Fin n) (x y : Word n)

theorem start : p pi y (blank n) = blank n ∧
    s red x (blank n) = middle n ∧ p pi y (middle n) = blank n := by
  simp [blank, middle, s, p]

private theorem guard (a b z : Bool) (e : (!z && (a ^^ b)) = z) :
    z = false ∧ a = b := by
  cases z <;> cases a <;> cases b <;> simp_all

theorem tails (v : Vertex n) :
    p pi y (s red x v) = v ↔ v = blank n ∨
    (v = middle n ∧ ∀ i, x (pi i) = y i) := by
  rcases v with ⟨d,u,t,z,c⟩
  cases u
  · simp [s, p, blank, middle, Vertex.mk.injEq, eq_comm]
  · simp only [p, s, blank, middle, Vertex.mk.injEq, Bool.true_and]
    constructor
    · rintro ⟨rfl, _, rfl, hz, rfl⟩
      have h (i : Fin n) := guard _ _ _ (congrFun hz i)
      have z0 : z = fun _ => false := funext fun i => (h i).1
      simp [z0, show ∀ i, x (pi i) = y i from fun i => (h i).2]
    · simp [funext_iff]
      intro d0 t0 z0 c0 hy
      simp [d0, t0, z0, c0, hy]

theorem edges (v w : Vertex n) :
    s red x v = w ∧ p pi y w = v ↔
    (v = blank n ∧ w = middle n) ∨
    (v = middle n ∧ w = last red x ∧ ∀ i, x (pi i) = y i) := by
  have h0 := start red pi x y
  have h1 : s red x (middle n) = last red x := by simp [s, middle, blank, last]
  constructor
  · rintro ⟨rfl, h⟩
    rcases (tails red pi x y v).mp h with rfl | ⟨rfl, hy⟩
    · exact .inl ⟨rfl, h0.2.1⟩
    · exact .inr ⟨rfl, h1, hy⟩
  · rintro (⟨rfl,rfl⟩ | ⟨rfl,rfl,hy⟩)
    · exact h0.2
    · refine ⟨h1, ?_⟩
      rw [← h1]
      exact (tails red pi x y _).mpr (.inr ⟨rfl,hy⟩)

-- In the coordinate-only probe both data words and the tag are part
-- of the tile index. Its endpoints are all blue.
structure Site (n : Nat) where
  colour : Bool
  head : Bool
  tag : Bool
  x : Word n
  y : Word n
  pad : Bool

def site (head tag : Bool) (x y : Word n) : Site n := ⟨false,head,tag,x,y,false⟩
def forward (v : Site n) := site true v.tag v.x v.y
def backward (pi : Fin n → Fin n) (v : Site n) :=
  site false v.tag v.x (fun i => v.x (pi i))

theorem coordinates (v w : Site n) :
    forward v = w ∧ backward pi w = v ↔
    v = site false v.tag v.x v.y ∧ w = site true v.tag v.x v.y ∧
      ∀ i, v.x (pi i) = v.y i := by
  rcases v with ⟨d,h,t,a,b,z⟩
  constructor
  · rintro ⟨rfl, e⟩
    simp [forward, backward, site, Site.mk.injEq, funext_iff] at e
    simp [site, forward, Site.mk.injEq, e]
  · simp only [site, Site.mk.injEq]
    rintro ⟨⟨rfl, rfl, _, _, _, rfl⟩, rfl, e⟩
    simp [forward, backward, site, funext_iff, e]

#print axioms start
#print axioms edges
#print axioms coordinates
end FixedProbes
