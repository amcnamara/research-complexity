import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Singleton

/-- Algebraic version of the four directions. The likelihood ratios
    are a±u and a±v, where a² = u² + v². -/
theorem fourDirections (a u v : ℝ) (ha : a^2 = u^2+v^2) :
    2*a ≤ |1-(a+u)| + |1-(a-u)| + |1-(a+v)| + |1-(a-v)| := by
  have hs : a ≤ |u| + |v| := by
    by_contra! h
    have hab := mul_self_lt_mul_self
      (add_nonneg (abs_nonneg u) (abs_nonneg v)) h
    nlinarith [sq_abs u, sq_abs v, mul_nonneg (abs_nonneg u) (abs_nonneg v)]
  have hpair (x : ℝ) : 2*|x| ≤ |1-(a+x)| + |1-(a-x)| := by
    rcases le_total 0 x with hp | hn
    · rw [abs_of_nonneg hp]
      linarith [neg_le_abs (1-(a+x)), le_abs_self (1-(a-x))]
    · rw [abs_of_nonpos hn]
      linarith [le_abs_self (1-(a+x)), neg_le_abs (1-(a-x))]
  linarith [hpair u, hpair v]

theorem polar (x y : ℝ) :
    ((x^2+y^2)/2)^2 = ((x^2-y^2)/2)^2 + (x*y)^2 := by
  ring

/-- Include exceptional prefixes at their actual proposal weight. -/
theorem assemble (good bad mass cost₁ cost₂ : ℝ)
    (ht : good + bad = 1) (hb : 0 ≤ bad)
    (hg : good / 4 ≤ cost₁) (he : (bad - mass) / 2 ≤ cost₂) :
    1/4 - mass/2 ≤ cost₁+cost₂ := by
  linarith

#print axioms fourDirections
#print axioms polar
#print axioms assemble
end Singleton
