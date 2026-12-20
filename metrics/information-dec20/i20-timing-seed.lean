import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace ErasureSeed

/-- Forward tightness and reveal support order the two false-positive rates. -/
theorem ordered (ρ p z t d : ℝ) (hρ : 0 < ρ) (hρ' : ρ < 1)
    (hp : t ≤ p) (cap : ρ*p+(1-ρ)*z ≤ ρ*t+(1-ρ)*d) :
    z ≤ d := by
  by_contra! h
  nlinarith [mul_pos (sub_pos.mpr hρ') (sub_pos.mpr h),
    mul_le_mul_of_nonneg_left hp hρ.le]

/-- A better predictor can be degraded by a public lottery of copying,
constant one and constant zero. -/
theorem degrade (p z t d : ℝ) (hz : 0 ≤ z) (hp : p ≤ 1)
    (h1 : z ≤ d) (h2 : d < t) (h3 : t ≤ p) :
    ∃ l b : ℝ, 0 < l ∧ l ≤ 1 ∧ 0 ≤ b ∧ b+l ≤ 1 ∧
      t = b+l*p ∧ d = b+l*z := by
  let l := (t-d)/(p-z)
  have gap : 0 < p-z := by linarith
  have hl : 0 < l := div_pos (by linarith) gap
  have hu : l ≤ 1 := (div_le_one gap).mpr (by linarith)
  have he : l*(p-z) = t-d := div_mul_cancel₀ _ gap.ne'
  refine ⟨l, d-l*z, hl, hu, ?_, ?_, ?_, ?_⟩
  · nlinarith [mul_le_mul_of_nonneg_right hu hz]
  · nlinarith [mul_le_mul_of_nonneg_right hu (sub_nonneg.mpr hp)]
  · linarith
  · ring

/-- The reverse cap forces the lottery to copy with probability one. -/
theorem rigid (p z t d l b r R : ℝ) (hl : 0 < l) (hu : l ≤ 1)
    (hb : 0 ≤ b) (hs : b+l ≤ 1) (hp : t = b+l*p) (hz : d = b+l*z)
    (hr : 0 < r) (cap : R ≤ r) (dp : r ≤ l*R) :
    p = t ∧ z = d := by
  have he : l = 1 := by
    nlinarith [mul_le_mul_of_nonneg_left cap hl.le]
  have hb0 : b = 0 := by linarith
  rw [he, hb0] at hp hz
  constructor <;> linarith

/-- After charging both input informations, only seed and slack can
pay for the report entropy. All quantities are total block bits. -/
theorem account (seed f r path conditionalEntropy ifwd irev flags e1 e2 e3 : ℝ)
    (wire : path ≤ seed+f+r)
    (chain : path = conditionalEntropy+ifwd+irev)
    (forward : f-e1 ≤ ifwd) (reverse : r-e2 ≤ irev)
    (predict : flags ≤ conditionalEntropy+e3) :
    flags ≤ seed+e1+e2+e3 := by linarith

#print axioms ordered
#print axioms degrade
#print axioms rigid
#print axioms account
end ErasureSeed
