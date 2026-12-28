import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

/- One step of the deterministic choice of a map for one trial.
   Each constraint has a set of maps giving a positive response.
   Clear denominators in all conditional expectations. -/
namespace PairSchedule
open Finset
variable {α : Type}

def nextCost (I : Finset α) (w : α → ℕ) (A : α → Finset ℕ) (g : ℕ) :=
  ∑ i ∈ I, (w i + if g ∈ A i then w i else 0)

theorem fixOne (I : Finset α) (G : Finset ℕ) (w : α → ℕ) (A : α → Finset ℕ)
    (pos : G.Nonempty) (sub : ∀ i ∈ I, A i ⊆ G) :
    ∃ g ∈ G, G.card * nextCost I w A g ≤
      ∑ i ∈ I, (G.card + (A i).card) * w i := by
  have eq : ∑ g ∈ G, nextCost I w A g =
      ∑ i ∈ I, (G.card + (A i).card) * w i := by
    unfold nextCost
    rw [sum_comm]
    refine sum_congr rfl ?_
    intro i hi
    have h : G.filter (fun g => g ∈ A i) = A i := by
      ext g
      exact mem_filter.trans ⟨fun u => u.2, fun u => ⟨sub i hi u, u⟩⟩
    rw [sum_add_distrib, ← sum_filter, h, sum_const, sum_const,
        Nat.nsmul_eq_mul, Nat.nsmul_eq_mul, add_mul]
  rw [← eq]
  by_contra h
  have each (g : ℕ) (hg : g ∈ G) :
      (∑ j ∈ G, nextCost I w A j) < G.card * nextCost I w A g :=
    Nat.lt_of_not_ge (fun le => h ⟨g, hg, le⟩)
  have bad := sum_lt_sum_of_nonempty pos each
  rw [sum_const, Nat.nsmul_eq_mul, ← mul_sum] at bad
  exact Nat.lt_irrefl _ bad

theorem outsider (I : Finset α) (hits : α → ℕ) (i : α) (hi : i ∈ I)
    (trials errors : ℕ) (budget : 8 * errors ≤ trials)
    (mass : (∑ j ∈ I, (2:ℕ) ^ hits j)^4 < 2^trials) :
    2 * (hits i + errors) < trials := by
  have one : 2 ^ hits i ≤ ∑ j ∈ I, (2:ℕ) ^ hits j :=
    single_le_sum (f := fun j => (2:ℕ) ^ hits j) (fun _ _ => Nat.zero_le _) hi
  have low := lt_of_le_of_lt (Nat.pow_le_pow_left one 4) mass
  rw [← pow_mul] at low
  have small : hits i * 4 < trials := by
    by_contra! h
    exact Nat.not_le_of_lt low (Nat.pow_le_pow_right (by decide) h)
  omega

#print axioms fixOne
#print axioms outsider
end PairSchedule
