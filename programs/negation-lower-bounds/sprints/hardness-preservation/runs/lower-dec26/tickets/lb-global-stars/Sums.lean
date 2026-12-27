import Mathlib.Tactic.Abel
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card

namespace StarSums
open Finset
variable {V : Type} [AddCommGroup V]

/-- The common triple weight cancels. -/
theorem pivot (xy xt txY x y t : V) :
    (xy - x - y) - (xt - x - t) =
      (txY - xt - y) - (txY - xy - t) := by abel

/-- The two changes of bridge pivot and the two selected triples give
exactly the pool correction, including its sign. -/
theorem balance (old mid fresh p q u v i j s : V)
    (left : fresh - mid = p - q) (right : mid - old = u - v) :
    s - (s + (p - q + u - v - i - j)) - old + fresh - i - j = 0 := by
  have b : fresh = p - q + (u - v + old) := by
    rw [← (sub_eq_iff_eq_add.mp right)]
    exact sub_eq_iff_eq_add.mp left
  rw [b]
  abel

/-- A representation avoiding the extra index gives the plus request. -/
theorem plus {A : Type} [DecidableEq A] (v : A → V) (s t : Finset A) (x : A)
    (newx : x ∉ s) (absent : x ∉ t) (size : t.card = (insert x s).card)
    (eq : (∑ i ∈ t, v i) = ∑ i ∈ insert x s, v i) :
    x ∉ t ∧ t.card = s.card + 1 ∧ (∑ i ∈ t, v i) = (∑ i ∈ s, v i) + v x := by
  rw [sum_insert newx, add_comm] at eq
  exact ⟨absent, by simpa [newx] using size, eq⟩

/-- A representation meeting the extra index gives the minus request. -/
theorem minus {A : Type} [DecidableEq A] (v : A → V) (s t : Finset A) (x : A)
    (hit : x ∈ t) (size : t.card = s.card)
    (eq : (∑ i ∈ t, v i) = ∑ i ∈ s, v i) :
    x ∉ t.erase x ∧ (t.erase x).card = s.card - 1 ∧
      (∑ i ∈ t.erase x, v i) = (∑ i ∈ s, v i) - v x := by
  refine ⟨by simp, by rw [card_erase_of_mem hit, size], ?_⟩
  exact eq_sub_iff_add_eq.mpr ((sum_erase_add _ _ hit).trans eq)

theorem count (k z : ℕ) (fit : 144*k+1 ≤ z) (pos : 0 < k) :
    2 + (z-1-144*k) + 138*k + 2*(k+1) + 4*(k-1) = z-1 := by omega

#print axioms pivot
#print axioms balance
#print axioms plus
#print axioms minus
#print axioms count
end StarSums
