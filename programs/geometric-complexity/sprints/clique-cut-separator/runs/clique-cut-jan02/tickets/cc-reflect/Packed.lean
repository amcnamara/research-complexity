import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar identities for the packed observation and its two-adjacent-column test. -/
namespace ReflectPacked

/-- The nonnegative transition contribution is supported on a change of state. -/
theorem transition (a b : Bool) (m i : ℝ) :
    let u : ℝ := if a then 1 else 0
    let v : ℝ := if b then 1 else 0
    let g : ℝ := if a = b then 0 else 1
    m*g + (m-i+1)*u - (m-i)*v - v =
      (if a = b then 0 else if a then 2*(m-i+1)+(i-1) else i-1) := by
  cases a <;> cases b <;> simp
  ring

/-- One step of the distance fold, with the disagreement weight subtracted. -/
theorem reflection (a b : ℝ) :
    (a+b)^2 - (a-b)^2 - 1 = (2*a-1)*(2*b) + (2*b-1) := by
  ring

/-- The original bit payment and the new normalized excess recombine exactly. -/
theorem shift (h u v c e : ℝ) :
    h-e*c*(u-v)^2+e*(c*(u-v)^2-1) = h-e := by ring

/-- The two adjacent tangents confine the first coordinate at any minimizer. -/
theorem neighbors (u v z e : ℝ)
    (left : e ≤ v-2*(z-1)*u+(z-1)^2) (right : e ≤ v-2*(z+1)*u+(z+1)^2)
    (obj : v-2*z*u+z^2 ≤ 0) :
    -(1-e) ≤ 2*(u-z) ∧ 2*(u-z) ≤ 1-e := by
  constructor <;> linarith

#print axioms transition
#print axioms reflection
#print axioms shift
#print axioms neighbors
end ReflectPacked
