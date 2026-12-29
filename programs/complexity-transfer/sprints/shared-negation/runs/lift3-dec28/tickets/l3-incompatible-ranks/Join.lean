import Mathlib.Algebra.Group.Basic
import Mathlib.Data.Set.Basic

namespace JointProjection
variable {G : Type} [AddCommGroup G]

def plus (A B : Set G) : Set G :=
  {t | ∃ a ∈ A, ∃ b ∈ B, a + b = t}

/-- On a permitted parent state, trimming either child by the
sum obtainable on its complement leaves the same answer. -/
theorem join (A B U V W : Set G) (au : A ⊆ U) (bv : B ⊆ V)
    (t : G) (other : -t ∈ W) :
    t ∈ plus A B ↔
    t ∈ plus {a ∈ A | -a ∈ plus V W} {b ∈ B | -b ∈ plus U W} := by
  constructor
  · rintro ⟨a, ha, b, hb, e⟩
    have ea : b + -t = -a := by
      rw [← e, neg_add_rev, ← add_assoc, add_neg_cancel, zero_add]
    have eb : a + -t = -b := by
      rw [← e, add_comm a b, neg_add_rev, ← add_assoc, add_neg_cancel, zero_add]
    exact ⟨a, ⟨ha,b,bv hb,-t,other,ea⟩, b, ⟨hb,a,au ha,-t,other,eb⟩,e⟩
  · rintro ⟨a, ha, b, hb, e⟩
    exact ⟨a, ha.1, b, hb.1, e⟩

/-- Shift a whole relation by a chosen decomposition. -/
theorem shifted (a b x y : G) :
    (a - x) + (b - y) = 0 ↔ a + b = x + y := by
  rw [sub_add_sub_comm, sub_eq_zero]

theorem gated (a b f : Prop) (ok : a) (one : ¬ b) :
    b ∨ (a ∧ f) ↔ f := by simp [ok,one]

#print axioms join
#print axioms shifted
#print axioms gated
end JointProjection
