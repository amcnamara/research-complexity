import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Posterior second moments in a cell split on a right site. -/
namespace NativeCover
open Finset

lemma mixture (p a b q : ℝ) (hp : p = q*a + (1-q)*b) :
    q*a^2 + (1-q)*b^2 = p^2 + q*(a-p)^2 + (1-q)*(b-p)^2 := by
  rw [hp]
  ring

/-- The bit is on with probability q, with new membership probabilities a.
An endpoint is initially uncertain but rarely absent when the bit is on. -/
theorem single_gain {p a b q ε : ℝ} (pos : 0 < ε) (mass : ε ≤ q) (top : q ≤ 1)
    (hp : p = q*a + (1-q)*b) (prob : a ≤ 1)
    (weak : p ≤ 1-ε) (rare : q*(1-a) ≤ ε^2/2) :
    p^2 + ε^3/4 ≤ q*a^2 + (1-q)*b^2 := by
  have high : 1-ε/2 ≤ a := by
    have h := (mul_le_mul_of_nonneg_right mass (sub_nonneg.mpr prob)).trans rare
    by_contra! low
    nlinarith [mul_lt_mul_of_pos_left low pos]
  have gap : ε/2 ≤ a-p := by linarith
  have hs : (ε/2)^2 ≤ (a-p)^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr gap)
      (show 0 ≤ (a-p) + ε/2 by linarith)]
  have gain := mul_le_mul mass hs (sq_nonneg _) (pos.le.trans mass)
  rw [mixture p a b q hp]
  nlinarith [mul_nonneg (sub_nonneg.mpr top) (sq_nonneg (b-p))]

/-- The posterior sum of squares increases in conditional expectation by
at least the number of distinct certified weak endpoints times ε^3/4. -/
theorem split_gain {A : Type*} [Fintype A] (p a b : A → ℝ) (D : Finset A)
    {q ε : ℝ} (pos : 0 < ε) (mass : ε ≤ q) (top : q ≤ 1)
    (hp : ∀ i, p i = q*a i + (1-q)*b i) (prob : ∀ i, a i ≤ 1)
    (weak : ∀ i ∈ D, p i ≤ 1-ε) (rare : ∀ i ∈ D, q*(1-a i) ≤ ε^2/2) :
    (∑ i, (p i)^2) + D.card * (ε^3/4) ≤
      q * (∑ i, (a i)^2) + (1-q) * (∑ i, (b i)^2) := by
  classical
  let g (i : A) := q * (a i)^2 + (1-q) * (b i)^2 - (p i)^2
  have nn (i : A) : 0 ≤ g i := by
    dsimp [g]
    rw [mixture _ _ _ _ (hp i)]
    linarith [mul_nonneg (pos.le.trans mass) (sq_nonneg (a i-p i)),
      mul_nonneg (sub_nonneg.mpr top) (sq_nonneg (b i-p i))]
  have low : ∑ _i ∈ D, ε^3/4 ≤ ∑ i, g i := by
    refine le_trans ?_ (sum_le_sum_of_subset_of_nonneg (subset_univ D)
      (fun i _ _ => nn i))
    apply sum_le_sum
    intro i hi
    exact le_sub_iff_add_le'.mpr
      (single_gain pos mass top (hp i) (prob i) (weak i hi) (rare i hi))
  simp only [g, sum_const, nsmul_eq_mul, sum_sub_distrib, sum_add_distrib, ← mul_sum] at low
  exact le_sub_iff_add_le'.mp low

#print axioms single_gain
#print axioms split_gain
end NativeCover
