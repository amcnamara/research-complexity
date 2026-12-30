import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace IntervalEntropy

/-- Restricted to one forward input and one backward output, u is the
incoming signal (including raw prices) and v the returning coefficient.
No division, choice of a unique winner or exclusion of zero gaps. -/
theorem endpoints {ι : Type*} (J : Finset ι)
    (d h r q u v : ι → ℝ) (N : ι → ι → ℝ)
    (fwd : ∀ i ∈ J, d i = u i + ∑ j ∈ J, N i j * h j)
    (bwd : ∀ j ∈ J, r j = v j + ∑ i ∈ J, N i j * q i) :
    (∑ j ∈ J, ((r j - q j) * h j + q j * (h j - d j))) =
      (∑ j ∈ J, v j * h j) - ∑ i ∈ J, q i * u i := by
  have expand : ∀ j ∈ J,
      (r j - q j) * h j + q j * (h j - d j) =
        v j * h j - q j * u j +
        (∑ i ∈ J, q i * (N i j * h j)) - ∑ i ∈ J, q j * (N j i * h i) := by
    intro j hj
    rw [fwd j hj, bwd j hj, add_sub_assoc, add_mul, sub_mul, Finset.sum_mul,
        mul_sub, mul_add, Finset.mul_sum]
    have e : (∑ i ∈ J, N i j * q i * h j) = ∑ i ∈ J, q i * (N i j * h j) :=
      Finset.sum_congr rfl fun _ _ => by ring
    rw [e]
    ring
  rw [Finset.sum_congr rfl expand, Finset.sum_sub_distrib, Finset.sum_add_distrib,
      Finset.sum_sub_distrib]
  conv_lhs =>
    lhs
    rhs
    rw [Finset.sum_comm]
  ring

/-- Fix the substitution word of one input in a short block. If all
formal gaps so evaluated have the same signs on a second input then
the word is compatible there too. The induction uses true hinge values. -/
theorem replay (I : Finset ℕ) (u s w t : ℕ → ℝ) (N : ℕ → ℕ → ℝ)
    (hu : ∀ i ∈ I, s i = u i + ∑ j ∈ I.filter (· < i), N i j * max (s j) 0)
    (ht : ∀ i ∈ I, t i = u i + ∑ j ∈ I.filter (· < i), N i j *
             (if w j > 0 then t j else 0))
    (test : ∀ i ∈ I, w i > 0 ↔ t i > 0) :
    ∀ i ∈ I, s i = t i := by
  intro i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    intro hi
    rw [hu i hi, ht i hi]
    congr 1
    apply Finset.sum_congr rfl
    intro j hj
    obtain ⟨hjI, hjlt⟩ := Finset.mem_filter.mp hj
    simp only [ih j hjlt hjI, test j hjI]
    split
    · rename_i h
      rw [max_eq_left h.le]
    · rename_i h
      rw [max_eq_right (le_of_not_gt h)]

#print axioms endpoints
#print axioms replay
end IntervalEntropy
