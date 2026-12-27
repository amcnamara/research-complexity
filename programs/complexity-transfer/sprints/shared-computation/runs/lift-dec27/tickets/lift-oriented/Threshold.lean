import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Field.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! The two forced values on fibers of the positive product. -/
namespace Threshold
open Finset
variable {I K : Type} [DecidableEq I] [Field K]

theorem large (m : ℕ) (a b : Finset I) (h : 3*m ≤ (a ∩ b).card) :
    3*m ≤ a.card ∧ 3*m ≤ b.card :=
  ⟨h.trans (card_le_card inter_subset_left), h.trans (card_le_card inter_subset_right)⟩

theorem small (m : ℕ) (a b : Finset I) (u : (a ∪ b).card ≤ 4*m)
    (h : (a ∩ b).card < 2*m) : ¬ (3*m ≤ a.card ∧ 3*m ≤ b.card) := by
  have c := card_union_add_card_inter a b
  omega

omit [DecidableEq I]

/-- If the Boolean evaluations vanish on all small supports, so do all
    coefficients indexed by them. -/
theorem low (c : Finset I → K) (d : ℕ)
    (h : ∀ s : Finset I, s.card < d → ∑ t ∈ s.powerset, c t = 0)
    (s : Finset I) (hs : s.card < d) : c s = 0 := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    have hv := h s hs
    rw [sum_eq_single s] at hv
    · exact hv
    · intro t ht ne
      have lt : t ⊂ s := Finset.ssubset_iff_subset_ne.mpr ⟨mem_powerset.mp ht, ne⟩
      exact ih t lt (lt_trans (card_lt_card lt) hs)
    · simp

theorem cover (c : Finset I → K) (d : ℕ)
    (h : ∀ s : Finset I, s.card < d → ∑ t ∈ s.powerset, c t = 0)
    (w : Finset I) (u : ∑ t ∈ w.powerset, c t = 1) :
    ∃ t, t ⊆ w ∧ d ≤ t.card ∧ c t ≠ 0 := by
  by_contra! miss
  have e : ∑ t ∈ w.powerset, c t = 0 := by
    apply sum_eq_zero
    intro t ht
    rcases lt_or_ge t.card d with h₁ | h₂
    · exact low c d h t h₁
    · exact miss t (mem_powerset.mp ht) h₂
  exact one_ne_zero (u.symm.trans e)

#print axioms large
#print axioms small
#print axioms low
#print axioms cover
end Threshold
