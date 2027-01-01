import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace MixturePatches

def tent (x : ℝ) := 2 * min x (1 - x)

/-- Every binary interval has a rising or falling inverse branch. -/
theorem half (x : ℝ) (hx : x ≤ 1) :
    tent (x / 2) = x ∧ tent (1 - x / 2) = x := by
  unfold tent
  constructor
  · rw [min_eq_left (by linarith)]
    ring
  · rw [min_eq_right (by linarith)]
    ring

/-- Local decoding stability on the open central half. -/
theorem threshold {v p : ℝ} (hv : v ≤ p - 1/4 ∨ p ≤ v) :
    min 1 (max 0 (4 * (v - p) + 1)) = if v < p then 0 else 1 := by
  rcases hv with h|h
  · rw [if_pos (by linarith : v < p), max_eq_left (by linarith), min_eq_right (by norm_num)]
  · rw [if_neg (not_lt.mpr h), max_eq_right (by linarith), min_eq_left (by linarith)]

/-- Residual mass can be much smaller than the distance between grid counts. -/
theorem countWindow {a b c N : ℝ} (hc : 0 ≤ c) (hc' : c ≤ N)
    (ha : 0 ≤ a) (ha' : N*a ≤ 1/8) (hb : 0 ≤ b) (hb' : b ≤ 1) :
    |((1-a)*c + a*(N*b)) - c| ≤ 1/8 := by
  rw [abs_le]
  have hN : 0 ≤ N := hc.trans hc'
  have lo := mul_nonneg hN hb
  have hi : N*b ≤ N := by nlinarith
  constructor
  · nlinarith [mul_nonneg ha (sub_nonneg.mpr (show c - N ≤ N*b by linarith))]
  · nlinarith [mul_nonneg ha (sub_nonneg.mpr (show N*b-c ≤ N by linarith))]

/-- On an unchanged support the relative variation is bounded on every atom. -/
theorem relative {a p q N : ℝ} (ha : 0 ≤ a) (hp : 0 ≤ p)
    (hq : 0 ≤ q) (minMass : 1 ≤ N*p) (hp' : p ≤ 1) (hq' : q ≤ 1) :
    |(1-a)*p+a*q-p| ≤ (N*a)*p := by
  have h := mul_le_mul_of_nonneg_left minMass ha
  rw [abs_le]
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left (show p-q ≤ 1 by linarith) ha]
  · nlinarith [mul_le_mul_of_nonneg_left (show q-p ≤ 1 by linarith) ha]

/-- One exact one-bit product in a lift. -/
theorem productBit {x b z M : ℝ} (bit : b = 0 ∨ b = 1) (lo : 0 ≤ z)
    (hi : z ≤ x) (lo' : x-M*(1-b) ≤ z) (hi' : z ≤ M*b) :
    z = b*x := by
  rcases bit with h|h <;> subst b <;> linarith

/-- Rank-one evaluation including the diagonal at a binary coordinate. -/
theorem appendSquare (t u v : ℝ) (bit : v = 0 ∨ v = 1) :
    (t + u*v)^2 = t^2 + 2*t*u*v + u^2*v := by
  rcases bit with h|h <;> subst v <;> ring

#print axioms half
#print axioms threshold
#print axioms countWindow
#print axioms relative
#print axioms productBit
#print axioms appendSquare
end MixturePatches
