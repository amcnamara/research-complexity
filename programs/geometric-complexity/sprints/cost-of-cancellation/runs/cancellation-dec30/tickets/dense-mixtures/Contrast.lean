import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith

namespace DenseMixtures

/-- Reverse decoding for (24). At exceptional positions the bits are
given. Elsewhere the two predictions must be closer than one diagonal
step. No bound on the off-diagonal entries is needed. -/
theorem reverseDecode {ι : Type*} [LinearOrder ι] (s bad : Finset ι)
    (C : ι → ι → ℝ) (x y : ι → ℝ) (a : ℝ) (ha : 0 < a)
    (hsep : ∀ i ∈ s, x i ≠ y i → 1 ≤ |x i - y i|)
    (hbad : ∀ i ∈ bad, x i = y i)
    (htri : ∀ i ∈ s, ∀ j ∈ s, j < i → C i j = 0)
    (hdiag : ∀ i ∈ s, i ∉ bad → a ≤ C i i)
    (hclose : ∀ i ∈ s, i ∉ bad →
      |(∑ j ∈ s, C i j * x j) - ∑ j ∈ s, C i j * y j| < a) :
    ∀ i ∈ s, x i = y i := by
  classical
  intro u hu
  by_contra hne
  let d := s.filter fun i => x i ≠ y i
  have hd : d.Nonempty := ⟨u, Finset.mem_filter.mpr ⟨hu, hne⟩⟩
  let i := d.max' hd
  have hi : i ∈ d := d.max'_mem hd
  obtain ⟨his, hdiff⟩ := Finset.mem_filter.mp hi
  have good : i ∉ bad := fun h => hdiff (hbad i h)
  have hoff : ∀ j ∈ s, j ≠ i → C i j * (x j - y j) = 0 := by
    intro j hj hji
    by_cases h : x j = y j
    · rw [h, sub_self, mul_zero]
    have hjd : j ∈ d := Finset.mem_filter.mpr ⟨hj, h⟩
    have step : j ≤ i := Finset.le_max' d j hjd
    rw [htri i his j hj (lt_of_le_of_ne step hji), zero_mul]
  have h := hclose i his good
  rw [← Finset.sum_sub_distrib] at h
  simp_rw [← mul_sub] at h
  rw [Finset.sum_eq_single_of_mem i his hoff, abs_mul] at h
  have diag := hdiag i his good
  rw [abs_of_pos (ha.trans_le diag)] at h
  exact (not_lt_of_ge (diag.trans (le_mul_of_one_le_right
    (ha.le.trans diag) (hsep i his hdiff)))) h

/-- Removing a common baseline preserves the query up to a signed
shift on unclipped columns. Its value at a clipped tie bounds that shift. -/
theorem strip {ι : Type*} (s : Finset ι) (f g t b : ι → ℝ) (x z : ℝ)
    (hf : ∀ i ∈ s, 0 ≤ f i) (hb : ∀ i ∈ s, b i ≤ g i)
    (hq : ∑ i ∈ s, f i * g i = x + z)
    (ht : ∑ i ∈ s, f i * t i = z) :
    (∑ i ∈ s, f i * max (g i - b i) 0) = x + (z - ∑ i ∈ s, f i * b i) ∧
    z - (∑ i ∈ s, f i * b i) ≤ ∑ i ∈ s, f i * max (t i - b i) 0 := by
  constructor
  · have h : (∑ i ∈ s, f i * max (g i - b i) 0) =
        ∑ i ∈ s, f i * (g i - b i) := by
      apply Finset.sum_congr rfl
      intro i hi
      rw [max_eq_left (sub_nonneg.mpr (hb i hi))]
    simp_rw [h, mul_sub, Finset.sum_sub_distrib, hq, add_sub_assoc]
  · rw [← ht, ← Finset.sum_sub_distrib]
    apply Finset.sum_le_sum
    intro i hi
    rw [← mul_sub]
    exact mul_le_mul_of_nonneg_left (le_max_left _ _) (hf i hi)

#print axioms reverseDecode
#print axioms strip

end DenseMixtures
