import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Unsupplied.Counts
open Finset

/-- Charge and vote counts use the same four types of face. -/
theorem signs (lp lm rp rm W : ℤ)
    (total : lp - lm + (rp - rm) = 1)
    (seam : -W ≤ rp - rm ∧ rp - rm ≤ W) (width : 1 ≤ W) :
    let one := lm + rp
    let zero := lp + rm
    (one - zero = 2*(rp - rm) - 1) ∧
    (zero < one ↔ 0 < rp - rm) ∧
    (4 * min one zero ≤ one + zero → one + zero ≤ 6*W) ∧
    (1 < |one - zero| → lp ≠ lm ∧ rp ≠ rm) := by
  dsimp only
  rw [abs_eq_max_neg]
  omega

/-- Only the lower bound on the sum of class sizes is used. It holds
    even when two classes share physical triangles. -/
theorem promote {ι : Type} (C : Finset ι) (size : ι → ℕ)
    (M q i e T : ℕ) (positive : 0 < M) (base : 2 ≤ q)
    (few : C.card ≤ M) (margin : 2 * (M*q) * e ≤ T)
    (cover : T ≤ (∑ c ∈ C, size c) + 2*e) (wrong : q^i ≤ e) :
    ∃ c ∈ C, q^(i+1) ≤ size c := by
  have room : 2 ≤ M*q := by
    have h := Nat.mul_le_mul_right q positive
    omega
  have pay := Nat.mul_le_mul_right e room
  have lo : M * q^(i+1) ≤ ∑ c ∈ C, size c := by
    calc
      M * q^(i+1) = M*q*q^i := by rw [pow_succ]; ring
      _ ≤ M*q*e := Nat.mul_le_mul_left _ wrong
      _ ≤ ∑ c ∈ C, size c := by nlinarith only [pay, margin, cover]
  by_contra missing
  have small (c : ι) (h : c ∈ C) : size c ≤ q^(i+1)-1 := by
    have : ¬ q^(i+1) ≤ size c := fun le => missing ⟨c,h,le⟩
    omega
  have upper : (∑ c ∈ C, size c) ≤ C.card * (q^(i+1)-1) := by
    simpa using sum_le_card_nsmul C size _ small
  have pos : 0 < q^(i+1) := Nat.pow_pos (by omega)
  have lt : M * (q^(i+1)-1) < M * q^(i+1) :=
    Nat.mul_lt_mul_of_pos_left (by omega) positive
  exact (Nat.not_le_of_lt lt)
    (Nat.le_trans lo (Nat.le_trans upper (Nat.mul_le_mul_right _ few)))

/-- At the last level the promised total itself forbids a wrong vote. -/
theorem last (M q K e T : ℕ) (positive : 0 < M)
    (margin : 2 * (M*q) * e ≤ T) (guard : T < q^(K+1)) : e < q^K := by
  by_contra bad
  have h1 := Nat.mul_le_mul_left q (Nat.le_of_not_gt bad)
  have h2 := Nat.mul_le_mul_right (q*e) positive
  rw [pow_succ] at guard
  nlinarith only [h1, h2, margin, guard]

/-- Uniform constants for the even branch. Take f = p^(b-1) and
    p = ceil(log2(N+2)). The wire charge absorbs the g term in u. -/
theorem smallBudget (g w u j p f C A D : ℕ)
    (fallback : g*(5+2*w) ≤ D + 6*j*(u+1) + 12)
    (ports : u ≤ 2*g + 12 + 2*p)
    (wide : 12*j ≤ w) (scale : p ≤ A*w) (pos : 0 < p)
    (power : 1 ≤ f) (deficit : D ≤ C*f*p) :
    g ≤ A * (C + 90*j + 12) * f := by
  have prod := Nat.mul_le_mul_left (6*j) ports
  have absorbed := Nat.mul_le_mul_left g wide
  have part : g*w ≤ D + 6*j*(13 + 2*p) + 12 := by
    nlinarith only [fallback, prod, absorbed, Nat.zero_le g]
  have arg : 13 + 2*p ≤ 15*(f*p) := by
    have h := Nat.mul_le_mul_right p power
    omega
  have unit : 1 ≤ f*p := Nat.mul_pos power pos
  have joined : g*w ≤ (C+90*j+12)*f*p := by
    have h := Nat.mul_le_mul_left (6*j) arg
    nlinarith only [part, deficit, h, unit]
  apply Nat.le_of_mul_le_mul_right _ pos
  calc
    g*p ≤ g*(A*w) := Nat.mul_le_mul_left g scale
    _ = A*(g*w) := by ring
    _ ≤ A*((C+90*j+12)*f*p) := Nat.mul_le_mul_left _ joined
    _ = A*(C+90*j+12)*f*p := by ring

#print axioms signs
#print axioms promote
#print axioms last
#print axioms smallBudget
end Unsupplied.Counts
