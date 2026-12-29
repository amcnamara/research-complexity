import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Algebra.Group.Basic

namespace NameBasis

variable {G K X Z : Type*} [AddCommGroup G] [AddCommGroup K]

def covers (need : Prop) (f : G →+ K) (a : K) (rows : G → Prop) :=
  (∀ x, rows x → f x = a) ∧ (need → ∀ x, f x = a → rows x)

def sums (l r : G → Prop) (x : G) :=
  ∃ y z, l y ∧ r z ∧ y + z = x

/-- Only the source needs a witness, and then only for required outputs. -/
theorem addition {need : Prop} {f : G →+ K} {a b : K} {l r : G → Prop}
    (left : covers need f a l) (right : covers need f b r)
    (source : need → ∃ z, f z = b) :
    covers need f (a+b) (sums l r) := by
  constructor
  · rintro x ⟨y,z,hy,hz,rfl⟩
    rw [map_add, left.1 y hy, right.1 z hz]
  · intro yes x hx
    obtain ⟨z,hz⟩ := source yes
    refine ⟨x-z,z,left.2 yes _ ?_,right.2 yes _ hz,sub_add_cancel x z⟩
    apply add_right_cancel (b := b)
    rw [← hz, ← map_add, sub_add_cancel, hx, hz]

def total (f : G →+ K) := ∀ b, ∃ z, f z = b

/-- Reusing a bank does not restrict the support of the dense column. -/
theorem bank {need : Prop} {f : G →+ K} {d : K} {v : G → Prop}
    (onto : need → total f) (dense : covers need f d v)
    (u : X → G → Prop) (name : X → K)
    (units : ∀ i, covers need f (name i) (u i)) :
    ∀ i, covers need f (name i + d) (sums (u i) v) :=
  fun i => addition (units i) dense (fun req => onto req d)

/-- The domain X contains the actual enabled images. The auxiliary
    correction is in the equation space, over a binary field. -/
theorem restore [Zero Z] (old : X → Z → K) (base : X → K)
    (oldZero : ∀ x, old x 0 = base x)
    (delta : Z → K) (binary : ∀ c, delta c + delta c = 0)
    (name : K) (x : X) (c : Z) :
    old x 0 = name + delta c ↔ base x + delta c = name := by
  rw [oldZero]
  constructor
  · intro h
    rw [h, add_assoc, binary, add_zero]
  · intro h
    rw [← h, add_assoc, binary, add_zero]

#print axioms addition
#print axioms bank
#print axioms restore
end NameBasis
