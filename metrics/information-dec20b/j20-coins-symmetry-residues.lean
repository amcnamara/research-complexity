import Mathlib.Tactic.Abel
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReportResidues
open Finset

/-- An arbitrary report phase on a pair of columns detects a two-row
swap exactly through the variation across rows of the phase quotient. -/
theorem swap {M : Type*} [AddCommGroup M] {I : Type*} (f g : I → M)
    (i : I) :
    (∀ j k, f j + g k - g j - f k = 0) ↔ ∀ j, f j - g j = f i - g i := by
  have h (j k : I) : f j + g k - g j - f k = (f j - g j) - (f k - g k) := by
    simp only [sub_eq_add_neg, neg_add_rev, neg_neg]
    abel
  simp only [h, sub_eq_zero]
  exact ⟨fun a j => a j i, fun a j k => (a j).trans (a k).symm⟩

/-- One incoming point per source coset, the mass factor in (6). -/
theorem incoming {I : Type*} (s : Finset I) (p : I → ℝ)
    (cell eps original group subgroup : ℝ)
    (hs : 0 < subgroup) (hc : (s.card : ℝ) * subgroup = group)
    (small : ∀ i ∈ s, (1-eps)*original ≤ p i) (he : cell = 1/subgroup) :
    (1-eps) * group * original * cell ≤ ∑ i ∈ s, p i := by
  have l : ∑ _i ∈ s, (1-eps)*original ≤ ∑ i ∈ s, p i := sum_le_sum small
  rw [sum_const, nsmul_eq_mul] at l
  rw [he, ← hc, ← mul_div_assoc, mul_one]
  exact (div_le_iff₀ hs).mpr (by nlinarith [mul_le_mul_of_nonneg_right l hs.le])

/-- Conditioning on the residue supplied jointly by two independent
halves. The likelihood ratio bound is uniform in that residue. -/
theorem halves (p g den num : ℝ) (hp : 0 ≤ p) (hd : 0 < den)
    (lower : g ≤ den) (upper : num ≤ 2*g*p) : num / den ≤ 2*p := by
  exact (div_le_iff₀ hd).mpr (by nlinarith)

#print axioms swap
#print axioms incoming
#print axioms halves
end ReportResidues
