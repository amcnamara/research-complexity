import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

/- The budget argument and two finite counting steps in group-omission.md.
   Neither feasibility of the clock encoding nor the resource bounds are axioms. -/
namespace GroupOmission

-- A strict majority on the same population cannot select two labels.
theorem unique {U : Type} [DecidableEq U] (A B C : Finset U)
    (ab : B ⊆ A) (ac : C ⊆ A) (bc : Disjoint B C)
    (hb : A.card < 2*B.card) (hc : A.card < 2*C.card) : False := by
  have h := Finset.card_le_card (Finset.union_subset ab ac)
  rw [Finset.card_union_of_disjoint bc] at h
  omega

-- Complete groups carry more candidates than all small slots can return.
theorem gap {U : Type} (candidates small : Finset U) (L R : ℕ)
    (enough : L*R < candidates.card) (limit : small.card ≤ L*R) :
    ∃ i ∈ candidates, i ∉ small := by
  by_contra! h
  have sub : candidates ⊆ small := fun _ hi => h _ hi
  exact (not_lt_of_ge ((Finset.card_le_card sub).trans limit)) enough

-- Insertion adds K copies. Erasing the recorded slot and restoring the old
-- suffix requires at most L*D possibilities.
theorem incomplete {A B L D K : ℕ} (pos : 0 < A)
    (room : 4 * L * D < K) (bound : B*K ≤ A*(L*D)) : 4*B < A := by
  have h : (4*B)*K < A*K := by
    calc
      (4*B)*K = 4*(B*K) := Nat.mul_assoc ..
      _ ≤ 4*(A*(L*D)) := Nat.mul_le_mul_left _ bound
      _ = A*(4*L*D) := by ac_rfl
      _ < A*K := Nat.mul_lt_mul_of_pos_left room pos
  exact (Nat.mul_lt_mul_right (by omega : 0 < K)).mp h

theorem selected {A incompleteCount wrong chosen : ℕ}
    (h : A ≤ incompleteCount + wrong + chosen)
    (h₁ : 4 * incompleteCount < A) (h₂ : 4 * wrong < A) :
    A < 2 * chosen := by omega

#print axioms unique
#print axioms gap
#print axioms incomplete
#print axioms selected
end GroupOmission
