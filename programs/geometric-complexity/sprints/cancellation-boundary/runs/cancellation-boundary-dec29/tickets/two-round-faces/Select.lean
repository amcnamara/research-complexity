import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace TwoReadings

/-- Detect an internal edge outside all old readings and the anchor
    star by a scalar functional. The four corners are the diagonal
    values for two membership toggles. -/
theorem diagonal (q w z e : ℝ) (he : e ≠ 0) :
    ∃ b c : ℝ, (b = 0 ∨ b = 1) ∧ (c = 0 ∨ c = 1) ∧
      q + b*w + c*z + 2*b*c*e ≠ 0 := by
  by_contra! bad
  have aa := bad 0 0 (Or.inl rfl) (Or.inl rfl)
  have ab := bad 0 1 (Or.inl rfl) (Or.inr rfl)
  have ba := bad 1 0 (Or.inr rfl) (Or.inl rfl)
  have bb := bad 1 1 (Or.inr rfl) (Or.inr rfl)
  apply he
  linarith

/-- The remaining anchor toggle has enough rank, by subadditivity
    for the difference of the two candidate column maps. -/
theorem anchor {R M p x y : ℝ} (big : 8*M ≤ R) (size : 2 ≤ M)
    (rate : p ≤ 1/32) (total : (1-8*p)*R-3 ≤ x+y) :
    2*M ≤ x ∨ 2*M ≤ y := by
  by_contra! bad
  nlinarith [mul_nonneg (show 0 ≤ 1/32-p by linarith) (show 0 ≤ R by linarith)]

/-- Enabled connections identify both ends with a relay. Disabled
    connections place no relation at all on the ends. -/
theorem relay (d x y z : ℤ) (hd : d = 0 ∨ d = 1) (hx : x = 0 ∨ x = 1)
    (hy : y = 0 ∨ y = 1) (hz : z = 0 ∨ z = 1) :
    let p := d*(x+y)+5*z-3*d*z-2*z*(x+y)
    0 ≤ p ∧ (p = 0 ↔ (d = 0 ∧ z = 0) ∨ (d = 1 ∧ x = y ∧ x = z)) := by
  rcases hd with rfl | rfl <;> rcases hx with rfl | rfl <;>
    rcases hy with rfl | rfl <;> rcases hz with rfl | rfl <;> decide

theorem proxy (d x y : ℤ) (hd : d = 0 ∨ d = 1) (hx : x = 0 ∨ x = 1)
    (hy : y = 0 ∨ y = 1) :
    let p := x-2*x*y+d*y+2*(1-d)*x
    0 ≤ p ∧ (p = 0 ↔ (d = 0 ∧ x = 0) ∨ (d = 1 ∧ x = y)) := by
  rcases hd with rfl | rfl <;> rcases hx with rfl | rfl <;>
    rcases hy with rfl | rfl <;> decide

#print axioms diagonal
#print axioms anchor
#print axioms relay
#print axioms proxy
end TwoReadings
