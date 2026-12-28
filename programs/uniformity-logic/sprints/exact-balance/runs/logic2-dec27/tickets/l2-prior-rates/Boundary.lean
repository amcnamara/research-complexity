import Mathlib.Data.Nat.Log
import Mathlib.Tactic.Ring

/-!
Arithmetic only. R = r+1 is the length parameter. u/v is the promised
positive exponent. The CLOCK encoding and machine costs are external.
-/

namespace PriorRates

def suppress (R K : ℕ) : Prop := Nat.log 2 R ≤ K^2

def deadlineIndex (R u v : ℕ) : ℕ := Nat.log 2 (R^(v+u)) / v

/-- Every fixed table eventually escapes the altered answers. -/
theorem fixed (R K : ℕ) (h : 2^(K^2+1) ≤ R) : ¬suppress R K := by
  have g := Nat.log_mono_right (b := 2) h
  rw [Nat.log_pow (by decide : 1 < 2)] at g
  unfold suppress
  omega

/-- On exact powers the maximal eligible length is at the altered answers,
and the rounded time exponent takes the upper endpoint. -/
theorem moving (u v t : ℕ) (hu : 1 ≤ u) (hv : 1 ≤ v) (ht : v ≤ t) :
    let R := 2^(v*t)
    let K := u*t
    v*K = u * Nat.log 2 R ∧ suppress R K ∧ deadlineIndex R u v = (v+u)*t := by
  dsimp only [suppress, deadlineIndex]
  rw [← pow_mul, Nat.log_pow (by decide : 1 < 2), Nat.log_pow (by decide : 1 < 2)]
  refine ⟨by ring, ?_, ?_⟩
  · have g : t ≤ u*t := by simpa using Nat.mul_le_mul_right t hu
    rw [pow_two]
    exact Nat.mul_le_mul (ht.trans g) g
  · rw [show v*t*(v+u) = v*((v+u)*t) by ring, Nat.mul_div_cancel_left _ hv]

/-- A common exponential bound on onset as a function of description
length permits retaining a logarithmic description window. -/
theorem early (R K A N : ℕ) (n : R ≠ 0) (onset : N ≤ 2^(A*(K+1)))
    (large : 2*A ≤ Nat.log 2 R) (eligible : 2*A*K ≤ Nat.log 2 R) : N ≤ R := by
  apply onset.trans
  apply le_trans _ (Nat.pow_log_le_self 2 n)
  apply Nat.pow_le_pow_right (by decide : 0 < 2)
  rw [Nat.mul_add, Nat.mul_one]
  rw [Nat.mul_assoc] at eligible
  omega

/-- Even one tick of extra setup outside the scale changes the inclusive
test for the last allowed transition. -/
theorem endpoint (D H P : ℕ) (hp : 0 < P) :
    D*H ≤ D*H ∧ ¬(P+D*H ≤ D*H) := by omega

#print axioms fixed
#print axioms moving
#print axioms early
#print axioms endpoint

end PriorRates
