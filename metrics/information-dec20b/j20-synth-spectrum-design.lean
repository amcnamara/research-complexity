import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace SpectrumDesign
open Finset

theorem ratio (a b c R D : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hc : 0 < c) (hr : 0 < R) (hd : 0 < D)
    (h : 1/2 * (R/(4*D^2)) * (c/(4*R^4)) ≤ b/(a+b)) :
    a/b + 1 ≤ 32*R^3*D^2/c := by
  have hab : 0 < a+b := add_pos ha hb
  field_simp at h ⊢
  rw [div_le_div_iff₀ (by positivity) hab] at h
  rw [div_le_div_iff₀ hb hc]
  apply le_of_mul_le_mul_left _ hr
  linarith

theorem mass {n : ℕ} (hn : 0 < (n : ℝ)) (x : Fin n → ℝ)
    (h : (∑ i, (x i)^2) = (n : ℝ)) :
    ∑ i, (x i)^2 / (n : ℝ) = 1 := by
  rw [← sum_div, h, div_self hn.ne']

theorem ceiling (x R n : ℝ) (hn : 0 < n) (h : 0 ≤ x) (h' : x ≤ R) :
    x^2 / n ≤ R^2 / n := by
  exact div_le_div_of_nonneg_right (by nlinarith) hn.le

#print axioms ratio
#print axioms mass
#print axioms ceiling
end SpectrumDesign
