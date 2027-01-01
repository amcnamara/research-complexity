import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixturePatterns

/-- Outside the reference list a farthest score is an affine
    offset, even at a tie between nearest centers. -/
theorem farthest (x y gap : ℝ) (h : |x-y| = gap) :
    x = y + gap ∨ x = y - gap := by
  rcases le_total 0 (x-y) with hp | hn
  · rw [abs_of_nonneg hp] at h
    exact Or.inl (by linarith)
  · rw [abs_of_nonpos hn] at h
    exact Or.inr (by linarith)

/-- Incorrect ties at the rounding boundary still cost a quarter. -/
theorem rounding (a v : ℝ) (ha : a = 0 ∨ a = 1) :
    |a - (if v < 1/2 then 0 else 1)| ≤ 4 * (a-v)^2 := by
  rcases ha with rfl | rfl <;> split_ifs with h
  · simp [sq_nonneg]
  · norm_num
    nlinarith
  · norm_num
    nlinarith
  · simp [sq_nonneg]

/-- This is the error identity for a weighted list of masks. -/
theorem gram {I J : Type} [Fintype I] [Fintype J]
    (a : I → J → ℝ) (mass : J → ℝ) (c : I → ℝ) :
    (∑ i, c i * ∑ j, mass j * a i j * (∑ l, c l * a l j)) =
    ∑ j, mass j * (∑ l, c l * a l j)^2 := by
  conv_lhs =>
    arg 2
    ext i
    rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro j _
  rw [pow_two, ← mul_assoc, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem mean_rounding {J : Type} [Fintype J]
    (a v mass : J → ℝ) (ha : ∀ j, a j = 0 ∨ a j = 1)
    (hm : ∀ j, 0 ≤ mass j) :
    (∑ j, mass j * |a j - (if v j < 1/2 then 0 else 1)|) ≤
    4 * ∑ j, mass j * (a j-v j)^2 := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun j _ =>
    (mul_le_mul_of_nonneg_left (rounding _ _ (ha j)) (hm j)).trans_eq (by ring)

/-- The common scalar separation pays even a tiny disagreement. -/
theorem margin (C ξ k E z p : ℝ) (hC : 0 < C) (hx : 0 < ξ) (hk : 0 ≤ k)
    (bound : E ≤ 4 * (C*z)) (separated : ξ*z ≤ p) :
    0 ≤ (4*C*k/ξ)*p - k*E := by
  rw [div_mul_eq_mul_div, sub_nonneg, le_div_iff₀ hx]
  have h1 := mul_le_mul_of_nonneg_left bound (mul_nonneg hk hx.le)
  have h2 := mul_le_mul_of_nonneg_left separated
    (mul_nonneg (show 0 ≤ 4*C by linarith) hk)
  linarith

theorem terminal (K k p E : ℝ) (h : 0 ≤ K*p - k*E) :
    0 ≤ K*p - k*E ∧ K*p - k*E + k*E = K*p := by
  constructor
  · exact h
  · ring

#print axioms farthest
#print axioms rounding
#print axioms gram
#print axioms mean_rounding
#print axioms margin
#print axioms terminal
end MixturePatterns
