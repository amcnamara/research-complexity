import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ScanMask
open Finset

/- Active edges have fraction a. Their endpoint fractions are u,v.
   The two local distances and the mixing upper bound force density. -/
theorem support (a u v δ ρ : ℝ)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (ha : 0 < a)
    (hd : 0 < δ) (hr : 0 ≤ ρ) (small : ρ ≤ δ/2)
    (left : δ*u ≤ a) (right : δ*v ≤ a)
    (mixing : a ≤ u*v + ρ*Real.sqrt (u*v)) :
    δ^2/2 ≤ a := by
  let z := max u v
  have uz : u ≤ z := le_max_left _ _
  have vz : v ≤ z := le_max_right _ _
  have hz : 0 ≤ z := hu.trans uz
  have both : u*v ≤ z*z := mul_le_mul uz vz hv hz
  have root : Real.sqrt (u*v) ≤ z := by
    rw [Real.sqrt_le_iff]
    exact ⟨hz, by simpa [sq] using both⟩
  have upper : a ≤ z*z + ρ*z := by
    exact mixing.trans (add_le_add both (mul_le_mul_of_nonneg_left root hr))
  have lower : δ*z ≤ a := by
    rcases le_total u v with h | h
    · simpa [z, max_eq_right h] using right
    · simpa [z, max_eq_left h] using left
  have strict : 0 < z := by
    by_contra! hh
    rw [le_antisymm hh hz] at upper
    linarith
  have bound : δ/2 ≤ z := by
    by_contra! h
    have : 0 < z*(δ-z-ρ) := mul_pos strict (by linarith)
    nlinarith
  nlinarith [mul_le_mul_of_nonneg_left bound hd.le]

/- A nonzero syndrome has a seed bit whose toggle negates the character.
   Equivariance is only needed for this one character. -/
theorem zero_sum {U : Type*} [Fintype U] (f : U → ℝ) (flip : U ≃ U)
    (neg : ∀ x, f (flip x) = -f x) : (∑ x, f x) = 0 := by
  have eq := Equiv.sum_comp flip f
  simp only [neg, sum_neg_distrib] at eq
  linarith

/- s vertices per side, D ports, h checks per vertex, n bits per
   block and c fresh bits for its stride. Charge k increments. -/
theorem budget (s n D h k c : ℕ)
    (checks : 32*k*h ≤ D) (strides : 32*k*c ≤ 3*n) :
    s*D*n + k*(s*D*c + 2*s*h*n) ≤ 2*(s*D*n) := by
  have h₁ := Nat.mul_le_mul_left (s*n) checks
  have h₂ := Nat.mul_le_mul_left (s*D) strides
  linarith [Nat.zero_le (s*D*n)]

theorem two_sides (P Q R err : ℝ) (large : 1 < R) (p : P ≤ 1) (q : Q ≤ 1)
    (forward : (R-1)*P ≤ (R+1)*Q + err)
    (backward : (R-1)*Q ≤ (R+1)*P + err) :
    |P-Q| ≤ (2+err)/(R-1) := by
  rw [abs_le]
  constructor
  · rw [neg_le, le_div_iff₀ (by linarith : 0 < R-1)]
    linarith
  · rw [le_div_iff₀ (by linarith : 0 < R-1)]
    linarith

#print axioms support
#print axioms zero_sum
#print axioms budget
#print axioms two_sides
end ScanMask
