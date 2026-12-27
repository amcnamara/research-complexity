import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Gate.Controls
open Finset

def answer (x y z g t : Bool) : Bool :=
  (x && (y || (z && g))) || ((x && (y || z || g)) && t)

theorem honest (x y z g : Bool) :
    answer x y z g (!g) = (x && (y || z)) := by
  cases x <;> cases y <;> cases z <;> cases g <;> decide

theorem tests (x y g : Bool) :
    answer x false true g false = (x && g) ∧
    answer true y false g true = (y || g) := by
  cases x <;> cases y <;> cases g <;> decide

/-- Each column listed in C has a common zero at some good row.
Each row listed in R has a common one at some bad column.
Columns of A index the A tests, rows of B the B tests. -/
theorem common_answers {X Y : Type}
    (C : Finset Y) (R : Finset X)
    (A B : X → Y → Bool)
    (hz : ∃ x, ∀ j ∈ C, A x j = false)
    (ho : ∃ y, ∀ i ∈ R, B i y = true) :
    ∃ x : X, ∃ y : Y, (∀ j ∈ C, answer true false true (A x j) false = false) ∧
           (∀ i ∈ R, answer true false false (B i y) true = true) := by
  obtain ⟨x, hx⟩ := hz
  obtain ⟨y, hy⟩ := ho
  exact ⟨x, y, fun j hj => by rw [hx j hj]; decide,
    fun i hi => by rw [hy i hi]; decide⟩

/-- For an integer grid of quantile levels, q*r is the full grid
length in a stage, r levels are omitted. N is the number of
(stage,score) pairs. The sum over levels of the list hits is
bounded using the first occurrences plus all repeated values. -/
theorem list_charge (N q r first marks hits : ℕ)
    (caught repeated : ℕ → ℕ)
    (outside : hits ≤ r*N + ∑ i ∈ range ((q-1)*r), caught i)
    (new_hits : ∀ i ∈ range ((q-1)*r), caught i ≤ first + repeated i)
    (cap : ∀ i ∈ range ((q-1)*r), repeated i ≤ marks) :
    hits ≤ r*N + (q-1)*r*(first+marks) := by
  have s : (∑ i ∈ range ((q-1)*r), caught i) ≤
      ∑ _i ∈ range ((q-1)*r), (first+marks) :=
    sum_le_sum fun i hi => (new_hits i hi).trans (Nat.add_le_add_left (cap i hi) _)
  simp only [sum_const, nsmul_eq_mul, Nat.cast_id, card_range] at s
  exact outside.trans (Nat.add_le_add_left s _)

#print axioms honest
#print axioms tests
#print axioms common_answers
#print axioms list_charge
end Gate.Controls
