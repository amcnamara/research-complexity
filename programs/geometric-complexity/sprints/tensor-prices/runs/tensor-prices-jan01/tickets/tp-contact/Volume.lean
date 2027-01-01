import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace ContactVolume

/-- Every nonnegative lower estimate is tight when the totals agree. -/
theorem equalAt {ι : Type*} [Fintype ι] (f g : ι → ℝ)
    (lower : ∀ i, f i ≤ g i) (total : ∑ i, f i = ∑ i, g i) (i : ι) :
    f i = g i := by
  by_contra h
  have lt := Finset.sum_lt_sum (s := Finset.univ)
    (fun j _ => lower j) ⟨i, Finset.mem_univ i, lt_of_le_of_ne (lower i) h⟩
  exact ne_of_lt lt total

/-- At a group with singleton sum one and zero internal pairs, apply
the 01 test with one more label of singleton s. -/
theorem otherGroup (s b w : ℝ) (sumOne : b = 1)
    (test : 0 ≤ 1 - (s+b) + w) : s ≤ w := by
  linarith

/-- Conditional on two independent choices of index, the probability
of two positive signs for a symmetric pair contributes one quarter. -/
theorem bothPositive (pp pm mp mm z : ℝ) (mass : pp + pm + mp + mm = 1)
    (symm : pp = mm) (corr : pp - pm - mp + mm = z) :
    pp/4 = (1+z)/16 := by
  linarith

/-- Entries bounded by respective coefficients times a common error. -/
theorem productEstimate {ι κ : Type*} [Fintype ι] [Fintype κ]
    (f : ι → ℝ) (g : κ → ℝ) (x : ι → κ → ℝ) (e : ℝ)
    (bound : ∀ i j, x i j ≤ e*f i*g j) :
    (∑ i, ∑ j, x i j) ≤ e*(∑ i, f i)*(∑ j, g j) := by
  calc
    _ ≤ ∑ i, ∑ j, e*f i*g j := Finset.sum_le_sum fun i _ =>
      Finset.sum_le_sum fun j _ => bound i j
    _ = _ := by simp_rw [← Finset.mul_sum, ← Finset.sum_mul, ← Finset.mul_sum]

/-- Adding a common nonnegative background cannot worsen a relative bound. -/
theorem smooth (m g e h t : ℝ) (lo : (1-e)*g ≤ m) (hi : m ≤ (1+e)*g)
    (he : 0 ≤ e) (hh : 0 ≤ h) (ht : 0 ≤ t) (ht' : t ≤ 1) :
    (1-e)*((1-t)*g+t*h) ≤ (1-t)*m+t*h ∧
    (1-t)*m+t*h ≤ (1+e)*((1-t)*g+t*h) := by
  have pos := mul_nonneg he (mul_nonneg ht hh)
  constructor
  · linarith [mul_le_mul_of_nonneg_left lo (sub_nonneg.mpr ht')]
  · linarith [mul_le_mul_of_nonneg_left hi (sub_nonneg.mpr ht')]

#print axioms equalAt
#print axioms otherGroup
#print axioms bothPositive
#print axioms productEstimate
#print axioms smooth

end ContactVolume
