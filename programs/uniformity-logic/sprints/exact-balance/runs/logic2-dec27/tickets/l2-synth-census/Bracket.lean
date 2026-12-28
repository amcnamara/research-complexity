import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CensusBracket
open Finset

/- Marker and data fractions are defined on one block. The decoder is
   allowed to see any choices on the unpromised marker rows. -/
variable {I : Type*} [Fintype I]
noncomputable def above (p : I → ℝ) (x : ℝ) : Finset I :=
  univ.filter fun i => x < p i
noncomputable def passes (g : I → ℝ) (x : ℝ) : Finset I :=
  univ.filter fun i => x ≤ g i

theorem margin (p g : I → ℝ) (x d : ℝ) (close : ∀ i, |g i - p i| < d) :
    above p (x+d) ⊆ passes g x ∧ passes g x ⊆ above p (x-d) := by
  constructor
  · intro i hi
    simp only [above, passes, mem_filter, mem_univ, true_and] at hi ⊢
    linarith [(abs_lt.mp (close i)).1]
  · intro i hi
    simp only [above, passes, mem_filter, mem_univ, true_and] at hi ⊢
    linarith [(abs_lt.mp (close i)).2]

/- A positive marker at x+2d gives the first count bound. A negative
   marker at x-2d gives the second, also obtainable from a support cap. -/
theorem exactData (p g : I → ℝ) (x d : ℝ) (t : ℕ)
    (positive : t ≤ (above p (x+2*d-d)).card)
    (negative : (above p (x-2*d+d)).card < t+1)
    (close : ∀ i, |g i - p i| < d) :
    (above p (x+d)).card = t ∧ passes g x = above p (x+d) ∧
      above p (x-d) = above p (x+d) := by
  rw [show x+2*d-d=x+d by ring] at positive
  rw [show x-2*d+d=x-d by ring] at negative
  obtain ⟨lo,hi⟩ := margin p g x d close
  have total := Subset.trans lo hi
  have eq := eq_of_subset_of_card_le total (by omega)
  have counts := card_le_card total
  exact ⟨by omega, (eq_of_subset_of_card_le lo ((card_le_card hi).trans
    (by omega))).symm, eq.symm⟩

/- Every witnessed subtuple of the exact census size is the same set. -/
omit [Fintype I] in
theorem coded (s : Finset I) (t : ℕ) (h : s.card = t) (bit : Finset I → Prop) :
    (∃ u : Finset I, u ⊆ s ∧ u.card = t ∧ bit u) ↔ bit s := by
  constructor
  · rintro ⟨u,us,hu,b⟩
    rwa [eq_of_subset_of_card_le us (by omega)] at b
  · intro b
    exact ⟨s, Subset.rfl, h, b⟩

/- One reply at the midpoint shrinks a positive/negative bracket by
   half. No restriction is imposed on the intermediate replies. -/
theorem halve (yes : ℕ → Prop) [DecidablePred yes] (l r m u : ℕ)
    (pos : yes l) (neg : ¬ yes r) (gap : l < r) (bound : r-l ≤ 2*u)
    (mid : m = (l+r)/2) :
    let a := if yes m then m else l
    let b := if yes m then r else m
    l ≤ a ∧ a < b ∧ b ≤ r ∧ yes a ∧ ¬yes b ∧ b-a ≤ u := by
  by_cases h : yes m
  · simp only [if_pos h]
    exact ⟨by omega, by omega, le_rfl, h, neg, by omega⟩
  · simp only [if_neg h]
    have ne : l ≠ m := by rintro rfl; contradiction
    exact ⟨le_rfl, by omega, by omega, pos, h, by omega⟩

#print axioms margin
#print axioms exactData
#print axioms coded
#print axioms halve
end CensusBracket
