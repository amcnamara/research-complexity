import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseProfile
open Finset

/-- Index i is an ordered pair of distinct groups; rev i reverses it.
    All other cross moments vanish and the reverse term costs at most
    the average of the two diagonal terms. -/
theorem ordered {ι : Type*} [Fintype ι] [DecidableEq ι]
    (rev : ι ≃ ι) (ne : ∀ i, rev i ≠ i)
    (K : ι → ι → ℝ) (off : ∀ i j, j ≠ i → j ≠ rev i → K i j = 0)
    (bound : ∀ i, 2*K i (rev i) ≤ K i i + K (rev i) (rev i)) :
    (∑ i, ∑ j, K i j) ≤ 2 * ∑ i, K i i := by
  have row (i : ι) : (∑ j, K i j) = K i i + K i (rev i) := by
    rw [← sum_subset (subset_univ ({i,rev i} : Finset ι))
      (fun j _ h => by
        simp only [mem_insert, mem_singleton, not_or] at h
        exact off i j h.1 h.2)]
    rw [sum_insert (by simpa using (ne i).symm), sum_singleton]
  have total := sum_le_sum (s := univ) (fun i _ => bound i)
  rw [← mul_sum, sum_add_distrib, rev.sum_comp (fun i => K i i)] at total
  simp_rw [row, sum_add_distrib]
  linarith

/-- Entrywise expansion before summing the cross-group matrix. -/
theorem expand (m n v w u z : ℝ) :
    (m+v)*(n+w) = m*n+m*w+v*n+u*z+(v-u)*w+u*(w-z) := by ring

#print axioms ordered
#print axioms expand
end DenseProfile
