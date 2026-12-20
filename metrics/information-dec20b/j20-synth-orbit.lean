import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrbitResponse

/-- Completeness and positivity of the invariant spectral weights are
assumed. This is the dimension-free trace transfer for finite sums. -/
theorem traceBound {ι : Type*} (s : Finset ι) (w e : ι → ℝ)
    (r : ℝ) (hr : 0 ≤ r) (hw : ∀ i ∈ s, 0 ≤ w i)
    (ht : ∑ i ∈ s, w i ≤ 1) (he : ∀ i ∈ s, e i ≤ r) :
    ∑ i ∈ s, w i * e i ≤ r := by
  calc
    _ ≤ ∑ i ∈ s, w i * r :=
      Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (he i hi) (hw i hi))
    _ = (∑ i ∈ s, w i) * r := Finset.sum_mul s w r |>.symm
    _ ≤ r := mul_le_of_le_one_left hr ht

/-- Given the other draws, two differences have product expectation
equal to the squared gap minus both sampling corrections. -/
theorem lastTwo (p q a b : ℝ) :
    (p^2-a) - p*q - q*p + (q^2-b) = (p-q)^2-a-b := by ring

theorem correction (p q a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    |(p-q)^2-a-b| ≤ (p-q)^2+a+b := by
  rw [abs_le]
  constructor <;> nlinarith [sq_nonneg (p-q)]

/-- Conditional disagreement of the next pair. -/
theorem mismatch (p q : ℝ) (hl : 1/16 ≤ p) (hu : p ≤ 15/16)
    (hq : 0 ≤ q) (ht : q ≤ 1) :
    p*(1-q)+(1-p)*q ≤ 15/16 := by
  linarith [mul_le_mul_of_nonneg_right hu (sub_nonneg.mpr ht),
    mul_le_mul_of_nonneg_right (show 1-p ≤ 15/16 by linarith) hq]

/-- After multiplying by n, bound each higher-level projection using
the entropy estimate for the squared overlap gap. -/
theorem aggregate (D z v : ℝ) (hd : 0 ≤ D)
    (hz : 3*z ≤ 32*(D+6/5)) (hv : v ≤ 64*z+1024) :
    v ≤ 2048*(1+D) := by linarith

#print axioms traceBound
#print axioms lastTwo
#print axioms correction
#print axioms mismatch
#print axioms aggregate
end OrbitResponse
