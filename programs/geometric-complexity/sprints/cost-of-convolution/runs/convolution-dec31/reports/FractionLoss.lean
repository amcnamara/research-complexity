import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar and incidence steps for the comparison of absolute and relative losses.
No formal claim about the lifts, their exposed faces or the asymptotic bounds. -/
namespace FractionLoss

/-- The unshared parts of the two scaled components telescope. -/
theorem scaled_parts (h s L r d D e : ℝ) (hs : s = L*r) :
    (e-r)*d + (r*(d-L)+h) + D = D + e*d + h - s := by
  rw [hs]
  ring

/-- A lower bound on each coordinate also bounds a reduction of the minimum. -/
theorem floor (m l x t : ℝ) (ht : 0 ≤ t) (hm : l ≤ m) (hx : m ≤ x) :
    x - (1-t)*m ≤ x - l + t*x := by
  linarith [mul_le_mul_of_nonneg_left hx ht]

/-- Comparison in units of the total loss at a nonwinning column. -/
theorem relative (a W H e z D : ℝ) (ha : a ≤ W + H + e*z)
    (he : 0 ≤ e) (hz : z ≤ D) (h : W + H ≤ e * D) :
    a ≤ 2*e*D := by
  linarith [mul_le_mul_of_nonneg_left hz he]

/-- Exact compensation in a single coordinate leaves an additive reading. -/
theorem restore (p other kept h d : ℝ) (htotal : p + other = h + d) :
    p + (other-kept) = h + (d-kept) := by linarith

theorem four_corners (a b c d : ℝ) :
    (a+c) - (b+c) - (a+d) + (b+d) = 0 := by ring

/-- Directed separation of the rectangle index sets. -/
theorem separates {A I : Type*} (row col : I → A → Prop)
    (hd : ∀ i f, row i f → ¬ col i f)
    (hc : ∀ f g : A, f ≠ g → ∃ i, row i f ∧ col i g)
    {f g : A} (hne : f ≠ g) :
    ∃ i, row i f ∧ ¬ row i g := by
  obtain ⟨i, h, k⟩ := hc f g hne
  exact ⟨i, h, fun j => hd i g j k⟩

#print axioms scaled_parts
#print axioms floor
#print axioms relative
#print axioms restore
#print axioms four_corners
#print axioms separates
end FractionLoss
