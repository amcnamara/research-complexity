import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FixedQueries
open Real

/-- Split the assigned parent mass under the two positive parts.
    The rule uses no continuation information. -/
theorem split (a b m : ℝ) (hm : 0 ≤ m) (hp : m ≤ max (a+b) 0) :
    let left := min m (max a 0)
    0 ≤ left ∧ left ≤ max a 0 ∧ 0 ≤ m-left ∧ m-left ≤ max b 0 := by
  dsimp
  refine ⟨le_min hm (le_max_right _ _), min_le_right _ _,
    sub_nonneg.mpr (min_le_left _ _), ?_⟩
  have u : max (a+b) 0 ≤ max a 0 + max b 0 :=
    max_le (add_le_add (le_max_left _ _) (le_max_left _ _))
      (add_nonneg (le_max_right _ _) (le_max_right _ _))
  rw [sub_le_comm]
  exact le_min (sub_le_self _ (le_max_right _ _)) (by linarith)

/-- The mass at any leaf receiving excess is charged to the squared
    root distance. a,b are square roots of g and blank mass. -/
theorem excess (a b p : ℝ) (hb : 0 ≤ b)
    (hp : 0 ≤ p) (small : p ≤ 1/4)
    (neg : (1+p)*a^2 ≤ p*b^2) :
    p*b^2 ≤ 4*p*(a-b)^2 := by
  have h : 2*a ≤ b := by
    by_contra! h
    have z := mul_pos (sub_pos.mpr h) (show 0 < 2*a+b by linarith)
    nlinarith [mul_nonneg hp (sq_nonneg a),
      mul_le_mul_of_nonneg_right small (sq_nonneg b)]
  nlinarith only [mul_nonneg hp (mul_nonneg (sub_nonneg.mpr h)
    (show 0 ≤ 3*b-2*a by linarith))]

/-- For the moderate likelihood case of the weighted JS inequality. -/
theorem moderate (a b p : ℝ) (ha : 0 < a) (hb : 0 ≤ b)
    (hp : 0 ≤ p) (small : b ≤ 2*a) :
    p*(a^2-b^2)^2/(a^2+p*b^2) ≤ 9*p*(a-b)^2 := by
  have h := mul_nonneg hp (sq_nonneg b)
  rw [div_le_iff₀ (show 0 < a^2+p*b^2 by nlinarith)]
  have r : (a+b)^2 ≤ 9*a^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr small) (show 0 ≤ 4*a+b by linarith)]
  nlinarith only [mul_nonneg (mul_nonneg hp (sq_nonneg (a-b)))
    (show 0 ≤ 9*(a^2+p*b^2)-(a+b)^2 by linarith)]

/-- Entropy loss on moving τ ≤ P between at most m cells. -/
theorem move (t P L : ℝ) (ht : 0 < t) (h : t ≤ P) (hl : 0 ≤ L) :
    t * (1+L+log (P/t)) ≤ P*(1+L) := by
  have r := mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos
    (div_pos (ht.trans_le h) ht)) ht.le
  rw [mul_sub, mul_div_cancel₀ _ ht.ne'] at r
  nlinarith [mul_le_mul_of_nonneg_right h hl]

#print axioms split
#print axioms excess
#print axioms moderate
#print axioms move
end FixedQueries
