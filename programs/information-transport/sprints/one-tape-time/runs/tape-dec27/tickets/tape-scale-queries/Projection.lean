import Mathlib.Data.Finset.Card
import Mathlib.Data.Set.Basic

/-!
A local oracle label for one packet. The projection may be scattered.
Record decoding and the simulation of the machine itself are external.
-/
namespace QueryScale
open Finset
variable {W X P I Z : Type}

noncomputable def view (B : Set W) (proj : W → X) (y : W) : Option X := by
  classical
  exact if proj y ∈ proj '' B then some (proj y) else none

/-- The code preserves comparison with every possible positive word. -/
theorem matches_positive (B : Set W) (proj : W → X) (x y : W)
    (same : view B proj y = view B proj x) {b : W} (hb : b ∈ B) :
    proj y = proj b ↔ proj x = proj b := by
  classical
  have h (z : W) : view B proj z = some (proj b) ↔ proj z = proj b := by
    unfold view
    split
    · simp
    · rename_i hz
      have ne : proj z ≠ proj b := fun e => hz ⟨b, hb, e.symm⟩
      simp [ne]
  rw [← h, ← h, same]

/-- Each packet may choose its own realizing donor. The reference x and
hybrid z have the same outside fragment and the same membership bit. -/
theorem splice (B : Set W) (proj : P → W → X) (fixedPart : W → Z)
    (separates : ∀ u v, fixedPart u = fixedPart v →
      (∀ p, proj p u = proj p v) → u = v)
    (x z : W) (donor : P → W)
    (outside : fixedPart z = fixedPart x)
    (assembled : ∀ p, proj p z = proj p (donor p))
    (labels : ∀ p, view B (proj p) (donor p) = view B (proj p) x) :
    z ∈ B ↔ x ∈ B := by
  have compare (p : P) (b : W) (hb : b ∈ B) : proj p z = proj p b ↔ proj p x = proj p b := by
    rw [assembled p]
    exact matches_positive B (proj p) x (donor p) (labels p) hb
  constructor
  · intro hz
    have e := separates x z outside.symm (fun p => (compare p z hz).mp rfl)
    exact e.symm ▸ hz
  · intro hx
    have e := separates z x outside (fun p => (compare p x hx).mpr rfl)
    exact e.symm ▸ hx

/-- The local label alphabet fits inside the projected catalogue plus one. -/
theorem view_bound [DecidableEq X] (B domain : Finset W) (proj : W → X) :
    (domain.image (view (B : Set W) proj)).card ≤ (B.image proj).card + 1 := by
  classical
  have sub : domain.image (view (B : Set W) proj) ⊆
      insert none ((B.image proj).image some) := by
    intro y hy
    obtain ⟨w, _, rfl⟩ := mem_image.mp hy
    unfold view
    split
    · rename_i h
      obtain ⟨u, hu, eq⟩ := h
      exact mem_insert_of_mem (mem_image_of_mem _ (mem_image.mpr ⟨u, hu, eq⟩))
    · exact mem_insert_self _ _
  exact (card_le_card sub).trans ((card_insert_le _ _).trans (Nat.add_le_add_right card_image_le _))

/-- A context-independent label that permits substitution on every
negative pair must separate all rows of an identity restriction.
Every prefix here has a negative completion if there are at least two indices. -/
theorem negative_rows (table : I → I → Prop) (code : I → Z)
    (identity : ∀ i j, table i j ↔ i = j)
    (safe : ∀ i j k, ¬ table i j → code i = code k → ¬ table k j) :
    Function.Injective code := by
  intro i k eq
  by_contra h
  exact (safe i k k (fun m => h ((identity i k).mp m)) eq) ((identity k k).mpr rfl)

#print axioms matches_positive
#print axioms splice
#print axioms view_bound
#print axioms negative_rows
end QueryScale
