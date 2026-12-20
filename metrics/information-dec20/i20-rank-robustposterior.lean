import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace PricedPosterior

/-- The doubling step in the dual half-net test.
The variables are the support norm and evaluation at the nearest net functional. -/
theorem polar (norm test : ℝ) (approx : norm - test ≤ norm/2)
    (cap : test ≤ 1) : norm ≤ 2 := by linarith

/-- Change both signed rows to true rows after sampling the tests. -/
theorem detect (score clean sampled loss e anchor t : ℝ)
    (first : score ≤ clean + e + anchor)
    (cover : clean ≤ 2 * sampled)
    (last : sampled ≤ loss + e + anchor + 3*t) :
    score ≤ 2 * loss + 3 * e + 3 * anchor + 6*t := by
  linarith

/-- Price cancellation in (9), including the uncovered mass and regret. -/
theorem price (m d avg cost old cmp t : ℝ)
    (anchor : avg ≤ d+t)
    (primalDual : m-2*avg ≤ cmp-2*old + 10*t)
    (uncovered : cmp ≤ d+t+cost)
    (hull : cost ≤ 2*(avg+old)+8*t) :
    m ≤ 5*d+23*t := by
  linarith

/-- Average score to a single chosen validation round. -/
theorem choose (best mean m reused d t : ℝ)
    (fit : m+reused ≤ 5*d+23*t)
    (joint : -mean ≤ 2*m+3*d+3*reused+10*t)
    (nonneg : 0 ≤ m) (compare : mean-2*t ≤ best) :
    -best ≤ 18*d+81*t := by linarith

/-- Squared distance before the simplex projection. -/
theorem stable (dist pair grad dir step reg : ℝ)
    (step0 : 0 ≤ step)
    (lip : step*grad ≤ 2*reg*dir)
    (mon : reg*dir ≤ pair) :
    dist-2*step*pair+step^2*grad ≤ dist := by
  linarith [mul_le_mul_of_nonneg_left lip step0, mul_le_mul_of_nonneg_left mon step0]

/-- Conditional relative entropy change plus removed letter loss.
The last argument z is the log of the true-to-fitted mass ratio. -/
theorem chain (s c b z : ℝ) (pos : 0 < c) (le : b ≤ c) (realized : 0 ≤ s) :
    -s*z+s*b/c-b + (s*z-s+c) ≤ c-b := by
  have h : s*b/c ≤ s := (div_le_iff₀ pos).mpr (mul_le_mul_of_nonneg_left le realized)
  linarith

#print axioms polar
#print axioms detect
#print axioms price
#print axioms choose
#print axioms stable
#print axioms chain
end PricedPosterior
