import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace Opposite

variable {I : Type*}

/-- Capping each summand is exact below the cap and an upper bound above it. -/
theorem positive (s : Finset I) (v : I → ℝ) (hv : ∀ i, 0 ≤ v i)
    (t : ℝ) (ht : 0 ≤ t) :
    min (∑ i ∈ s, v i) t ≤ ∑ i ∈ s, min (v i) t ∧
    ((∑ i ∈ s, v i) ≤ t → ∑ i ∈ s, min (v i) t = ∑ i ∈ s, v i) := by
  classical
  by_cases all : ∀ i ∈ s, v i ≤ t
  · have h : ∑ i ∈ s, min (v i) t = ∑ i ∈ s, v i :=
      Finset.sum_congr rfl (fun i hi => min_eq_left (all i hi))
    rw [h]
    exact ⟨min_le_left _ _, fun _ => rfl⟩
  push_neg at all
  obtain ⟨i, hi, big⟩ := all
  have hi1 : min (v i) t ≤ ∑ j ∈ s, min (v j) t :=
    Finset.single_le_sum (f := fun j => min (v j) t) (fun j _ => le_min (hv j) ht) hi
  rw [min_eq_right big.le] at hi1
  have hi2 : v i ≤ ∑ j ∈ s, v j := Finset.single_le_sum (f := v) (fun j _ => hv j) hi
  exact ⟨(min_le_right _ _).trans hi1, fun h => False.elim ((not_le_of_gt big) (hi2.trans h))⟩

noncomputable def cap (s : Finset I) (v : I → ℝ) (t : ℝ) :=
  min 0 t + ∑ i ∈ s, min (v i) (max 0 t)

theorem side (s : Finset I) (v : I → ℝ) (hv : ∀ i, 0 ≤ v i) (t : ℝ) :
    min (∑ i ∈ s, v i) t ≤ cap s v t ∧
    ((∑ i ∈ s, v i) ≤ t → cap s v t = ∑ i ∈ s, v i) ∧
    (t ≤ 0 → cap s v t = t) := by
  have total : 0 ≤ ∑ i ∈ s, v i := Finset.sum_nonneg (fun i _ => hv i)
  by_cases hn : t ≤ 0
  · have eq : cap s v t = t := by
      simp [cap, min_eq_right hn, max_eq_left hn, min_eq_right (hv _)]
    rw [eq]
    exact ⟨min_le_right _ _, fun h => le_antisymm (hn.trans total) h, fun _ => rfl⟩
  have ht := le_of_not_ge hn
  unfold cap
  rw [min_eq_left ht, max_eq_right ht, zero_add]
  exact ⟨(positive s v hv t ht).1, (positive s v hv t ht).2, fun h => False.elim (hn h)⟩

/-- The two arrays are the selected and complementary penalties.
The parent compares the two affine majorants with the SAME payload. -/
theorem both (s : Finset I) (v w : I → ℝ) (hv : ∀ i, 0 ≤ v i) (hw : ∀ i, 0 ≤ w i)
    (P z t : ℝ) (hs : ∑ i ∈ s, v i = z) (hc : ∑ i ∈ s, w i = P-z) :
    min (cap s v t) (t+z-P + cap s w (P-t)) = min z t := by
  have a := side s v hv t
  have b := side s w hw (P-t)
  rw [hs] at a
  rw [hc] at b
  rcases le_total z t with h | h
  · rw [min_eq_left h, a.2.1 h]
    have h' := b.1
    rw [min_eq_right (by linarith : P-t ≤ P-z)] at h'
    exact min_eq_left (by linarith)
  · rw [min_eq_right h, b.2.1 (by linarith)]
    have h' := a.1
    rw [min_eq_right h] at h'
    rw [show t+z-P+(P-z) = t by linarith, min_eq_right h']

end Opposite

#print axioms Opposite.positive
#print axioms Opposite.side
#print axioms Opposite.both
