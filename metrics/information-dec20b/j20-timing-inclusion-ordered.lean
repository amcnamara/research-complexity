import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Data.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace OrderedTests

/-- After discarding the unused output mass, both call and put
    objectives of a subexperiment are bounded simultaneously. -/
theorem subexperiment {ι κ : Type} [Fintype ι] [Fintype κ]
    (r : ι → ℝ) (k : ι → κ → ℝ)
    (hn : ∀ i j, 0 ≤ k i j) (cap : ∀ i, ∑ j, k i j ≤ 1) :
    (∑ j, max (∑ i, r i * k i j) 0) ≤ ∑ i, max (r i) 0 := by
  calc
    _ ≤ ∑ j, ∑ i, max (r i) 0 * k i j := by
      apply Finset.sum_le_sum
      intro j _
      exact max_le
        (Finset.sum_le_sum fun i _ =>
          mul_le_mul_of_nonneg_right (le_max_left _ _) (hn i j))
        (Finset.sum_nonneg fun i _ =>
          mul_nonneg (le_max_right _ _) (hn i j))
    _ = ∑ i, ∑ j, max (r i) 0 * k i j := Finset.sum_comm
    _ ≤ _ := by
      apply Finset.sum_le_sum
      intro i _
      rw [← Finset.mul_sum]
      exact mul_le_of_le_one_right (le_max_right _ _) (cap i)

theorem invert (a px pz m e : ℝ) (ha : 0 < a)
    (h : |a*px - a*m*pz| ≤ e) :
    |px-m*pz| ≤ e/a := by
  rw [le_div_iff₀ ha, mul_comm, ← abs_of_pos ha, ← abs_mul]
  simpa only [mul_sub, mul_assoc] using h

theorem joinBound (u v w b : ℝ)
    (hu : b*u ≤ w) (hv : b*v ≤ w) :
    b*max u v ≤ w := by
  rcases le_total u v with h | h
  · rwa [max_eq_right h]
  · rwa [max_eq_left h]

theorem pay (sy uy syb uyb slack : ℝ)
    (initial : sy ≤ uy + slack) (terminal : uyb ≤ syb) :
    sy-syb ≤ uy-uyb + slack := by linarith

#print axioms subexperiment
#print axioms invert
#print axioms joinBound
#print axioms pay
end OrderedTests
