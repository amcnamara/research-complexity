import Mathlib.Algebra.Ring.Basic
import Mathlib.Algebra.BigOperators.Group.List.Defs
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace StateTilt

variable {R : Type*} [Ring R]

/-- The first coordinate is the child value and the second its default. -/
def deviations [DecidableEq R] : List (R × R) → ℕ
  | [] => 0
  | (x,y) :: l => (if x = y then 0 else 1) + deviations l

/-- Ordered expansion with a budget on the number of differences selected. -/
def truncated : List (R × R) → ℕ → R
  | [], _ => 1
  | (x,y) :: l, k => y * truncated l k +
      (if k = 0 then 0 else (x-y) * truncated l (k-1))

/-- No commutativity is assumed. -/
theorem ordered [DecidableEq R] (l : List (R × R)) (k : ℕ) (h : deviations l ≤ k) :
    truncated l k = (l.map Prod.fst).prod := by
  induction l generalizing k with
  | nil => simp [truncated]
  | cons a l ih =>
    rcases a with ⟨x,y⟩
    simp only [deviations] at h
    simp only [truncated, List.map_cons, List.prod_cons]
    by_cases hxy : x = y
    · subst x
      simp at h
      simp [ih k h]
    · simp only [if_neg hxy] at h
      rw [if_neg (show k ≠ 0 by omega), ih k (by omega), ih (k-1) (by omega)]
      rw [sub_mul, add_sub_cancel]

/-- A single incorrect integer entry forces a unit penalty. -/
theorem defect {ι : Type*} [Fintype ι] (v : ι → ℤ) (i : ι) (h : v i ≠ 0) :
    1 ≤ ∑ j, (v j)^2 := by
  have h0 : 1 ≤ (v i)^2 := by
    have hp : 0 < (v i)^2 := sq_pos_of_ne_zero h
    omega
  exact h0.trans (Finset.single_le_sum (f := fun j => (v j)^2)
    (fun j _ => sq_nonneg (v j)) (Finset.mem_univ i))

#print axioms ordered
#print axioms defect
end StateTilt
