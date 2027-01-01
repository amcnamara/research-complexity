import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixturePacking

open Finset

/-- Outside patterns fit in this many lists, each of which can be used
    even if every pattern with an unchanged face is retained. -/
theorem slots (A H t : ℕ) (ha : H ≤ A) (ht : t < H) :
    A - t ≤ (A-H+1)*(H-t) := by
  have := Nat.mul_le_mul_left (A-H) (show 1 ≤ H-t by omega)
  rw [Nat.add_mul]
  omega

/-- Use the one-step bound simultaneously on all the lists.
    The unchanged contributions are kept in each list. -/
theorem lists {I : Type*} [Fintype I] [Nonempty I]
    (z c a : ℝ) (b : I → ℝ) (h : ∀ i, c*a + b i ≤ z)
    (hr : (Fintype.card I : ℝ) * ((1-c)*a) ≤ ∑ i, b i) :
    a ≤ z := by
  have h₀ := sum_le_sum (s := (univ : Finset I)) (fun i _ => h i)
  rw [sum_add_distrib, sum_const, sum_const, card_univ, nsmul_eq_mul, nsmul_eq_mul] at h₀
  have hp : (0:ℝ) < Fintype.card I := by exact_mod_cast Fintype.card_pos
  exact le_of_mul_le_mul_left (by linarith) hp

/-- The uniform block step bounds all choices of earlier conditioning. -/
theorem next {I : Type*} (hits : Finset I) (future : I → ℝ) (h m : ℝ)
    (hm : 0 ≤ m) (small : (hits.card : ℝ) ≤ h)
    (bound : ∀ i ∈ hits, future i ≤ m) :
    ∑ i ∈ hits, future i ≤ h*m := by
  have a := sum_le_sum (s := hits) bound
  rw [sum_const, nsmul_eq_mul] at a
  exact a.trans (mul_le_mul_of_nonneg_right small hm)

theorem length (v d : ℕ) (p : ℕ → ℝ) (h0 : p 0 ≤ v)
    (step : ∀ i, 2*p (i+1) ≤ p i) (endp : 1 ≤ p d) :
    (2:ℝ)^d ≤ v := by
  have grow (k : ℕ) : (2:ℝ)^k * p k ≤ v := by
    induction k with
    | zero => simpa using h0
    | succ k ih =>
      rw [pow_succ, mul_assoc]
      exact (mul_le_mul_of_nonneg_left (step k) (by positivity)).trans ih
  simpa using (mul_le_mul_of_nonneg_left endp (show (0:ℝ) ≤ 2^d by positivity)).trans (grow d)

/-- Starting with a fixed cap, a proper face supplies the factor A
    that compensates for using just one of A lists. -/
theorem factor {A : ℝ} (n : ℕ) (h : 1 ≤ A) :
    A * (A^(n+1))⁻¹ = (A^n)⁻¹ := by
  have ha : A ≠ 0 := by linarith
  rw [pow_succ, mul_inv_rev, ← mul_assoc, mul_inv_cancel₀ ha, one_mul]

#print axioms slots
#print axioms lists
#print axioms next
#print axioms length
#print axioms factor
end MixturePacking
