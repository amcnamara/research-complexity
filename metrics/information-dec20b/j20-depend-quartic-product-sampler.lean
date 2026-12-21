import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace QuarticProductSampler
open Finset

/-- Normalizing a small tilt measured in the original law. -/
theorem tilt (a m v : ℝ) (ha : a < 1) (hm : 1-a ≤ m) (hv : 0 ≤ v)
    (h : m*v ≤ a) : v ≤ a/(1-a) := by
  apply (le_div_iff₀ (by linarith : 0 < 1-a)).mpr
  nlinarith

/-- Accumulation under the nonexpansive drift, after taking expectations. -/
theorem accumulate (e : ℕ → ℝ) (c : ℝ) (h : e 0 = 0)
    (s : ∀ i, e (i+1) ≤ e i + c) (k : ℕ) : e k ≤ (k:ℝ)*c := by
  induction k with
  | zero => simp [h]
  | succ k ih =>
    rw [Nat.cast_succ]
    linarith [s k]

/-- Cost of approximating plus probabilities by dyadics. -/
theorem rounded (a b d : ℝ) (h : |b-a| ≤ 2*d) :
    b^2 ≤ 2*a^2 + 8*d^2 := by
  have hs := pow_le_pow_left₀ (abs_nonneg _) h 2
  rw [sq_abs] at hs
  nlinarith [sq_nonneg (b-2*a)]

/-- For each atom sum centered densities over the address set.
    Pairwise independence over omitted signs gives the hypothesis. -/
theorem diagonal {α β : Type*} (s : Finset α) (w : Finset β) (f : α → β → ℝ)
    (h : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ∑ r ∈ w, f i r * f j r = 0) :
    ∑ r ∈ w, (∑ i ∈ s, f i r)^2 = ∑ i ∈ s, ∑ r ∈ w, (f i r)^2 := by
  simp_rw [pow_two, Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl ?_
  intro i hi
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_eq_single_of_mem i hi (fun j hj hne => h i hi j hj (Ne.symm hne))

#print axioms tilt
#print axioms accumulate
#print axioms rounded
#print axioms diagonal
end QuarticProductSampler
