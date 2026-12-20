import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace RareCylinders

/-- Weighted rank split. The first finite sum bounds the old restrictions
on the zero branch. The shifted sum bounds the restrictions multiplied
by the query indicator. -/
theorem weight {N : ℕ} (a b c : ℕ → ℝ) (v : ℝ)
    (h : ∀ i < N, b i + v*c i ≤ a i) :
    (∑ i ∈ Finset.range N, b i) + v * (∑ i ∈ Finset.range N, c i) ≤
    ∑ i ∈ Finset.range N, a i := by
  induction N with
  | zero => simp
  | succ n ih =>
    have old := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    simp only [Finset.sum_range_succ]
    linarith [h n (Nat.lt_succ_self n)]

/-- The parent log potential pays for half the entropy plus the
appropriate expected child potentials at a rare node. -/
theorem charge {h p s l a b c : ℝ}
    (step : h + ((1-p)*b + p*c) ≤ a + p*l)
    (tail : p*s ≤ h) (prob : 0 ≤ p) (price : 2*l ≤ s) :
    h/2 + ((1-p)*b + p*c) ≤ a := by
  nlinarith [mul_le_mul_of_nonneg_left price prob]

theorem repair {a d bad e : ℝ}
    (joint : a*d*bad ≤ e) (h : 0 < a*d) :
    bad ≤ e/(a*d) := by
  apply (le_div_iff₀ h).mpr
  linarith

#print axioms weight
#print axioms charge
#print axioms repair
end RareCylinders
