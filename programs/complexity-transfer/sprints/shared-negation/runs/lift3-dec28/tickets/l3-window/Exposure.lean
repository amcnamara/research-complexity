import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- Conditional cut lemmas. An off-context bit may be overwritten separately.
   The predicate holds when the monotone continuation outputs one. -/
namespace Exterior
open Finset

variable {I X : Type} [Preorder X]

def agrees (matchAt signal proposed : I → Prop) :=
  ∀ i, matchAt i → (proposed i ↔ signal i)

/-- A monotone combiner on ordered data and independently guarded advice
    must see a common equality at a decreasing advice slot. -/
theorem common (C : X → (I → Prop) → Prop)
    (inc : ∀ x y p q, x ≤ y → (∀ i, p i → q i) → C x p → C y q)
    (x y : X) (le : x ≤ y) (mx my sx sy : I → Prop)
    (yes : ∀ p, agrees mx sx p → C x p)
    (no : ∀ q, agrees my sy q → ¬ C y q) :
    ∃ i, mx i ∧ my i ∧ sx i ∧ ¬sy i := by
  by_contra bad
  let p := fun i => mx i ∧ sx i
  let q := fun i => my i → sy i
  have a := yes p (by intro i hi; simp [p,hi])
  have b := no q (by intro i hi; simp [q,hi])
  apply b
  apply inc x y p q le _ a
  intro i hp hy
  exact Classical.byContradiction fun h => bad ⟨i,hp.1,hy,hp.2,h⟩

/-- On the high input a strict exterior threshold gives zero at equality.
    On a lower positive input the same equality forces the new bit high
    if its exterior grows. -/
theorem replace (C : X → (I → Prop) → Prop)
    (inc : ∀ x y p q, x ≤ y → (∀ i, p i → q i) → C x p → C y q)
    (x y : X) (le : x ≤ y) (mx my sx sy fresh : I → Prop)
    (up : ∀ i, mx i → fresh i) (down : ∀ i, my i → ¬ fresh i) :
    ((∀ p, agrees mx sx p → C x p) → C y fresh) ∧
    ((∀ p, agrees my sy p → ¬ C y p) → ¬ C y fresh) := by
  constructor
  · intro good
    apply inc x y (fun i => mx i ∧ sx i) fresh le (fun i h => up i h.1)
    exact good _ (by intro i hi; simp [hi])
  · intro bad good
    have b := bad (fun i => my i → sy i) (by intro i hi; simp [hi])
    exact b (inc y y fresh _ (le_refl _) (fun i h hi => (down i hi h).elim) good)

/-- The same global threshold works when the omitted score is bounded. -/
theorem compress (a x y h b : ℕ) (inside : a ≤ x) (rise : x + b < y) (hit : a = h) :
    h+b < y := by omega

theorem block (a y h b : ℕ) (small : y ≤ a+b) (hit : a = h) : ¬ h+b < y := by omega

variable {J : Type} [DecidableEq J]

/-- The union count uses a slot per input to the combiner, regardless
    of how many shared gates computed the underlying signal. -/
theorem cover (pool : Finset J) (slots : Finset I) (U : I → Finset J) (g L : ℕ)
    (small : ∀ i ∈ slots, (U i).card ≤ L)
    (hits : ∀ s ∈ pool.powersetCard g, ∃ i ∈ slots, s ⊆ U i) :
    pool.card.choose g ≤ slots.card * L.choose g := by
  classical
  have sub : pool.powersetCard g ⊆ slots.biUnion (fun i => (U i).powersetCard g) := by
    intro s hs
    obtain ⟨i,hi,hu⟩ := hits s hs
    exact mem_biUnion.mpr ⟨i,hi,mem_powersetCard.mpr ⟨hu,(mem_powersetCard.mp hs).2⟩⟩
  rw [← card_powersetCard]
  apply (card_le_card sub).trans
  apply card_biUnion_le.trans
  calc
    _ ≤ ∑ _i ∈ slots, L.choose g := by
      apply sum_le_sum
      intro i hi
      rw [card_powersetCard]
      exact Nat.choose_le_choose g (small i hi)
    _ = _ := by simp

#print axioms common
#print axioms replace
#print axioms compress
#print axioms block
#print axioms cover
end Exterior
