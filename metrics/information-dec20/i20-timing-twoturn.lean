import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace TurnOrder

/-- The information chain on the minimum total face forces both
conditional independence gaps to vanish. -/
theorem saturate (F a R C joint marked reveal H : ℝ)
    (cost : F+R+C ≤ H) (forward : a ≤ F) (flag : joint ≤ R+C)
    (data : marked ≤ joint) (drop : reveal ≤ marked) (floor : H ≤ a+reveal) :
    F = a ∧ joint = marked ∧ marked = reveal ∧ a+reveal = H := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

/-- At mark mass twice the actual reveal mass, the two conditional
request probabilities are distinct. -/
theorem posterior (ρ w : ℝ) (hρ : ρ < 1) (hw : w < 1/2) :
    (ρ-w)/(1-w) < (1 + (ρ-w)/(1-w))/2 := by
  have h : (ρ-w)/(1-w) < 1 := (div_lt_one (by linarith)).mpr (by linarith)
  linarith

/-- Conditional independence of membership and the mark given
the first label, with reverse conditional independence as well,
forces a deterministic mark at that label. -/
theorem known (u p a b : ℝ) (gap : a < b)
    (zero : (1-u)*p = (1-u)*a)
    (one : u*p = u*b) : u = 0 ∨ u = 1 := by
  by_cases h : u = 0
  · exact Or.inl h
  right
  by_contra h1
  have ha := mul_left_cancel₀ (sub_ne_zero.mpr (Ne.symm h1)) zero
  have hb := mul_left_cancel₀ h one
  linarith

theorem firstOnly (f r s a H : ℝ) (cost : f+r+s = H)
    (forward : a ≤ f) (first : H-a ≤ r+s) :
    f = a ∧ r+s = H-a := by constructor <;> linarith

#print axioms saturate
#print axioms posterior
#print axioms known
#print axioms firstOnly
end TurnOrder
