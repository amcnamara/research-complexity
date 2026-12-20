import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

namespace BinaryWire
open Finset

/-- On a complementary pair, m is the modulus for the tested input,
n for the other input. r is the action norm of the undilated observable. -/
theorem pairLoss (u m n r a gap : ℝ)
    (whole : m + n ≤ u) (deleted : n + gap ≤ u)
    (score : a ≤ m * r + n) (r0 : 0 ≤ r) (r1 : r ≤ 1)
    (good : 0 ≤ gap) :
    gap * (1 - r ^ 2) ≤ 2 * (u - a) := by
  have h : gap * (1 - r) ≤ u - a := by
    linarith [mul_le_mul_of_nonneg_right whole r0,
      mul_le_mul_of_nonneg_right deleted (sub_nonneg.mpr r1)]
  linarith [mul_nonneg good (sq_nonneg (1-r))]

/-- Average the pair estimate without dependence on the number of blocks. -/
theorem average {ι : Type*} (S : Finset ι) (w r a : ι → ℝ)
    (gap u : ℝ) (hw : ∀ i ∈ S, 0 ≤ w i)
    (mass : ∑ i ∈ S, w i = 1)
    (h : ∀ i ∈ S, gap * (1 - r i ^ 2) ≤ 2 * (u - a i)) :
    gap * (1 - ∑ i ∈ S, w i * r i ^ 2) ≤ 2 * (u - ∑ i ∈ S, w i * a i) := by
  have aux := sum_le_sum (s := S) (fun i hi =>
    mul_le_mul_of_nonneg_left (h i hi) (hw i hi))
  simp only [mul_left_comm (w _) gap, mul_left_comm (w _) (2 : ℝ),
    ← mul_sum, mul_sub, mul_one, sum_sub_distrib, ← sum_mul, mass, one_mul] at aux
  simpa only [mul_sub, mul_one] using aux

/-- The interference estimate with a game-dependent constant. -/
theorem gain {E ι : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (I : Finset ι) (v w : ι → E) (u a b L K : ℝ) (pos : 0 < K)
    (forward : ∑ i ∈ I, ‖v i‖ ^ 2 ≤ L)
    (reverse : ∑ i ∈ I, ‖w i‖ ^ 2 ≤ K * (u-a))
    (expansion : b ≤ a + L + 2 * ∑ i ∈ I, @inner ℝ E _ (v i) (w i)) :
    b ≤ u + (1+K)*L := by
  have aux : ∑ i ∈ I, (2*K) * @inner ℝ E _ (v i) (w i) ≤
      ∑ i ∈ I, (K^2 * ‖v i‖ ^ 2 + ‖w i‖ ^ 2) := by
    apply sum_le_sum
    intro i _
    nlinarith [mul_le_mul_of_nonneg_left (real_inner_le_norm (v i) (w i)) pos.le,
      sq_nonneg (K * ‖v i‖ - ‖w i‖)]
  rw [← mul_sum, sum_add_distrib, ← mul_sum] at aux
  apply le_of_mul_le_mul_left _ pos
  linarith [mul_le_mul_of_nonneg_left forward (sq_nonneg K),
    mul_le_mul_of_nonneg_left expansion pos.le]

/-- Supporting quadratic certificate for the iid Bernoulli(2/3) AND game. -/
theorem andBound (x t s : ℝ) (hx : x ≤ 1) (ht : 3 ≤ t)
    (ht2 : t^2 = 10) (hs : s^2 = 41 - 24*x - 16*x^2) :
    5 + 4*x + 2*s ≤ 2 + 5*t := by
  have h : (5*t-3-4*x)^2 - (2*s)^2 = 5*(4*x+3-t)^2 := by
    linarith
  nlinarith [sq_nonneg (4*x+3-t)]

#print axioms pairLoss
#print axioms average
#print axioms gain
#print axioms andBound
end BinaryWire
