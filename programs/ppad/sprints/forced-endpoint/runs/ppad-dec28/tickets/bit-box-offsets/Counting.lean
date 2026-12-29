import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Likelihood and coverage bounds for a collection of adaptive trees.
All probability masses are rescaled by common denominators. -/

namespace OffsetCount
open Finset

private theorem expand (K d j : ℕ) :
    (K+d)^j*K ≤ K^j*K + j*d*(K+d)^j := by
  induction j with
  | zero => simp
  | succ j ih =>
    have h : K^(j+1) ≤ (K+d)^(j+1) :=
      Nat.pow_le_pow_left (Nat.le_add_right K d) _
    calc
      _ = ((K+d)^j*K)*(K+d) := by ring
      _ ≤ (K^j*K + j*d*(K+d)^j)*(K+d) := Nat.mul_le_mul_right _ ih
      _ = K^(j+1)*K + j*d*(K+d)^(j+1) + d*K^(j+1) := by ring
      _ ≤ K^(j+1)*K + j*d*(K+d)^(j+1) + d*(K+d)^(j+1) :=
        Nat.add_le_add_left (Nat.mul_le_mul_left d h) _
      _ = _ := by ring

/-- Only j touched dual heights are counted, regardless of the area. -/
theorem ratio (K d j : ℕ) (pos : 0 < K) (room : 2*j*d ≤ K) :
    (K+d)^j ≤ 2*K^j := by
  have h := Nat.mul_le_mul_right ((K+d)^j) room
  have hi : 2*((K+d)^j*K) ≤ 2*(K^j*K) + K*(K+d)^j := calc
    _ ≤ 2*(K^j*K + j*d*(K+d)^j) := Nat.mul_le_mul_left 2 (expand K d j)
    _ = 2*(K^j*K) + (2*j*d)*(K+d)^j := by ring
    _ ≤ _ := Nat.add_le_add_left h _
  rw [Nat.mul_comm K ((K+d)^j)] at hi
  apply Nat.le_of_mul_le_mul_right _ pos
  rw [Nat.mul_assoc 2]
  omega

theorem touched (K Q j : ℕ) (pos : 0 < K) (width : 32*Q^2 ≤ K) (small : j ≤ 2*Q) :
    (K+8*Q)^j ≤ 2*K^j := by
  apply ratio K (8*Q) j pos
  calc
    _ ≤ 2*(2*Q)*(8*Q) := Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ small)
    _ = 32*Q^2 := by ring
    _ ≤ _ := width

/-- For a fixed prefix, at least half of the reference positions work. -/
theorem average {Z : Type} (all good : Finset Z) (sub : good ⊆ all)
    (lots : all.card ≤ 2*good.card) (p : ℕ) (ref : Z → ℕ)
    (compare : ∀ z ∈ good, p ≤ 2*ref z) :
    all.card*p ≤ 4*∑ z ∈ all, ref z := by
  have h : good.card*p ≤ 2 * ∑ z ∈ good, ref z := calc
    _ = ∑ _z ∈ good, p := by simp
    _ ≤ ∑ z ∈ good, 2*ref z := sum_le_sum compare
    _ = _ := (mul_sum ..).symm
  have s : ∑ z ∈ good, ref z ≤ ∑ z ∈ all, ref z :=
    sum_le_sum_of_subset sub
  calc
    _ ≤ 2*good.card*p := Nat.mul_le_mul_right p lots
    _ = 2*(good.card*p) := by ring
    _ ≤ _ := by omega

/-- A reference trace hits at most H hidden positions. Each source must
accept some word. The two families need not have identical traces. -/
theorem cover {Z W T : Type} (sites : Finset Z) (words : Finset W) (traces : Finset T)
    (accept : Z → W → ℕ) (hits : Z → W → T → ℕ)
    (weight : W → T → ℕ) (M H : ℕ) (pos : 0 < M)
    (complete : ∀ z ∈ sites, M ≤ ∑ w ∈ words, accept z w)
    (dom : ∀ z ∈ sites, ∀ w ∈ words, accept z w ≤ 4*∑ t ∈ traces, hits z w t)
    (cap : ∀ w ∈ words, ∀ t ∈ traces, ∑ z ∈ sites, hits z w t ≤ H*weight w t)
    (norm : ∀ w ∈ words, ∑ t ∈ traces, weight w t = M) :
    sites.card ≤ 4*words.card*H := by
  have hw (w : W) (h : w ∈ words) : ∑ z ∈ sites, accept z w ≤ 4*(H*M) := calc
    _ ≤ ∑ z ∈ sites, 4 * ∑ t ∈ traces, hits z w t :=
      sum_le_sum fun z hz => dom z hz w h
    _ = 4 * ∑ t ∈ traces, ∑ z ∈ sites, hits z w t := by rw [← mul_sum, sum_comm]
    _ ≤ 4 * ∑ t ∈ traces, H * weight w t := Nat.mul_le_mul_left _ (sum_le_sum (cap w h))
    _ = _ := by rw [← mul_sum, norm w h]
  apply Nat.le_of_mul_le_mul_right _ pos
  calc
    _ = ∑ _z ∈ sites, M := by simp
    _ ≤ ∑ z ∈ sites, ∑ w ∈ words, accept z w := sum_le_sum complete
    _ = ∑ w ∈ words, ∑ z ∈ sites, accept z w := sum_comm
    _ ≤ ∑ _w ∈ words, 4*(H*M) := sum_le_sum hw
    _ = _ := by simp; ring

#print axioms ratio
#print axioms touched
#print axioms average
#print axioms cover
end OffsetCount
