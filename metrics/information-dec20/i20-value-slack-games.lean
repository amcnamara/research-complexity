import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SlackGames

/-- A conditional mean has the second-moment increment identity.
Use within one old cell, with conditional weights on its children. -/
theorem increment {ι : Type} [Fintype ι] (p x : ι → ℝ) (a : ℝ)
    (one : ∑ i, p i = 1) (avg : ∑ i, p i * x i = a) :
    ∑ i, p i * (x i-a)^2 = (∑ i, p i * (x i)^2) - a^2 := by
  calc
    _ = ∑ i, (p i * (x i)^2 - 2*a*(p i*x i) + a^2*p i) := by
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = _ := by
      rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
        ← Finset.mul_sum, one, avg]
      ring

/-- Account for target and score changes under replacement of one
    task by a representative, and the covariance error at that level. -/
theorem substitute (a b f g h d e t u : ℝ)
    (et : e ≤ 1) (tp : 0 ≤ t)
    (target : a-b ≤ 2*t) (paid : b-f ≤ e*(1+3*t))
    (refine : f-g ≤ 2*t+u) (coarse : g-h ≤ t)
    (gap : h-d ≤ t) :
    a-d ≤ e+9*t+u := by
  nlinarith only [target, paid, refine, coarse, gap,
    mul_nonneg (sub_nonneg.mpr et) tp]

#print axioms increment
#print axioms substitute
end SlackGames
