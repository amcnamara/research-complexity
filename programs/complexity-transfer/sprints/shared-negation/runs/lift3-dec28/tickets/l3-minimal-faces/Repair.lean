import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.Ring.Nat

/-! One directional support check repairs a missing slice of the promise. -/
namespace MinimalFaces
open Finset
open scoped Classical

variable {α : Type*}

def prune (p : α) (A x : Set α) : Set α :=
  {i | i ∈ x ∧ (i = p → ∃ j ∈ A, j ∈ x)}

def clear (p : α) (A x : Set α) := p ∈ x → ∃ j ∈ A, j ∈ x

theorem repair (p : α) (A : Set α) (U V : Set (Set α))
    (witness : ∀ x ∈ U, ∃ y ∈ U, y ⊆ x ∧ clear p A y)
    (up : ∀ x y, x ∈ U → x ⊆ y → y ∈ U)
    (down : ∀ x y, x ∈ V → y ⊆ x → y ∈ V)
    (sep : Set α → Prop)
    (yes : ∀ x ∈ U, clear p A x → sep x)
    (no : ∀ x ∈ V, clear p A x → ¬sep x) :
    (∀ x ∈ U, sep (prune p A x)) ∧ (∀ x ∈ V, ¬sep (prune p A x)) := by
  have safe (x) : clear p A (prune p A x) := by
    intro hx
    obtain ⟨j, hj, hxj⟩ := hx.2 rfl
    exact ⟨j, hj, hxj, fun _ => ⟨j, hj, hxj⟩⟩
  constructor
  · intro x hx
    obtain ⟨y, hy, sub, ok⟩ := witness x hx
    apply yes _ (up y _ hy _) (safe x)
    intro i hi
    refine ⟨sub hi, fun h => ?_⟩
    subst i
    obtain ⟨j, hj, h'⟩ := ok hi
    exact ⟨j, hj, sub h'⟩
  · intro x hx
    exact no _ (down x _ hx (fun _ hi => hi.1)) (safe x)

/-- If each observed bit occurs on at most one eighth of the sampled
rows, seven observations miss a whole row. -/
theorem avoid {Ω : Type*} [Fintype Ω] [Nonempty Ω]
    (R : Ω → Set α) (S : Finset α) (few : S.card < 8)
    (rare : ∀ a ∈ S, 8 * #{i | a ∈ R i} ≤ Fintype.card Ω) :
    ∃ i, ∀ a ∈ S, a ∉ R i := by
  by_contra! hit
  have cover : (univ : Finset Ω) ⊆ S.biUnion (fun a => {i | a ∈ R i}) := by
    intro i _
    obtain ⟨a, h, h'⟩ := hit i
    exact mem_biUnion.mpr ⟨a, h, mem_filter.mpr ⟨mem_univ _, h'⟩⟩
  have contra : 8 * Fintype.card Ω < 8 * Fintype.card Ω := by
    calc
      8 * Fintype.card Ω ≤ 8 * ∑ a ∈ S, #{i | a ∈ R i} := by
        rw [← card_univ]
        exact Nat.mul_le_mul_left _ ((card_le_card cover).trans card_biUnion_le)
      _ = ∑ a ∈ S, 8 * #{i | a ∈ R i} := mul_sum ..
      _ ≤ ∑ _a ∈ S, Fintype.card Ω := sum_le_sum rare
      _ = S.card * Fintype.card Ω := by simp
      _ < 8 * Fintype.card Ω := Nat.mul_lt_mul_of_pos_right few Fintype.card_pos
  exact (lt_irrefl _ contra)

/-- A positive-only output guard at a missed point needs an observed
change at every single-vertex hole, even when negations are allowed. -/
theorem guardHit {ι : Type*} (x : Set α) (hole : ι → Set α)
    (wires : Finset (Set α → Prop)) (guard : Set α → Prop)
    (observes : ∀ y, (∀ f ∈ wires, f x ↔ f y) → (guard x ↔ guard y))
    (on : guard x) (off : ∀ i, ¬guard (hole i)) (i : ι) :
    ∃ f ∈ wires, ¬(f x ↔ f (hole i)) := by
  by_contra! h
  exact off i ((observes (hole i) h).mp on)

#print axioms repair
#print axioms avoid
#print axioms guardHit
end MinimalFaces
