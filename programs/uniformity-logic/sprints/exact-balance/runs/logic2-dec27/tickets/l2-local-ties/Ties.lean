import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace RowTies

variable {ι : Type} [Fintype ι]

/-- Only positive branches are indexed. A backward error cannot disappear
if the two marginal masses agree. -/
theorem retained (w src dst : ι → ℝ)
    (hw : ∀ i, 0 < w i) (back : ∀ i, dst i ≤ src i)
    (transport : ∑ i, w i * src i = ∑ i, w i * dst i) :
    ∀ i, src i = dst i := by
  intro i
  by_contra ne
  have bad : ∑ j, w j * dst j < ∑ j, w j * src j := by
    apply sum_lt_sum
    · intro j _
      exact mul_le_mul_of_nonneg_left (back j) (hw j).le
    · exact ⟨i, mem_univ _, mul_lt_mul_of_pos_left (lt_of_le_of_ne (back i) (Ne.symm ne)) (hw i)⟩
  exact (ne_of_lt bad) transport.symm

/-- The branch weight already includes the simultaneous tie test. The
vertical sign gives the zero mass, which the independent horizontal
transport equates to the first-column mass, including the diagonal. -/
theorem noError (w src dst before after zero wrap : ι → ℝ)
    (hw : ∀ i, 0 < w i) (back : ∀ i, dst i ≤ src i)
    (transport : ∑ i, w i * src i = ∑ i, w i * dst i)
    (absent : ∀ i, dst i * wrap i = 0)
    (sign : ∀ i, after i + wrap i = before i + zero i)
    (weighted : ∑ i, w i * dst i * after i = ∑ i, w i * src i * before i)
    (diag : ℝ) (horizontal : diag ≤ ∑ i, w i * src i * zero i)
    (nonneg : 0 ≤ diag) : diag = 0 := by
  have same := retained w src dst hw back transport
  have step (i : ι) :
      w i * dst i * after i =
        w i * src i * before i + w i * src i * zero i := by
    rw [same i, ← mul_add, ← sign i, mul_add, mul_assoc (w i) (dst i) (wrap i),
      absent i, mul_zero, add_zero]
  simp only [step, sum_add_distrib] at weighted
  linarith only [weighted, horizontal, nonneg]

/-- Recover the cut mass without conditioning on its representative.
The weak test on the target is the strict test plus the arrival flag. -/
theorem firstMass (w strict equal cut : ι → ℝ)
    (transport : ∑ i, w i * (strict i + equal i) =
                 ∑ i, w i * (strict i + cut i))
    (anchor : ∑ i, w i * equal i = 1) :
    ∑ i, w i * cut i = 1 := by
  simp only [mul_add, sum_add_distrib] at transport
  exact (add_left_cancel transport).symm.trans anchor

/-- On the nonwrap head-tuple incidences, the current negative mass
plus zero reindexes to all negative mass (initial is zero).
Adding back the last zeros prices the entire tuple population. -/
theorem tupleMass (w neg zero last : ι → ℝ) (side heads : ℝ)
    (flow : ∑ i, w i * (1 - last i) * (neg i + zero i) = ∑ i, w i * neg i)
    (initialAndLast : ∑ i, w i * last i * (neg i + zero i) = side)
    (horizontal : ∑ i, w i * zero i = heads) :
    heads = side := by
  have split : (∑ i, w i * (1 - last i) * (neg i + zero i)) +
      (∑ i, w i * last i * (neg i + zero i)) =
      (∑ i, w i * neg i) + ∑ i, w i * zero i := by
    rw [← sum_add_distrib, ← sum_add_distrib]
    exact sum_congr rfl (fun i _ => by ring)
  rw [flow, initialAndLast, horizontal] at split
  exact (add_left_cancel split).symm

#print axioms retained
#print axioms noError
#print axioms firstMass
#print axioms tupleMass

end RowTies
