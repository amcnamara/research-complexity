import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PanelGeneration

theorem posteriorStep (p q y : ℝ) :
    ((p*(1+y)+q*(1-y))+(p*(1-y)+q*(1+y)))/2 = p+q := by ring

theorem addCrossing (price old compatible : ℝ)
    (nonneg : 0 ≤ price) (le : compatible ≤ old) :
    old + price * compatible ≤ (1+price)*old := by nlinarith

theorem coincident (old u v z w a b : ℝ)
    (pa : 0 < a) (pb : 0 < b)
    (step₁ : z ≤ a*u) (step₂ : w ≤ b*v)
    (cond : (u+v)/2 = old) :
    (z/a + w/b)/2 ≤ old := by
  have h : z/a ≤ u := (div_le_iff₀ pa).mpr (by nlinarith)
  have g : w/b ≤ v := (div_le_iff₀ pb).mpr (by nlinarith)
  linarith

theorem tailCost (p r u : ℝ) (pp : 0 < p)
    (large : p < |u|) (moment : u^2 ≤ r) : |u| ≤ r/p := by
  apply (le_div_iff₀ pp).mpr
  nlinarith [sq_abs u, mul_le_mul_of_nonneg_left large.le (abs_nonneg u)]

theorem tiltedGap (v : ℝ) (logCosh : v ≤ (1/4)^2/2) :
    v - (1/4)*(1/4) ≤ -1/32 := by linarith

theorem levelCost (b n K : ℝ) (pos : 0 < n) (small : n*b ≤ K) :
    b ≤ K/n := by
  apply (le_div_iff₀ pos).mpr
  linarith

#print axioms posteriorStep
#print axioms addCrossing
#print axioms coincident
#print axioms tailCost
#print axioms tiltedGap
#print axioms levelCost

end PanelGeneration
