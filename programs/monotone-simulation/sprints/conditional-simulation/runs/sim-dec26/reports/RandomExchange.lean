import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace RandomExchange
open Finset

/-- Count exceptional starts before conditioning on any allowed pivot set.
The type D is the set of choices from the rows of a block. -/
theorem small_fibers {D S : Type} [Fintype D] [Fintype S] [DecidableEq S]
    (f : D → S) (t : ℕ) :
    (univ.filter fun x : D => (univ.filter fun y => f y = f x).card < t).card ≤
      Fintype.card S * t := by
  let bad := univ.filter fun j : S => (univ.filter fun y => f y = j).card < t
  have eq : (univ.filter fun x : D => (univ.filter fun y => f y = f x).card < t)
      = univ.filter (fun x => f x ∈ bad) := by
    ext x
    simp [bad]
  rw [eq, ← sum_card_fiberwise_eq_card_filter]
  calc
    _ ≤ ∑ _j ∈ bad, t := sum_le_sum fun j hj =>
        Nat.le_of_lt (mem_filter.mp hj).2
    _ ≤ _ := by
      rw [sum_const_nat (m := t) (fun _ _ => rfl)]
      exact Nat.mul_le_mul_right _ (card_le_univ _)

/-- Discarding the original selection loses at most half the mass
in a fiber of size at least two. -/
theorem changed_choices {D S : Type} [Fintype D] [DecidableEq D] [DecidableEq S]
    (f : D → S) (x : D)
    (large : 2 ≤ (univ.filter fun y => f y = f x).card) :
    (univ.filter fun y => f y = f x).card ≤
      2 * ((univ.filter fun y => f y = f x).erase x).card := by
  have h := card_erase_add_one (s := univ.filter fun y => f y = f x)
    (a := x) (by simp)
  omega

/-- With at least half the arrays good and a quarter of their blocks
good, uniform array and block choice succeeds at least one eighth of the time. -/
theorem average {A B : Type} [Fintype A] [Fintype B] (good : Finset A)
    (eligible : A → Finset B)
    (arrays : Fintype.card A ≤ 2 * good.card)
    (blocks : ∀ a ∈ good, Fintype.card B ≤ 4 * (eligible a).card) :
    Fintype.card (A × B) ≤ 8 * ∑ a, (eligible a).card := by
  have h := sum_le_sum (s := good) blocks
  rw [sum_const_nat (m := Fintype.card B) (fun _ _ => rfl), ← mul_sum] at h
  have bound : ∑ a ∈ good, (eligible a).card ≤ ∑ a, (eligible a).card :=
    sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun _ _ _ => Nat.zero_le _)
  rw [Fintype.card_prod]
  have h' := Nat.mul_le_mul_right (Fintype.card B) arrays
  rw [Nat.mul_assoc] at h'
  omega

#print axioms small_fibers
#print axioms changed_choices
#print axioms average

end RandomExchange
