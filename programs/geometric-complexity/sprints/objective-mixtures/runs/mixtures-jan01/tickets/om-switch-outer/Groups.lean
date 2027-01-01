import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SwitchGroups
open Finset

/-- One count test, after choosing the core label when there is one. -/
theorem count (c d p m a b : ℝ) (ones : d ≤ m*a)
    (pairs : m*(m-1)/2*b ≤ p) (test : 0 ≤ c-m*a+m*(m-1)/2*b) :
    0 ≤ c-d+p := by linarith

/-- Group data are independent moments. The joint sign test needs
    only a weak budget on the sum of each type of term. -/
theorem sumGroups {n : ℕ} (c d p : Fin n → ℝ) (C D P e : ℝ)
    (signs : ∀ j, 0 ≤ c j-d j+p j)
    (mass : ∑ j, c j ≤ C)
    (single : D ≤ e+∑ j, d j)
    (pair : ∑ j, p j ≤ P) : -e ≤ C-D+P := by
  have h := sum_nonneg (s := univ) (fun j _ => signs j)
  simp only [sum_add_distrib, sum_sub_distrib] at h
  linarith

/-- Positive core readings are forced, except on whole groups
    of scaled mass at most 256/C. Here e=1/C. -/
theorem visible (a w f e : ℝ) (ha : 0 ≤ a)
    (mass : 256*e < a*w) (strong : w/8 ≤ f) :
    32*e < a*f := by linarith [mul_le_mul_of_nonneg_left strong ha]

theorem optional (a w p f e : ℝ) (ha : 0 ≤ a)
    (strong : w*p/2 ≤ f) (small : a*f ≤ 32*e) :
    a*w*p ≤ 64*e := by linarith [mul_le_mul_of_nonneg_left strong ha]

/-- Total error remains below the integer step. -/
theorem error (C H L k : ℝ) (hc : 0 < C)
    (hi : 16*H ≤ C) (hk : 512*L*k^2 ≤ C) :
    (H+256*L*k^2)/C < 1 := by
  rw [div_lt_iff₀ hc]
  linarith

theorem uniform (m : ℝ) : 0 < 1-0.35*m+0.08*(m*(m-1)/2) := by
  nlinarith [sq_nonneg (m-39/8)]

theorem tilted (m u : ℝ) (hu : 0 ≤ u) (top : u ≤ 1/3) :
    0 < 1-1.1*u*m+0.85*u^2*(m*(m-1)/2) := by
  have h : 0 < (1.7 : ℝ) - (1.1+0.425*u)^2 := by
    nlinarith [mul_nonneg hu (sub_nonneg.mpr top)]
  linarith [sq_nonneg (0.85*u*m - (1.1+0.425*u))]

#print axioms count
#print axioms sumGroups
#print axioms visible
#print axioms optional
#print axioms error
#print axioms uniform
#print axioms tilted
end SwitchGroups
