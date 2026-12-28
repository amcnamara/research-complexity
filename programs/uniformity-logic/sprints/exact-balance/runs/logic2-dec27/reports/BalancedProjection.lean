import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith

namespace BalancedProjection
open Finset

-- S is the population on one branch and a counts its accepting words.
-- m is the ceiling of H times the complementary fraction.
theorem filler (S a H m t : ℕ)
    (lo : H*S ≤ H*a + m*S) (hi : H*a + m*S < H*S + S)
    (down : t*H ≤ m*S) (next : m*S < (t+1)*H) :
    S ≤ a+t ∧ (a+t)*H < S*H + S := by
  constructor
  · by_contra! h
    have h' := Nat.mul_le_mul_left H (show a+t+1 ≤ S by omega)
    nlinarith
  · nlinarith

-- Even changing the choice of a common filler cannot merge distinct densities.
theorem simultaneous (a b t S : ℕ) (ha : a+t = S) (hb : b+t = S) :
    a = b := by omega

-- Each changed input may affect up to d of the measured rows.
theorem affected {A B : Type} [DecidableEq B] (changed : Finset A)
    (touch : A → Finset B) (diff : Finset B) (d : ℕ)
    (sub : diff ⊆ changed.biUnion touch) (size : ∀ i ∈ changed, (touch i).card ≤ d) :
    diff.card ≤ changed.card*d := by
  calc
    diff.card ≤ (changed.biUnion touch).card := card_le_card sub
    _ ≤ ∑ i ∈ changed, (touch i).card := card_biUnion_le
    _ ≤ ∑ _ ∈ changed, d := sum_le_sum size
    _ = changed.card*d := by simp

-- The same list entry cannot cover two different swaps at strict radius r.
theorem separate {A B : Type} (near : A → B → ℕ) (sep : A → A → ℕ)
    (r : ℕ) (tri : ∀ i j z, sep i j ≤ near i z + near j z)
    (apart : ∀ i j, i ≠ j → 2*r ≤ sep i j)
    (f : A → B) (close : ∀ i, near i (f i) < r) : Function.Injective f := by
  intro i j eq
  by_contra ne
  have t := tri i j (f j)
  have e := close i
  rw [eq] at e
  have := apart i j ne
  have := close j
  omega

-- Ideal differences all belong to one side of a bit partition.
theorem recover {α : Type} [DecidableEq α] (ideal observed left right : Finset α)
    (subset : ideal ⊆ left) (disjoint : Disjoint left right)
    (budget : (ideal \ observed).card + (observed \ ideal).card < ideal.card) :
    (observed ∩ right).card < (observed ∩ left).card := by
  have a : observed ∩ right ⊆ observed \ ideal := by
    intro z hz
    obtain ⟨ho,hr⟩ := mem_inter.mp hz
    exact mem_sdiff.mpr ⟨ho, fun hi => disjoint_left.mp disjoint (subset hi) hr⟩
  have b : ideal ⊆ (ideal \ observed) ∪ (observed ∩ left) := by
    intro z hz
    by_cases ho : z ∈ observed
    · exact mem_union_right _ (mem_inter.mpr ⟨ho,subset hz⟩)
    · exact mem_union_left _ (mem_sdiff.mpr ⟨hz,ho⟩)
  have l := card_le_card a
  have r := (card_le_card b).trans (card_union_le _ _)
  omega

#print axioms filler
#print axioms simultaneous
#print axioms affected
#print axioms separate
#print axioms recover
end BalancedProjection
