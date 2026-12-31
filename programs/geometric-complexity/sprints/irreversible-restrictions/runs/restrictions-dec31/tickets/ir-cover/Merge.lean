import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.LinearAlgebra.LinearIndependent.Defs
import Mathlib.Tactic.Linarith

namespace Merge
open Finset

/-- Inputs are signed point masses, the target and one newly paid maximum. -/
theorem sees {X : Type*} (S : Finset X) (m h y : X → ℝ)
    (contact : ∀ x ∈ S, 0 < m x → y x = h x)
    (below : ∀ x ∈ S, y x ≤ h x)
    (pos : 0 < ∑ x ∈ S, m x * h x) :
    0 < ∑ x ∈ S, m x * y x := by
  apply lt_of_lt_of_le pos
  apply sum_le_sum
  intro x hx
  rcases le_or_gt (m x) 0 with l | r
  · exact mul_le_mul_of_nonpos_left (below x hx) l
  · rw [contact x hx r]

/-- The records are the witness evaluations on all the paid maxima.
Orthogonality to earlier maxima and strict detection of the new one
suffice even when arbitrary later maxima reuse those same signals. -/
theorem independent {I : Type*} [LinearOrder I] (record : I → I → ℝ)
    (past : ∀ i j, j < i → record i j = 0)
    (own : ∀ i, 0 < record i i) :
    LinearIndependent ℝ record := by
  classical
  apply linearIndependent_iff'.mpr
  intro s g h i hi
  by_contra hgi
  let t := s.filter (fun j => g j ≠ 0)
  have hn : t.Nonempty := ⟨i, mem_filter.mpr ⟨hi, hgi⟩⟩
  let k := t.min' hn
  obtain ⟨hk, gn⟩ := mem_filter.mp (t.min'_mem hn)
  have e := congrFun h k
  simp only [sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at e
  rw [sum_eq_single_of_mem k hk] at e
  · exact (mul_ne_zero gn (ne_of_gt (own k))) e
  · intro j hj jne
    by_cases gj : g j = 0
    · exact mul_eq_zero_of_left gj _
    · have kj : k ≤ j := t.min'_le j (mem_filter.mpr ⟨hj, gj⟩)
      exact mul_eq_zero_of_right _ (past j k (lt_of_le_of_ne kj (Ne.symm jne)))

#print axioms sees
#print axioms independent
end Merge
