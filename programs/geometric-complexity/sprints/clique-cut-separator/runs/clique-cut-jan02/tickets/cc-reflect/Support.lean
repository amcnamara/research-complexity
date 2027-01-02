import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic

/-! Minimal nonnegative certificates. Give the linear equations coordinate by
coordinate, including the final normalization of the negative reading. -/
namespace ReflectSupport
open Finset
variable {I J : Type*}

/-- Any nontrivial dependence with a positive coefficient removes a term
while preserving every coordinate and every sign. -/
theorem eraseTerm [DecidableEq I] (s : Finset I) (w g : I → ℝ)
    (hw : ∀ i ∈ s, 0 < w i) (hg : ∃ i ∈ s, 0 < g i)
    (A : I → J → ℝ) (rel : ∀ j, ∑ i ∈ s, g i * A i j = 0) :
    ∃ i ∈ s, ∃ f : I → ℝ, (∀ k ∈ s.erase i, 0 ≤ f k) ∧
      ∀ j, ∑ k ∈ s.erase i, f k * A k j = ∑ k ∈ s, w k * A k j := by
  let t := s.filter fun i => 0 < g i
  have ht : t.Nonempty := by
    obtain ⟨i,hi,gi⟩ := hg
    exact ⟨i,mem_filter.mpr ⟨hi,gi⟩⟩
  obtain ⟨i,hi,hm⟩ := t.exists_min_image (fun i => w i / g i) ht
  obtain ⟨his,gi⟩ := mem_filter.mp hi
  let c := w i / g i
  have hc : 0 < c := div_pos (hw i his) gi
  let f := fun k => w k - c * g k
  have fi : f i = 0 := sub_eq_zero.mpr (div_mul_cancel₀ (w i) gi.ne').symm
  refine ⟨i,his,f,?_,?_⟩
  · intro k hk
    have hks := (mem_erase.mp hk).2
    apply sub_nonneg.mpr
    by_cases gk : 0 < g k
    · exact (le_div_iff₀ gk).mp (hm k (mem_filter.mpr ⟨hks,gk⟩))
    exact le_trans (mul_nonpos_of_nonneg_of_nonpos hc.le (le_of_not_gt gk)) (hw k hks).le
  · intro j
    rw [sum_erase _ (by rw [fi,zero_mul])]
    simp only [f, sub_mul, mul_assoc, sum_sub_distrib, ← mul_sum, rel, mul_zero, sub_zero]

/-- If the augmented family is independent, each relation in the
unaugmented rows is proportional to the chosen normalized relation.
The last coordinate here is minus the test at the forbidden input. -/
theorem uniqueRay (s : Finset I) (A : I → J → ℝ) (b w : I → ℝ)
    (null : ∀ j, ∑ i ∈ s, w i * A i j = 0)
    (hit : ∑ i ∈ s, w i * b i = 1)
    (ind : ∀ g : I → ℝ, (∀ j, ∑ i ∈ s, g i * A i j = 0) →
      (∑ i ∈ s, g i * b i = 0) → ∀ i ∈ s, g i = 0)
    (v : I → ℝ) (hv : ∀ j, ∑ i ∈ s, v i * A i j = 0) :
    ∀ i ∈ s, v i = (∑ k ∈ s, v k * b k) * w i := by
  let a := ∑ k ∈ s, v k * b k
  have he := ind (fun i => v i - a * w i)
  have h := he (by intro j; simp only [sub_mul,mul_assoc,sum_sub_distrib,
    ← mul_sum,null,hv,mul_zero,sub_zero]) (by
      simp only [sub_mul,mul_assoc,sum_sub_distrib,← mul_sum,hit,mul_one]
      exact sub_self a)
  exact fun i hi => sub_eq_zero.mp (h i hi)

#print axioms eraseTerm
#print axioms uniqueRay
end ReflectSupport
