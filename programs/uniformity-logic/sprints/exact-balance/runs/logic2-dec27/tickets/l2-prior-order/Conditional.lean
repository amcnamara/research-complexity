import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith

/-!
Residual use of the centred-square estimate. P, Q and z below are the
conditional split test, four times the centred test and the signed vote
error. The last lemma distinguishes a sum over names from replacing that
sum by a multiple of one term after marking that term.
-/
namespace ConditionalVote
open Finset

theorem everyPositive {ι : Type*} [Fintype ι] (p P Q z : ι → ℚ)
    (prob : ∀ i, 0 ≤ p i)
    (sign : ∀ i, 0 ≤ P i ∧ P i ≤ 3 * Q i)
    (relation : ∀ i, P i = Q i - 2 * z i)
    (centred : ∑ i, p i * Q i = 0) (i : ι) (hi : 0 < p i) :
    Q i = 0 ∧ P i = 0 ∧ z i = 0 := by
  have qnonneg (j : ι) : 0 ≤ Q j := by
    linarith [(sign j).1, (sign j).2]
  have zero : p i * Q i = 0 :=
    (sum_eq_zero_iff_of_nonneg (fun j _ => mul_nonneg (prob j) (qnonneg j))).mp
      centred i (mem_univ i)
  have hq := (mul_eq_zero.mp zero).resolve_left hi.ne'
  exact ⟨hq, by linarith [(sign i).1, (sign i).2],
    by linarith [(sign i).1, (sign i).2, relation i]⟩

theorem fresh {ι : Type*} [Fintype ι] (p : ι → ℚ) (x : ι)
    (remaining known mass : ℚ) (same : ∀ y, p y = p x)
    (total : known * mass + ∑ y, p y = remaining * mass) :
    (Fintype.card ι : ℚ) * p x = (remaining - known) * mass := by
  calc
    _ = ∑ _y : ι, p x := by simp [nsmul_eq_mul]
    _ = ∑ y, p y := sum_congr rfl (fun y _ => (same y).symm)
    _ = _ := by linarith

theorem marked {ι : Type*} [Fintype ι] [DecidableEq ι] (x : ι)
    (large : 1 < (Fintype.card ι : ℚ)) :
    (∑ y, if x = y then (1 : ℚ) else 0) < (Fintype.card ι : ℚ) * 1 := by
  simpa using large

#print axioms everyPositive
#print axioms fresh
#print axioms marked
end ConditionalVote
