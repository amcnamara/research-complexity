import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace AdjacentWalks
open Finset

/-- Charge the difference of two degree times count terms. Neither
    the target degree nor the size of its component is bounded. -/
theorem vertex (x y u v a w : ℕ) (degree : x ≤ y) (bound : x ≤ a)
    (ordered : u ≤ v) (top : v ≤ w) :
    y*v ≤ x*u + (y-x)*w + a*(v-u) := by
  have b := Nat.mul_le_mul_left (y-x) top
  have c := Nat.mul_le_mul_right (v-u) bound
  calc
    y*v = (x+(y-x))*v := by rw [Nat.add_sub_of_le degree]
    _ = x*v + (y-x)*v := by ring
    _ = x*(u+(v-u)) + (y-x)*v := by rw [Nat.add_sub_of_le ordered]
    _ ≤ x*u + (y-x)*w + a*(v-u) := by rw [Nat.mul_add]; omega

/-- Solve the total discrepancy recurrence with a degree budget e.
    The difference of powers is written without truncated subtraction. -/
theorem growth (a e : ℕ) (gap : ℕ → ℕ) (base : gap 0 = 0)
    (step : ∀ j, gap (j+1) ≤ e*(a+1)^j + a*gap j) (l : ℕ) :
    gap l + e*a^l ≤ e*(a+1)^l := by
  induction l with
  | zero => simp [base]
  | succ j ih =>
    calc
      gap (j+1) + e*a^(j+1) ≤ (e*(a+1)^j + a*gap j) + e*a^(j+1) :=
        Nat.add_le_add_right (step j) _
      _ = e*(a+1)^j + a*(gap j + e*a^j) := by ring
      _ ≤ e*(a+1)^j + a*(e*(a+1)^j) :=
        Nat.add_le_add_left (Nat.mul_le_mul_left a ih) _
      _ = e*(a+1)^(j+1) := by ring

/-- At most the total gap many integral local comparisons can
    be strict, including if several of them increase by more than one. -/
theorem count {V : Type} [Fintype V] (x y : V → ℕ)
    (ordered : ∀ v, x v ≤ y v) :
    #{v | x v < y v} + ∑ v, x v ≤ ∑ v, y v := by
  rw [show #{v | x v < y v} = ∑ v, if x v < y v then 1 else 0 from by
    simp [← sum_filter]]
  rw [← sum_add_distrib]
  apply sum_le_sum
  intro v _
  have := ordered v
  split <;> omega

#print axioms vertex
#print axioms growth
#print axioms count
end AdjacentWalks
