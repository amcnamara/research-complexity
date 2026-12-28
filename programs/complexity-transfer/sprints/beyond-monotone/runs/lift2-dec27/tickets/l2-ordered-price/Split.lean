/-! A single ordered comparison at a split, and a version using the actual leaf.
The scores have been multiplied by a common denominator. No graph assumptions.
-/
namespace Supplied

/-- A Boolean sequence with opposite endpoints has a falling step. -/
theorem fall (f : Nat → Bool) (m : Nat) (first : f 0 = true) (last : f m = false) :
    ∃ i, i < m ∧ f i = true ∧ f (i+1) = false := by
  induction m with
  | zero => rw [first] at last; contradiction
  | succ m ih =>
    cases e : f m with
    | true => exact ⟨m, Nat.lt_succ_self _, e, last⟩
    | false =>
      obtain ⟨i, lt, hi, hi'⟩ := ih e
      exact ⟨i, Nat.lt_succ_of_lt lt, hi, hi'⟩

/-- Code-independent partial comparisons from adjacent conditions.
Positive copies above negatives only need monotonicity of the raw test
on each one pair. Scores on either side of the pivot may vary. -/
theorem adjacent {W : Type} (m pivot : Nat) (d : Nat → Nat → Bool)
    (p n : W → Nat) (lo hi : W → Prop) (top bottom : Nat → W → Bool)
    (first : d 0 pivot = true) (last : d m pivot = false)
    (up : ∀ i a b, i ≤ m → a ≤ b → d i a = true → d i b = true)
    (small : ∀ w, lo w → p w ≤ pivot) (big : ∀ w, hi w → pivot ≤ n w)
    (above : ∀ i w, i < m → bottom i w = true → top i w = true)
    (pos : ∀ i w, i < m → top i w = true → d (i+1) (p w) = true)
    (neg : ∀ i w, i < m → d i (n w) = true → bottom i w = true) :
    ∃ i, i < m ∧ (∀ w, lo w → bottom i w = false) ∧
                    (∀ w, hi w → bottom i w = true) := by
  obtain ⟨i, lt, a, b⟩ := fall (fun j => d j pivot) m first last
  change d i pivot = true at a
  change d (i+1) pivot = false at b
  refine ⟨i, lt, ?_, ?_⟩
  · intro w hw
    cases e : bottom i w with
    | false => rfl
    | true =>
      have h := up (i+1) _ _ lt (small w hw) (pos i w lt (above i w lt e))
      rw [b] at h
      contradiction
  · intro w hw
    exact neg i w lt (up i _ _ (Nat.le_of_lt lt) (big w hw) a)

/-- At a selected leaf, thresholds at the pivot separate the two
extreme cases if leaf indices are monotone on the two copies and
decisions are decreasing in the leaf index at that pivot. -/
theorem chosen (d : Nat → Nat → Bool) (p n pivot l h : Nat)
    (up : ∀ i a b, a ≤ b → d i a = true → d i b = true)
    (down : l ≤ h → d h pivot = true → d l pivot = true)
    (ord : l ≤ h) (pos : d h p = true) (neg : d l n = false) :
    (p ≤ pivot → d l pivot = true) ∧ (pivot ≤ n → d l pivot = false) := by
  constructor
  · exact fun hs => down ord (up h _ _ hs pos)
  · intro hb
    cases e : d l pivot with
    | false => rfl
    | true =>
      have h' := up l _ _ hb e
      rw [neg] at h'
      contradiction

#print axioms fall
#print axioms adjacent
#print axioms chosen
end Supplied
