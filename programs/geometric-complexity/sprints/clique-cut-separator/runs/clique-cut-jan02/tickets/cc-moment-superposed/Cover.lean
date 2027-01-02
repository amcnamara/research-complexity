import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Covered
open Finset

-- A cylinder, a sublaw, or the whole law. No normalization or independence.
theorem second (s : Finset ℕ) (w x : ℕ → ℝ) (M H Z : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ w i) (hm : ∑ i ∈ s, w i = M)
    (hh : ∑ i ∈ s, w i * x i = H)
    (hz : ∑ i ∈ s, w i * (x i * (x i - 1)) = 2*Z) :
    H^2 ≤ M*(H+2*Z) := by
  have h : 0 ≤ M := hm ▸ sum_nonneg hp
  rcases h.eq_or_lt with e | g
  · have he := (sum_eq_zero_iff_of_nonneg hp).mp (hm.trans e.symm)
    have h0 : H = 0 :=
      hh.symm.trans (sum_eq_zero fun i hi => by rw [he i hi, zero_mul])
    simp [← e, h0]
  have b : 0 ≤ ∑ i ∈ s, w i * (M*x i-H)^2 :=
    sum_nonneg fun i hi => mul_nonneg (hp i hi) (sq_nonneg _)
  have f (i : ℕ) : w i * (M*x i-H)^2 =
      w i * (x i*(x i-1))*M^2 + w i*x i*(M^2-2*M*H) + w i*H^2 := by ring
  simp_rw [f] at b
  rw [sum_add_distrib, sum_add_distrib, ← sum_mul, ← sum_mul, ← sum_mul,
    hz, hh, hm] at b
  apply le_of_mul_le_mul_left _ g
  linarith only [b]

-- On X, let Y count weighted incidences conditional on the anchor event.
theorem pay (M H Y Z a : ℝ) (hm : 0 < M) (hy : 0 ≤ Y)
    (h2 : Y^2 ≤ M*(Y+2*Z)) (large : (2*a+1)*M ≤ Y) (hh : H ≤ a*Y) :
    H ≤ Z := by
  apply le_of_mul_le_mul_left _ hm
  linarith only [mul_le_mul_of_nonneg_right large hy,
    mul_le_mul_of_nonneg_left hh hm.le, h2]

-- A pairwise low-intersection family with singleton floor 1/b.
-- n/b ≤ H and twice the sum of pair probabilities is at most (n/b)^2/2.
theorem few (x H Z : ℝ) (hx : 0 ≤ x) (h : x ≤ H)
    (small : 4*Z ≤ x^2) (hs : H^2 ≤ H+2*Z) : x ≤ 2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ H+x by linarith)]

-- Two cuts split into an old part, a removed set and cross edges.
theorem drop (base H Z cross : ℝ) (h : H ≤ Z) (hc : 0 ≤ cross)
    (bad : base - H + Z + cross < 0) : base < 0 := by linarith

-- Small, signed row contamination. The comparison can use an unknown
-- threshold in the proof because every strict ordering is proposed.
theorem threshold (u v e q : ℝ) (eq : 0 < q) (he : -q < e ∧ e < q)
    (hv : v = u+e) (hu : u = 0 ∨ 2*q ≤ u) : (q < v ↔ 0 < u) := by
  rcases hu with h | h <;> constructor <;> intro <;> linarith

#print axioms second
#print axioms pay
#print axioms few
#print axioms drop
#print axioms threshold
end Covered
