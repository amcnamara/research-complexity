import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SharedRegions
open Finset

/-- On the first vanishing coordinate the increment is nonzero. -/
theorem pivot {a q x v : ℝ} (ha : 0 < a)
    (hx : x = a ∨ x = -a) (step : -a < q*x-a*v ∧ q*x-a*v < a)
    (hq1 : 1 ≤ q) : v ≠ 0 := by
  intro hv
  have h := mul_le_mul_of_nonneg_right hq1 ha.le
  rcases hx with hx | hx <;> subst x <;> subst v <;> linarith

/-- Test the increments on the successive pivot coordinates. -/
theorem triangular {I : Type*} [Fintype I] [LinearOrder I]
    (v : I → I → ℝ) (diag : ∀ i, v i i ≠ 0)
    (tail : ∀ i j, i < j → v j i = 0)
    (a : I → ℝ) (h : ∀ i, ∑ j, a j * v j i = 0) : ∀ i, a i = 0 := by
  classical
  by_contra hbad
  obtain ⟨i, hi⟩ := not_forall.mp hbad
  let s := univ.filter fun j => a j ≠ 0
  have hn : s.Nonempty := ⟨i, mem_filter.mpr ⟨mem_univ _, hi⟩⟩
  let m := s.min' hn
  have hm : a m ≠ 0 := (mem_filter.mp (min'_mem s hn)).2
  have hm0 := h m
  rw [sum_eq_single m] at hm0
  · exact mul_ne_zero hm (diag m) hm0
  · intro j _ hj
    by_cases ha : a j = 0
    · rw [ha, zero_mul]
    · have hmem : j ∈ s := mem_filter.mpr ⟨mem_univ _, ha⟩
      have hle : m ≤ j := min'_le s _ hmem
      rw [tail _ _ (lt_of_le_of_ne hle (Ne.symm hj)), mul_zero]
  · intro hm'
    exact (hm' (mem_univ m)).elim

/-- On the actual mixtures, a single common shift absorbs both bills. -/
theorem shifted {X H : Type*} [Fintype X] [Fintype H]
    (a g : X → ℝ) (b t : H → ℝ) (u w M : ℝ) :
    (∑ i, a i * g i) + (∑ j, b j * (t j - w)) + M * (u+w) =
    (∑ i, a i * (g i + u)) + (M-∑ i, a i)*u +
      (∑ j, b j*t j) + (M-∑ j, b j)*w := by
  simp only [mul_add, mul_sub, sum_add_distrib, sum_sub_distrib, ← sum_mul]
  ring

/-- A coefficient budget is charged once on an entire translated slice. -/
theorem paid {I : Type*} [Fintype I] (v c : I → ℝ) (M t r : ℝ)
    (hr : M * (∑ i, v i) ≤ r) :
    0 ≤ r-M*(∑ i, v i) ∧
    (∑ i, v i * c i) + r*t =
      (∑ i, v i * (c i + M*t)) + (r-M*(∑ i, v i))*t := by
  refine ⟨sub_nonneg.mpr hr, ?_⟩
  simp only [mul_add, sum_add_distrib, ← sum_mul]
  ring

#print axioms pivot
#print axioms triangular
#print axioms shifted
#print axioms paid
end SharedRegions
