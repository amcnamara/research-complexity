import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Group.End
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace RadialParity
open Finset

noncomputable def pay (s : ℕ) : ℝ := 2*((s:ℝ)-1)^2 - 1 - (-1:ℝ)^s

theorem upper_sign (s : ℕ) : (-1:ℝ)^s = 1 ∨ (-1:ℝ)^s = -1 := by
  induction s with
  | zero => simp
  | succ s ih =>
    rcases ih with h|h <;> simp [pow_succ, h]

theorem nonnegative (s : ℕ) : 0 ≤ pay s := by
  unfold pay
  by_cases he : s = 1
  · subst s
    norm_num
  have hq : 1 ≤ ((s:ℝ)-1)^2 := by
    rcases Nat.eq_zero_or_pos s with hs|hs
    · subst s
      norm_num
    · have h : (2:ℝ) ≤ s := by exact_mod_cast (show 2 ≤ s by omega)
      nlinarith
  rcases upper_sign s with h|h <;> linarith

variable {T I : Type*} [Fintype T] [Fintype I]

theorem balanced [AddGroup T] (f : T → ℝ) (a : T)
    (flip : ∀ t, f (a+t) = - f t) : ∑ t, f t = 0 := by
  have h := Equiv.sum_comp (Equiv.addLeft a) f
  change (∑ t, f (a+t)) = _ at h
  simp_rw [flip] at h
  rw [sum_neg_distrib] at h
  linarith

theorem moments (v : I → T → ℝ)
    (center : ∀ i, ∑ t, v i t = 0)
    (unit : ∀ i t, v i t * v i t = 1)
    (ortho : ∀ i j, i ≠ j → ∑ t, v i t * v j t = 0) :
    (∑ t, ∑ i, v i t) = 0 ∧
    (∑ t, (∑ i, v i t)^2) = (Fintype.card T:ℝ) * Fintype.card I := by
  classical
  constructor
  · rw [sum_comm]
    simp [center]
  · simp_rw [pow_two, sum_mul_sum]
    rw [sum_comm]
    have one (i : I) :
        (∑ t, ∑ j, v i t * v j t) = (Fintype.card T:ℝ) := by
      rw [sum_comm]
      rw [sum_eq_single i]
      · simp [unit]
      · intro j _ h
        exact ortho i j h.symm
      · simp
    simp_rw [one]
    simp [mul_comm]

theorem exact_sum (s : T → ℕ) (a : T → ℝ) (j h : ℝ)
    (counts : ∀ t, a t = j - 2*s t)
    (first : ∑ t, a t = 0)
    (second : ∑ t, (a t)^2 = (Fintype.card T:ℝ) * j)
    (parity : ∑ t, (-1:ℝ)^(s t) = (Fintype.card T:ℝ) * h) :
    (Fintype.card T : ℝ) * h + ∑ t, pay (s t) =
    (Fintype.card T : ℝ) * ((j-1)*(j-2)/2) := by
  have p (t : T) : pay (s t) =
      (1/2:ℝ)*(a t)^2 + (2-j)*a t + (j^2/2-2*j+1) - (-1:ℝ)^(s t) := by
    unfold pay
    rw [counts]
    ring
  simp_rw [p]
  rw [sum_sub_distrib, sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum,
      second, first, parity, sum_const, card_univ, nsmul_eq_mul]
  ring

#print axioms upper_sign
#print axioms nonnegative
#print axioms balanced
#print axioms moments
#print axioms exact_sum

end RadialParity
