import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Hall inequality from the degree bound, and two local parts of the
rainbow matching argument on ten labels. -/
namespace LabelSlice
open Finset

/-- X is a subset of the outside vertices, N contains its neighbors.
The degree count bounds twice the total number of edges by charging N
twice and the remaining vertices off X once. -/
theorem hall_count {r total x n rest : ℕ}
    (many : 9 * r < 2 * total) (ten : x + n + rest = 10)
    (charge : 2 * total ≤ 2 * n * r + rest * r) : x ≤ n := by
  by_contra! small
  have bound : 2 * n + rest ≤ 9 := by omega
  nlinarith [Nat.mul_le_mul_right r bound]

/-- The three selected crossings at a fixed pair come from distinct
colors. One color uses both ends, the others cannot use opposite ends. -/
theorem singles {V : Type} (a b c d : V) (ab : a ≠ b)
    (left : b = c) (right : a = d) (noSwap : c = d) : False :=
  ab (right.trans (noSwap.symm.trans left.symm))

/-- Given the forced capacities, the number of double pairs cannot be two. -/
theorem doubles {C : Type} [Fintype C] (three : Fintype.card C = 3)
    (missing ordinary : C → ℕ) (count : ∑ i, missing i = 2)
    (need : ∀ i, 4 + 2 * missing i = 5 + ordinary i) : False := by
  have lower : 3 ≤ ∑ i, missing i := by
    calc
      _ = ∑ _i : C, 1 := by simp [three]
      _ ≤ _ := by
        apply sum_le_sum
        intro i _
        have h := need i
        omega
  omega

/-- A class covers at most one of the distinct labels needed in a line.
Lift the resulting bound twice for sixteen boxes in three dimensions. -/
theorem exclude_six {a b c : ℕ} (first : 2 * 15 ≤ 7 * a)
    (second : a * 15 ≤ 7 * b) (outside : b + c ≤ 16) : c ≤ 5 := by omega

#print axioms hall_count
#print axioms singles
#print axioms doubles
#print axioms exclude_six
end LabelSlice
