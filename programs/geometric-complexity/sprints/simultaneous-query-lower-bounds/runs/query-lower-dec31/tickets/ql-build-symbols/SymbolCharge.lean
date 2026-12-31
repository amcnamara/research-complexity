import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset Real

namespace SymbolCharge

/-- One positive term of the relative entropy estimate with the mass
correction that disappears upon summation. -/
theorem logTerm {p s : ℝ} (hp : 0 < p) (hs : 0 < s) :
    (√s - √p)^2 ≤ p * log (p / s) + s - p := by
  have hp' := sqrt_pos.2 hp
  have h := log_le_sub_one_of_pos (div_pos (sqrt_pos.2 hs) hp')
  rw [log_div (sqrt_pos.2 hs).ne' hp'.ne', log_sqrt hs.le, log_sqrt hp.le] at h
  have t := mul_le_mul_of_nonneg_left h hp'.le
  rw [mul_sub _ (_ / √p) 1, mul_div_cancel₀ _ hp'.ne', mul_one] at t
  have u := mul_le_mul_of_nonneg_left t hp'.le
  rw [← mul_assoc, mul_self_sqrt hp.le] at u
  rw [log_div hp.ne' hs.ne']
  nlinarith only [u, sq_sqrt hp.le, sq_sqrt hs.le]

variable {A B H : Type*} [Fintype A] [Fintype B] [Fintype H]

/-- Restrict to letters of positive probability. -/
theorem divergence (p s : B → ℝ) (hp : ∀ b, 0 < p b) (hs : ∀ b, 0 < s b)
    (pn : ∑ b, p b = 1) (sn : ∑ b, s b = 1) :
    ∑ b, (√(s b) - √(p b))^2 ≤ ∑ b, p b * log (p b / s b) := by
  calc
    _ ≤ ∑ b, (p b * log (p b / s b) + s b - p b) :=
      sum_le_sum fun b _ => logTerm (hp b) (hs b)
    _ = _ := by rw [sum_sub_distrib, sum_add_distrib, pn, sn, add_sub_cancel_right]

/-- t is the regularized cell mass B M, r the conditional law, and
s the smoothed law occurring in the potential. -/
theorem smooth {r p s t : ℝ} (hp : 0 ≤ p) (hs : 0 ≤ s) (hr : 0 ≤ r)
    (ht : 1 ≤ t) (mix : (1 + t) * s = p + t * r) :
    r ≤ 4 * p + 4 * (√s - √p)^2 := by
  have a : r ≤ 2 * s := by
    apply le_of_mul_le_mul_left _ (show 0 < 1 + t by linarith)
    nlinarith only [mix, hp, mul_nonneg (sub_nonneg.mpr ht) hr]
  nlinarith only [a, sq_sqrt hp, sq_sqrt hs, sq_nonneg (√s - 2 * √p)]

/-- For a pair of slots, bound the sum of squared scalar overlaps.
A zero row of y allows a missing or inactive symbol. -/
theorem overlap (p : B → ℝ) (r d y z : A → B → ℝ)
    (hp : ∀ b, 0 ≤ p b) (pn : ∑ b, p b ≤ 1)
    (hy : ∀ a b, 0 ≤ y a b) (hy' : ∀ a b, y a b ≤ 1)
    (yn : ∀ b, ∑ a, y a b ≤ 1)
    (hd : ∀ a b, 0 ≤ d a b) (est : ∀ a b, r a b ≤ 4 * p b + 4 * d a b)
    (cs : ∀ a b, z a b ≤ r a b * y a b) :
    ∑ a, ∑ b, z a b ≤ 4 + 4 * ∑ a, ∑ b, d a b := by
  have bnd : ∀ a b, z a b ≤ 4 * p b * y a b + 4 * d a b := by
    intro a b
    refine (cs a b).trans ?_
    have q := mul_le_mul_of_nonneg_right (est a b) (hy a b)
    rw [add_mul] at q
    exact q.trans (add_le_add le_rfl
      (mul_le_of_le_one_right (by linarith [hd a b]) (hy' a b)))
  have base : ∑ a, ∑ b, 4 * p b * y a b ≤ 4 := by
    rw [sum_comm]
    simp_rw [← mul_sum]
    calc
      _ ≤ ∑ b, 4 * p b := sum_le_sum fun b _ =>
        mul_le_of_le_one_right (by linarith [hp b]) (yn b)
      _ ≤ 4 := by rw [← mul_sum]; linarith
  calc
    _ ≤ ∑ a, ∑ b, (4 * p b * y a b + 4 * d a b) :=
      sum_le_sum fun a _ => sum_le_sum fun b _ => bnd a b
    _ ≤ _ := by
      simp_rw [sum_add_distrib, ← mul_sum]
      exact add_le_add base le_rfl

/-- Charge each ordered off-diagonal overlap to its two endpoints.
Set the diagonal entries of z to zero. -/
theorem cover (z c : H → H → ℝ) (w : H → ℝ) (K : ℝ)
    (hw : ∀ h, 0 ≤ w h) (hz : ∀ h g, 0 ≤ z h g)
    (sym : ∀ h g, z h g = z g h)
    (bound : ∀ h, ∑ g, z h g ≤ K)
    (cost : ∀ h g, c h g ≤ w h + w g) :
    ∑ h, ∑ g, c h g * z h g ≤ 2 * (∑ h, w h) * K := by
  have left : ∑ h, ∑ g, w h * z h g ≤ (∑ h, w h) * K := by
    rw [sum_mul]
    exact sum_le_sum fun h _ => by
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (bound h) (hw h)
  have right : ∑ h, ∑ g, w g * z h g ≤ (∑ h, w h) * K := by
    rw [sum_comm]
    conv_lhs =>
      enter [2, g, 2, h]
      rw [sym h g]
    exact left
  calc
    _ ≤ ∑ h, ∑ g, (w h + w g) * z h g :=
      sum_le_sum fun h _ => sum_le_sum fun g _ =>
        mul_le_mul_of_nonneg_right (cost h g) (hz h g)
    _ ≤ _ := by simp_rw [add_mul, sum_add_distrib]; linarith

#print axioms logTerm
#print axioms divergence
#print axioms smooth
#print axioms overlap
#print axioms cover

end SymbolCharge
