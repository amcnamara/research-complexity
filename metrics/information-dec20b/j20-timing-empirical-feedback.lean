import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Cohort

-- The increment of the selected count has conditional mean (r-h)/(n-k).
theorem bridge (n r k h : ℝ) (h₀ : 0 < n) (h₁ : k+1 < n) :
    (h+(r-h)/(n-k)-r*(k+1)/n) / (n-(k+1)) =
      (h-r*k/n)/(n-k) := by
  have a : 0 < n-k := by linarith
  have b : 0 < n-(k+1) := by linarith
  field_simp
  ring

theorem reverse (n r k h : ℝ) (h₀ : 0 < n) :
    (r-h)-r*(n-k)/n = -(h-r*k/n) := by
  field_simp
  ring

theorem interval (a b a' b' t : ℝ) (h₁ : |a-a'| ≤ t) (h₂ : |b-b'| ≤ t) :
    |(b-a)-(b'-a')| ≤ 2*t := by
  rw [abs_le] at h₁ h₂ ⊢
  constructor <;> linarith

theorem central (cdf q : ℝ) (hq : 4/5 ≤ q) (h : |cdf-q| ≤ 1/10) :
    55/100 < cdf := by
  rw [abs_le] at h
  linarith

#print axioms bridge
#print axioms reverse
#print axioms interval
#print axioms central
end Cohort
