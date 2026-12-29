import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.Data.Fintype.Card

/-! Two forcing steps for the actual record. Extension counts and the
supply of comparable points on the physical graph are hand arguments. -/
namespace SlackProbes
open Finset
open scoped Classical

variable {I J : Type*}

/-- At a fixed start, distinct upper endpoints require distinct exact
guesses. A small menu forces a strict change on some continuation. -/
theorem force [Fintype I] (before : ℕ) (after : I → ℕ) (key : I → J)
    (keys : Function.Injective key) (menu : Finset J)
    (desc : ∀ i, after i ≤ before)
    (stays : ∀ i, after i = before → key i ∈ menu)
    (small : menu.card < Fintype.card I) : ∃ i, after i < before := by
  by_contra! h
  have covered : (univ : Finset I).image key ⊆ menu := by
    intro j hj
    obtain ⟨i, _, rfl⟩ := mem_image.mp hj
    exact stays i (Nat.le_antisymm (desc i) (h i))
  have cost := card_le_card covered
  rw [card_image_of_injective _ keys, card_univ] at cost
  omega

/-- Every changed group is hidden if both exterior signs persist.
A required probe survives backwards, giving the segment contradiction.
Here the two numbers are ordered ranks of the actual NOT outputs. -/
theorem segment (lo hi h r : ℕ) (first last : I → ℕ)
    (old fresh : J → Prop) (hidden wide : J → Finset I) (changed : Finset I)
    (desc : hi ≤ lo)
    (active : ∃ p, fresh p)
    (persist : hi = lo → ∀ p, fresh p → old p)
    (exterior : hi = lo → ∀ p, fresh p → old p →
        ∀ i ∈ changed, i ∉ hidden p → first i = last i)
    (range_ok : hi = lo → ∀ p, fresh p → old p →
        ∀ i ∈ hidden p, i ∉ wide p → last i ≤ first i + h)
    (few : ∀ p, (wide p).card ≤ r)
    (moves : ∀ i ∈ changed, first i + h < last i)
    (many : r < changed.card) : hi < lo := by
  by_contra! hle
  have eq := Nat.le_antisymm desc hle
  obtain ⟨p, hp⟩ := active
  have prior := persist eq p hp
  have subset : changed ⊆ wide p := by
    intro i hi'
    have move := moves i hi'
    by_contra hw
    by_cases ht : i ∈ hidden p
    · exact Nat.not_lt_of_le (range_ok eq p hp prior i ht hw) move
    · have := exterior eq p hp prior i hi' ht
      omega
  exact Nat.not_lt_of_le ((card_le_card subset).trans (few p)) many

/-- Sum strict drops, allowing arbitrary extra drops between segments. -/
theorem count (k n : ℕ) (v : ℕ → ℕ) (fits : v 0 < 2^k)
    (falls : ∀ i < n, v (i+1) < v i) : n + 1 ≤ 2^k := by
  have lower : ∀ j ≤ n, j + v j ≤ v 0 := by
    intro j hj
    induction j with
    | zero => simp
    | succ i ih =>
      have := ih (by omega)
      have := falls i (by omega)
      omega
  have := lower n le_rfl
  omega

#print axioms force
#print axioms segment
#print axioms count

end SlackProbes
