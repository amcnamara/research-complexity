import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.Analysis.Normed.Field.Basic
import Mathlib.Tactic.Linarith

/-!
Direct sum from the two tests at each off-diagonal subset.
The inner index K may contain the physical rows of both lifts.
-/
open Finset
namespace IndependentHits

/-- A selected anchor and two unselected coordinates kill their pair coefficient. -/
theorem outside (a x y z xy xz yz : ℝ)
    (h0 : a + z = 0)
    (hx : a + z + x + xz = 0) (hy : a + z + y + yz = 0)
    (hxy : a + z + x + y + xz + yz + xy = 0) : xy = 0 := by
  linarith

/-- Crossing from a selected endpoint to a free bit. -/
theorem cross (a x y xy : ℝ)
    (h0 : a + x = 0) (h1 : a + x + y + xy = 0) : xy = -y := by
  linarith

/-- Uniform disjoint and singleton values already determine the off-diagonal
    differences in the calibrated test. The double-hit value is a separate input. -/
theorem calibrated (d s t : ℝ) (gap : 0 < d - 2*s + t) :
    d - d - d + d = 0 ∧ s - d - s + d = 0 ∧ 0 < t - s - s + d := by
  constructor
  · linarith
  constructor <;> linarith

variable {I K : Type} [Fintype I] [DecidableEq I] [Fintype K]

/-- Disjoint losses are positive, double hits are nonnegative. -/
theorem dominate (f : I → ℝ) (e : I) (a : ℝ)
    (tests : ∀ J : Finset I, e ∉ J →
      0 < a - ∑ i ∈ J, f i ∧ 0 ≤ f e - a + ∑ i ∈ J, f i) :
    ∑ i ∈ univ.erase e, ‖f i‖ < ‖f e‖ := by
  let S := univ.erase e
  let P := S.filter fun i => 0 ≤ f i
  let N := S.filter fun i => ¬ 0 ≤ f i
  have hp := (tests P (by simp [P, S])).1
  have hn := (tests N (by simp [N, S])).2
  have decomp : ∑ i ∈ S, ‖f i‖ = ∑ i ∈ P, f i - ∑ i ∈ N, f i := by
    rw [← sum_filter_add_sum_filter_not S (fun i => 0 ≤ f i), sub_eq_add_neg,
      ← sum_neg_distrib]
    congr 1
    · apply sum_congr rfl
      intro i hi
      exact Real.norm_of_nonneg (mem_filter.mp hi).2
    · apply sum_congr rfl
      intro i hi
      exact Real.norm_of_nonpos (le_of_not_ge (mem_filter.mp hi).2)
  change ∑ i ∈ S, ‖f i‖ < _
  rw [decomp, Real.norm_eq_abs]
  exact lt_of_lt_of_le (by linarith : (∑ i ∈ P, f i) - ∑ i ∈ N, f i < f e)
    (le_abs_self _)

/-- All rows may use all coordinates of the one common factorization. -/
theorem directSum (U : Matrix I K ℝ) (V : Matrix K I ℝ) (a : I → ℝ)
    (tests : ∀ e (J : Finset I), e ∉ J →
      0 < a e - ∑ i ∈ J, (U * V) e i ∧
      0 ≤ (U * V) e e - a e + ∑ i ∈ J, (U * V) e i) :
    Fintype.card I ≤ Fintype.card K := by
  have hd : (U * V).det ≠ 0 :=
    det_ne_zero_of_sum_row_lt_diag (fun e => dominate ((U * V) e) e (a e) (tests e))
  have hu := (Matrix.isUnit_iff_isUnit_det (U * V)).mpr (isUnit_iff_ne_zero.mpr hd)
  rw [← Matrix.rank_of_isUnit (U * V) hu]
  exact (Matrix.rank_mul_le_right U V).trans V.rank_le_card_height

#print axioms outside
#print axioms cross
#print axioms calibrated
#print axioms dominate
#print axioms directSum
end IndependentHits

namespace IndependentHits

/-- In a test row, every internal coefficient dominates every crossing
    coefficient in magnitude.  The three losses are at the empty word, a
    disjoint singleton and the two selected endpoints plus that singleton. -/
theorem magnitude (a b c : ℝ) (empty : 0 < a) (disj : 0 < a + b)
    (pair : 0 ≤ c - a) (triple : 0 ≤ c - a - b) : |(-b)| < c := by
  rw [abs_lt]
  constructor <;> linarith

/-- Two strict upper level sets on the same weights are nested. -/
theorem nested {E : Type} (w : E → ℝ) (S T : Set E)
    (hs : ∀ i ∈ S, ∀ j ∉ S, w j < w i)
    (ht : ∀ i ∈ T, ∀ j ∉ T, w j < w i) :
    S ⊆ T ∨ T ⊆ S := by
  by_cases h : S ⊆ T
  · exact Or.inl h
  obtain ⟨i, hi, hn⟩ := Set.not_subset.mp h
  right
  intro j hj
  by_contra hj'
  exact (not_lt_of_ge (ht j hj i hn).le) (hs i hi j hj')

#print axioms magnitude
#print axioms nested
end IndependentHits
