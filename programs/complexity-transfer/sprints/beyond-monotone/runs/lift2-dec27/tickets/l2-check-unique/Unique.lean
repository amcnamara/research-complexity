import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
Independent checks for the unique-pair restriction. G can be the group
of all compatible pairs before requiring oddness. In the rank comparison
Z indexes coefficient words and J indexes labelled columns.
-/

namespace SinglePair

theorem evenTest {G : Type} [AddCommGroup G] (p : G →+ ZMod 2)
    (z : G) (odd : p z = 1) :
    (∃! w, p w = 1) ↔ ∀ w, p w = 0 → w = 0 := by
  constructor
  · rintro ⟨a, _, unique⟩ w hw
    have ow : p (w + z) = 1 := by rw [map_add, hw, zero_add, odd]
    have eq : w + z = z := (unique _ ow).trans (unique _ odd).symm
    exact add_right_cancel (eq.trans (zero_add z).symm)
  · intro none
    refine ⟨z, odd, fun w hw => sub_eq_zero.mp (none _ ?_)⟩
    rw [map_sub, hw, odd, sub_self]

variable {Z J I B : Type}

-- Each word z vanishes at exactly the columns in zeros z.
theorem extend [Fintype Z] (o : Z) (zeros : Z → Finset J)
    (inj : Function.Injective zeros) (x : Finset J)
    (bad : ∃ z, z ≠ o ∧ x ⊆ zeros z) :
    ∃ y : Finset J, x ⊆ y ∧ ∃! z, z ≠ o ∧ y ⊆ zeros z := by
  classical
  let s := Finset.univ.filter (fun z => z ≠ o ∧ x ⊆ zeros z)
  have mem : ∀ z, z ∈ s ↔ z ≠ o ∧ x ⊆ zeros z := fun z => by simp [s]
  obtain ⟨z₀, h₀⟩ := bad
  obtain ⟨z, hz, greatest⟩ := Finset.exists_max_image s
    (fun w => (zeros w).card) ⟨z₀, (mem _).mpr h₀⟩
  obtain ⟨ne, sub⟩ := (mem _).mp hz
  refine ⟨zeros z, sub, z, ⟨ne, Finset.Subset.refl _⟩, ?_⟩
  rintro w ⟨nw, h⟩
  have hw := greatest w ((mem w).mpr ⟨nw, sub.trans h⟩)
  exact inj (Finset.eq_of_subset_of_card_le h hw).symm

-- Only the extracted tests are monotone.
theorem coordinateAll [Fintype Z] (o : Z) (zeros : Z → Finset J)
    (inj : Function.Injective zeros) (bit : I → Z → ZMod 2)
    (detect : ∀ z, z ≠ o → ∃ i, bit i z = 1)
    (T : I → Finset J → Prop)
    (inc : ∀ i x y, x ⊆ y → T i x → T i y)
    (yes : ∀ i x, (¬ ∃ z, z ≠ o ∧ x ⊆ zeros z) → T i x)
    (no : ∀ i x z, z ≠ o → x ⊆ zeros z →
      (∀ w, w ≠ o → x ⊆ zeros w → w = z) → bit i z = 1 → ¬ T i x)
    (x : Finset J) :
    (∀ i, T i x) ↔ ¬ ∃ z, z ≠ o ∧ x ⊆ zeros z := by
  constructor
  · intro good bad
    obtain ⟨y, sub, z, ⟨ne, hy⟩, unique⟩ := extend o zeros inj x bad
    obtain ⟨i, hi⟩ := detect z ne
    exact no i y z ne hy (fun w h g => unique w ⟨h,g⟩) hi (inc i x y sub (good i))
  · exact fun h i => yes i x h

-- A single nonzero local word of sign one, surrounded by zero-only blocks.
theorem oneOdd [Fintype B] (o : Z) (valid : B → Z → Prop)
    (p : Z → ZMod 2) (p0 : p o = 0) (a : B) (w : Z)
    (starts : ∀ i, valid i o) (hw : valid a w) (pw : p w = 1)
    (active : ∀ z, valid a z → z ≠ o → z = w)
    (others : ∀ i, i ≠ a → ∀ z, valid i z → z = o) :
    ∃! f : B → Z, (∀ i, valid i (f i)) ∧ ∑ i, p (f i) = 1 := by
  classical
  have parity : ∀ f : B → Z, (∀ i, valid i (f i)) → ∑ i, p (f i) = p (f a) := by
    intro f h
    apply Finset.sum_eq_single a
    · intro i _ ne
      rw [others i ne _ (h i), p0]
    · simp
  let g := fun i => if i = a then w else o
  have hg : ∀ i, valid i (g i) := by
    intro i
    by_cases e : i = a
    · subst i
      simpa [g] using hw
    · simpa [g, e] using starts i
  refine ⟨g, ⟨hg, by simpa [parity g hg, g] using pw⟩, ?_⟩
  rintro f ⟨hf, sum⟩
  rw [parity f hf] at sum
  have ne : f a ≠ o := fun e => zero_ne_one (p0.symm.trans ((congrArg p e.symm).trans sum))
  funext i
  by_cases e : i = a
  · subst i
    simpa [g] using active _ (hf a) ne
  · simpa [g, e] using others i e _ (hf i)

#print axioms evenTest
#print axioms extend
#print axioms coordinateAll
#print axioms oneOdd

end SinglePair
