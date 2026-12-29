import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Basic
import Mathlib.Data.Fintype.Basic

/-!
Any persistent representation supporting the respective forced choices at
two inputs incurs simultaneous ambiguity on every changed gadget at a join.
The representation can be the union of accepting proof leaves with one name.
-/
namespace Persistence
open Classical

variable {I J X : Type} [DecidableEq I]

def diff (a b : Finset I) := (a \ b) ∪ (b \ a)

theorem pairSize (a b : Finset I) (same : a.card = b.card) :
    (diff a b).card = 2 * (b \ a).card := by
  have h : Disjoint (a \ b) (b \ a) := by
    refine Finset.disjoint_left.mpr ?_
    intro i hi hj
    exact (Finset.mem_sdiff.mp hi).2 (Finset.mem_sdiff.mp hj).1
  rw [diff, Finset.card_union_of_disjoint h]
  have h₁ := Finset.card_sdiff_add_card_inter a b
  have h₂ := Finset.card_sdiff_add_card_inter b a
  rw [Finset.inter_comm b a] at h₂
  omega

variable (keep : X → I → J → Bool → Prop)

def both (x : X) (i : I) := ∀ j, keep x i j false ∧ keep x i j true

theorem persist [Preorder X] {x y z : X} (hx : x ≤ z) (hy : y ≤ z)
    (inc : ∀ p q, p ≤ q → ∀ i j a, keep p i j a → keep q i j a)
    {a b : Finset I}
    (rows : ∀ i j, keep x i j (decide (i ∈ a)))
    (cols : ∀ i j, keep y i j (decide (i ∈ b))) :
    ∀ i ∈ diff a b, both keep z i := by
  intro i hi j
  have u := inc x z hx i j _ (rows i j)
  have v := inc y z hy i j _ (cols i j)
  rcases Finset.mem_union.mp hi with h | h
  · obtain ⟨p, q⟩ := Finset.mem_sdiff.mp h
    simpa [p, q] using And.intro v u
  · obtain ⟨p, q⟩ := Finset.mem_sdiff.mp h
    simpa [p, q] using And.intro u v

theorem bound [Fintype I] {x : X} {a b : Finset I} {d : ℕ}
    (h : ∀ i ∈ diff a b, both keep x i)
    (cap : (Finset.univ.filter (both keep x)).card ≤ d)
    (eq : a.card = b.card) :
    (b \ a).card ≤ d / 2 := by
  have hs : diff a b ⊆ Finset.univ.filter (both keep x) := by
    intro i hi
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, h i hi⟩
  have hle := (Finset.card_le_card hs).trans cap
  rw [pairSize a b eq] at hle
  omega

#print axioms pairSize
#print axioms persist
#print axioms bound
end Persistence
