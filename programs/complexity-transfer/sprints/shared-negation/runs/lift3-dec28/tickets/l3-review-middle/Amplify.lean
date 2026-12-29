import Fixing
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod

/-! A common list of joint draws at one grid index. The inner test and the
mask reaching it may both depend on the first draw. No guarantee about an
unpromised inner answer is assumed. -/
namespace MiddleCheck
open Finset Fintype IndependentReview
variable {A B X : Type*} [Fintype A] [Fintype B] [Fintype X]

def count (bad : A → Bool) : ℕ := (univ.filter fun a => bad a).card

private theorem mass (bad : A → Bool) (w : ℕ) :
    count bad * w = ∑ a, if bad a then w else 0 := by
  rw [← sum_filter, sum_const, nsmul_eq_mul]
  rfl

theorem joint (bad : A × B → Bool) (outside : A → Bool) (w : ℕ)
    (outer : count outside * w ≤ 3 * Fintype.card A)
    (inner : ∀ a, outside a = false → count (fun b => bad (a,b)) * w ≤ Fintype.card B) :
    count bad * w ≤ 4 * Fintype.card (A × B) := by
  rw [mass, Fintype.sum_prod_type, Fintype.card_prod]
  calc
    _ ≤ ∑ a, ((if outside a then w else 0) + 1) * Fintype.card B := by
      refine sum_le_sum fun a _ => ?_
      cases h : outside a
      · simpa [mass] using inner a h
      · refine le_trans (b := ∑ _b : B, w) ?_ ?_
        · apply sum_le_sum
          intro i _
          split <;> omega
        · simp only [sum_const, card_univ, nsmul_eq_mul, if_true]
          rw [Nat.mul_comm]
          exact Nat.mul_le_mul_right _ (Nat.le_succ _)
    _ ≤ _ := by
      rw [← sum_mul, sum_add_distrib, ← mass, sum_const, card_univ, nsmul_eq_mul,
        ← Nat.mul_assoc]
      apply Nat.mul_le_mul_right
      simpa using (show count outside * w + Fintype.card A * 1 ≤ 4 * Fintype.card A by omega)

theorem fixIndex [Nonempty A] [Nonempty B] (n g : ℕ)
    (size : Fintype.card X ≤ 2^n) (width : 16 ≤ g)
    (bad : A × B → X → Bool) (outside : X → A → Bool)
    (outer : ∀ x, count (outside x) * 2^g ≤ 3 * Fintype.card A)
    (inner : ∀ x a, outside x a = false →
      count (fun b => bad (a,b) x) * 2^g ≤ Fintype.card B) :
    ∃ l : List (A × B), l.length = 4*(1+n/g)+1 ∧
      ∀ x, 2 * misses bad l x < l.length := by
  apply fixTrials bad n g width size
  intro x
  have h := joint (fun ab => bad ab x) (outside x) (2^g) (outer x) (inner x)
  have eq : (2:ℕ)^g = 2^(g-2)*4 := by
    rw [show 4=(2:ℕ)^2 by decide, ← pow_add, Nat.sub_add_cancel (by omega)]
  rw [eq, ← Nat.mul_assoc, Nat.mul_comm 4] at h
  exact Nat.le_of_mul_le_mul_right h (by decide)

#print axioms joint
#print axioms fixIndex
end MiddleCheck
