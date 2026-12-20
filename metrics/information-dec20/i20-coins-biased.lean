import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace BiasedTernary

/-- A and B are the two conditional entropies contributed outside T,
already weighted by the probability of lying outside. -/
theorem pay {R q d j s r t A B h e : ℝ}
    (size : q+r = 1) (fair : t = 2*r)
    (source : R ≥ q*(1+d)+j-r-A-e)
    (outside : A+B ≤ 1-t+e)
    (target : 1 ≤ s+j+(h-t)+t+B+e) :
    R+s ≥ q*d+1-h-3*e := by
  linarith

theorem split {needed seed : ℝ} :
    min needed seed + max 0 (needed-seed) = needed := by
  rcases le_total needed seed with h|h
  · rw [min_eq_left h, max_eq_left (by linarith : needed-seed ≤ 0)]
    linarith
  · rw [min_eq_right h, max_eq_right (by linarith : 0 ≤ needed-seed)]
    linarith

#print axioms pay
#print axioms split
end BiasedTernary
