import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace QuarticConverse
open Finset

-- A path in a single-site decision tree counts as one list entry.
theorem leaf_budget {ι : Type} [Fintype ι] (count : ι → ℕ) (d : ℕ)
    (h : ∀ i, count i ≤ 2 ^ d) :
    ∑ i, count i ≤ Fintype.card ι * 2 ^ d := by
  calc
    _ ≤ ∑ _i : ι, 2 ^ d := sum_le_sum fun i _ => h i
    _ = _ := by simp

-- The row weights of a nonnegative comparison matrix need not be bounded individually.
theorem common_point {ι : Type} [Fintype ι] (D H : ι → ι → ℝ) (peak : ι → ℝ)
    (hD : ∀ i j, 0 ≤ D i j) (hH : ∀ i j, |H i j| ≤ peak i) :
    ∑ i, ∑ j, D i j * |H i j| ≤ ∑ i, (∑ j, D i j) * peak i := by
  apply sum_le_sum
  intro i _
  rw [sum_mul]
  exact sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hH i j) (hD i j)

theorem variance_gap (s eig δ a : ℝ) (hs : 0 < s) (ha : 0 < a)
    (h : eig*a ≤ (1-δ/s)*a) : δ ≤ s*(1-eig) := by
  have h' : eig ≤ 1-δ/s := by nlinarith
  have key : δ/s ≤ 1-eig := by linarith
  rw [mul_comm]
  exact (div_le_iff₀ hs).mp key

theorem rare_mass (p q tv good err : ℝ) (hP : 1-err ≤ p)
    (hQ : q ≤ good * err + (1-good)) (hg : good ≤ 1)
    (he : 0 ≤ err) (htv : p-q ≤ tv) : good ≤ tv + 2*err := by
  nlinarith

#print axioms leaf_budget
#print axioms common_point
#print axioms variance_gap
#print axioms rare_mass
end QuarticConverse
