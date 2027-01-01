import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace RadialLayers

-- Mass of the E-event is bounded by the total mass of the live components.
theorem live_mass (delta h alpha cap : ℝ) (hh : 0 < h)
    (cover : delta ≤ cap) (largest : cap ≤ h * alpha) :
    delta / h ≤ alpha := (div_le_iff₀ hh).mpr (by linarith)

-- A collection of many labels of conditional marginal at least beta has
-- an internal pair of conditional marginal at least beta^2 / 2.
theorem leftover (beta n mu pair : ℝ)
    (hb : 0 < beta) (hn : 2 ≤ n*beta)
    (hmu : n*beta ≤ mu) (second : mu^2 ≤ 2*pair + mu)
    (sparse : 2*pair ≤ n*(n-1)*(beta^2/2)) : False := by
  have hpos : 0 < n := by
    by_contra! h
    nlinarith [mul_nonpos_of_nonpos_of_nonneg h hb.le]
  have hcmp : (n*beta)^2 ≤ mu^2 := by nlinarith
  have hhalf : mu^2/2 ≤ mu^2-mu := by nlinarith
  have gap : 0 < n*beta^2 := mul_pos hpos (pow_pos hb 2)
  nlinarith

theorem threshold (delta h alpha beta q f : ℝ)
    (hh : 0 < h) (hb : 0 < beta) (hw : delta / h ≤ alpha)
    (ha : 0 ≤ alpha) (hf : alpha * q ≤ f)
    (pair : beta^2 / 2 ≤ q) :
    beta^2 / (2*h) * delta ≤ f := by
  calc
    _ = delta / h * (beta^2/2) := by field_simp; ring
    _ ≤ alpha * q := mul_le_mul hw pair (by positivity) ha
    _ ≤ f := hf

theorem conditional (delta tau p f : ℝ) (hd : 0 < delta)
    (h : tau * delta ≤ f) (h' : f ≤ p) : tau ≤ p / delta :=
  (le_div_iff₀ hd).mpr (h.trans h')

#print axioms live_mass
#print axioms leftover
#print axioms threshold
#print axioms conditional

end RadialLayers
