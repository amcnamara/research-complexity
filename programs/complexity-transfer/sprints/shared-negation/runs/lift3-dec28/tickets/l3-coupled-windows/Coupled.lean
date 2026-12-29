import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- One fixed interval. All implications refer to actual wire values.
   The host geometry and affine encodings are hypotheses of the cut argument. -/
namespace Coupled

variable {W J I : Type} [Preorder W]

/-- Satisfying a pinned column after the single right side changes.
    The other equations do not use that column. -/
theorem changePin (val rhs : J → Bool) (pivot : J)
    [DecidableEq J] (ok : ∀ j, val j = rhs j)
    (changed : J → Bool) (pin : changed pivot = !(val pivot))
    (rest : ∀ j, j ≠ pivot → changed j = val j) :
    ∀ j, changed j = if j = pivot then !(rhs j) else rhs j := by
  intro j
  split
  · subst j
    rw [pin, ok]
  · rename_i h
    rw [rest j h, ok]

/-- Every sign read by the accepting evaluation holds on the same upper
    word. The upper table need not itself encode any system. -/
theorem force (w₀ w₁ y : W) (le₀ : w₀ ≤ y) (le₁ : w₁ ≤ y)
    (rail : W → J → Bool → Prop)
    (mono : ∀ u v, u ≤ v → ∀ j b, rail u j b → rail v j b)
    (r₀ r₁ changed : J → Bool)
    (exact₀ : ∀ j, rail w₀ j (r₀ j)) (exact₁ : ∀ j, rail w₁ j (r₁ j))
    (entry : ∀ j, changed j = r₀ j ∨ changed j = r₁ j)
    (read : (J → Bool → Prop) → Prop)
    (inc : ∀ p q, (∀ j b, p j b → q j b) → read p → read q)
    (accept : read (fun j b => b = changed j)) : read (rail y) := by
  refine inc _ _ ?_ accept
  intro j b hb
  change b = changed j at hb
  rw [hb]
  rcases entry j with h | h
  · rw [h]
    exact mono _ _ le₀ _ _ (exact₀ j)
  · rw [h]
    exact mono _ _ le₁ _ _ (exact₁ j)

/-- Unlike an arbitrary slot replacement, the surplus property concerns
    a single real negative, and the bottom property a single real positive. -/
theorem crossing (x y : W) (le : x ≤ y) (h ex ey : I → ℕ)
    (up : ∀ i, ex i ≤ ey i) (tx ty : I → Prop)
    (bottom : ∀ i, tx i → h i ≤ ex i)
    (surplus : ∀ i, h i < ey i → ty i)
    (read : W → (I → Prop) → Prop)
    (inc : ∀ u v p q, u ≤ v → (∀ i, p i → q i) → read u p → read v q)
    (yes : read x tx) (no : ¬ read y ty) :
    ∃ i, tx i ∧ ¬ ty i ∧ ex i = h i ∧ ey i = h i := by
  by_contra bad
  refine no (inc _ _ _ _ le ?_ yes)
  intro i hit
  by_contra miss
  have h₁ := bottom i hit
  have h₂ := up i
  have h₃ : ¬ h i < ey i := fun hl => miss (surplus i hl)
  exact bad ⟨i, hit, miss, by omega, by omega⟩

open Finset
variable [DecidableEq J]

theorem contained (s u : Finset J) (x y : ℕ)
    (rise : y = x + (s \ u).card) (tie : x = y) : s ⊆ u := by
  have h : (s \ u).card = 0 := by omega
  exact sdiff_eq_empty_iff_subset.mp (card_eq_zero.mp h)

/-- Retain actual sizes of all the masks, allowing large and small ones. -/
theorem incidence (pool : Finset J) (slots : Finset I) (U : I → Finset J) (g : ℕ)
    (hits : ∀ s ∈ pool.powersetCard g, ∃ i ∈ slots, s ⊆ U i) :
    pool.card.choose g ≤ ∑ i ∈ slots, (U i).card.choose g := by
  classical
  have sub : pool.powersetCard g ⊆ slots.biUnion (fun i => (U i).powersetCard g) := by
    intro s hs
    obtain ⟨i,hi,hu⟩ := hits s hs
    exact mem_biUnion.mpr ⟨i,hi,mem_powersetCard.mpr ⟨hu,(mem_powersetCard.mp hs).2⟩⟩
  rw [← card_powersetCard]
  apply (card_le_card sub).trans
  apply card_biUnion_le.trans
  simp only [card_powersetCard, le_refl]

/-- The two positive parity flags of the last-coordinate encoding may
    be narrowed by a necessary condition without changing a matched bit. -/
theorem narrow (p ok : Prop) (necessary : p → ok) : (p ∧ ok) ↔ p :=
  ⟨And.left, fun h => ⟨h, necessary h⟩⟩

#print axioms changePin
#print axioms force
#print axioms crossing
#print axioms contained
#print axioms incidence
#print axioms narrow
end Coupled
