import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace SeedTesting

/-- Given a scalar statistic at each row with first and second moments m and u,
the excess single-draw variance over the mean within-row variance is nonnegative. -/
theorem stratify {ι : Type*} (s : Finset ι) (p m u : ι → ℝ) (a : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (h : ∑ i ∈ s, p i = 1)
    (hm : ∑ i ∈ s, p i * m i = a) :
    ∑ i ∈ s, p i * (u i - (m i)^2) ≤ (∑ i ∈ s, p i * u i) - a^2 := by
  have hgap : ∑ i ∈ s, p i * (m i - a)^2 =
      (∑ i ∈ s, p i * u i) - (∑ i ∈ s, p i * (u i - (m i)^2))
        - 2*a*(∑ i ∈ s, p i * m i) + a^2*(∑ i ∈ s, p i) := by
    simp only [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [hm, h] at hgap
  have hn : 0 ≤ ∑ i ∈ s, p i * (m i - a)^2 :=
    Finset.sum_nonneg fun i hi => mul_nonneg (hp i hi) (sq_nonneg _)
  linarith

#print axioms stratify
end SeedTesting
