import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AdaptiveVariance

/-- Before the flag, m = E l, r = E v, w = E W, s = E(lW), t = E(vW).
Under the flag the covariance uses the law weighted by l/m. -/
theorem flagged (m r w s t : ℝ) (hm : 0 < m) :
    m * (t/m - (r/m)*(s/m)) = (t-r*w)-r*(s-m*w)/m := by
  have h := ne_of_gt hm
  field_simp
  ring

/-- Under the unflagged law, weight l/(1-δl) to recover the covariance
before exposure. -/
theorem unflagged (m w s δ : ℝ) (h : 0 < 1-δ*m) :
    s/(1-δ*m) - m/(1-δ*m)*((w-δ*s)/(1-δ*m)) =
    (s-m*w)/(1-δ*m)^2 := by
  have hu := ne_of_gt h
  field_simp
  ring

/-- Covariance of the two conditional means in the flag experiment. -/
theorem between (δ m r w s t : ℝ) (hm : 0 < m) (h : 0 < 1-δ*m) :
    δ*m*(s/m)*(t/m) + (1-δ*m)*((r-δ*s)/(1-δ*m))*((w-δ*t)/(1-δ*m)) - r*w =
    δ*(s-m*r)*(t-m*w)/(m*(1-δ*m)) := by
  have h₁ := ne_of_gt hm
  have h₂ := ne_of_gt h
  field_simp
  ring

theorem remove (m δ c d r b : ℝ) (hm : 0 < m) (h : 0 < 1-δ*m) :
    (b-r*c/m) - (b-δ*d*c/(m*(1-δ*m))) =
    c*(δ*d-r*(1-δ*m))/(m*(1-δ*m)) := by
  have h₁ := ne_of_gt hm
  have h₂ := ne_of_gt h
  field_simp
  ring

/-- A total of η per direction cannot reside on rare sets if the
top β fraction and the excess over a linear threshold are both small. -/
theorem rare_energy (η k A B E : ℝ) (hk : 0 ≤ k)
    (small : A+B ≤ η/2)
    (bad : η*k ≤ A*k+B*k+E) : η*k ≤ 2*E := by
  nlinarith [mul_le_mul_of_nonneg_right small hk]

#print axioms flagged
#print axioms unflagged
#print axioms between
#print axioms remove
#print axioms rare_energy
end AdaptiveVariance
