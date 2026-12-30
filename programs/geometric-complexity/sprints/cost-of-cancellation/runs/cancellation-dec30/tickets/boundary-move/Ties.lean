import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Defs
import Mathlib.Data.Fintype.Basic

/-!
A relation over the tied classes. Identify both endpoint sets by the
exterior bijection. Normalize the two incoming residues to 0 and 1.
The geometric inputs are the nonzero common shift and the two fiber sizes.
-/
namespace BoundaryMove

/-- A shift in either direction is allowed, but it is fixed across the ties. -/
theorem residue (x y : Bool) (d : ℕ) (hd : d = 1 ∨ d = 2)
    (h : x.toNat = (y.toNat + d) % 3) :
    (d = 1 ∧ x = true ∧ y = false) ∨ (d = 2 ∧ x = false ∧ y = true) := by
  cases x <;> cases y <;> rcases hd with rfl | rfl <;> simp_all

variable {A : Type} (colour : A → Bool) (R : A → A → Prop) (d : ℕ)
    (hd : d = 1 ∨ d = 2)
    (extend : ∀ x y, R x y → (colour x).toNat = ((colour y).toNat + d) % 3)

include hd extend in
theorem missing (both : ∀ b, ∃ x, colour x = b) :
    (∃ x, ∀ y, ¬ R x y) ∧ (∃ y, ∀ x, ¬ R x y) ∧ (∀ x, ¬ R x x) := by
  obtain ⟨a, ha⟩ := both false
  obtain ⟨b, hb⟩ := both true
  have pair : ∀ x y, R x y → colour x ≠ colour y := by
    intro x y h
    rcases residue _ _ _ hd (extend x y h) with ⟨_, u, v⟩ | ⟨_, u, v⟩ <;> simp [u, v]
  refine ⟨?_, ?_, fun x h => pair x x h rfl⟩
  · rcases hd with h | h
    · refine ⟨a, fun y r => ?_⟩
      have e := extend _ _ r
      cases hy : colour y <;> simp_all
    · refine ⟨b, fun y r => ?_⟩
      have e := extend _ _ r
      cases hy : colour y <;> simp_all
  · rcases hd with h | h
    · refine ⟨b, fun x r => ?_⟩
      have e := extend _ _ r
      cases hx : colour x <;> simp_all
    · refine ⟨a, fun x r => ?_⟩
      have e := extend _ _ r
      cases hx : colour x <;> simp_all

include hd extend in
theorem matching [Fintype A] {I : Type} [Fintype I] (left right : I → A)
    (hl : Function.Injective left) (hr : Function.Injective right)
    (hR : ∀ i, R (left i) (right i))
    (n : ℕ) (count : Fintype.card {a // colour a = false} = 68 * n) :
    Fintype.card I ≤ 68 * n := by
  rw [← count]
  rcases hd with h | h
  · have hr0 : ∀ i, colour (right i) = false := by
      intro i
      rcases residue _ _ _ (Or.inl h) (extend _ _ (hR i)) with ⟨_, _, e⟩ | ⟨he, _⟩
      · exact e
      · omega
    exact Fintype.card_le_of_injective
      (fun i => (⟨right i, hr0 i⟩ : {a // colour a = false}))
      (fun _ _ e => hr (congrArg Subtype.val e))
  · have hl0 : ∀ i, colour (left i) = false := by
      intro i
      rcases residue _ _ _ (Or.inr h) (extend _ _ (hR i)) with ⟨he, _⟩ | ⟨_, e, _⟩
      · omega
      · exact e
    exact Fintype.card_le_of_injective
      (fun i => (⟨left i, hl0 i⟩ : {a // colour a = false}))
      (fun _ _ e => hl (congrArg Subtype.val e))

/- Any tie restricted to a single residue loses every extending pair.
The selected band in the geometric example has colour false. -/
include hd extend in
theorem singleBand (wins : A → Prop) (mono : ∀ x, wins x → colour x = false) :
    ∀ x y, wins x → wins y → ¬ R x y := by
  intro x y hx hy h
  have e := extend _ _ h
  rw [mono x hx, mono y hy] at e
  rcases hd with h1 | h2 <;> simp_all

/-- Relative to scoring all ordinary singletons fully and paying three,
no gain on the pair can pay for a missing singleton. -/
theorem price (full lost penalty : ℤ) (hl : 0 ≤ lost) (hp : 0 ≤ penalty)
    (menu : lost = 0 → 3 ≤ penalty)
    (win : 8 * full - 3 ≤ 8 * (full - lost) - penalty) :
    lost = 0 ∧ penalty = 3 := by
  omega

#print axioms singleBand
#print axioms price
#print axioms residue
#print axioms missing
#print axioms matching

end BoundaryMove
