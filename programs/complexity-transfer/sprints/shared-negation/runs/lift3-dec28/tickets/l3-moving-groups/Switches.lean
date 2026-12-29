import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

open Finset

namespace OrderedSwitches

variable {A B : Type*} [Preorder A] [Preorder B]

/-- Equal output and record at both ends fix the hits between them.
    The two cross identities are the only use of the physical cuts. -/
theorem interval {C : Type*} [PartialOrder C] (f : A → B → C)
    {a b c : A} {u v w : B} (ab : a ≤ b) (bc : b ≤ c) (uv : u ≤ v) (vw : v ≤ w)
    (mono : ∀ a b u v, a ≤ b → u ≤ v → f a u ≤ f b v)
    (lo : f a u = f a w) (hi : f c w = f a w) :
    f b v = f a w := by
  exact le_antisymm ((mono b c v w bc vw).trans_eq hi)
    (lo.symm.trans_le (mono a b u v ab uv))

/-- An outgoing transition cannot reuse an earlier record-output pair. -/
theorem transitions {R : Type*} [Fintype R] (s : Finset ℕ)
    (r : ℕ → R) (v : ℕ → Bool)
    (holds : ∀ i ∈ s, ∀ j ∈ s, i < j → r i = r j → v i = v j → v (i+1) = v i)
    (moves : ∀ i ∈ s, v (i+1) ≠ v i) :
    s.card ≤ 2 * Fintype.card R := by
  let f (i : ℕ) := (v i, r i)
  have hinj : Set.InjOn f ↑s := by
    intro i hi j hj eq
    have hv : v i = v j := congrArg Prod.fst eq
    have hr : r i = r j := congrArg Prod.snd eq
    rcases lt_trichotomy i j with h | h | h
    · exact False.elim (moves i hi (holds i hi j hj h hr hv))
    · exact h
    · exact False.elim (moves j hj (holds j hj i hi h hr.symm hv.symm))
  have h := card_le_card_of_injOn f (t := (univ : Finset (Bool × R)))
    (fun i _ => mem_univ (f i)) hinj
  simpa using h

/-- Charge an alternating correction to its changing output slots. -/
theorem cover {I : Type*} (slots : Finset I) (n : ℕ) (moves : I → Finset ℕ)
    (ranges : I → ℕ) (pays : ∀ i ∈ slots, (moves i).card ≤ 2 * ranges i)
    (hit : ∀ j < n, ∃ i ∈ slots, j ∈ moves i) :
    n ≤ 2 * ∑ i ∈ slots, ranges i := by
  have sub : range n ⊆ slots.biUnion moves := by
    intro j hj
    exact mem_biUnion.mpr (hit j (mem_range.mp hj))
  calc
    n = (range n).card := (card_range n).symm
    _ ≤ (slots.biUnion moves).card := card_le_card sub
    _ ≤ ∑ i ∈ slots, (moves i).card := card_biUnion_le
    _ ≤ ∑ i ∈ slots, 2 * ranges i := sum_le_sum pays
    _ = _ := (mul_sum slots ranges 2).symm

#print axioms interval
#print axioms transitions
#print axioms cover

end OrderedSwitches
