import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Fintype.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace MixedClock
open Finset

/-- Use the all-zero mask to output blue. For other masks with no
    mismatch, M out of 2Q possible tie strings return red. -/
theorem dyadicTie {Q : ℕ} (big : 8 ≤ Q) :
    ∃ M : ℕ, M ≤ 2*Q ∧ 4*Q^2 ≤ 3*(Q-1)*M ∧ 3*(Q-2)*M ≤ 4*Q^2 := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le big
  let a := 8+d
  let b := 3*(a-1)
  let M := (4*a^2+b-1)/b
  have bp : 0 < b := by unfold b a; omega
  have low : 4*a^2 ≤ b*M := by
    have ls := Nat.mod_lt (4*a^2+b-1) bp
    have eq := Nat.mod_add_div (4*a^2+b-1) b
    unfold M
    omega
  have high : b*M < 4*a^2+b := by
    have le := Nat.mul_div_le (4*a^2+b-1) b
    unfold M
    omega
  refine ⟨M, ?_, low, ?_⟩
  · change M ≤ 2*a
    by_contra! h
    have h' := Nat.mul_le_mul_left b (show 2*a+1 ≤ M from h)
    have base : 4*a^2 ≤ b*(2*a) := by
      rw [show b = 3*(7+d) by unfold b a; omega]
      unfold a
      nlinarith
    nlinarith
  · change 3*(a-2)*M ≤ 4*a^2
    have b1 : b = 3*(7+d) := by unfold b a; omega
    have b2 : 3*(a-2) = 3*(6+d) := by unfold a; omega
    have m1 : a ≤ M := by
      apply Nat.le_of_not_lt
      intro smaller
      have lt := Nat.mul_lt_mul_of_pos_left smaller bp
      rw [b1] at lt low
      unfold a at lt low
      nlinarith
    rw [b2]
    rw [b1] at high
    unfold a at high m1 ⊢
    nlinarith

/-- Number of directed pairs of distinct labels that a mask separates. -/
theorem splitBound (a b : ℕ) : 2*(a*b+b*a) ≤ (a+b)^2 := by
  nlinarith [sq_nonneg ((a:ℤ)-b)]

/-- With the intact replies an observer guesses at most one cut.
    Each event in the remaining correct set changes a reply. -/
theorem oneGuess {A I : Type} [Fintype I] [DecidableEq A]
    (answer : I → A) (inj : Function.Injective answer) (guess : A)
    (success changed : I → ℕ) (cap : ℕ)
    (h : ∀ i, success i ≤ changed i + if answer i = guess then cap else 0) :
    ∑ i, success i ≤ (∑ i, changed i) + cap := by
  have le := sum_le_sum (s := univ) (fun i _ => h i)
  rw [sum_add_distrib] at le
  apply le.trans
  apply Nat.add_le_add_left
  by_cases ex : ∃ i, answer i = guess
  · obtain ⟨k,rfl⟩ := ex
    classical
    rw [sum_eq_single k]
    · simp
    · intro j _ ne
      simp [inj.eq_iff,ne]
    · simp
  · push_neg at ex
    simp [ex]

#print axioms dyadicTie
#print axioms splitBound
#print axioms oneGuess
end MixedClock
