import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace QutritReadout

/-- A positive derivative on a rectangle gives unique extreme eigenvalues. -/
theorem increase (x x' y c : ℝ) (h : x < x') (hy : 0 < 1 + c*y) :
    x + y + c*x*y < x' + y + c*x'*y := by
  nlinarith only [mul_pos (sub_pos.mpr h) hy]

/-- First order terms cannot cancel if the middle eigenvalue misses the midpoint. -/
theorem response (p q : ℝ) (hp : p ≠ 0) (hq : q ≠ 0)
    (h : p + q ≠ 0) : p⁻¹ + q⁻¹ ≠ 0 := by
  intro he
  apply h
  calc
    p + q = p*(q*q⁻¹) + q*(p*p⁻¹) := by rw [mul_inv_cancel₀ hp, mul_inv_cancel₀ hq]; ring
    _ = p*q*(p⁻¹+q⁻¹) := by ring
    _ = 0 := by rw [he]; ring

theorem split (μ c : ℝ) :
    (2+c-(2*μ+c*μ^2)) + (-2+c-(2*μ+c*μ^2)) =
    2*(c*(1-μ^2)-2*μ) := by ring

/-- Projection onto the two equal extreme labels. -/
theorem leak (bad score δ γ K : ℝ)
    (hγ : 0 < γ) (gap : γ * bad ≤ 1-score)
    (h : 1-score ≤ 2*K*δ) : bad ≤ 2*K*δ/γ := by
  apply (le_div_iff₀ hγ).mpr
  linarith

#print axioms increase
#print axioms response
#print axioms split
#print axioms leak
end QutritReadout
