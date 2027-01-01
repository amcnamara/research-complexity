import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DirectTranslations

theorem pairDefect {m x : ℝ} (h : 0 ≤ m) :
    |x| + |m-x| - m = 2 * (max (-x) 0 + max (x-m) 0) := by
  rcases le_total x 0 with h' | h'
  · rw [abs_of_nonpos h', abs_of_nonneg (by linarith : 0 ≤ m-x),
      max_eq_left (by linarith : 0 ≤ -x), max_eq_right (by linarith : x-m ≤ 0)]
    ring
  rcases le_total x m with hm | hm
  · rw [abs_of_nonneg h', abs_of_nonneg (by linarith : 0 ≤ m-x),
      max_eq_right (by linarith : -x ≤ 0), max_eq_right (by linarith : x-m ≤ 0)]
    ring
  · rw [abs_of_nonneg h', abs_of_nonpos (by linarith : m-x ≤ 0),
      max_eq_right (by linarith : -x ≤ 0), max_eq_left (by linarith : 0 ≤ x-m)]
    ring

theorem twoAbs (u v : ℝ) : |u+v| + |u-v| = 2 * max |u| |v| := by
  rcases le_total |v| |u| with h | h
  · rw [max_eq_left h]
    rcases le_total 0 u with hu | hu
    · rw [abs_of_nonneg hu] at h ⊢
      obtain ⟨hl, hr⟩ := abs_le.mp h
      rw [abs_of_nonneg (by linarith : 0 ≤ u+v), abs_of_nonneg (by linarith : 0 ≤ u-v)]
      ring
    · rw [abs_of_nonpos hu] at h ⊢
      obtain ⟨hl, hr⟩ := abs_le.mp h
      rw [abs_of_nonpos (by linarith : u+v ≤ 0), abs_of_nonpos (by linarith : u-v ≤ 0)]
      ring
  · rw [max_eq_right h]
    rcases le_total 0 v with hv | hv
    · rw [abs_of_nonneg hv] at h ⊢
      obtain ⟨hl, hr⟩ := abs_le.mp h
      rw [abs_of_nonneg (by linarith : 0 ≤ u+v), abs_of_nonpos (by linarith : u-v ≤ 0)]
      ring
    · rw [abs_of_nonpos hv] at h ⊢
      obtain ⟨hl, hr⟩ := abs_le.mp h
      rw [abs_of_nonpos (by linarith : u+v ≤ 0), abs_of_nonneg (by linarith : 0 ≤ u-v)]
      ring

theorem singletonDefect (m p : ℝ) :
    2 * |p| + 2 * |m-p| - m - |2*p-m| = 2 * min |p| |m-p| + |m| - m := by
  have h := twoAbs p (m-p)
  rw [show p+(m-p)=m by ring, show p-(m-p)=2*p-m by ring] at h
  linarith [min_add_max |p| |m-p|]

theorem allPairs {r U V J L : ℝ} (hr : 3 ≤ r) (hj : 0 ≤ J) (hl : 0 ≤ L)
    (hu : U ≤ (r-1)*J + 2*L) (hv : V ≤ U + L) :
    U + V ≤ (2*r+3)*(L+J) := by
  nlinarith

theorem support {ι : Type*} [Fintype ι] (b w v : ι → ℝ) (D : ℝ)
    (h : ∀ i, |b i| ≤ 4) (hv : 0 ≤ ∑ i, v i*b i)
    (hd : (∑ i, |w i - v i|) ≤ D) : -(∑ i, w i*b i) ≤ 4*D := by
  have h' : ∑ i, (v i*b i - w i*b i) ≤ ∑ i, 4 * |w i - v i| := by
    refine Finset.sum_le_sum fun i _ => ?_
    rw [← sub_mul]
    apply (le_abs_self _).trans
    rw [abs_mul, abs_sub_comm, mul_comm (4:ℝ)]
    exact mul_le_mul_of_nonneg_left (h i) (abs_nonneg _)
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum] at h'
  linarith

#print axioms pairDefect
#print axioms twoAbs
#print axioms singletonDefect
#print axioms allPairs
#print axioms support
end DirectTranslations
