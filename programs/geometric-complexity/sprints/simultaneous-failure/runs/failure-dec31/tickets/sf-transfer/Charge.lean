import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedCharge

/-- An earlier row and a later column have zero total slack. A single
    physical product of the Q lift cannot pay inside both blocks. -/
theorem disjoint (u v x y h s : ℝ)
    (hu : 0 ≤ u) (hy : 0 ≤ y)
    (pos1 : 0 < u * x) (pos2 : 0 < v * y)
    (hh : 0 ≤ h) (dom : u * y ≤ s) (cross : h + s = 0) : False := by
  have up : 0 < u := lt_of_le_of_ne hu (by
    intro e
    rw [← e, zero_mul] at pos1
    exact lt_irrefl _ pos1)
  have yp : 0 < y := lt_of_le_of_ne hy (by
    intro e
    rw [← e, mul_zero] at pos2
    exact lt_irrefl _ pos2)
  linarith [mul_pos up yp]

/-- The intersection probability used in the densest subspace argument. -/
theorem heavy (N δ prob B : ℝ)
    (hd : 0 < δ) (hb : B * δ = 8)
    (hp : B ≤ 4 * N * prob) : 1 < N * δ * prob := by
  have h := mul_le_mul_of_nonneg_right hp hd.le
  nlinarith

/-- A separated pair cannot be comparable at two different columns. -/
theorem uniquePair (a b c d H q : ℝ)
    (ha : 0 < a) (hd : 0 < d) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (h1 : b ≤ H * a) (h2 : c ≤ H * d)
    (hq : H ^ 2 < q) (hsep : q * (a * d) ≤ b * c) : False := by
  have bound := mul_le_mul h1 h2 hc (le_trans hb h1)
  have k := mul_lt_mul_of_pos_right hq (mul_pos ha hd)
  linarith

/-- After cancellation of coefficient magnitudes, square roots compare
    the two product scales. g and h are the geometric means. -/
theorem leakage (g h M N H Q : ℝ)
    (hg : 0 ≤ g) (hh : 0 ≤ h) (hM : 0 ≤ M) (hN : 0 ≤ N)
    (hH : 0 ≤ H) (hQ : 0 ≤ Q)
    (big : M ^ 2 ≤ H * g ^ 2)
    (small : Q ^ 2 * h ^ 2 ≤ H * N ^ 2) :
    Q * M * h ≤ H * N * g := by
  have sq : (Q * M * h) ^ 2 ≤ (H * N * g) ^ 2 := by
    calc
      _ = M ^ 2 * (Q ^ 2 * h ^ 2) := by ring
      _ ≤ (H * g ^ 2) * (H * N ^ 2) :=
        mul_le_mul big small (mul_nonneg (sq_nonneg _) (sq_nonneg _))
          (mul_nonneg hH (sq_nonneg _))
      _ = _ := by ring
  have p := mul_nonneg (mul_nonneg hH hN) hg
  have t := mul_nonneg (mul_nonneg hQ hM) hh
  by_contra! bad
  nlinarith [mul_pos (sub_pos.mpr bad) (show 0 < Q * M * h + H * N * g by linarith)]

/-- Entrywise error can have either sign even on a negatively charged cell. -/
theorem signedLoss (u w l a t : ℝ)
    (err : |u - l * a| ≤ t * a) :
    l * (w * a) - t * (|w| * a) ≤ w * u := by
  have h := mul_le_mul_of_nonneg_left err (abs_nonneg w)
  rw [← abs_mul] at h
  linarith [(abs_le.mp h).1]

/-- A signed objective of positive density forces a violation when an
    averaged test has sufficiently small entrywise error. -/
theorem violation (c δ L value mass G expected : ℝ)
    (hc : 0 < c) (hd : 0 < δ) (hvalue : δ * L ≤ value)
    (hmass : mass ≤ 2 * L) (threshold : 2 * G < c * δ * L)
    (gpos : 0 < G)
    (avg : c * value - (c * δ / 8) * mass ≤ expected) :
    G < expected := by
  linarith [mul_le_mul_of_nonneg_left hvalue hc.le,
    mul_le_mul_of_nonneg_left hmass (mul_pos hc hd).le]

#print axioms disjoint
#print axioms heavy
#print axioms uniquePair
#print axioms leakage
#print axioms signedLoss
#print axioms violation
end MixedCharge
