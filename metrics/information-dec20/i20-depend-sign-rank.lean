import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic

namespace SignRank
open Finset

/-- Weak sign-prediction error forces little confident mass. -/
theorem predict (s act large bad wrong dev tail : ℝ)
    (hs : 0 ≤ s)
    (cover : large ≤ act + bad)
    (lower : s * act ≤ wrong + dev)
    (upper : wrong ≤ bad + tail) :
    s * large ≤ (1+s)*bad + dev + tail := by
  linarith [mul_le_mul_of_nonneg_left cover hs]

/-- A nonnegative diagonal in the approximating matrix makes the
bit-aligned logit no smaller. -/
theorem diagonal (h d x : ℝ) (bit : x = 0 ∨ x = 1) (hd : 0 ≤ d) :
    (2*x-1)*h ≤ (2*x-1)*(h+d*(x-1/2)) := by
  rcases bit with rfl | rfl <;> nlinarith

/-- In reverse pivot order the unknown term is a bit times a residual
length. An erroneous nearest value forces at least half that length. -/
theorem pivot (a b v : ℝ)
    (bit : b = 0 ∨ b = 1)
    (wrong : (v+a*(1-b))^2 ≤ (v+a*b)^2) :
    a^2 ≤ 4*(v+a*b)^2 := by
  rcases bit with rfl | rfl
  · nlinarith [sq_nonneg (a+2*v)]
  · nlinarith [sq_nonneg (a+2*v)]

theorem count {I : Type} (S : Finset I) (z : I → ℝ) (a R : ℝ)
    (wrong : ∀ i ∈ S, a^2 ≤ 4*(z i)^2)
    (budget : ∑ i ∈ S, (z i)^2 ≤ R) :
    (S.card : ℝ)*a^2 ≤ 4*R := by
  have h := sum_le_sum wrong
  rw [sum_const, nsmul_eq_mul, ← mul_sum] at h
  linarith

#print axioms predict
#print axioms diagonal
#print axioms pivot
#print axioms count
end SignRank
