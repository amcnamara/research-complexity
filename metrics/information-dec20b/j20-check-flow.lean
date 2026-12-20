import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace PairedLearning

/-- Old eigenbasis accounting for a minimizer of the updated potential.
The diagonal h is the new high projection in that basis. -/
theorem traceGap {ι : Type*} (s : Finset ι) (w h : ι → ℝ)
    (lo : ∀ i, 0 ≤ h i) (hi : ∀ i, h i ≤ 1) :
    ∑ i ∈ s, min (w i) 2 + ∑ i ∈ s, (if w i ≤ 1 then h i else 0) ≤
      ∑ i ∈ s, ((1-h i)*w i+2*h i) := by
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro i _
  split
  · rename_i hh
    rw [min_eq_left (by linarith : w i ≤ 2)]
    nlinarith [lo i]
  · rcases le_total (w i) 2 with hh | hh
    · rw [min_eq_left hh]
      nlinarith [lo i]
    · rw [min_eq_right hh]
      nlinarith [hi i]

/-- a and c bound the low signal lost to the new high space and
the signal remaining in its complement, respectively. -/
theorem gain (a c signal gap price : ℝ)
    (h : signal ≤ a+c) (hs : 0 ≤ signal)
    (hgap : a^2 ≤ gap) (paid : gap+c^2 ≤ price) :
    signal^2 / 2 ≤ price := by
  nlinarith [sq_nonneg (a-c)]

/-- A signed scalar perturbation cannot increase when the estimate
is clipped to the nonnegative half-line. Includes missing children. -/
theorem clip (x z : ℝ) (hx : 0 ≤ x) : |x - max z 0| ≤ |x-z| := by
  rcases le_total z 0 with h | h
  · rw [max_eq_right h, sub_zero, abs_of_nonneg hx, abs_of_nonneg (by linarith : 0 ≤ x-z)]
    linarith
  · rw [max_eq_left h]

#print axioms traceGap
#print axioms gain
#print axioms clip
end PairedLearning
