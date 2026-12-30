import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The inputs are inequalities on consecutive layer masses and capped
means, not assumptions that a particular rectangle has high rank.
-/
namespace PairedLayers

/-- A comparison with a constant additive error can be iterated without
paying a factor equal to the path length on that error. -/
theorem propagate (p : ℕ → ℝ) (δ : ℝ) (h : ℕ) (nonneg : 0 ≤ δ)
    (step : ∀ i < h, (3 / 4 : ℝ) * p i ≤ p (i+1) + δ) :
    (3 / 4 : ℝ) ^ h * p 0 - 4 * δ ≤ p h := by
  induction h with
  | zero =>
    rw [pow_zero, one_mul]
    linarith
  | succ h ih =>
    have a := ih (fun i hi => step i (Nat.lt_succ_of_lt hi))
    have b := step h (Nat.lt_succ_self h)
    rw [pow_succ]
    linarith

/-- The approximating matrix is the separated value plus twice the
oscillation bound. Its diagonal row values need only be accurate on
the two tested layers. -/
theorem sandwich (observed separated θ : ℝ)
    (lo : -θ ≤ observed - separated)
    (hi : observed - separated ≤ θ) :
    observed + θ ≤ separated + 2 * θ ∧ separated + 2 * θ ≤ observed + 3 * θ := by
  constructor <;> linarith

/-- After zero extension, u,v are the masses in the rectangle. The
winning mean w and the capped losing mean b include these masses. -/
theorem layers (u v w b r δ : ℝ)
    (moved : u / 2 ≤ v) (loss : v / 4 ≤ b) (win : w ≤ u / 32)
    (corruption : (3 / 4 : ℝ) * b ≤ w + r * δ) :
    u / 16 ≤ r * δ := by
  linarith

/-- Central higher-crossing layers of a restricted perfect matching
matrix. The comparison at k=501 uses Rothvoss's coefficient 400/k²
times the slack (k-1)/2. -/
theorem matchGap (ρ a b r δ : ℝ)
    (three : 3 * ρ / 4 ≤ a) (large : b ≤ 5 * ρ / 4)
    (witness : a ≤ 400 / (501:ℝ)^2 * (250 * b) + r * δ)
    (nonneg : 0 ≤ ρ) :
    ρ / 4 ≤ r * δ := by
  linarith

#print axioms propagate
#print axioms sandwich
#print axioms layers
#print axioms matchGap

end PairedLayers
