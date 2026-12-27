import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.GroupWithZero.Finset
import Mathlib.Algebra.Field.Defs
import Mathlib.Data.Fintype.BigOperators

/-!
The first child containing the table is chosen in a directed-chain cover.
The last part contains precisely the tables that are zero in column c.
We check an alternating-difference test against this last part on the full
parent cube, at every number of coordinates and over any field.
-/

namespace Loss.Pivot
open Finset
variable {I K : Type*} [Fintype I] [DecidableEq I] [Field K]

/-- At a row, x is the test address, y the address of the difference,
and b is the value placed at y (the other cell contains zero). -/
def entry (x y c b : Bool) : K :=
  (if b then 1 else -1) *
  (if (b && y == c) then 0 else 1) *
  (if x == c || (b && y == x) then 1 else 0)

/-- A test for x uses all coordinates where x differs from c. -/
def delta (x y : I → Bool) (c : Bool) : K :=
  ∑ z : I → Bool, ∏ i, (entry (x i) (y i) c (z i) : K)

lemma one_row (x y c : Bool) :
    (∑ b, (entry x y c b : K)) =
      if x = y then (if x = c then -1 else 1) else 0 := by
  cases x <;> cases y <;> cases c <;> simp [Fintype.sum_bool, entry]

theorem isolate (x y : I → Bool) (c : Bool) :
    (delta x y c : K) =
      if x = y then ∏ i, (if x i = c then (-1 : K) else 1) else 0 := by
  unfold delta
  rw [← Fintype.prod_sum (fun i b => (entry (x i) (y i) c b : K))]
  simp_rw [one_row]
  split
  · rename_i eq
    subst y
    simp
  · rename_i ne
    obtain ⟨i, hi⟩ := Function.ne_iff.mp ne
    exact prod_eq_zero (mem_univ i) (by simp [hi])

/-- Other finite differences cannot cancel the test while leaving the
coefficient of the primary difference equal to one. -/
theorem no_correction (x : I → Bool) (c : Bool) (a : (I → Bool) → K)
    (unit : a x = 1) : (∑ y, a y * delta x y c) ≠ 0 := by
  rw [sum_eq_single_of_mem x (mem_univ _) (by
    intro y _ ne
    simp [isolate, Ne.symm ne])]
  rw [unit, one_mul, isolate, if_pos rfl]
  apply prod_ne_zero_iff.mpr
  intro i _
  split <;> simp

#print axioms isolate
#print axioms no_correction
end Loss.Pivot
