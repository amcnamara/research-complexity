import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Ring.Defs
import Mathlib.Data.Finset.Card

/- The initial coefficient and two-support count in space.md. -/
namespace CommonSpace
open Finset

variable {ι : Type*}

/-- Each distinct moved label has larger weight, hence so does the ordered tuple. -/
theorem strict_weight (s : Finset ι) (a b : ι → ℕ)
    (weak : ∀ i ∈ s, a i ≤ b i) (strict : ∃ i ∈ s, a i < b i) :
    (∑ i ∈ s, a i) < ∑ i ∈ s, b i := by
  exact sum_lt_sum weak strict

/-- No other initial monomial can cancel a fixed minimum under an expansion
whose off-diagonal terms have strictly increasing weight. -/
theorem survives {R : Type*} [Semiring R]
    (s : Finset ι) (x : ι) (hx : x ∈ s) (w : ι → ℕ)
    (low : ∀ j ∈ s, w x ≤ w j) (v : ι → R) (A : ι → ι → R)
    (diag : A x x = 1)
    (off : ∀ j ∈ s, j ≠ x → A j x ≠ 0 → w j < w x) :
    (∑ j ∈ s, v j * A j x) = v x := by
  rw [sum_eq_single_of_mem x hx]
  · simp [diag]
  · intro j hj hn
    have ha : A j x = 0 := by
      by_contra h
      exact (not_lt_of_ge (low j hj)) (off j hj hn h)
    simp [ha]

theorem two_supports [DecidableEq ι] (a b p : Finset ι) (g h : ℕ)
    (cap : p.card ≤ g+1)
    (ha : (a \ p).card ≤ h) (hb : (b \ p).card ≤ h) :
    (a ∪ b).card ≤ g + 1 + 2*h := by
  have sub : a ∪ b ⊆ p ∪ ((a \ p) ∪ (b \ p)) := by
    intro x hx
    by_cases hp : x ∈ p
    · exact mem_union_left _ hp
    · simpa [hp] using hx
  have h1 := card_le_card sub
  have h2 := card_union_le p ((a \ p) ∪ (b \ p))
  have h3 := card_union_le (a \ p) (b \ p)
  omega

#print axioms CommonSpace.strict_weight
#print axioms CommonSpace.survives
#print axioms CommonSpace.two_supports
end CommonSpace
