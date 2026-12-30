import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic from the projection bound to the two different prices.
The variable W denotes the sum of one plus log pattern counts. -/
namespace DenseCounts
open Finset

/-- The total error in approximating the identity is at most *twice*
the sum of the missing diagonal entries. -/
theorem good (p q bad loss : ℝ) (pp : 0 < p) (qp : 0 ≤ q)
    (budget : loss ≤ 3/200 * p * q)
    (test : bad * (p/16) ≤ 2*loss) :
    bad ≤ q/2 := by
  apply le_of_mul_le_mul_left _ pp
  linarith only [budget, test, mul_nonneg pp.le qp]

theorem queryTrace (p h : ℝ) (hp : 4 ≤ p) (maxLoss : h ≤ 3/4 + p/256) :
    3*p/5 ≤ p - 2*h := by
  linarith

/-- The average of the number of pairs is used, with no condition
that a single tuple passes every residual test. -/
theorem eligible (t q m u : ℝ) (ht : 0 ≤ t) (hq : 0 ≤ q) (hu : u ≤ 1/64)
    (kept : (t/2 - 2*t*u)*q/4 - 2*t*q*u ≤ m) :
    t*q ≤ 16*m := by
  have x := mul_nonneg ht hq
  linarith only [x, kept, mul_le_mul_of_nonneg_left hu x]

/-- The maximizing column witnessing a hit can depend on the factor.
Pay from its contribution alone, then bound by the full diagonal. -/
theorem hits {L J : Type*} [Fintype L] [Fintype J] (S : Finset L)
    (cost : L → J → ℝ) (a : ℝ) (nn : ∀ i j, 0 ≤ cost i j)
    (pay : ∀ i ∈ S, ∃ j, a ≤ cost i j) :
    S.card * a ≤ ∑ j, ∑ i, cost i j := by
  calc
    _ = ∑ _i ∈ S, a := by simp
    _ ≤ ∑ i ∈ S, ∑ j, cost i j := by
      apply sum_le_sum
      intro i hi
      obtain ⟨j, hj⟩ := pay i hi
      exact hj.trans (single_le_sum (f := cost i) (fun k _ => nn i k) (mem_univ j))
    _ ≤ ∑ i, ∑ j, cost i j := sum_le_sum_of_subset_of_nonneg
      (subset_univ _) (fun i _ _ => sum_nonneg fun j _ => nn i j)
    _ = _ := sum_comm

theorem diagonal (p q t r K δ d γ J D : ℝ) (pc : 0 < p)
    (qc : 0 < q) (kc : 0 < K) (dc : 0 < δ) (rc : 0 < r)
    (threshold : 2^23*r*K^3*γ = q*δ^3)
    (paid : p*γ*J ≤ 2*t*q*d)
    (defD : p*δ^3*D = t*r*K^3*d) :
    J ≤ 2^24*D := by
  apply le_of_mul_le_mul_left _ (mul_pos (mul_pos pc qc) (pow_pos dc 3))
  calc
    _ = p * (2^23*r*K^3*γ) * J := by rw [threshold]; ring
    _ = 2^23*r*K^3 * (p*γ*J) := by ring
    _ ≤ 2^23*r*K^3 * (2*t*q*d) := mul_le_mul_of_nonneg_left paid
      (mul_pos (mul_pos (by norm_num) rc) (pow_pos kc 3)).le
    _ = p*q*δ^3 * (2^24*D) := by rw [show 2^23*r*K^3 * (2*t*q*d) =
          2^24*q*(t*r*K^3*d) by ring, ← defD]; ring

/-- C counts contributions before sharing over right labels.
U counts them once per factor and selector. -/
theorem common (p q t δ K m C U R : ℝ) (pp : 0 ≤ p) (kp : 0 ≤ K)
    (pairs : t*q ≤ R*m) (rp : 0 ≤ R)
    (perPair : p*m ≤ 1024*K*C) (reuse : δ^2*C ≤ 2^15*K^2*U) :
    δ^2*t*p*q ≤ R * 2^25 * K^3 * U := by
  calc
    _ = δ^2*p*(t*q) := by ring
    _ ≤ δ^2*p*(R*m) := mul_le_mul_of_nonneg_left pairs (mul_nonneg (sq_nonneg _) pp)
    _ = δ^2*R*(p*m) := by ring
    _ ≤ δ^2*R*(1024*K*C) :=
      mul_le_mul_of_nonneg_left perPair (mul_nonneg (sq_nonneg _) rp)
    _ = R*1024*K*(δ^2*C) := by ring
    _ ≤ R*1024*K*(2^15*K^2*U) := mul_le_mul_of_nonneg_left reuse
      (mul_nonneg (mul_nonneg rp (by norm_num)) kp)
    _ = _ := by ring

theorem supports (p q t δ K m C U W : ℝ) (pp : 0 ≤ p) (kp : 0 ≤ K)
    (pairs : t*q ≤ 4*m) (perPair : p*m ≤ 1024*K*C)
    (reuse : δ^2*C ≤ 2^15*K^2*U) (avoid : U ≤ 2*W) :
    δ^2*t*p*q ≤ 2^28 * K^3 * W := by
  apply (common p q t δ K m C U 4 pp kp pairs (by norm_num) perPair reuse).trans
  linarith only [mul_le_mul_of_nonneg_left avoid (pow_nonneg kp 3)]

theorem orders (p q t δ K m C U W J D : ℝ) (pp : 0 ≤ p) (kp : 0 ≤ K)
    (wp : 0 ≤ W) (pairs : t*q ≤ 16*m) (perPair : p*m ≤ 1024*K*C)
    (reuse : δ^2*C ≤ 2^15*K^2*U) (adaptive : U ≤ 16*W + 8*J)
    (paid : J ≤ 2^24*D) :
    δ^2*t*p*q ≤ 2^56 * K^3 * (W+D) := by
  apply (common p q t δ K m C U 16 pp kp pairs (by norm_num) perPair reuse).trans
  have h : U ≤ 2^27 * (W+D) := by linarith only [adaptive, paid, wp]
  linarith only [mul_le_mul_of_nonneg_left h (pow_nonneg kp 3)]

#print axioms good
#print axioms queryTrace
#print axioms eligible
#print axioms hits
#print axioms diagonal
#print axioms common
#print axioms supports
#print axioms orders

end DenseCounts
