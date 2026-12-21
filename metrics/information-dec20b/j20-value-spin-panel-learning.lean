import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace PanelLearning

theorem maskVariance (p m : ℝ) (hp : 0 < p) :
    p*(1/p)^2 - m^2 ≤ 1/p := by
  have h : p*(1/p)^2 = 1/p := by field_simp; ring
  rw [h]
  exact sub_le_self _ (sq_nonneg m)

theorem maskBudget (d p t : ℝ) (hp : 0 < p) (ht : 0 < t) :
    d * (1/p) * (1/t) = d/(t*p) := by field_simp; exact Or.inl (mul_comm _ _)

theorem scale (a d l q r : ℝ) (ha : 0 < a) (hd : 0 < d)
    (hr : 0 ≤ r) (hq : 1-q ≤ l^2/(a*d)) :
    4*a*(1-q)*r ≤ 4*l^2*(r/d) := by
  have h := (le_div_iff₀ (mul_pos ha hd)).mp hq
  have hk := mul_le_mul_of_nonneg_right h hr
  apply (le_of_mul_le_mul_right _ hd)
  rw [mul_assoc (4*l^2) (r/d) d, div_mul_cancel₀ r hd.ne']
  linarith

theorem floorMass (x : ℝ) (hx : 0 ≤ x) :
    max x (1/2) - x ≤ 1/2 := by
  rw [sub_le_iff_le_add]
  exact max_le (by linarith) (by linarith)

theorem floorBound (x z : ℝ) (hz : 0 < z) (hu : z ≤ 3/2) :
    1/3 ≤ max x (1/2) / z := by
  apply (le_div_iff₀ hz).mpr
  linarith [le_max_right x (1/2)]

theorem tailSplit (f g : ℝ) (h : 1+f+g < 1/2) :
    f < -1/4 ∨ g < -1/4 := by
  by_cases hf : f < -1/4
  · exact Or.inl hf
  · exact Or.inr (by linarith)

#print axioms maskVariance
#print axioms maskBudget
#print axioms scale
#print axioms floorMass
#print axioms floorBound
#print axioms tailSplit
end PanelLearning
