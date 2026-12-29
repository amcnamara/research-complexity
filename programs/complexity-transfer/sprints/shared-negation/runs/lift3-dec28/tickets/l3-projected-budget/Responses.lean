import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
Each enabled list gives equations on a local address.  A response at one
vertex satisfies its equations and the homogeneous equations at every
other vertex.  Regions supporting different responses may overlap.
-/
namespace ProjectedBudget
open Finset
abbrev Bit := ZMod 2

variable {V E S : Type*} [Fintype V] [AddCommMonoid E] [AddCommMonoid S]

/-- Every affine equation valid on the enabled list. -/
def Valid (L : Set S) (f : S →+ Bit) (b : Bit) : Prop :=
  ∀ x ∈ L, f x = b

/-- The zero extension of the edge word outside its chosen support is
already included in w.  No disjointness is assumed. -/
def Response (star : V → E →+ S) (L : V → Set S) (v : V) (w : E) : Prop :=
  ∀ u (f : S →+ Bit) b, Valid (L u) f b →
    (u = v → f (star u w) = b) ∧ (u ≠ v → f (star u w) = 0)

/-- The sum meets all local affine hulls simultaneously. -/
theorem sum_meets_hulls (star : V → E →+ S) (L : V → Set S) (w : V → E)
    (ok : ∀ v, Response star L v (w v)) :
    ∀ u (f : S →+ Bit) b, Valid (L u) f b →
      f (star u (∑ v, w v)) = b := by
  classical
  intro u f b hv
  rw [map_sum, map_sum, sum_eq_single u]
  · exact (ok u u f b hv).1 rfl
  · intro v _ hvu
    exact (ok v u f b hv).2 (Ne.symm hvu)
  · simp

/-- A common table word has incident linear parts cancelling on every
edge assignment and odd total right side. -/
theorem rejects_table (star : V → E →+ S) (L : V → Set S)
    (f : V → S →+ Bit) (b : V → Bit) (cover : ∀ u, Valid (L u) (f u) (b u))
    (cancel : ∀ z, ∑ u, f u (star u z) = 0) (odd : ∑ u, b u = 1) :
    ¬ ∀ v, ∃ w, Response star L v w := by
  intro h
  choose w ok using h
  have hzero : (1 : Bit) = 0 := calc
    1 = ∑ u, b u := odd.symm
    _ = ∑ u, f u (star u (∑ v, w v)) :=
      sum_congr rfl fun u _ => (sum_meets_hulls star L w ok u (f u) (b u) (cover u)).symm
    _ = 0 := cancel _
  exact one_ne_zero hzero

#print axioms sum_meets_hulls
#print axioms rejects_table
end ProjectedBudget
