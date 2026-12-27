import CircularMenu

/-! Effect of a binary symmetric hint observed before the second batch. -/
namespace EarlyParity
noncomputable section
open Finset CircularMenu

def mix (e w : ℝ) := (1-e)*w + e*(1-w)
def factor (e w : ℝ) := risk w + e/(1-e)*(1-risk w)

/-- Likelihood of the observed hint if its preferred true parity has mass a. -/
theorem likelihood (e a : ℝ) (he : 0 ≤ e) (half : 2*e ≤ 1)
    (ha : a ∈ Set.Icc (0:ℝ) 1) : mix e a ∈ Set.Icc (0:ℝ) (1-e) := by
  have lo := ha.1
  have hi := ha.2
  unfold mix
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.mpr half) lo]
  · nlinarith [mul_nonneg (sub_nonneg.mpr half) (sub_nonneg.mpr hi)]

theorem mixedRisk (e w : ℝ) (half : 2*e ≤ 1) :
    risk (mix e w) = e + (1-2*e)*risk w := by
  unfold mix risk
  rcases le_total w (1-w) with a|a
  · have u := mul_le_mul_of_nonneg_left a (sub_nonneg.mpr half)
    rw [min_eq_left a, min_eq_left (by linarith)]
    ring
  · have u := mul_le_mul_of_nonneg_left a (sub_nonneg.mpr half)
    rw [min_eq_right a, min_eq_right (by linarith)]
    ring

theorem scaled (e w : ℝ) (half : 2*e ≤ 1) :
    factor e w * (1-e) = risk (mix e w) := by
  have ne : 1-e ≠ 0 := by linarith
  rw [mixedRisk e w half]
  unfold factor
  rw [add_mul, mul_right_comm (e / (1-e)), div_mul_cancel₀ _ ne]
  ring

theorem bounds (e w : ℝ) (he : 0 ≤ e) (half : 2*e ≤ 1)
    (hw : w ∈ Set.Icc (0:ℝ) 1) :
    max (risk w) (e/(1-e)) ≤ factor e w := by
  have h : 0 < 1-e := by linarith
  have hr : 0 ≤ risk w := le_min hw.1 (sub_nonneg.mpr hw.2)
  have hu : risk w ≤ 1 := (min_le_left _ _).trans hw.2
  have hq : e/(1-e) ≤ 1 := (div_le_iff₀ h).mpr (by linarith)
  unfold factor
  apply max_le
  · exact le_add_of_nonneg_right (mul_nonneg (div_nonneg he h.le) (sub_nonneg.mpr hu))
  · nlinarith [mul_nonneg (sub_nonneg.mpr hq) hr]

/-- Conditional risk lower bound (10). The weights a index second records
under the auxiliary product law. The outside first parity has mass w on
agreement with the hint. z normalizes the actual first record. -/
theorem afterChoice {ι : Type*} (s : Finset ι) (a p q : ι → ℝ)
    (e w z : ℝ) (he : 0 ≤ e) (half : 2*e ≤ 1)
    (hw : w ∈ Set.Icc (0:ℝ) 1) (hz : 0 < z) (h1 : z ≤ 1-e)
    (ha : ∀ i ∈ s, 0 ≤ a i)
    (hp : ∀ i ∈ s, p i ∈ Set.Icc (0:ℝ) 1)
    (hq : ∀ i ∈ s, q i ∈ Set.Icc (0:ℝ) 1) :
    factor e w * (∑ i ∈ s, a i * min (risk (p i)) (risk (q i))) ≤
      (∑ i ∈ s, a i * mass (mix e w) (p i) (q i)) / z := by
  have hl := likelihood e w he half hw
  have hm : mix e w ∈ Set.Icc (0:ℝ) 1 :=
    ⟨hl.1, le_trans hl.2 (by linarith)⟩
  have hbound := integrated s a p q (mix e w) 1 hm zero_lt_one le_rfl ha hp hq
  rw [div_one] at hbound
  have pos : ∀ u ∈ Set.Icc (0:ℝ) 1, 0 ≤ risk u :=
    fun _ h => le_min h.1 (sub_nonneg.mpr h.2)
  have hf : 0 ≤ factor e w := le_trans
    (le_max_of_le_left (pos _ hw)) (bounds e w he half hw)
  have hs : 0 ≤ ∑ i ∈ s, a i * min (risk (p i)) (risk (q i)) :=
    sum_nonneg fun i hi => mul_nonneg (ha i hi)
      (le_min (pos _ (hp i hi)) (pos _ (hq i hi)))
  apply (le_div_iff₀ hz).mpr
  refine le_trans (mul_le_mul_of_nonneg_left h1 (mul_nonneg hf hs)) ?_
  rw [mul_right_comm, scaled _ _ half]
  exact hbound

end
#print axioms likelihood
#print axioms mixedRisk
#print axioms scaled
#print axioms bounds
#print axioms afterChoice
end EarlyParity
