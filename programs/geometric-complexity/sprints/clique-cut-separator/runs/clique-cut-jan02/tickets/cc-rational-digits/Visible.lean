import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace VisibleOpposites

noncomputable def pairs (x : ℝ) : ℝ := x*(x-1)/2

/-- Extract the second moment mixed with the product of side sizes. -/
theorem extractThird (q s t T : ℝ) :
    (2*q-3)*t+2*T-2*(t*(q-2)-pairs t+T-s*t) = t^2 + 2*s*t := by
  unfold pairs
  ring

/-- The observed total and exterior degrees give the pattern masses. -/
theorem fourth (a b c : ℝ) :
    3*(a+b+c)-2*a-(a+2*b+3*c) = b ∧
    a+2*b+3*c+a-2*(a+b+c) = c := by
  constructor <;> ring

/-- The side-dependent diagonal forces opposite directions into the kernel. -/
theorem centeredDiagonal (c₂ c₃ c₄ q s t T : ℝ) :
    let same := t*c₃ + pairs t*c₄
    let opp := c₂ + (q-2)*c₃ + (T-s-t+1)*c₄
    let count := t*(T-s*t)+(s-1)*pairs t
    let D := t*c₂ + t*(q-1-t)*c₃ + count*c₄
    D-2*t*c₃+(s-1)*(same-2*t*c₃)=t*(opp-(s+t)*c₃) := by
  dsimp
  unfold pairs
  ring

theorem internal (c₂ c₃ c₄ q s t P : ℝ) :
    let a := t*c₃ + t*(t+1)/2*c₄
    let b := c₂ + (q-2-s-t)*c₃ + (P-s-t+1)*c₄
    s*a+t*b = t*(c₂+(q-2-t)*c₃+(P+(s-2)*(t-1)/2)*c₄) := by
  dsimp
  ring

/-- Only the exceptional negative block needs a correction. -/
theorem exceptional (m p u v z : ℝ) (hp : 0 < p) (hm : p < m)
    (cs : v^2 ≤ p*z) :
    (m-p)*u^2 ≤ m*((u+v)^2+(m-p)*z) := by
  have h : 0 ≤ m*(m-p) := mul_nonneg (le_trans hp.le hm.le) (sub_nonneg.mpr hm.le)
  apply le_of_mul_le_mul_left _ hp
  linarith only [sq_nonneg (p*u+m*v), mul_le_mul_of_nonneg_left cs h]

#print axioms extractThird
#print axioms fourth
#print axioms centeredDiagonal
#print axioms internal
#print axioms exceptional
end VisibleOpposites
