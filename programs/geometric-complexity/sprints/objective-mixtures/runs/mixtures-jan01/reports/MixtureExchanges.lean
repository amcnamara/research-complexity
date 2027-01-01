import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace MixtureExchanges

def loss (a b x : ℝ) := a*x + b*x^2

/-- Nonnegative loss at the far endpoint controls the sign of the error. -/
theorem interpolation (a b r h t : ℝ) :
    r*h*(r-h)*loss a b t =
      r*t*(r-t)*loss a b h + h*t*(t-h)*loss a b r := by
  unfold loss
  ring

theorem forward (a b r h t : ℝ) (hh : 0 ≤ h) (ht : h ≤ t)
    (hend : 0 ≤ loss a b r) :
    r*t*(r-t)*loss a b h ≤ r*h*(r-h)*loss a b t := by
  rw [interpolation a b r h t]
  exact le_add_of_nonneg_right
    (mul_nonneg (mul_nonneg (mul_nonneg hh (hh.trans ht)) (sub_nonneg.mpr ht)) hend)

theorem normalize (u : ℝ) (h : 0 ≤ u) (hu : u ≤ 1) :
    u / (1+u) ≤ 1/2 := by
  rw [div_le_div_iff₀ (by linarith : (0:ℝ) < 1+u) (by norm_num : (0:ℝ) < 2)]
  linarith

noncomputable def pairs (x : ℝ) := x*(x-1)/2

theorem payMany (m j : ℝ) :
    (m-1)*(m-2*j+pairs j) = 2*pairs (m-j)+(m-3)*pairs j := by
  unfold pairs
  ring

theorem payTwo (j : ℝ) :
    1+(2-2*j+pairs j) = pairs (2-j)+(2-j) := by
  unfold pairs
  ring

/-- The common point at the first price has no loss there. -/
theorem transfer (b₀ a₀ b₁ a₁ : ℝ) :
    (b₀-a₀) - (b₁-a₁) = (b₀-b₁) - (a₀-a₁) := by ring

#print axioms interpolation
#print axioms forward
#print axioms normalize
#print axioms payMany
#print axioms payTwo
#print axioms transfer
end MixtureExchanges
