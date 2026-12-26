import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SlotOverlap

open Finset
variable {ι : Type*}

/-- For independent repeated edge positions, only matching sets in
the two orthogonal expansions survive expectation. -/
theorem diagonal (s : Finset ι) [DecidableEq ι] (a r : ι → ℝ) :
    (∑ i ∈ s, ∑ j ∈ s, if i = j then a i * a j * r i else (0:ℝ)) =
    ∑ i ∈ s, a i ^ 2 * r i := by
  apply sum_congr rfl
  intro i hi
  simp [hi, pow_two]

/-- The equal density contribution for tuples of disjoint edges
cancels against the mean for intersecting tuples. -/
theorem disjointMean (p d c K : ℝ)
    (pp : 0 ≤ p) (small : p ≤ 1/2)
    (avg : (1-p)*d+p*c = 0) (h : |c| ≤ K) :
    |d| ≤ 2*p*K := by
  have hh : |(1-p)*d| = |p*c| := by
    rw [show (1-p)*d = -(p*c) by linarith, abs_neg]
  rw [abs_mul, abs_mul, abs_of_nonneg (show 0 ≤ 1-p by linarith), abs_of_nonneg pp] at hh
  nlinarith only [hh, mul_le_mul_of_nonneg_left h pp,
    mul_le_mul_of_nonneg_right small (abs_nonneg d)]

/-- A common first derivative in every part size contributes zero. -/
theorem cancel (s : Finset ι) (a b : ι → ℝ) (c : ℝ)
    (mass : ∑ i ∈ s, a i = ∑ i ∈ s, b i) :
    ∑ i ∈ s, c*(a i-b i) = 0 := by
  rw [← mul_sum, sum_sub_distrib, mass, sub_self, mul_zero]

/-- The response can be any bounded function of polynomially many
slots. The total Fourier mass controls the sum without a slot factor. -/
theorem combine (s : Finset ι) (w d : ι → ℝ) (K : ℝ) (k0 : 0 ≤ K)
    (hw : ∀ i ∈ s, 0 ≤ w i) (mass : ∑ i ∈ s, w i ≤ 1)
    (hd : ∀ i ∈ s, d i ≤ K) : ∑ i ∈ s, w i * d i ≤ K := by
  calc
    _ ≤ ∑ i ∈ s, w i * K :=
      sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (hd i hi) (hw i hi))
    _ ≤ K := by rw [← sum_mul]; exact mul_le_of_le_one_left k0 mass

#print axioms diagonal
#print axioms disjointMean
#print axioms cancel
#print axioms combine

end SlotOverlap
