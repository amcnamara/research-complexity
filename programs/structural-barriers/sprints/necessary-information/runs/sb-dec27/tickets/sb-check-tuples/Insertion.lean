import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Lattice.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Fibers of the insertion experiment. Each column has a finite view Y
and a set of possible inserted values. One joint view selects all lists.
Only the unlisted experiment has to factor over columns. -/

namespace TupleInsertion

open Finset
open scoped BigOperators Classical

variable {J Y I : Type} [Fintype J] [Fintype Y] [DecidableEq J] [DecidableEq I]

def room (Q : Finset J) (P : J → Y → Finset I)
    (L : (J → Y) → J → Finset I) (g : J → Y) (j : J) : Finset I :=
  if j ∈ Q then P j (g j) ∩ L g j else P j (g j)

def mass (P : J → Y → Finset I) (j : J) : ℝ := ∑ y, ((P j y).card : ℝ)

theorem ambient (Q : Finset J) (P : J → Y → Finset I)
    (L : (J → Y) → J → Finset I)
    (special : J → Y → Prop) [∀ j, DecidablePred (special j)]
    {a b : ℝ} (hb : 0 ≤ b)
    (small : ∀ j, (∑ y, if special j y then ((P j y).card : ℝ) else 0) ≤ a * mass P j)
    (large : ∀ g j, ¬ special j (g j) →
      ((L g j).card : ℝ) ≤ b * (P j (g j)).card) :
    (∑ g, ∏ j, ((room Q P L g j).card : ℝ)) ≤
      (a + b)^Q.card * ∏ j, mass P j := by
  let w (j : J) (y : Y) := ((P j y).card : ℝ)
  let u (j : J) (y : Y) :=
    if j ∈ Q then (if special j y then w j y else 0) + b * w j y else w j y
  have nn (j : J) (y : Y) : 0 ≤ u j y := by
    unfold u w
    split_ifs <;> positivity
  have point (g : J → Y) (j : J) : ((room Q P L g j).card : ℝ) ≤ u j (g j) := by
    by_cases inQ : j ∈ Q
    · simp only [room, u, if_pos inQ]
      by_cases h : special j (g j)
      · rw [if_pos h]
        refine le_trans ?_ (le_add_of_nonneg_right (mul_nonneg hb (Nat.cast_nonneg _)))
        unfold w
        exact_mod_cast card_le_card (inter_subset_left : P j (g j) ∩ L g j ⊆ _)
      · rw [if_neg h, zero_add]
        refine le_trans ?_ (large g j h)
        exact_mod_cast card_le_card (inter_subset_right : P j (g j) ∩ L g j ⊆ _)
    · simp [room, u, inQ, w]
  have column (j : J) : (∑ y, u j y) ≤ (if j ∈ Q then a + b else 1) * mass P j := by
    by_cases h : j ∈ Q
    · simp only [u, if_pos h, sum_add_distrib, ← mul_sum, add_mul]
      exact add_le_add (small j) le_rfl
    · simp [u, w, h, mass]
  calc
    _ ≤ ∑ g : J → Y, ∏ j, u j (g j) :=
      sum_le_sum fun g _ => prod_le_prod (fun _ _ => Nat.cast_nonneg _) fun j _ => point g j
    _ = ∏ j, ∑ y, u j y := (Fintype.prod_sum (κ := fun _ : J => Y) u).symm
    _ ≤ ∏ j, (if j ∈ Q then a + b else 1) * mass P j :=
      prod_le_prod (fun j _ => sum_nonneg fun y _ => nn j y) fun j _ => column j
    _ = _ := by rw [prod_mul_distrib, ← prod_filter]; simp

#print axioms ambient

end TupleInsertion
