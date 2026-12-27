import Packing

/-!
Import CappedReview.imageBound from the pinned CHECK evidence. The selector
may depend arbitrarily on the face assignment. Both terminals and gate
functions may vary with the index. The face and the graph are common.
-/

namespace SwitchMenu
open Finset CappedReview

variable {X V T J : Type*} [DecidableEq V] [DecidableEq X]
    [Fintype T] [DecidableEq T] [Fintype J] [DecidableEq J]

/-- The named index and its answer vector together identify at most this
many different inputs. The list at each index has the same padded length. -/
theorem menuBound
    (edge : V → V → Prop) (src : X → V) (term : J → T → V)
    (rank : V → ℕ) (up : ∀ v w, edge v w → rank v < rank w)
    (I : Finset X) (C : J → Finset V) {K a : ℕ}
    (sep : ∀ j, cuts (routes edge src (term j)) I (C j))
    (deficit : ∀ j, (C j).card + K ≤ I.card)
    (price : Fintype.card J ≤ 2^a)
    (value : J → (↥I → Bool) → V → Bool)
    (step : ∀ j x y v, value j x v ≠ value j y v →
      (∃ i ∈ I, src i = v) ∨ ∃ w, edge w v ∧ value j x w ≠ value j y w)
    (pick : (↥I → Bool) → J) :
    (univ.image (fun x => (pick x, fun t => value (pick x) x (term (pick x) t)))).card
      ≤ 2^(a + (I.card-K)) := by
  let outputs (j : J) := univ.image (fun x t => value j x (term j t))
  let pairs (j : J) := (outputs j).image (fun y => (j, y))
  let record (x : ↥I → Bool) := (pick x, fun t => value (pick x) x (term (pick x) t))
  have covers : univ.image record ⊆ univ.biUnion pairs := by
    intro y hy
    obtain ⟨x,_,rfl⟩ := mem_image.mp hy
    exact mem_biUnion.mpr ⟨pick x, mem_univ _, mem_image.mpr
      ⟨_, mem_image.mpr ⟨x, mem_univ _, rfl⟩, rfl⟩⟩
  have count (j : J) : (pairs j).card ≤ 2^(I.card-K) := by
    apply card_image_le.trans
    exact imageBound edge src (term j) rank up I (C j) (sep j) (deficit j) (value j) (step j)
  calc
    _ ≤ (univ.biUnion pairs).card := card_le_card covers
    _ ≤ ∑ j, (pairs j).card := card_biUnion_le
    _ ≤ ∑ _j : J, 2^(I.card-K) := sum_le_sum fun j _ => count j
    _ = Fintype.card J * 2^(I.card-K) := by rw [sum_const, card_univ]; rfl
    _ ≤ 2^a * 2^(I.card-K) := Nat.mul_le_mul_right _ price
    _ = _ := (pow_add _ _ _).symm

/-- Exact identification on this single face already forces at least K
bits of index budget. No computation bound is placed on the selector. -/
theorem priceOfIdentification
    (edge : V → V → Prop) (src : X → V) (term : J → T → V)
    (rank : V → ℕ) (up : ∀ v w, edge v w → rank v < rank w)
    (I : Finset X) (C : J → Finset V) {K a : ℕ}
    (sep : ∀ j, cuts (routes edge src (term j)) I (C j))
    (deficit : ∀ j, (C j).card + K ≤ I.card)
    (price : Fintype.card J ≤ 2^a)
    (value : J → (↥I → Bool) → V → Bool)
    (step : ∀ j x y v, value j x v ≠ value j y v →
      (∃ i ∈ I, src i = v) ∨ ∃ w, edge w v ∧ value j x w ≠ value j y w)
    (pick : (↥I → Bool) → J)
    (identifies : Function.Injective
      (fun x => (pick x, fun t => value (pick x) x (term (pick x) t)))) :
    K ≤ a := by
  have count := menuBound edge src term rank up I C sep deficit price value step pick
  rw [card_image_of_injective _ identifies, card_univ, Fintype.card_fun, Fintype.card_bool,
      Fintype.card_coe] at count
  have bound := deficit (pick (fun _ => false))
  by_contra h
  have lt : a + (I.card-K) < I.card := by omega
  exact Nat.not_lt_of_ge count (Nat.pow_lt_pow_right (a := 2) (by decide) lt)

#print axioms menuBound
#print axioms priceOfIdentification
end SwitchMenu
