import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PrivateCheck
open Finset

/-- On a complex circle x + i y, the likelihood factor of an adaptive
channel has a conditional squared modulus budget. -/
theorem complexFactor {I : Type*} (s : Finset I) (p d : I → ℝ)
    (x y m : ℝ) (hp : ∑ i ∈ s, p i = 1)
    (hd : ∑ i ∈ s, p i*d i = 0) (hv : ∑ i ∈ s, p i*(d i)^2 ≤ m^2) :
    ∑ i ∈ s, p i*((1 + x*d i)^2 + (y*d i)^2) ≤ 1 + m^2*(x^2+y^2) := by
  calc
    _ = (∑ i ∈ s, p i) + (∑ i ∈ s, p i*d i)*(2*x) +
        (∑ i ∈ s, p i*(d i)^2)*(x^2+y^2) := by
      rw [sum_mul, sum_mul, ← sum_add_distrib, ← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      ring
    _ ≤ _ := by
      rw [hp, hd, zero_mul, add_zero]
      exact add_le_add_left (mul_le_mul_of_nonneg_right hv
        (add_nonneg (sq_nonneg x) (sq_nonneg y))) _

/-- Two probabilities on the same bounded interval contribute
at most one power of the maximum support to a moment difference. -/
theorem diff (a b B : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hu : a ≤ B) (hv : b ≤ B) :
    |a-b| ≤ B := by
  exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- Tail after cancelling through L and evaluating at half radius. -/
theorem halfRadius (L n : ℕ) :
    (∑ j ∈ range n, ((1:ℝ)/2)^(L+1+j)) + ((1:ℝ)/2)^(L+n) = ((1:ℝ)/2)^L := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, Nat.add_right_comm L 1 n, Nat.add_succ, pow_succ, ← ih]
    ring

/-- Off-diagonal monomial covariances remain nonpositive. -/
theorem powerSign (x y t : ℝ) (h l : ℕ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (ht : 0 ≤ t) (hu : t ≤ 1) :
    x^h*y^l*(1-t)^min h l ≤ x^h*y^l := by
  exact mul_le_of_le_one_right (mul_nonneg (pow_nonneg hx h) (pow_nonneg hy l))
    (pow_le_one₀ (sub_nonneg.mpr hu) (by linarith))

#print axioms complexFactor
#print axioms diff
#print axioms halfRadius
#print axioms powerSign
end PrivateCheck
