import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Implications of support and strictness on one table of slacks. -/
open Finset
namespace BranchClosure

/-- A zero slack sum forces every positively used slot to vanish. -/
theorem slotZero {I : Type*} (S : Finset I) (u z : I → ℝ)
    (hu : ∀ i ∈ S, 0 ≤ u i) (hz : ∀ i ∈ S, 0 ≤ z i)
    (loss : ∑ i ∈ S, u i * z i = 0)
    (i : I) (hi : i ∈ S) (active : 0 < u i) : z i = 0 := by
  have le := single_le_sum (f := fun j => u j * z j)
    (fun j hj => mul_nonneg (hu j hj) (hz j hj)) hi
  rw [loss] at le
  by_contra h
  exact not_lt.mpr le (mul_pos active (lt_of_le_of_ne (hz i hi) (Ne.symm h)))

/-- When both nearby readings vanish, so does the normal displacement. -/
theorem bothSigns (cost shift eps : ℝ) (he : 0 < eps)
    (plus : cost + eps * shift = 0)
    (minus : cost - eps * shift = 0) : shift = 0 := by
  exact (mul_eq_zero.mp (show eps * shift = 0 by linarith)).resolve_left he.ne'

/-- A supporting functional on the row cone provides a simultaneous witness
off the exposed face. Its coefficient sum has no prescribed sign. -/
theorem strictWitness (z v s t : ℝ) (hz : 0 ≤ z) (hv : 0 < v)
    (ht : 0 < t) (hs : 0 < 1 - t*s) :
    0 < (1 - t*s)*z + t*v :=
  add_pos_of_nonneg_of_pos (mul_nonneg hs.le hz) (mul_pos ht hv)

/-- Strictness persists at the first boundary point of the displayed hull. -/
theorem strictSegment (x y t : ℝ) (hx : 0 < x) (hy : 0 ≤ y)
    (ht : 0 ≤ t) (hs : t < 1) : 0 < (1-t)*x + t*y :=
  add_pos_of_pos_of_nonneg (mul_pos (sub_pos.mpr hs) hx) (mul_nonneg ht hy)

/-- Order reflection uses the same tuple domain on the two faces. -/
theorem reflection {I X : Type*} (z : X → I → ℝ)
    (A B : Set X) (s t : Set I)
    (ha : ∀ x, x ∈ A ↔ ∀ i ∈ s, z x i = 0)
    (hb : ∀ i, i ∈ t ↔ ∀ x ∈ B, z x i = 0) :
    B ⊆ A ↔ s ⊆ t := by
  constructor
  · intro h i hi
    exact (hb i).mpr fun x hx => (ha x).mp (h hx) i hi
  · intro h x hx
    exact (ha x).mpr fun i hi => (hb i).mp (h hi) x hx

#print axioms slotZero
#print axioms bothSigns
#print axioms strictWitness
#print axioms strictSegment
#print axioms reflection

end BranchClosure
