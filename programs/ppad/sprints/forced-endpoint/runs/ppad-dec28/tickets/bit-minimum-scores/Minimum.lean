import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MinimumScores
open Finset

/-- The common odd mask keeps moment mass when the parity test is small.
The entries of w already incorporate the probability weights. -/
theorem oddMass {ι : Type} (I : Finset ι) (w mask : ι → ℝ)
    {a err : ℝ} (hm : a + err ≤ ∑ i ∈ I, w i)
    (hp : |∑ i ∈ I, w i * (1 - 2 * mask i)| ≤ err) :
    a ≤ 2 * ∑ i ∈ I, w i * mask i := by
  have hs : ∑ i ∈ I, w i * (1 - 2 * mask i) =
      (∑ i ∈ I, w i) - 2 * ∑ i ∈ I, w i * mask i := by
    rw [mul_sum, ← sum_sub_distrib]
    exact sum_congr rfl fun i _ => by ring
  rw [hs] at hp
  linarith [(abs_le.mp hp).2]

/-- In a product of factors the dyadic scale in [1,2] gives the gain. -/
theorem oneScale {ι : Type} [DecidableEq ι] (I : Finset ι) (x : ι → ℝ)
    (a : ι) (ha : a ∈ I) (hx : ∀ i ∈ I, 0 ≤ x i)
    (hl : 1 ≤ x a) (hu : x a ≤ 2) :
    3 * (∏ i ∈ I, |1 - x i|) ≤ ∏ i ∈ I, (1 + x i) := by
  have h : 3 * |1 - x a| ≤ 1 + x a := by
    rw [abs_of_nonpos (by linarith : 1 - x a ≤ 0)]
    linarith
  have e : (∏ i ∈ I.erase a, |1 - x i|) ≤ ∏ i ∈ I.erase a, (1 + x i) := by
    apply prod_le_prod (fun i _ => abs_nonneg _)
    intro i hi
    have hm := hx i (mem_of_mem_erase hi)
    exact abs_le.mpr ⟨by linarith, by linarith⟩
  rw [← mul_prod_erase I (fun i => |1 - x i|) ha,
      ← mul_prod_erase I (fun i => 1 + x i) ha, ← mul_assoc]
  exact mul_le_mul h e (prod_nonneg fun i _ => abs_nonneg _) (by linarith)

/-- The contrast survives an additive exceptional term and both projection
errors. Variables p and q include the common positive normal density. -/
theorem stableContrast {good bad p q r err : ℝ}
    (hr : 0 ≤ r) (hr' : r ≤ 1) (he : 0 ≤ err) (hg : 0 < good)
    (hb : 0 ≤ bad) (hc : bad ≤ r * good + err)
    (hs : 4 * err ≤ r * good) (hp : |p - good| ≤ err) (hq : |q - bad| ≤ err) :
    0 < p ∧ |q| ≤ 2 * r * p := by
  have h₁ := (abs_le.mp hp).1
  have h₂ := (abs_le.mp hq).1
  have h₃ := (abs_le.mp hq).2
  have h₄ := mul_le_mul_of_nonneg_left h₁ hr
  have h₅ := mul_le_mul_of_nonneg_right hr' he
  have h₆ := mul_le_mul_of_nonneg_right hr' hg.le
  exact ⟨by linarith, abs_le.mpr ⟨by linarith, by linarith⟩⟩

/-- Squared form of the triangle-ratio estimate used per complex root.
Here z is the real displacement, b its imaginary part and u the offset. -/
theorem distanceRatio (z b u : ℝ) :
    let x := (z+u)^2+b^2
    let y := (z-u)^2+b^2
    (x-y)^2*(z^2+b^2+u^2)^2 ≤ (x+y)^2*4*(z^2+b^2)*u^2 := by
  dsimp
  have h := sq_nonneg (4*b*u*(z^2+b^2+u^2))
  linarith

/-- The local sign of the factor includes integer ties on the upper side. -/
theorem threshold (a b : ℤ) :
    0 < 1 + 2*a - 2*b ↔ b ≤ a := by
  constructor
  · intro h
    by_contra! h'
    have := Int.add_one_le_of_lt h'
    linarith
  · intro h
    linarith

/-- A prescribed size forces positivity. Elsewhere a nonzero integer
factor keeps its sign. -/
theorem sizeFilter (a f : ℤ) (ha : 0 ≤ a) (hz : f ≠ 0) :
    0 < 1 + 2*a*f ↔ a = 0 ∨ 0 < f := by
  rcases eq_or_lt_of_le ha with h|h
  · simp [← h]
  have h1 : 1 ≤ a := h
  rcases le_or_gt f 0 with hf|hf
  · /- A negative integer factor has absolute value at least one. -/
    have hm : 1 ≤ -f := by
      have := Int.add_one_le_of_lt (lt_of_le_of_ne hf hz)
      linarith
    have hn := mul_le_mul h1 hm (by decide : (0:ℤ) ≤ 1) ha
    constructor
    · intro hp
      exfalso
      linarith
    · rintro (he|hg) <;> linarith
  · have hm := mul_pos h hf
    exact iff_of_true (by linarith) (Or.inr hf)

theorem seam (p : ℤ) : 2*(3*p+2)-1 = 3*(1+2*p) := by ring

theorem bothCharges (p : ℤ) :
    (0 < 3*p+2 ∧ 1-(3*p+2) < 0) ∨ (3*p+2 < 0 ∧ 0 < 1-(3*p+2)) := by
  rcases le_or_gt 0 p with h|h
  · left
    constructor <;> linarith
  · have := Int.add_one_le_of_lt h
    right
    constructor <;> linarith

#print axioms oddMass
#print axioms oneScale
#print axioms stableContrast
#print axioms distanceRatio
#print axioms threshold
#print axioms sizeFilter
#print axioms seam
#print axioms bothCharges
end MinimumScores
