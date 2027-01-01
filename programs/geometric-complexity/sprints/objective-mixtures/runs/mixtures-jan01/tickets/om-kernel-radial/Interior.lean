import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace RadialInterior

/-- Rescale the mean support gap into the common center row. -/
theorem gap (M δ h z : ℝ) (hh : 0 < h) (hM : 0 ≤ M) (hd : 0 < δ) :
    let t := h/(h+M*δ)
    0 < t ∧ t ≤ 1 ∧ t*(z+M*δ) = (1-t)*h+t*z := by
  have pos : 0 < h+M*δ := add_pos_of_pos_of_nonneg hh (mul_nonneg hM hd.le)
  dsimp only
  refine ⟨div_pos hh pos, (div_le_one pos).2 ?_, ?_⟩
  · exact le_add_of_nonneg_right (mul_nonneg hM hd.le)
  · field_simp
    ring

/-- The displacement and support scalar of a conic remainder. -/
theorem interior (h M t c p z a u : ℝ) (ht : 0 < t)
    (size : t*h = h+M*p-a-M*z) :
    t*(h+(c-u)/t+M*(z/t)) + (a+u) = h+c+M*p := by
  rw [mul_add, mul_add, mul_div_cancel₀ _ ht.ne', mul_left_comm t M,
    mul_div_cancel₀ _ ht.ne', size]
  ring

/-- If an interior representation is positive on a slot in use,
    sufficiently small signed changes are allowed there. -/
theorem both (x h t : ℝ) (pos : |t*h| < x) :
    0 < x+t*h ∧ 0 < x-t*h := by
  rcases abs_lt.mp pos with ⟨ha, hb⟩
  constructor <;> linarith

#print axioms gap
#print axioms interior
#print axioms both
end RadialInterior
