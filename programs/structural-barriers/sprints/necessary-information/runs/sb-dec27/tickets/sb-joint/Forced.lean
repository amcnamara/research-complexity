import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! The implications using local width, balanced copies and a common score. -/
namespace ForceJoint
open Finset

theorem progression (d : ℕ) :
    129*(802+1525*d) = 61*(1696+3225*d)+2 ∧
    (802+1525*d)%25 = 2 ∧ 7*(1696+3225*d) ≤ 15*(802+1525*d) ∧
    11*(546+1037*d) < 7*(892+1700*d) := by omega

/-- The equalities are written additively to avoid truncated subtraction. -/
theorem copies (om : Fin 9 → ℕ) (p s : ℕ)
    (total : ∑ i, om i = s) (matched : ∀ i, p + om i = s) :
    ∀ i, p = 8*om i ∧ s = 9*om i := by
  have h := sum_congr (s₁ := univ) rfl (fun i _ => matched i)
  simp only [sum_add_distrib, total, sum_const, card_univ, Fintype.card_fin,
    nsmul_eq_mul] at h
  intro i
  have hi := matched i
  omega

theorem forced {j m d : ℕ} (cost : 4*j ≤ 4)
    (balance : 25*m + 2*j = 802+1525*d) :
    j = 1 ∧ m = 32+61*d := by omega

theorem conflict {x d : ℕ} (pres : 25*(15-x : ℤ)+8*x ≥ 25*7)
    (absent : 7*(892+1700*d) ≤ x*(546+1037*d)) : False := by
  have small : x ≤ 11 := by omega
  have h := Nat.mul_le_mul_right (546+1037*d) small
  omega

/-- The score upper bound spends the slack only once. -/
theorem score {I : Type} [Fintype I] (g w slack : I → ℚ)
    (nn : ∀ i, 0 ≤ slack i)
    (bound : ∀ i, 1 + max 0 (-g i) ≤ 5/2*w i) :
    (∑ i, (-g i)*slack i)+(∑ i, slack i) ≤ 5/2*∑ i, w i*slack i := by
  rw [← sum_add_distrib, mul_sum]
  apply sum_le_sum
  intro i _
  have h : -g i + 1 ≤ 5/2*w i := by
    linarith [bound i, le_max_right (0:ℚ) (-g i)]
  linarith [mul_le_mul_of_nonneg_right h (nn i)]

theorem margin {M h s p r : ℚ} (deficit : s = 129*M-61*h)
    (nn : 0 ≤ s-r/2) (rn : 0 ≤ r) (tags : 29*(M-p-r/2) ≤ s-r/2)
    (allowance : 4/25*p ≤ 5/2*(s-r/2)) :
    8113*h ≤ 17149*M := by
  have hp : M-s ≤ p := by linarith
  have hs : 8*M ≤ 133*s := by linarith
  linarith

/-- Accounting for selected minima, other generators and four exceptions in (3). -/
theorem combine {P c δ a other loss k e W slack gamma charged : ℚ}
    (agree : P*δ ≤ a+loss)
    (rest : -c*e ≤ other+k*charged)
    (scoreEq : a+other+gamma+loss ≤ k*slack)
    (budget : slack+charged ≤ W)
    (nk : 0 ≤ k) :
    P*δ + gamma ≤ c*e + k*W := by
  linarith [mul_le_mul_of_nonneg_left budget nk]

#print axioms progression
#print axioms copies
#print axioms forced
#print axioms conflict
#print axioms score
#print axioms margin
#print axioms combine
end ForceJoint
