import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

/-! The ordinary path equations force one signed copy per arm. This is
the remaining two-coordinate terminal test, independent of sheet names. -/
namespace LiftSlope

abbrev R := ZMod 121
def slope (a : R) := 1 + 11 * a
def moved (x : R × R) :=
  x = (1, 0) ∨ x = (-1, 0) ∨ x = (0, 1) ∨ x = (0, -1)

theorem unit (a : R) : slope a * (1 - 11 * a) = 1 := by
  have h : (11 : R) * 11 = 0 := by decide
  unfold slope
  calc
    _ = 1 - (11 * 11) * (a * a) := by ring
    _ = 1 := by rw [h, zero_mul, sub_zero]

theorem notOpposite (a b : R) : slope a ≠ -slope b := by
  have fixed (x : R) : 11 * slope x = 11 := by
    unfold slope
    rw [mul_add, mul_one, ← mul_assoc, show (11 : R) * 11 = 0 by decide, zero_mul, add_zero]
  intro h
  have bad := fixed a
  rw [h, mul_neg, fixed b] at bad
  exact (show -(11 : R) ≠ 11 by decide) bad

theorem terminal (a b : R) :
    (∃ x y, moved x ∧ moved y ∧
      slope a * x.1 = slope b * y.1 ∧ slope a * x.2 = slope b * y.2)
      ↔ slope a = slope b := by
  constructor
  · rintro ⟨x, y, hx, hy, h, k⟩
    have sign (v : R × R) (hv : moved v) : v.1 + v.2 = 1 ∨ v.1 + v.2 = -1 := by
      rcases hv with rfl | rfl | rfl | rfl <;> simp
    have e : slope a * (x.1 + x.2) = slope b * (y.1 + y.2) := by
      rw [mul_add, mul_add, h, k]
    rcases sign x hx with ex | ex <;> rcases sign y hy with ey | ey <;>
      simp only [ex, ey, mul_neg, mul_one, neg_inj] at e
    · exact e
    · exact (notOpposite a b e).elim
    · exact (notOpposite b a e.symm).elim
    · exact e
  · intro h
    exact ⟨(1, 0), (1, 0), .inl rfl, .inl rfl, by rw [h], by rw [h]⟩

#print axioms unit
#print axioms notOpposite
#print axioms terminal
end LiftSlope
