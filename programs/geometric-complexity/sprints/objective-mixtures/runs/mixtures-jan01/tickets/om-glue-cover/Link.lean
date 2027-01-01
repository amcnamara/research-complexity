import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureLink

open Finset

/-- Correcting the law by a difference of tight measures fixes the
    singleton of the reference atom as well as the other positions. -/
theorem corrected (base moving anchor ref eps : ℝ) :
    base + eps * (moving - (anchor + (moving - 3*ref) - (anchor - 3*ref))) = base := by
  ring

/-- Compare at any preimage on the whole generic tight face. -/
theorem compare (amount left right : ℝ) (h : 0 < amount) :
    0 ≤ amount * (left - right) ↔ right ≤ left := by
  rw [mul_nonneg_iff_of_pos_left h, sub_nonneg]

/-- Projection is normalized by the mass away from the tight face.
    The exposing functional has value h at one projected vertex. -/
theorem project {I : Type*} [Fintype I] (w a s : I → ℝ) (h : ℝ)
    (hw : ∀ i, 0 ≤ w i) (ha : ∀ i, 0 ≤ a i)
    (hs : ∀ i, s i ≤ h)
    (positive : 0 < ∑ i, w i * a i)
    (on_face : (∑ i, w i * a i * s i) = (∑ i, w i * a i) * h) :
    ∃ i, 0 < w i * a i ∧ s i = h := by
  have z : (∑ i, w i * a i * (h - s i)) = 0 := by
    simp_rw [mul_sub]
    rw [sum_sub_distrib, ← sum_mul, on_face, sub_self]
  by_contra! bad
  have hh : ∃ i, 0 < w i * a i := by
    by_contra! nh
    exact not_le_of_gt positive (sum_nonpos fun i _ => nh i)
  obtain ⟨j, hj⟩ := hh
  have hp := sub_pos.mpr (lt_of_le_of_ne (hs j) (bad j hj))
  have total := single_le_sum (f := fun i => w i * a i * (h-s i))
    (fun i _ => mul_nonneg (mul_nonneg (hw i) (ha i)) (sub_nonneg.mpr (hs i)))
    (mem_univ j)
  rw [z] at total
  exact not_lt_of_ge total (mul_pos hj hp)

/-- Both signs of each triple give this binary Fourier expansion. -/
theorem mono (a b c : ℝ) (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1)
    (hc : c = 1 ∨ c = -1) :
    1 + a*b + a*c + b*c = if a = b ∧ b = c then 4 else 0 := by
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;>
    rcases hc with rfl | rfl <;> norm_num

#print axioms corrected
#print axioms compare
#print axioms project
#print axioms mono

end MixtureLink
