import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Dyadic obstruction at the blue layer, including propagation of a list
of possible integer quadratics via the polynomial of layer averages. -/

namespace OutputGrid
open Finset Polynomial

def twice (a c q : ℕ) := a * (q * (q + 1)) + c * (q * (q - 1))

theorem neighbors (A B : ℝ) (a c q : ℕ) (hq : 1 ≤ q)
    (hp : A + B = a) (hm : A - B = c) :
    2 * (A * (q : ℝ)^2 + B * q) = (twice a c q : ℝ) := by
  unfold twice
  push_cast [Nat.cast_sub hq]
  rw [← hp, ← hm]
  ring

theorem dyadic (k b a c : ℕ) (hk : 2 ≤ k) (hb : b < 2*k) :
    2 * 2^b ≠ twice a c (2^k) := by
  let q := 2^k
  have hq : 4 ≤ q := Nat.pow_le_pow_right (by decide : 0 < 2) hk
  have sq : q*q = 2^(2*k) := by rw [two_mul, pow_add]
  have near : 2 * 2^b = q*q ∨ 4 * 2^b ≤ q*q := by
    rw [sq]
    by_cases h : b+1 = 2*k
    · left
      rw [← h, pow_succ, Nat.mul_comm]
    · right
      have := Nat.pow_le_pow_right (by decide : 0 < 2) (show b+2 ≤ 2*k by omega)
      rw [pow_add] at this
      omega
  have pos : 0 < 2^b := Nat.two_pow_pos _
  have sub : q * (q - 1) + q = q*q := by
    simpa using (Nat.mul_add q (q-1) 1).symm.trans
      (by rw [Nat.sub_add_cancel (by omega : 1 ≤ q)])
  have gap : q+q < q*q := by nlinarith
  intro eq
  change 2 * 2^b = a * (q * (q + 1)) + c * (q * (q - 1)) at eq
  have lo : (a+c) * (q*(q-1)) ≤ 2 * 2^b := by
    rw [eq, Nat.add_mul]
    exact Nat.add_le_add_right (Nat.mul_le_mul_left a (by nlinarith)) _
  have small : a+c < 2 := by
    by_contra! h
    have := (Nat.mul_le_mul_right (q*(q-1)) h).trans lo
    omega
  rw [Nat.mul_add q q 1, Nat.mul_one] at eq
  rcases (show a = 0 ∨ a = 1 by omega) with rfl | rfl <;>
    rcases (show c = 0 ∨ c = 1 by omega) with rfl | rfl <;>
    simp only [zero_mul, one_mul] at eq <;> omega

/-- The layer polynomial is the mean of the product of twice the gap
minus each listed twice-quadratic. Its degree and values are inputs. -/
theorem propagate (k b : ℕ) (hk : 2 ≤ k) (hb : b < 2*k)
    (L : Finset (ℕ × ℕ)) (p : ℝ[X]) (layers : Finset ℝ)
    (hsize : p.natDegree < layers.card)
    (hv : ∀ i ∈ layers, p.eval i = 0)
    (h0 : p.eval 0 = ∏ u ∈ L, ((2 * 2^b : ℝ) - twice u.1 u.2 (2^k))) :
    False := by
  have h := eq_zero_of_natDegree_lt_card_of_eval_eq_zero' p layers hv hsize
  have nz : (∏ u ∈ L, ((2 * 2^b : ℝ) - twice u.1 u.2 (2^k))) ≠ 0 := by
    refine prod_ne_zero_iff.mpr ?_
    intro u _
    apply sub_ne_zero.mpr
    exact_mod_cast dyadic k b u.1 u.2 hk hb
  rw [h, eval_zero] at h0
  exact nz h0.symm

#print axioms neighbors
#print axioms dyadic
#print axioms propagate
end OutputGrid
