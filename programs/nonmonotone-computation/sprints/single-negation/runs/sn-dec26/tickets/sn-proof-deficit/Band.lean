import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- The counts and independent-word tests of band.md. -/
namespace Band
open Finset

theorem deficit (l k w a b m d p q dl dr : ℕ)
    (room : k + w < l) (left : dl ≤ p) (right : dr ≤ q)
    (ha : a = k + 1 + p - dl) (hb : b = (l - k - w - 1) + 1 + q - dr)
    (shape : m = l + 2 + p + q) (split : d = w + dl + dr) :
    a + b + 1 + d = m := by omega

theorem layer (p D j k core blocks fill extra need base : ℕ)
    (reserve : p = D + j + need + base)
    (lower : k + j ≤ core) (blockMin : base ≤ blocks) (fillMin : need ≤ fill)
    (cap : 1 + core + blocks + fill + extra ≤ k + 1 + p - D) :
    core = k + j ∧ blocks = base ∧ fill = need ∧ extra = 0 := by omega

theorem individual {G : Type*} [Fintype G] (r : G → ℕ) (s : ℕ)
    (lo : ∀ i, s ≤ r i) (tight : ∑ i, r i = ∑ _i : G, s) (i : G) :
    r i = s := by
  by_contra ne
  have h : (∑ _i : G, s) < ∑ j, r j :=
    sum_lt_sum (fun j _ => lo j) ⟨i, mem_univ _, lt_of_le_of_ne (lo i) (Ne.symm ne)⟩
  exact (ne_of_lt h) tight.symm

variable {I : Type*} [DecidableEq I]

theorem negativeWire (z : Finset I) (i : I) (t : ℕ) (weight : z.card = t) :
    t ≤ (z.erase i).card ↔ i ∉ z := by
  by_cases hi : i ∈ z
  · have := card_pos.mpr (show z.Nonempty from ⟨i, hi⟩)
    rw [card_erase_of_mem hi]
    simp only [hi, not_true_eq_false, iff_false]
    omega
  · simp [hi, weight]

theorem omitted [Fintype I] (z : Finset I) (i : I) (one : z.card + 1 = Fintype.card I) :
    (univ.erase i ⊆ z) ↔ i ∉ z := by
  have eqCard : (univ.erase i).card = z.card := by
    rw [card_erase_of_mem (mem_univ _), card_univ]
    omega
  constructor
  · intro sub
    have e := eq_of_subset_of_card_le sub eqCard.ge
    rw [← e]
    simp
  · intro hi
    have sub : z ⊆ univ.erase i := by
      intro j hj
      exact mem_erase.mpr ⟨fun e => hi (e ▸ hj), mem_univ _⟩
    rw [eq_of_subset_of_card_le sub eqCard.le]

omit [DecidableEq I] in
/-- Both flag alternatives and arbitrary independent core words. -/
theorem cross (yes no : (I → Prop) → Prop) (s t : I → Prop)
    (domain : ∀ x y, yes x → no y → (∀ i, x i → y i) → False)
    (leftExtra rightExtra : Prop) (left : leftExtra ∨ yes s)
    (right : rightExtra ∨ no (fun i => ¬ t i)) :
    leftExtra ∨ rightExtra ∨ ∃ i, s i ∧ t i := by
  rcases left with e | h
  · exact Or.inl e
  rcases right with e | h'
  · exact Or.inr (Or.inl e)
  right; right
  by_contra none
  exact domain _ _ h h' fun i hs ht => none ⟨i, hs, ht⟩

#print axioms deficit
#print axioms layer
#print axioms individual
#print axioms negativeWire
#print axioms omitted
#print axioms cross
end Band
