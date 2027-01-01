import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace MixturePositions
open Finset

/-- The sum of all deletion readings. -/
theorem deletion (n a b : ℝ) :
    n - (n-1)*a + (n-2)*b = (n-2)*(1-a+b) + 2-a := by ring

/-- At an inclusion-minimal violation the mean number of hits is at most two. -/
theorem hits (n a f : ℝ) (hn : 2 ≤ n) (hf : f < 0)
    (h : 0 ≤ (n-2)*f + 2-a) : a ≤ 2 := by
  linarith [mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hn) hf.le]

/-- The family of tested lists need only add twenty labels to the rare ones. -/
theorem covered {ι : Type*} [DecidableEq ι] (s r : Finset ι) (p : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hr : ∀ i ∈ s, i ∉ r → 1 ≤ 10*p i)
    (hm : ∑ i ∈ s, p i ≤ 2) :
    ∃ t : Finset ι, t.card ≤ 20 ∧ s ⊆ r ∪ t := by
  refine ⟨s \ r, ?_, ?_⟩
  · have h : (∑ _i ∈ s \ r, (1:ℝ)) ≤ ∑ i ∈ s \ r, 10*p i :=
      sum_le_sum fun i hi => hr i (mem_sdiff.mp hi).1 (mem_sdiff.mp hi).2
    rw [← mul_sum, sum_const, nsmul_eq_mul, mul_one] at h
    have h' : (∑ i ∈ s \ r, p i) ≤ ∑ i ∈ s, p i :=
      sum_le_sum_of_subset_of_nonneg sdiff_subset (fun i hi _ => hp i hi)
    have he : ((s \ r).card : ℝ) ≤ 20 := by linarith
    exact_mod_cast he
  · intro i hi
    by_cases h : i ∈ r
    · exact mem_union_left _ h
    · exact mem_union_right _ (mem_sdiff.mpr ⟨hi,h⟩)

/-- Density at one point, with the sign fixed throughout the cone. -/
theorem frequent (v w : ℝ) (hv : 1/9 ≤ v)
    (h : (10*v-1 ≤ 0 ∧ 10*w-1 ≤ 0) ∨ (0 ≤ 10*v-1 ∧ 0 ≤ 10*w-1)) :
    1 ≤ 10*w := by rcases h with h|h <;> linarith

/-- Adding the covering mask preserves the leading pivot. -/
theorem pivot (h a b t c : ℝ) (hh : 0 < h) (ha : 6*h ≤ a)
    (hb : b ≤ 5*h) (ht : t ≤ 8*h) (hc : h ≤ c) :
    b < a ∧ t < 9*c := by constructor <;> linarith

/-- The endpoint exclusion bound along the new normalized first direction. -/
theorem digits (d t θ : ℝ) (hd : 0 < d) (ht : 8*d*t ≥ 1)
    (hθ : 10*d*θ < 1) : θ < t := by
  apply lt_of_mul_lt_mul_left _ hd.le
  linarith

#print axioms deletion
#print axioms hits
#print axioms covered
#print axioms frequent
#print axioms pivot
#print axioms digits
end MixturePositions
