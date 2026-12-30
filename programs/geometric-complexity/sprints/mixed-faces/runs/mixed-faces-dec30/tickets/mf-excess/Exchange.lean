import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace MixedExchange

/-- A common box for all center and slope pairs across a finite test list.
c is the one-norm of the slope. -/
theorem commonRadius {ι : Type*} (I : Finset ι) (w c : ι → ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i) (hc : ∀ i ∈ I, 0 ≤ c i)
    (use : ∀ i ∈ I, 0 < c i → 0 < w i) :
    ∃ r : ℝ, 0 < r ∧ ∀ i ∈ I, r * c i ≤ w i := by
  classical
  let J := I.filter (fun i => 0 < c i)
  by_cases h : J.Nonempty
  · obtain ⟨i, hi, low⟩ := J.exists_min_image (fun j => w j / c j) h
    obtain ⟨hiI, hiC⟩ := mem_filter.mp hi
    refine ⟨w i / c i, div_pos (use i hiI hiC) hiC, ?_⟩
    intro j hj
    rcases (hc j hj).eq_or_lt with he|hp
    · rw [← he, mul_zero]
      exact hw j hj
    exact (le_div_iff₀ hp).mp (low j (mem_filter.mpr ⟨hj,hp⟩))
  · refine ⟨1, one_pos, ?_⟩
    intro i hi
    have hn : ¬ 0 < c i := fun hh => h ⟨i, mem_filter.mpr ⟨hi,hh⟩⟩
    rw [one_mul]
    exact (le_of_not_gt hn).trans (hw i hi)

/-- Validity of any signed affine relation on the affine continuation
of the chosen columns (constant terms can be included in f). -/
theorem continuation {ι κ : Type*} (I : Finset ι) (V : Finset κ)
    (a : κ → ℝ) (w : ι → ℝ) (u : ι → κ → ℝ) (f : κ → ℝ)
    (eqn : ∀ z ∈ V, f z = ∑ i ∈ I, w i * u i z) :
    ∑ z ∈ V, a z * f z = ∑ i ∈ I, w i * ∑ z ∈ V, a z * u i z := by
  calc
    _ = ∑ z ∈ V, ∑ i ∈ I, w i * (a z * u i z) := by
      refine sum_congr rfl ?_
      intro z hz
      rw [eqn z hz, mul_sum]
      exact sum_congr rfl (fun i _ => by ring)
    _ = _ := by rw [sum_comm]; simp only [mul_sum]

theorem positiveWinner {ι : Type*} (I : Finset ι) (w s : ι → ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i) (hs : ∀ i ∈ I, 0 ≤ s i)
    (zero : ∑ i ∈ I, w i * s i = 0)
    (i : ι) (hi : i ∈ I) (pos : 0 < s i) : w i = 0 := by
  have he := single_le_sum (f := fun j => w j * s j)
    (fun j hj => mul_nonneg (hw j hj) (hs j hj)) hi
  rw [zero] at he
  exact le_antisymm (nonpos_of_mul_nonpos_left he pos) (hw i hi)

theorem cellCenter (a b c d f x θ : ℝ)
    (h : a+b=x+c+d) (cap : c+d+f=x) :
    (1/3+θ)*a+(1/3+θ)*b+(1/3-θ)*c+(1/3-θ)*d+2/3*f = (1+θ)*x := by
  have H : θ*(a+b) = θ*(x+c+d) := congrArg (θ * ·) h
  linarith

theorem exchange (q t used rest newCost : ℕ)
    (size : used + rest = q + t)
    (rebuild : q ≤ newCost + rest) :
    used ≤ newCost + t := by omega

#print axioms commonRadius
#print axioms continuation
#print axioms positiveWinner
#print axioms cellCenter
#print axioms exchange
end MixedExchange
