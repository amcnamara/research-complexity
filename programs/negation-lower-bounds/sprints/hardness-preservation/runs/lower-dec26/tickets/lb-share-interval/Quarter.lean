import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace UniformQuarter

/-- A contributing displacement at the stationary point gives the
fixed-count cost after removing the cost of reaching that count. -/
theorem touch (B u a h : ℝ) (hi : B < 1/2)
    (stat : 2*B*u = u-a) (eq : B*u^2 = h+(u-a)^2/2) :
    a = (1-2*B)*u ∧ h = 2*B/(1-2*B)*a^2/2 := by
  have ha : a = (1-2*B)*u := by linarith
  have h0 : 1-2*B ≠ 0 := by linarith
  have hh : h = B*u^2 - (u-a)^2/2 := by linarith
  refine ⟨ha, ?_⟩
  rw [hh, ha]
  field_simp
  ring

theorem complete_square (k a : ℝ) (hk : 0 < k) :
    k*a^2/2+(1-a)^2/2 =
      k/(2*(1+k)) + (1+k)/2*(a-1/(1+k))^2 := by
  have h : 1+k ≠ 0 := by linarith
  field_simp
  ring

theorem boundary (B : ℝ) (hi : B < 1/2) :
    1 < 2*B/(1-2*B) ↔ 1/4 < B := by
  rw [lt_div_iff₀ (by linarith : 0 < 1-2*B)]
  constructor <;> intro h <;> linarith

#print axioms touch
#print axioms complete_square
#print axioms boundary

end UniformQuarter
