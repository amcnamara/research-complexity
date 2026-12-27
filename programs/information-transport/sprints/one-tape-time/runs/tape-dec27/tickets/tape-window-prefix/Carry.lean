import Std

/-!
Induction through the first and subsequent altered rows.
The owner of a cell is its donating word. A surviving witness at
the last altered row must be carried to the next aligned row, or
across the entry of the next altered row if its endpoint is protected.
The physical cut argument and the existence of the masks are external.
-/

namespace PrefixCarry

variable {Y J : Type}

/-- Carry a donor from row k to the end. Both k and n are included.
The predicates live j and safe j refer to the ordered pair (d, r). -/
theorem propagate (d : Y) (cell : J) (k n : Nat)
    (different : Nat → Prop)
    (own : Nat → J → Y)
    (live safe : Nat → J → Prop)
    (initial : ∀ j, own k j = d)
    (uniform : ∀ i, k < i → i ≤ n → different i → ∀ j l, own i j = own i l)
    (survive : ∀ i, k ≤ i → i < n → ∃ j, live i j ∧ safe (i+1) j)
    (link : ∀ i, k ≤ i → i < n → ∀ j, live i j → own i j = d →
      (¬ different (i+1) ∨ safe (i+1) j) → own (i+1) j = d)
    (persist : ∀ i, k ≤ i → i < n → ¬ different (i+1) →
      (∃ j, own (i+1) j = d) → ∀ j, live (i+1) j → live i j) :
    ∀ i, k ≤ i → i ≤ n →
      (∀ j, live i j → own i j = d) ∧ (∃ j, own i j = d) := by
  classical
  intro i lo
  obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le lo
  clear lo
  induction t with
  | zero =>
    intro hi
    exact ⟨fun j _ => initial j, ⟨cell, initial cell⟩⟩
  | succ t ih =>
    let i := k+t
    have lo : k ≤ i := Nat.le_add_right k t
    intro hi
    have prev := (ih (Nat.le_of_succ_le hi)).1
    obtain ⟨j, hj, hs⟩ := survive i lo hi
    have next := link i lo hi j hj (prev j hj) (.inr hs)
    have someD : ∃ l, own (i+1) l = d := ⟨j, next⟩
    refine ⟨?_, someD⟩
    intro l hl
    by_cases h : different (i+1)
    · exact (uniform (i+1) (Nat.lt_succ_of_le lo) hi h l j).trans next
    · have earlier := persist i lo hi h someD l hl
      exact link i lo hi l earlier (prev l earlier) (.inl h)

#print axioms propagate
end PrefixCarry
