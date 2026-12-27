import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Cost of tabulating replies. Pad inactive stages with zero new bits.
N is log base two of the tile count. -/
namespace ChainCost
noncomputable section

theorem step (r l L t : ℝ) (hr : 0 ≤ r) (hl : 1 ≤ l) (hL : 1 ≤ L)
    (ht : t ≤ r + L*(112 + 2*r + 6*l)) :
    t+l ≤ (201*L)*(r+l) := by
  have pos : 0 ≤ L := le_trans zero_le_one hL
  linarith only [ht, hr, hl, mul_le_mul_of_nonneg_left hl pos,
    mul_le_mul_of_nonneg_right hL hr, mul_le_mul_of_nonneg_right hL (zero_le_one.trans hl)]

theorem tree (r : ℕ → ℝ) (l L : ℝ) (M : ℕ)
    (hr : ∀ i, 0 ≤ r i) (hz : r 0 = 0) (hl : 1 ≤ l) (hL : 1 ≤ L)
    (hs : ∀ i < M, r (i+1) ≤ r i + L*(112 + 2*r i + 6*l)) :
    r M + l ≤ (201*L)^M*l := by
  induction M with
  | zero => simp [hz]
  | succ m ih =>
    have recBound := ih (fun i hi => hs i (Nat.lt_succ_of_lt hi))
    refine (step _ _ _ _ (hr m) hl hL (hs m (Nat.lt_succ_self m))).trans ?_
    rw [pow_succ', mul_assoc (201*L) ((201*L)^m) l]
    exact mul_le_mul_of_nonneg_left recBound (by positivity)

def saving (L : ℝ) (M : ℕ) := 1 / (2*((201*L)^M+2))

theorem rangeSaving (L : ℝ) (M : ℕ) (hL : 1 ≤ L) :
    0 < saving L M ∧ saving L M ≤ 1/4 := by
  have hp : 0 ≤ (201*L)^M := by positivity
  unfold saving
  constructor
  · positivity
  · rw [div_le_div_iff₀ (by positivity) (by norm_num)]
    linarith

theorem table (r : ℕ → ℝ) (N l L : ℝ) (M : ℕ)
    (hr : ∀ i, 0 ≤ r i) (hz : r 0 = 0) (hl : 1 ≤ l) (hL : 1 ≤ L)
    (hs : ∀ i < M, r (i+1) ≤ r i + L*(112 + 2*r i + 6*l))
    (scale : l = N * saving L M) :
    let n := (2:ℝ)^N
    let h := n ^ saving L M
    let count := (2:ℝ)^(r M)
    let ρ := count⁻¹ * (h^2)⁻¹
    count * h^2 ≤ n ^ ((1:ℝ)/2) ∧ count * (ρ*n) = (h^2)⁻¹*n := by
  have h2 : 0 < (2:ℝ) := by norm_num
  have hN : l * (2*((201*L)^M+2)) = N := by
    rw [scale, saving, mul_assoc, one_div, inv_mul_cancel₀ (by positivity), mul_one]
  have hb : r M + (l+l) ≤ N * (1/2) := by
    linarith only [tree r l L M hr hz hl hL hs, hN, hl]
  dsimp only
  constructor
  · rw [← Real.rpow_mul h2.le, ← Real.rpow_mul h2.le, ← scale, sq,
        ← Real.rpow_add h2, ← Real.rpow_add h2]
    exact Real.rpow_le_rpow_of_exponent_le (by norm_num) hb
  · rw [← mul_assoc, ← mul_assoc, mul_inv_cancel₀ (by positivity), one_mul]

#print axioms step
#print axioms tree
#print axioms rangeSaving
#print axioms table
end
end ChainCost
