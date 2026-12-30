import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Isolation
open Finset

/-- A losing bit has zero cost exactly at an all-one opposite bit with
the cancelling sign. The row statement follows by summing nonnegative costs. -/
theorem zeroEntry (y e : ℝ) (hy : y = 0 ∨ y = 1) (he : e = -1 ∨ e = 1) :
    0 ≤ 1+e*y ∧ (1+e*y = 0 ↔ (y = 1 ∧ e = -1)) := by
  rcases hy with rfl | rfl <;> rcases he with rfl | rfl <;> norm_num

theorem cubeTerm (h x : ℝ) (hh : -1 ≤ h) (hl : 0 ≤ x) (hu : x ≤ 1) :
    1+h*x = (1-x) + (1+h)*x ∧ 0 ≤ 1+h*x := by
  constructor
  · ring
  · nlinarith [mul_nonneg (by linarith : 0 ≤ 1+h) hl]

/-- A single budget bound prevents residual slacks at zero scale. -/
theorem noSlack {ι : Type*} (I : Finset ι) (f : ι → ℝ)
    (hp : ∀ i ∈ I, 0 ≤ f i) (hz : ∑ i ∈ I, f i ≤ 0) :
    ∀ i ∈ I, f i = 0 := by
  intro i hi
  exact le_antisymm ((single_le_sum hp hi).trans hz) (hp i hi)

/-- A binary output in a mixture fixes that coordinate in every
positive component. This applies to labels and both banks. -/
theorem binaryComponent (x y z t : ℝ) (ht : 0 < t) (hu : t ≤ 1)
    (hx : 0 ≤ x) (hx' : x ≤ 1) (hy : 0 ≤ y) (hy' : y ≤ 1)
    (hz : z = 0 ∨ z = 1) (h : z = t*x+(1-t)*y) : x = z := by
  rcases hz with rfl | rfl
  · by_contra hn
    nlinarith [mul_pos ht (lt_of_le_of_ne hx (Ne.symm hn)),
      mul_nonneg (sub_nonneg.mpr hu) hy]
  · by_contra hn
    nlinarith [mul_pos ht (sub_pos.mpr (lt_of_le_of_ne hx' hn)),
      mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hy')]

/-- One new subgap keeps an arc from the old hub.
Only one of its arcs and at most two from the other subgap are new. -/
theorem newArcs {ι : Type*} [DecidableEq ι] (old new p q : Finset ι)
    (hp : p.card ≤ 1) (hq : q.card ≤ 2) (hs : new \ old ⊆ p ∪ q) :
    (new \ old).card ≤ 3 := by
  exact (card_le_card hs).trans ((card_union_le p q).trans (Nat.add_le_add hp hq))

/-- An all-ones indicator invalidates signed extension along a sparse ray. -/
theorem cutoff (z : ℝ) (hz : 0 ≤ z) (hs : 0 ≤ 1-z) :
    |1-z| ≤ 1 := by
  rw [abs_of_nonneg hs]
  linarith

#print axioms zeroEntry
#print axioms cubeTerm
#print axioms noSlack
#print axioms binaryComponent
#print axioms newArcs
#print axioms cutoff

end Isolation
