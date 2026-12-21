import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace CheckShrinkage

-- Good-word restriction in the joint experiment with the same observation channel.
theorem restrictedTest (p pg qg qPower tv bad rare loss : ℝ)
    (hp : p - pg ≤ bad) (ht : pg - qg ≤ tv)
    (hq : qg ≤ qPower + rare + loss) :
    p - qPower ≤ tv + bad + rare + loss := by linarith

theorem tailTransfer (high mass low power loss : ℝ)
    (hh : high ≤ mass) (hl : low ≤ 1)
    (hloss : 0 ≤ loss) (hpow : (1-loss)*low ≤ power) :
    high + low ≤ power + mass + loss := by
  linarith only [hh, hpow, mul_le_mul_of_nonneg_left hl hloss]

-- The logarithmic likelihood ratio is a function of the strip coordinate.
theorem stripIdentity (c v h z b : ℝ) (hb : b*(1+c*v) = c) :
    c*(h+z)^2 - (b*h^2 + 2*b*h*z + b^2*v*h^2) =
      c*(z+b*v*h)^2 := by
  linear_combination -(h^2 + 2*h*z + b*v*h^2)*hb

-- Shifted residual replaces the head marginal by a centered Gaussian tilt.
theorem tiltedKernel (b v h z : ℝ) (hv : 0 < v) :
    z^2/v + b*h^2 + 2*b*h*z + b^2*v*h^2 =
      b*h^2 + (z+b*v*h)^2/v := by
  field_simp
  ring

#print axioms restrictedTest
#print axioms tailTransfer
#print axioms stripIdentity
#print axioms tiltedKernel
end CheckShrinkage
