import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureCorners
open Finset

/-- When the second cube comes within c of the support, each individual
absolute coordinate x is more than 1/2. L is the sum and w is the maximum. -/
theorem outer_near (h w L x M H c : ℝ)
    (hm : 8*h ≤ M) (hh : 1 ≤ h)
    (hl : L ≤ H) (hg : h-1+M*(w-1) ≤ H)
    (hc : c ≤ 1/8) (hn : H-(2*L-h) < c)
    (hs : L ≤ h*w) (hi : L ≤ x+(h-1)*w) :
    1/2 < x := by
  rcases le_total w 1 with hw | hw
  · nlinarith [mul_nonneg (sub_nonneg.mpr hh) (sub_nonneg.mpr hw)]
  · have hmax : h*(w-1) < 1/4 := by
      nlinarith [mul_nonneg (sub_nonneg.mpr hm) (sub_nonneg.mpr hw)]
    nlinarith

/-- One unscaled Hamming discrepancy can be taken off each term
in the near region, leaving nonnegative coordinate slacks. -/
theorem take_one (x : ℝ) (hx : 1/2 < x) :
    0 ≤ 2*x-1 ∧ 0 ≤ 4*x-1 := by
  constructor <;> linarith

/-- Paying the marked translation block by a shifted Hamming table. -/
theorem residual (gap total d c : ℝ) :
    gap + (total-d) + (d-c) + c = gap+total := by ring

/-- The blocked carrier and all other rows vanish on the unit-loss
winner after a zero forces their coefficients out. -/
theorem forced {ι : Type} (I : Finset ι) (a u v : ι → ℝ) (f : ℝ)
    (ha : ∀ i ∈ I, 0 ≤ a i) (hu : ∀ i ∈ I, 0 ≤ u i)
    (h : ∀ i ∈ I, u i = 0 → v i = 0)
    (hzero : ∑ i ∈ I, a i * u i = 0)
    (hone : f + ∑ i ∈ I, a i * v i = 1) :
    f = 1 := by
  have hz := (sum_eq_zero_iff_of_nonneg
    (fun i hi => mul_nonneg (ha i hi) (hu i hi))).mp hzero
  have ht : ∑ i ∈ I, a i * v i = 0 := by
    refine sum_eq_zero fun i hi => ?_
    rcases mul_eq_zero.mp (hz i hi) with k | k
    · rw [k, zero_mul]
    · rw [h i hi k, mul_zero]
  rwa [ht, add_zero] at hone

/-- The common step works on every factor. Here v is a signed average
of losing zero columns, b the unit-loss column, u and w the two tight zeros. -/
theorem step {ι : Type} (I : Finset ι) (v b u w : ι → ℝ)
    (hv : ∀ i ∈ I, 0 ≤ v i) (hu : ∀ i ∈ I, 0 ≤ u i)
    (hw : ∀ i ∈ I, 0 ≤ w i)
    (hcover : ∀ i ∈ I, 0 < b i → 0 < v i + u i + w i) :
    ∃ e : ℝ, 0 < e ∧
      ∀ i ∈ I, 0 ≤ v i - e*b i + (1+e)*u i + 2*w i := by
  classical
  suffices ∃ e : ℝ, 0 < e ∧ ∀ i ∈ I, e*b i ≤ v i + u i + w i by
    obtain ⟨e, he, hall⟩ := this
    refine ⟨e, he, fun i hi => ?_⟩
    nlinarith [hall i hi, mul_nonneg he.le (hu i hi), hw i hi]
  induction I using Finset.induction_on with
  | empty => exact ⟨1, zero_lt_one, by simp⟩
  | @insert i J _ ih =>
    obtain ⟨e, he, hJ⟩ := ih (fun j hj => hv j (mem_insert_of_mem hj))
      (fun j hj => hu j (mem_insert_of_mem hj)) (fun j hj => hw j (mem_insert_of_mem hj))
      (fun j hj => hcover j (mem_insert_of_mem hj))
    have h0 : i ∈ insert i J := mem_insert_self _ _
    by_cases hi : 0 < b i
    · refine ⟨min e ((v i+u i+w i)/b i), lt_min he (div_pos (hcover i h0 hi) hi), ?_⟩
      intro j hj
      rcases mem_insert.mp hj with rfl | hj
      · exact (le_div_iff₀ hi).mp (min_le_right _ _)
      · rcases le_total 0 (b j) with hjb | hjb
        · exact (mul_le_mul_of_nonneg_right (min_le_left _ _) hjb).trans (hJ j hj)
        · have hj' : j ∈ insert i J := mem_insert_of_mem hj
          exact (mul_nonpos_of_nonneg_of_nonpos
            (le_min he.le (div_pos (hcover i h0 hi) hi).le) hjb).trans
              (add_nonneg (add_nonneg (hv j hj') (hu j hj')) (hw j hj'))
    · refine ⟨e, he, ?_⟩
      intro j hj
      rcases mem_insert.mp hj with rfl | hj
      · exact (mul_nonpos_of_nonneg_of_nonpos he.le (le_of_not_gt hi)).trans
          (add_nonneg (add_nonneg (hv _ h0) (hu _ h0)) (hw _ h0))
      exact hJ j hj

/-- Affine translation coordinates balance at the midpoint. -/
theorem midpoint (e A B : ℝ) :
    (A-e*A+(1+e)*A+2*B)/4 = (A+B)/2 := by ring

/-- With only translation additions, the step c works for both carriers. -/
theorem carriers (c : ℝ) :
    c-c*1+(1+c)*0+2*0 = 0 ∧
    0-c*1+(1+c)*0+2*c = c := by constructor <;> ring

#print axioms outer_near
#print axioms take_one
#print axioms residual
#print axioms forced
#print axioms step
#print axioms midpoint
#print axioms carriers

end MixtureCorners
