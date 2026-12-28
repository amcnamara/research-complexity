import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Ring

namespace Stages
open Finset

/-- The score index of row i has already been shifted by i*d.
All probabilities are scaled to integer masses. -/
theorem row_bounds (f : ℕ → ℕ → ℤ) (K W i t : ℕ) (g : ℤ)
    (row : ∀ r, Monotone (f r))
    (step : ∀ r < K, ∀ a ≤ W, f r a + g ≤ f (r+1) a)
    (hi : i ≤ K) (ht : t ≤ W) :
    f 0 0 + i*g ≤ f i t ∧ f i t ≤ f K W - ((K:ℤ)-i)*g := by
  have travel (x y a : ℕ) (ha : a ≤ W) (xy : x ≤ y) (hy : y ≤ K) :
      f x a + ((y:ℤ)-x)*g ≤ f y a := by
    induction y, xy using Nat.le_induction with
    | base => simp
    | succ y _ ih =>
      have s := step y (by omega) a ha
      have u := ih (by omega)
      rw [Nat.cast_succ, show ((y:ℤ)+1-x)*g = ((y:ℤ)-x)*g + g by ring]
      omega
  constructor
  · have h := travel 0 i 0 (Nat.zero_le W) (Nat.zero_le i) hi
    simp only [Nat.cast_zero, sub_zero] at h
    exact h.trans (row i (Nat.zero_le t))
  · exact le_sub_iff_add_le.mpr
      ((add_le_add_right (row i ht) _).trans (travel i K W le_rfl hi le_rfl))

/-- Horizontal motion only pays for the width left between the row bounds. -/
theorem motion (f : ℕ → ℤ) (L U : ℤ) (m d : ℕ)
    (h : ∀ t ≤ m+d, L ≤ f t ∧ f t ≤ U) :
    ∑ t ∈ range m, (f (t+d) - f t) ≤ d*(U-L) := by
  induction d with
  | zero => simp
  | succ d ih =>
    have h' := ih (fun t ht => h t (by omega))
    have diff : ∑ t ∈ range m, (f (t+d.succ) - f t) =
        (∑ t ∈ range m, (f (t+d) - f t)) + (f (m+d) - f d) := by
      have e (t : ℕ) : f (t+d.succ) - f t =
          f (t+d) - f t + (f (t+1+d) - f (t+d)) := by
        rw [show t+d.succ = t+1+d by omega]
        omega
      simp_rw [e]
      rw [sum_add_distrib, sum_range_sub (fun t => f (t+d))]
      simp
    have left := (h d (by omega)).1
    have right := (h (m+d) (by omega)).2
    rw [diff, Nat.cast_succ, add_mul, one_mul]
    omega

/-- Adjacent groups have exactly the same averaged exterior endpoint.
No factor equal to the number of groups multiplies the transcript range. -/
theorem pool (E H B : ℕ → ℤ) (G : ℕ) (A D : ℤ)
    (localBound : ∀ j < G, H j ≤ B j + A*(E (j+1)-E j-D)) :
    ∑ j ∈ range G, H j ≤
      (∑ j ∈ range G, B j) + A*(E G-E 0-G*D) := by
  calc
    _ ≤ ∑ j ∈ range G, (B j + A*(E (j+1)-E j-D)) :=
      sum_le_sum (fun j hj => localBound j (mem_range.mp hj))
    _ = _ := by
      rw [sum_add_distrib, ← mul_sum, sum_sub_distrib, sum_range_sub E, sum_const,
        card_range, nsmul_eq_mul]

/-- A masked count that goes up by one pays for a hit. Drops and stalls
are charged to the shortfall in its increment. -/
theorem charge (D F : ℕ → ℕ) (hit loss : ℕ → ℕ) (K b : ℕ)
    (paid : ∀ i < K, hit i + F (D i) ≤ F (D (i+1)) + loss i)
    (last : F (D K) + hit K ≤ b) :
    ∑ i ∈ range (K+1), hit i ≤ b + ∑ i ∈ range K, loss i := by
  have aux (k : ℕ) (hk : k ≤ K) :
      ∑ i ∈ range k, hit i ≤ F (D k) + ∑ i ∈ range k, loss i := by
    induction k with
    | zero => simp
    | succ k ih =>
      have a := paid k (by omega)
      have h := ih (by omega)
      rw [sum_range_succ, sum_range_succ]
      omega
  have h := aux K le_rfl
  rw [sum_range_succ]
  omega

#print axioms row_bounds
#print axioms motion
#print axioms pool
#print axioms charge
end Stages
