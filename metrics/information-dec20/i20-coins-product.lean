import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ProductPrices

/-- One minimum-wire witness dominates all higher multipliers
if all alternatives have a wire charge at least as large. -/
theorem plateau {u v a b r c : ℝ}
    (order : u ≤ v) (wire : r ≤ a)
    (best : c+u*r ≤ b+u*a) :
    c+v*r ≤ b+v*a := by
  linarith [mul_nonneg (sub_nonneg.mpr order) (sub_nonneg.mpr wire)]

theorem dominant {a b c d l : ℝ}
    (low : a < c) (high : d < b) (pos : 0 < l) :
    max (b+l*a) (d+l*c) - (1+l)*c < b-c := by
  rw [sub_lt_iff_lt_add, max_lt_iff]
  constructor
  · linarith [mul_lt_mul_of_pos_left low pos]
  · linarith

theorem saving {a b c p q t u : ℝ}
    (first : p = c-a) (second : q = t)
    (joint : u = b-a+t) (gap : b < c) :
    p+q-u = c-b ∧ u < p+q := by
  constructor <;> linarith

theorem common {a b x y e : ℝ}
    (hx : x ≤ a) (hy : y ≤ b) (approx : a+b-e ≤ x+y) :
    a-e ≤ x ∧ b-e ≤ y := by
  constructor <;> linarith

#print axioms plateau
#print axioms dominant
#print axioms saving
#print axioms common
end ProductPrices
