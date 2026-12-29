import Mathlib.Data.Nat.Basic

namespace OmittedArcs

abbrev Word := ℕ → Prop

def put (z : Word) (i : ℕ) : Word := fun h => h = i ∨ z h

/-- A usable deletion. The alternative agrees up to the second endpoint,
and the suffix of the alternative is totally free. -/
def usable (S : Word → Prop) (i j : ℕ) (z : Word) : Prop :=
  ¬ z i ∧ z j ∧ S (put z i) ∧
    ∃ y, S y ∧ ¬ y j ∧ ∀ h, h < j → (y h ↔ put z i h)

/-- This condition permits arbitrary losses inside the preceding prefix. -/
def valid (S : Word → Prop) (i j : ℕ) : Prop :=
  ∀ x y, S x → S y → x j → ¬ y j → (∀ h, h < i → (x h ↔ y h)) →
    (∀ h, h < j → (¬ x h ∧ y h ↔ h = i)) → False

/-- A gain at the smaller index, against a larger background, would
violate the allowed transcripts for that missing pair. -/
theorem cannotRise (S : Word → Prop) (i j i' j' : ℕ)
    (ij : i < j) (ii : i < i') (rule : valid S i j)
    (z z' : Word) (up : ∀ h, z h → z' h)
    (same : ∀ h, h ≤ i → (z h ↔ z' h))
    (hit : usable S i j z) (later : usable S i' j' z') : False := by
  obtain ⟨miss, one, _, y, sy, zero, agree⟩ := hit
  refine rule (put z' i') y later.2.2.1 sy (Or.inr (up j one)) zero ?_ ?_
  · intro h hi
    rw [agree h (by omega)]
    simp only [put, show h ≠ i' by omega, show h ≠ i by omega, false_or]
    exact (same h (by omega)).symm
  · intro h hj
    rw [agree h hj]
    constructor
    · rintro ⟨a,b⟩
      rcases b with rfl | old
      · rfl
      · exact (a (Or.inr (up h old))).elim
    · rintro rfl
      exact ⟨fun a => a.elim (by omega) (fun b => miss ((same h le_rfl).mpr b)),
        Or.inl rfl⟩

/-- First endpoints order all the labels, even for nested second endpoints. -/
theorem uniqueLabel (S : Word → Prop) (i j i' j' : ℕ)
    (ij : i < j) (ij' : i' < j') (rule : valid S i j) (rule' : valid S i' j')
    (z : Word) (hit : usable S i j z) (other : usable S i' j' z) : i = i' := by
  rcases lt_trichotomy i i' with h|h|h
  · exact (cannotRise S i j i' j' ij h rule z z (fun _ => id)
      (fun _ _ => Iff.rfl) hit other).elim
  · exact h
  · exact (cannotRise S i' j' i j ij' h rule' z z (fun _ => id)
      (fun _ _ => Iff.rfl) other hit).elim

/-- Extension by the maximum future label, given a maximum with bottom zero. -/
theorem agrees {X : Type} (le : X → X → Prop) (refl : ∀ x, le x x)
    (label : X → ℕ → Prop)
    (ordered : ∀ x y a b, le x y → label x a → label y b → b ≤ a)
    (f : X → ℕ)
    (bound : ∀ x y a, le x y → label y a → a ≤ f x)
    (attains : ∀ x, f x = 0 ∨ ∃ y, le x y ∧ label y (f x))
    (x : X) (a : ℕ) (hit : label x a) : f x = a := by
  refine Nat.le_antisymm ?_ (bound x x a (refl x) hit)
  rcases attains x with zero | ⟨y, xy, use⟩
  · omega
  · exact ordered x y a _ xy hit use

#print axioms cannotRise
#print axioms uniqueLabel
#print axioms agrees
end OmittedArcs
