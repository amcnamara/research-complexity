import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

open Finset Equiv
namespace MixedClock

variable {J : Type} [Fintype J] [DecidableEq J]

/-- Site labels already prescribed by a proposed embedding in a schedule.
    No independence of observations at the prescribed sites is assumed. -/
theorem oneLevel (s : Finset J) (wanted : J → J) :
    (univ.filter (fun f : Perm J => ∀ j ∈ s, f j = wanted j)).card ≤
      Nat.factorial (Fintype.card J - s.card) := by
  let ok := univ.filter (fun f : Perm J => ∀ j ∈ s, f j = wanted j)
  change ok.card ≤ _
  by_cases empty : ok = ∅
  · simp [empty]
  obtain ⟨g,hg⟩ := nonempty_iff_ne_empty.mpr empty
  rw [← card_compl, ← card_perms_of_finset]
  apply card_le_card_of_injOn (fun f : Perm J => g⁻¹ * f)
  · intro f hf
    apply mem_perms_of_finset_iff.mpr
    intro x hx
    apply mem_compl.mpr
    intro inside
    apply hx
    rw [Perm.mul_apply,(mem_filter.mp hf).2 _ inside,
        ← (mem_filter.mp hg).2 _ inside, Perm.inv_apply_self]
  intro f _ z _ e
  exact mul_left_cancel e

variable {I T : Type} [Fintype I] [DecidableEq I]

/-- A list of candidate embeddings, possibly using different sites per
    embedding. Each fixes labels from independent level permutations. -/
theorem candidates [DecidableEq T] (tests : Finset T)
    (s : T → I → Finset J) (wanted : T → I → J → J)
    (cap : ℕ)
    (hcap : ∀ t ∈ tests, (∏ i, Nat.factorial (Fintype.card J - (s t i).card)) ≤ cap) :
    (tests.biUnion (fun t => univ.filter
      (fun p : I → Perm J => ∀ i, ∀ j ∈ s t i, p i j = wanted t i j))).card ≤
      tests.card * cap := by
  apply card_biUnion_le_card_mul
  intro t ht
  let opts (i : I) := univ.filter
    (fun f : Perm J => ∀ j ∈ s t i, f j = wanted t i j)
  have he : (univ.filter
      (fun p : I → Perm J => ∀ i, ∀ j ∈ s t i, p i j = wanted t i j)) =
      Fintype.piFinset opts := by
    ext p
    simp [Fintype.mem_piFinset, opts]
  rw [he,Fintype.card_piFinset]
  apply le_trans _ (hcap t ht)
  suffices hh : ∀ u : Finset I, (∏ i ∈ u, (opts i).card) ≤
      ∏ i ∈ u, Nat.factorial (Fintype.card J - (s t i).card) from hh univ
  intro u
  induction u using Finset.induction_on with
  | empty => simp
  | @insert a u ha ih =>
    rw [prod_insert ha,prod_insert ha]
    exact Nat.mul_le_mul (oneLevel (s t a) (wanted t a)) ih

#print axioms oneLevel
#print axioms candidates
end MixedClock
