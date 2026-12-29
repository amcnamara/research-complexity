import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
Abstract implications used for the coupled decision in moving.md.
The movement relation represents realizable changes on a fixed permission word.
-/
namespace Coupled
open Finset

section Transfer
variable {V I : Type*} [AddCommGroup V]

/-- Each relation edge attests the difference with every other coordinate fixed. -/
theorem path_move (e : I → V) (R : I → I → Prop) (change : V → Prop)
    (z : change 0)
    (add : ∀ a b, change a → change b → change (a + b))
    (edge : ∀ i j, R i j → change (e i - e j))
    {i j : I} (p : Relation.ReflTransGen R i j) : change (e i - e j) := by
  induction p with
  | refl => simpa using z
  | @tail a b _ hab ih =>
    simpa only [sub_add_sub_cancel] using add _ _ ih (edge a b hab)

/-- Cancellation at representatives suffices even with shared vertices or paths.
Use the support of the mismatch as s, and include a dummy with vector zero in I. -/
theorem correct_mismatch (e : I → V) (R : I → I → Prop) (change : V → Prop)
    (z : change 0)
    (add : ∀ a b, change a → change b → change (a + b))
    (edge : ∀ i j, R i j → change (e i - e j))
    (s : Finset I) (rep : I → I)
    (mobile : ∀ i ∈ s, Relation.ReflTransGen R i (rep i))
    (cancel : ∑ i ∈ s, e (rep i) = 0) :
    change (∑ i ∈ s, e i) := by
  classical
  have combine (t : Finset I) (sub : t ⊆ s) :
      change (∑ i ∈ t, (e i - e (rep i))) := by
    induction t using Finset.induction_on with
    | empty => simpa using z
    | @insert i t h ih =>
      rw [sum_insert h]
      exact add _ _ (path_move e R change z add edge (mobile i (sub (mem_insert_self i t))))
        (ih fun _ ht => sub (mem_insert_of_mem ht))
  simpa only [sum_sub_distrib, cancel, sub_zero] using combine s (Subset.refl _)
end Transfer

section Sites
variable {Site Node I Class V X : Type*}

/-- For rooted subtrees, a deeper nearest occurrence is on the path from the
other nearest occurrence to a common node. Only this implication is needed. -/
theorem common_bag (occurs : Site → Node → Prop) (first : Site → Node)
    (depth : Node → ℕ)
    (nested : ∀ i j t, occurs i t → occurs j t →
      depth (first j) ≤ depth (first i) → occurs j (first i))
    (s : Finset Site) (live : s.Nonempty)
    (pairs : ∀ i ∈ s, ∀ j ∈ s, ∃ t, occurs i t ∧ occurs j t) :
    ∃ t, ∀ i ∈ s, occurs i t := by
  obtain ⟨i, hi, hd⟩ := exists_max_image s (fun a => depth (first a)) live
  refine ⟨first i, ?_⟩
  intro j hj
  obtain ⟨t, hit, hjt⟩ := pairs i hi j hj
  exact nested i j t hit hjt (hd j hj)

/-- A containing piece and a common bag give one witness per component.
Outside the marked sites, uniqueness identifies the preselected XOR charges. -/
theorem patch (part : I → Class) (link : I → I → Prop)
    (localTo : ∀ i j, link i j → part i = part j)
    (ok : I → X → Prop) (agree : I → I → X → X → Prop)
    (mark : I → Prop) (charge : I → X → V) (target : I → V)
    (forced : ∀ i x, ¬mark i → ok i x → charge i x = target i)
    (localWitness : ∀ c, ∃ w : I → X,
      (∀ i, part i = c → ok i (w i)) ∧
      (∀ i, part i = c → mark i → charge i (w i) = target i) ∧
      (∀ i j, part i = c → link i j → agree i j (w i) (w j))) :
    ∃ w : I → X, (∀ i, ok i (w i)) ∧
      (∀ i, charge i (w i) = target i) ∧
      (∀ i j, link i j → agree i j (w i) (w j)) := by
  choose w hw using localWitness
  refine ⟨fun i => w (part i) i, fun i => (hw (part i)).1 i rfl, ?_, ?_⟩
  · intro i
    by_cases h : mark i
    · exact (hw (part i)).2.1 i rfl h
    · exact forced i _ h ((hw (part i)).1 i rfl)
  · intro i j h
    change agree i j (w (part i) i) (w (part j) j)
    rw [← localTo i j h]
    exact (hw (part i)).2.2 i j rfl h
end Sites

#print axioms path_move
#print axioms correct_mismatch
#print axioms common_bag
#print axioms patch
end Coupled
