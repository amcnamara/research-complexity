import Mathlib.Tactic

namespace LiftThree.Exterior

variable {ι : Type}

/-- A filter can delete enabled ports. Once it preserves the prescribed
    exterior, the entire remaining variation is inside the chosen set. -/
theorem band [DecidableEq ι] (inside fixed y : Finset ι) (preserved : fixed ⊆ y)
    (noAdd : y ⊆ fixed ∪ inside) (a w : ℕ)
    (low : a ≤ fixed.card) (high : fixed.card ≤ a + 15)
    (small : inside.card + 15 ≤ w) :
    a ≤ y.card ∧ y.card ≤ a + w := by
  have h₁ := Finset.card_le_card preserved
  have h₂ := Finset.card_le_card noAdd
  have h₃ := Finset.card_union_le fixed inside
  omega

/-- Correctness is only used on surviving examples. -/
theorem filtered {X Y : Type} (map : X → Y) (ok out : Y → Bool) (task : X → Bool)
    (kept : ∀ x, task x = true → ok (map x) = true)
    (agrees : ∀ x, ok (map x) = true → out (map x) = task x) (x : X) :
    (ok (map x) && out (map x)) = task x := by
  cases hx : ok (map x) with
  | false =>
    cases ht : task x with
    | false => rfl
    | true => exact False.elim (Bool.false_ne_true (hx.symm.trans (kept x ht)))
  | true => simp [agrees x hx]

/-- Every surviving pair that differs only on one piece must be read there.
    In particular, this does not charge a prerequisite test to the separator. -/
theorem readPiece {J : Type} [Fintype J] (region : J → Set ι)
    (disj : ∀ j j' i, i ∈ region j → i ∈ region j' → j = j')
    (cuts : Finset ι) (out : (ι → Bool) → Bool)
    (dep : ∀ x y, (∀ i ∈ cuts, x i = y i) → out x = out y)
    (witness : ∀ j, ∃ x y, (∀ i, i ∉ region j → x i = y i) ∧ out x ≠ out y) :
    Fintype.card J ≤ cuts.card := by
  classical
  have pick : ∀ j, ∃ i : ↥cuts, i.val ∈ region j := by
    intro j
    obtain ⟨x, y, eq, ne⟩ := witness j
    by_contra! fail
    apply ne
    apply dep
    intro i hi
    exact eq i (fail ⟨i, hi⟩)
  choose f hf using pick
  have inj : Function.Injective f := by
    intro j k h
    exact disj j k (f j).val (hf j) (h.symm ▸ hf k)
  simpa using Fintype.card_le_of_injective f inj

#print axioms band
#print axioms filtered
#print axioms readPiece

end LiftThree.Exterior
