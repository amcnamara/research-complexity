import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Max
import Mathlib.Data.ZMod.Basic

namespace ComponentCounts
open Finset

/-- Same-grade components are either equal or far enough apart in union size. -/
theorem grade {I : Type*} [DecidableEq I] (s t : Finset I) (a : ℕ)
    (lo : a ≤ s.card) (hi : s.card < a + a) (lo' : a ≤ t.card)
    (part : s = t ∨ Disjoint s t) :
    (s ∪ t).card < a + a ↔ s = t := by
  constructor
  · intro h
    rcases part with he | hd
    · exact he
    · rw [card_union_of_disjoint hd] at h
      omega
  · rintro rfl
    simpa

/-- The combined rank recovers the ordinary index and the minimum price. -/
theorem decode {f r x y : ℕ} (lf : x ≤ f) (lr : y ≤ r)
    (sel : f + r = x + y) : x = f ∧ y = r := by omega

/-- Recover individual negative bits from the sum excluding that bit. -/
theorem absent {cost others value : ℕ} (he : value + others = cost) :
    cost ≤ others ↔ value = 0 := by omega

/-- Equation (8). Nothing at all is required of the outputs at false guesses. -/
theorem mask {I : Type*} (f : I → ℕ) (r : ℕ) (ans : I → Prop) (truth : Prop)
    (least : ∀ i, r ≤ f i) (attained : ∃ i, f i = r)
    (correct : ∀ i, f i = r → (ans i ↔ truth)) :
    (∀ i, f i ≥ r + 1 ∨ ans i) ↔ truth := by
  constructor
  · intro h
    obtain ⟨i, hi⟩ := attained
    exact (correct i hi).mp ((h i).resolve_left (by omega))
  · intro h i
    rcases (least i).eq_or_lt with hi | hi
    · exact Or.inr ((correct i hi.symm).mpr h)
    · exact Or.inl hi

/-- The two coefficient vectors are local homogeneous-cycle choices with
arbitrary common totals. An unrepresented owner has zero syndrome on every
allowed odd choice. This also forces zero on an allowed inside vector. -/
theorem unrepresented {X V : Type*} [AddCommGroup V]
    (total : X → ZMod 2) (charge : X → V) (ok : X → Prop)
    (fixed : ∀ z, ok z → total z = 1 → charge z = 0)
    (i o t : X) (ki : ok i) (ko : ok o) (kt : ok t)
    (ht : total t = 1) (hi : total i = 0 ∨ total i = 1)
    (et : total i + total o = total t)
    (ec : charge i + charge o = charge t) : charge i = 0 := by
  rcases hi with hi | hi
  · rw [hi, zero_add, ht] at et
    rw [fixed o ko et, add_zero, fixed t kt ht] at ec
    exact ec
  · exact fixed i ki hi

/-- A marked component absent from a chosen piece would reach its cut.
Witness permissions exclude precisely this and any charge of foreign pieces. -/
theorem guarded {I : Type*} (inPiece sameCut reachesRoot reachesOther : I → Prop)
    (inside outside : I → Prop)
    (allowIn : ∀ i, inPiece i → inside i → ¬ sameCut i ∧ ¬ reachesOther i)
    (allowOut : ∀ i, inPiece i → outside i → ¬ reachesRoot i)
    (odd : ∀ i, inPiece i → inside i ∨ outside i) :
    (∀ i, inPiece i → reachesRoot i → inside i ∧ ¬ outside i ∧ ¬ sameCut i) ∧
    (∀ i, inPiece i → sameCut i ∨ reachesOther i → ¬ inside i) := by
  constructor
  · intro i h hr
    have no : ¬ outside i := fun h' => allowOut i h h' hr
    have yes := (odd i h).resolve_right no
    exact ⟨yes, no, (allowIn i h yes).1⟩
  · intro i h bad useIn
    exact bad.elim (allowIn i h useIn).1 (allowIn i h useIn).2

#print axioms grade
#print axioms decode
#print axioms absent
#print axioms mask
#print axioms unrepresented
#print axioms guarded
end ComponentCounts
