import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.Analysis.Normed.Field.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace CutBands

theorem many_omissions (P A B Z V f : ℝ) :
    2*(A+2*P+Z-B)-(P+Z+V)-3*(f+A+P) = Z-A-2*B-V-3*f := by ring

theorem gap (u v a z f D cost h b : ℝ) (hu : 0 < u)
    (hz : (2*b+h+4)*u ≤ z) (ha : a ≤ 2*b*u)
    (hc : 2*v+cost ≤ u) (hD : D ≤ 2*u) (hh : 0 ≤ h) (hf : f < 0) :
    h*D/8 < z-a-2*v-cost-3*f := by
  nlinarith [mul_nonneg hh hu.le, mul_le_mul_of_nonneg_left hD hh]

/-- A product distribution adds at most one eighth of the diagonal per free bit. -/
theorem rounded_entry (x d w : ℝ) (hd : 0 ≤ d) (hw : d ≤ w) :
    d*x*(1-x)/2 ≤ w/8 := by
  nlinarith [mul_nonneg hd (sq_nonneg (2*x-1))]

/-- Pick a new representative from a pool by avoiding the prior conflicts. -/
theorem choose_site {ι α : Type*} [DecidableEq α]
    (pool : Finset α) (later : Finset ι) (ban : ι → Finset α)
    (budget : ℕ) (hc : ∀ i ∈ later, (ban i).card ≤ budget)
    (hm : later.card * budget < pool.card) :
    ∃ x ∈ pool, ∀ i ∈ later, x ∉ ban i := by
  have hc' : (later.biUnion ban).card < pool.card := by
    calc
      _ ≤ ∑ i ∈ later, (ban i).card := card_biUnion_le
      _ ≤ ∑ _i ∈ later, budget := sum_le_sum hc
      _ = later.card * budget := by simp
      _ < pool.card := hm
  obtain ⟨x,hx,hxb⟩ := exists_mem_not_mem_of_card_lt_card hc'
  exact ⟨x,hx,fun i hi hxi => hxb (mem_biUnion.mpr ⟨i, hi, hxi⟩)⟩

/-- At most h neighbors of magnitude at most λ/(2h) per row. -/
theorem representatives {ι : Type*} [Fintype ι] [DecidableEq ι]
    (M : Matrix ι ι ℝ) (L w : ℝ) (h : ℕ)
    (hs : (h : ℝ)*w < L) (hn : Fintype.card ι = h+1)
    (hdiag : ∀ i, L ≤ |M i i|) (hoff : ∀ i j, i ≠ j → |M i j| ≤ w) :
    M.det ≠ 0 := by
  apply det_ne_zero_of_sum_row_lt_diag
  intro i
  simp only [Real.norm_eq_abs]
  calc
    _ ≤ ∑ _j ∈ univ.erase i, w :=
      sum_le_sum fun j hj => hoff i j (mem_erase.mp hj).1.symm
    _ = (h : ℝ)*w := by simp [card_erase_of_mem, hn]
    _ < L := hs
    _ ≤ _ := hdiag i

#print axioms many_omissions
#print axioms gap
#print axioms rounded_entry
#print axioms choose_site
#print axioms representatives

end CutBands
