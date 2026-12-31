import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Mask

variable {I : Type} [Fintype I]

/-- The barrier argument only needs the two trace budgets and unused count.
    This is the scalar inequality for the inverse update. -/
theorem choose (u v : I → ℝ) (m Δ : ℝ) (hd : 0 < Δ)
    (hv : ∀ i, 0 ≤ v i)
    (ht : ∑ i, u i ≤ 4*m) (hs : ∑ i, v i ≤ 4*m*Δ)
    (hc : 8*m < (Fintype.card I : ℝ)) :
    ∃ i, u i < 1 ∧ v i / (1 - u i) ≤ Δ := by
  by_contra h
  have hbad (i : I) : Δ ≤ Δ * u i + v i := by
    by_contra hh
    have hlt : u i < 1 := by
      by_contra hg
      have hmul : Δ * 1 ≤ Δ * u i :=
        mul_le_mul_of_nonneg_left (le_of_not_gt hg) hd.le
      linarith [hv i]
    exact h ⟨i, hlt, (div_le_iff₀ (sub_pos.mpr hlt)).2 (by linarith)⟩
  have hsum := Finset.sum_le_sum (s := Finset.univ) fun i _ => hbad i
  rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, Finset.sum_add_distrib,
    ← Finset.mul_sum] at hsum
  linarith [mul_le_mul_of_nonneg_left ht hd.le, mul_lt_mul_of_pos_right hc hd]

/-- One orientation suffices for the sum of the coordinate maxima.
    The probabilistic moment estimate is a separate hypothesis. -/
theorem orient {Ω : Type} [Fintype Ω] [Nonempty Ω]
    (loss : Ω → I → ℝ) (budget : I → ℝ)
    (h : ∀ i, (∑ s, loss s i ^ 2) ≤ (Fintype.card Ω : ℝ) * budget i) :
    ∃ s, ∑ i, loss s i ^ 2 ≤ ∑ i, budget i := by
  by_contra hbad
  have bad (s : Ω) : ∑ i, budget i < ∑ i, loss s i ^ 2 :=
    lt_of_not_ge fun hs => hbad ⟨s, hs⟩
  have hl := Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty (fun s _ => bad s)
  rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, Finset.sum_comm] at hl
  have hr := Finset.sum_le_sum (s := Finset.univ) fun i _ => h i
  rw [← Finset.mul_sum] at hr
  exact (not_le.mpr hl) hr

/-- The two points can be different extrema of the same aggregate box. -/
theorem box (x y a : I → ℝ) (X : ℝ)
    (hx : ∀ i, -a i ≤ x i ∧ x i ≤ a i)
    (hy : ∀ i, -a i ≤ y i ∧ y i ≤ a i)
    (h : ∑ i, a i ^ 2 ≤ 4*X) :
    ∑ i, (x i - y i)^2 ≤ 16*X := by
  have ht (i : I) : (x i - y i)^2 ≤ 4 * a i ^ 2 := by
    have h₁ : 0 ≤ 2*a i - (x i-y i) := by linarith [(hx i).2, (hy i).1]
    have h₂ : 0 ≤ 2*a i + (x i-y i) := by linarith [(hx i).1, (hy i).2]
    nlinarith [mul_nonneg h₁ h₂]
  have hu := Finset.sum_le_sum (s := Finset.univ) fun i _ => ht i
  rw [← Finset.mul_sum] at hu
  linarith

/-- After applying the left inverse, at most half the signal is reabsorbed. -/
theorem residual (d err boxCost paid : ℝ)
    (h : d ≤ 2*err + 4*boxCost + d/2)
    (hbox : boxCost ≤ 4*paid) :
    d ≤ 4*err + 32*paid := by
  linarith

#print axioms choose
#print axioms orient
#print axioms box
#print axioms residual
end Mask
