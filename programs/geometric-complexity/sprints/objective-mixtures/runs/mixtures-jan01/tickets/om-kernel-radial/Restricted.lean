import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace RestrictedRadial

-- In a missed trace reserve the whole outside part for block one.
theorem split (blocks m u : ℕ)
    (minimal : blocks ≤ 1 ∨ (blocks-1)*u < m) :
    blocks*u ≤ u + (if u < m then m else 0) := by
  rcases minimal with h|h
  · have h' := Nat.mul_le_mul_right u h
    simp at h'
    split <;> omega
  · by_cases hb : blocks ≤ 1
    · have h' := Nat.mul_le_mul_right u hb
      simp at h'
      split <;> omega
    have hi : (blocks-1)*u + u = blocks*u := by
      rw [← Nat.succ_mul, show (blocks-1).succ = blocks by omega]
    have hj : 1*u ≤ (blocks-1)*u := Nat.mul_le_mul_right u (by omega)
    simp at hj
    rw [if_pos (by omega : u < m)]
    omega

theorem failure (u miss third heavy cost available : ℝ)
    (hu : 0 < u) (used : u*cost ≤ u*miss + heavy)
    (haveMass : miss+third ≤ available) (fail : available < cost) :
    u*third < heavy := by
  nlinarith [mul_lt_mul_of_pos_left (haveMass.trans_lt fail) hu]

-- a = first scale, z = centered singleton value divided by a,
-- t = centered first digit divided by its denominator.
theorem reading (a ρ z t δ : ℝ) (hρ : 0 ≤ ρ) (hρ' : ρ ≤ 1)
    (hδ : 0 < δ) (hdown : ρ ≤ a) (ha : a-ρ ≤ δ)
    (hz : -8 ≤ z ∧ z ≤ 8) (ht : -δ ≤ t-z ∧ t-z ≤ δ) :
    -9*δ ≤ (1/3 + ρ*t)-(1/3+a*z) ∧
    (1/3 + ρ*t)-(1/3+a*z) ≤ 9*δ := by
  have hl := mul_le_mul_of_nonneg_left ht.1 hρ
  have hr := mul_le_mul_of_nonneg_left ht.2 hρ
  have hlo := mul_le_mul_of_nonneg_left hz.1 (sub_nonneg.mpr hdown)
  have hhi := mul_le_mul_of_nonneg_left hz.2 (sub_nonneg.mpr hdown)
  constructor <;> nlinarith [mul_le_mul_of_nonneg_right hρ' hδ.le]

theorem flags (p approxP c : ℝ) (hc : 0 < c)
    (err : -c/8 ≤ approxP-p ∧ approxP-p ≤ c/8) :
    (3*c/4 ≤ approxP → c/2 ≤ p) ∧ (approxP < 3*c/4 → p < c) := by
  constructor <;> intro <;> linarith

theorem loss (count c M high rest direct smaller size : ℝ)
    (hm : 0 ≤ M) (hh : high ≥ count*(M*c/2))
    (enough : count*c ≥ 4) (hr : 0 ≤ rest) (hs : 2 < size)
    (prev : 0 ≤ smaller)
    (deletion : smaller = (size-2)*direct + 2*M - (high+rest)) :
    0 ≤ direct := by
  have left : 2*M ≤ high := by
    nlinarith [mul_le_mul_of_nonneg_right enough hm]
  by_contra! hn
  nlinarith [mul_neg_of_pos_of_neg (sub_pos.mpr hs) hn]

#print axioms split
#print axioms failure
#print axioms reading
#print axioms flags
#print axioms loss
end RestrictedRadial
