import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MinimizingCompletions

open Finset

/-- A single finite conditional class of (26) and (27).
z i evaluates one translation on the ith larger price. The two
premises are optimality at the mean and legality of the mean lift. -/
theorem meanComparison {ι : Type*} (s : Finset ι)
    (μ h z o F : ι → ℝ) (support minimum : ℝ)
    (atMean : ∑ i ∈ s, μ i * z i = support)
    (legal : minimum ≤ support) :
    (∑ i ∈ s, μ i * (h i - z i - o i)) ≤
      (∑ i ∈ s, μ i * (h i - F i)) +
        ((∑ i ∈ s, μ i * F i) - minimum) - (∑ i ∈ s, μ i * o i) := by
  simp only [mul_sub, sum_sub_distrib]
  linarith

/-- A zero-loss word pays the entire offset, leaving a nonnegative shift. -/
theorem removePayment (H Z payment L : ℝ) (pay : payment ≤ H - Z) :
    0 ≤ H - Z - payment ∧
      (L + H - Z) - payment = L + (H - Z - payment) := by
  exact ⟨sub_nonneg.mpr pay, by ring⟩

/-- Express the midpoint as a combination of any query on the chord
and the farther endpoint. The weight on the query is at least one half. -/
theorem midpointDeficit (gap mid r B : ℝ) (nn : 0 ≤ gap)
    (half : 1/2 ≤ r) (concave : r*gap ≤ mid) (cap : mid ≤ B) :
    gap ≤ 2*B := by
  linarith [mul_le_mul_of_nonneg_right half nn]

#print axioms meanComparison
#print axioms removePayment
#print axioms midpointDeficit

end MinimizingCompletions
