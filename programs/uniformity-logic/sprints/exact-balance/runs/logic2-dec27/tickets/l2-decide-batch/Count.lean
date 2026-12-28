import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SparseBatch
open Finset

-- Two fresh increments per transition. B chunks of M bits each.
theorem seedBound {N T B M h : ℕ} (length : B*M = 2*N)
    (blocks : 8*T ≤ B) (bits : h ≤ M) :
    2*N + 2*(T-1)*(2*M+h) ≤ 4*N := by
  have cap := Nat.mul_le_mul_right M blocks
  rw [length] at cap
  have cost : 2*(T-1)*(2*M+h) ≤ (2*T)*(3*M) :=
    Nat.mul_le_mul (by omega) (by omega)
  nlinarith

-- Nonconstant Walsh coefficients x and y of two [0,1]-valued functions.
-- One increment has eigenvalues e. Two independent increments square them.
theorem covariance {ι : Type} (S : Finset ι) (x y e : ι → ℝ) (l : ℝ)
    (bias : ∀ i ∈ S, e i ^ 2 ≤ l^2)
    (ux : ∑ i ∈ S, (x i)^2 ≤ 1) (uy : ∑ i ∈ S, (y i)^2 ≤ 1) :
    |∑ i ∈ S, e i ^ 2 * (x i*y i)| ≤ l^2 := by
  have point (i : ι) (hi : i ∈ S) :
      |e i ^ 2 * (x i*y i)| ≤ (l^2/2)*((x i)^2+(y i)^2) := by
    rw [abs_mul, abs_of_nonneg (sq_nonneg (e i))]
    have h : |x i*y i| ≤ ((x i)^2+(y i)^2)/2 := by
      rw [abs_le]
      constructor
      · linarith only [sq_nonneg (x i+y i)]
      · linarith only [sq_nonneg (x i-y i)]
    have b := mul_le_mul_of_nonneg_right (bias i hi) (abs_nonneg (x i*y i))
    linarith only [b, mul_le_mul_of_nonneg_left h (sq_nonneg l)]
  calc
    _ ≤ ∑ i ∈ S, |e i ^ 2 * (x i*y i)| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ S, (l^2/2)*((x i)^2+(y i)^2) := sum_le_sum point
    _ ≤ l^2 := by
      rw [← mul_sum, sum_add_distrib]
      linarith only [mul_le_mul_of_nonneg_left (add_le_add ux uy) (sq_nonneg l)]

-- A t k is the actual count mass. C t k also requires the next
-- trial to succeed. B t k is the independent count mass.
variable (A B C : ℕ → ℤ → ℝ) (p l : ℝ)

theorem countError (hp : 0 ≤ p) (hp' : p ≤ 1)
    (start : ∀ k, A 0 k = B 0 k)
    (joint : ∀ t k, |C t k - p*A t k| ≤ l^2)
    (actual : ∀ t k, A (t+1) k = A t k - C t k + C t (k-1))
    (ideal : ∀ t k, B (t+1) k = (1-p)*B t k + p*B t (k-1))
    (t : ℕ) (k : ℤ) : |A t k - B t k| ≤ 2*t*l^2 := by
  induction t generalizing k with
  | zero => simp [start]
  | succ t ih =>
    have h := abs_le.mp (ih k)
    have g := abs_le.mp (ih (k-1))
    have f := abs_le.mp (joint t k)
    have b := abs_le.mp (joint t (k-1))
    have pp := sub_nonneg.mpr hp'
    rw [actual, ideal, Nat.cast_succ, abs_le]
    constructor
    · linarith only [mul_le_mul_of_nonneg_left h.1 pp,
        mul_le_mul_of_nonneg_left g.1 hp, f.2, b.1]
    · linarith only [mul_le_mul_of_nonneg_left h.2 pp,
        mul_le_mul_of_nonneg_left g.2 hp, f.1, b.2]

theorem eventError (T : ℕ) (S : Finset ℤ)
    (small : (S.card : ℝ) ≤ (T : ℝ)+1)
    (point : ∀ k ∈ S, |A T k-B T k| ≤ 2*T*l^2) :
    |(∑ k ∈ S, A T k) - ∑ k ∈ S, B T k| ≤ 2*T*(T+1)*l^2 := by
  have hl : 0 ≤ 2*(T : ℝ)*l^2 :=
    mul_nonneg (mul_nonneg zero_le_two (Nat.cast_nonneg _)) (sq_nonneg _)
  rw [← sum_sub_distrib]
  calc
    _ ≤ ∑ k ∈ S, |A T k - B T k| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _k ∈ S, 2*T*l^2 := sum_le_sum point
    _ = (S.card : ℝ) * (2*T*l^2) := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ((T : ℝ)+1) * (2*T*l^2) := mul_le_mul_of_nonneg_right small hl
    _ = _ := by ring

-- No independence between alternative candidates on the same seed.
theorem orBound (labels : Finset ℕ) (wins : ℕ → Finset ℕ)
    (n pop : ℕ) (size : labels.card ≤ n)
    (few : ∀ i ∈ labels, 12*n*(wins i).card ≤ pop) (hn : 0 < n) :
    12*(labels.biUnion wins).card ≤ pop := by
  have bound : n*(12*(labels.biUnion wins).card) ≤ n*pop := by
    calc
      _ = 12*n*(labels.biUnion wins).card := by ring
      _ ≤ 12*n*(∑ i ∈ labels, (wins i).card) :=
        Nat.mul_le_mul_left _ card_biUnion_le
      _ = ∑ i ∈ labels, 12*n*(wins i).card := mul_sum _ _ _
      _ ≤ ∑ _i ∈ labels, pop := sum_le_sum few
      _ = labels.card*pop := sum_const_nat (fun _ _ => rfl)
      _ ≤ n*pop := Nat.mul_le_mul_right _ size
  exact Nat.le_of_mul_le_mul_left bound hn

#print axioms seedBound
#print axioms covariance
#print axioms countError
#print axioms eventError
#print axioms orBound
end SparseBatch
