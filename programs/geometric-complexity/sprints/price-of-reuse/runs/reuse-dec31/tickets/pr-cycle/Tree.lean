import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local charge, summation, and scaling in the guarded Hamming argument. -/
namespace ReuseTree

/-- a averages squared row factors. m is the square of the ratio of
the mean to the maximum, and u is the average of its child analogues.
R is the square root of the coefficient in the cube inequality. -/
theorem local_charge (a m q u p R z : ℝ)
    (ha : 0 ≤ a) (hu : 0 ≤ u) (hp : 0 ≤ p) (hR : 0 < R)
    (hm : m ≤ q * u) (hcube : q * a ≤ R^2 * (1 - q))
    (hz : z^2 ≤ p * (m * a)) :
    2 * z ≤ R * (p + (u - m)) := by
  have h : m * a ≤ R^2 * (u - m) := calc
    _ ≤ (q * u) * a := mul_le_mul_of_nonneg_right hm ha
    _ = u * (q * a) := by ring
    _ ≤ u * (R^2 * (1 - q)) := mul_le_mul_of_nonneg_left hcube hu
    _ = R^2 * (u - q * u) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left (sub_le_sub_left hm u) (sq_nonneg _)
  have hz' : z^2 ≤ p * (R^2 * (u - m)) :=
    hz.trans (mul_le_mul_of_nonneg_left h hp)
  have hs : (2 * z)^2 ≤ (R * (p + (u - m)))^2 := by
    nlinarith [sq_nonneg (R * (p - (u - m)))]
  have hr : 0 ≤ u - m := by
    by_contra hh
    have ht := mul_neg_of_pos_of_neg (pow_pos hR 2) (not_le.mp hh)
    by_cases hnon : 0 ≤ m
    · exact (not_lt.mpr (mul_nonneg hnon ha)) (lt_of_le_of_lt h ht)
    · linarith
  by_contra he
  have ht : 0 ≤ R * (p + (u - m)) := mul_nonneg hR.le (add_nonneg hp hr)
  nlinarith [mul_pos (sub_pos.mpr (not_le.mp he))
    (show 0 < 2*z + R * (p + (u - m)) by linarith)]

/-- w contains prefix probabilities. The two budgets are the disjoint
support bound and the telescoped difference of second moments. -/
theorem total_charge {ι : Type*} [Fintype ι] (w z p f : ι → ℝ) (R : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hr : 0 ≤ R)
    (h : ∀ i, 2 * z i ≤ R * (p i + f i))
    (hp : ∑ i, w i * p i ≤ 1) (hf : ∑ i, w i * f i ≤ 1) :
    ∑ i, w i * z i ≤ R := by
  have hsum : 2 * ∑ i, w i * z i ≤ R * ((∑ i, w i * p i) + ∑ i, w i * f i) := by
    rw [← Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i _
    calc
      _ = w i * (2 * z i) := by ring
      _ ≤ w i * (R * (p i + f i)) := mul_le_mul_of_nonneg_left (h i) (hw i)
      _ = _ := by ring
  linarith [mul_le_mul_of_nonneg_left (add_le_add hp hf) hr]

/-- The crossing from one stage to the next is allowed in both directions
once the row scaling ratio K is at least the within-stage bound R. -/
theorem join_stages (u v s R K : ℝ) (hu : 0 ≤ u) (hv : v ≤ 1)
    (hs : 0 ≤ s) (hR : 1 ≤ R) (hK : R ≤ K) (hrow : u ≤ R * s) :
    u * v / K ≤ s ∧ K * (u * v) ≤ K^2 * s := by
  have hk : 0 < K := by linarith
  have h : u * v ≤ K * s := calc
    _ ≤ u * 1 := mul_le_mul_of_nonneg_left hv hu
    _ = u := mul_one _
    _ ≤ R * s := hrow
    _ ≤ _ := mul_le_mul_of_nonneg_right hK hs
  constructor
  · exact (div_le_iff₀ hk).mpr (by rwa [mul_comm s])
  · rw [pow_two, mul_assoc]
    exact mul_le_mul_of_nonneg_left h hk.le

#print axioms local_charge
#print axioms total_charge
#print axioms join_stages
end ReuseTree
