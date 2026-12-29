import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RankCoverage

/-- The normalized upper bound on the omitted low second moment and the
Cauchy-Schwarz estimate force a two-sided sign tail of mass at least 1/12. -/
theorem tail_mass {n a b : ℝ} (hn : 0 < n)
    (split : n ≤ n / 2 + a) (cs : a ^ 2 ≤ b * (3 * n ^ 2)) : 1 ≤ 12 * b := by
  have ha : n / 2 ≤ a := by linarith
  have hs := mul_self_le_mul_self (by linarith : 0 ≤ n / 2) ha
  apply le_of_mul_le_mul_right _ (show 0 < n ^ 2 from sq_pos_of_pos hn)
  nlinarith

/-- An interval cannot contain witnesses in both tails after any conditioning
shift. Width is the difference of the endpoints. -/
theorem tails {lo hi b shift : ℕ} (gap : b < hi - lo) (l : ℕ) :
    ¬ (l ≤ shift + lo ∧ shift + hi ≤ l + b) := by omega

/-- The loss incurred by discarding blocks with too-wide ranges is controlled
by the sum of the product of width and square root of the incidence count. -/
theorem large {b A s : ℝ} (hs : 0 ≤ s) (wide : A * s ≤ b) :
    A * (s ^ 2) ≤ b * s := by
  rw [sq, ← mul_assoc]
  exact mul_le_mul_of_nonneg_right wide hs

/-- At least a third of colorings conditional on a red block keep at least
a quarter of the incident edges. The statement uses normalized counts. -/
theorem color {p : ℝ} (avg : 1 / 2 ≤ p + (1 - p) / 4) : 1 ≤ 3 * p := by
  linarith

#print axioms tail_mass
#print axioms tails
#print axioms large
#print axioms color
end RankCoverage
