import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.Convex.Jensen

/-!
Survival of a pair of light hits and of the exponential charge in (13).
Fix the addresses and the sampled labels first. The finite outcomes below
only choose the set of retained factors. The subblock of each role is fixed.
-/

namespace DepthSix

open Finset

variable {Ω E B : Type*} [LinearOrder E] [DecidableEq B]

/-- The event keep retains the common factor of two light hits. The exposure
totals are the additional bits of the two roles read by other retained factors. -/
theorem joint_free (keep : Finset Ω) (μ extra₁ extra₂ : Ω → ℝ)
    (r θ own₁ own₂ : ℝ)
    (hr : 0 < r) (ht : 0 < θ) (h₁ : own₁ ≤ θ * r) (h₂ : own₂ ≤ θ * r)
    (hμ : ∀ w, 0 ≤ μ w) (h₃ : ∀ w, 0 ≤ extra₁ w) (h₄ : ∀ w, 0 ≤ extra₂ w)
    (hm : ∑ w ∈ keep, μ w = θ / 4)
    (e₁ : ∑ w ∈ keep, μ w * extra₁ w ≤ (θ / 4) * (θ * r / 4))
    (e₂ : ∑ w ∈ keep, μ w * extra₂ w ≤ (θ / 4) * (θ * r / 4)) :
    θ / 8 ≤ ∑ w ∈ keep,
      if own₁ + extra₁ w ≤ 2 * θ * r ∧ own₂ + extra₂ w ≤ 2 * θ * r then μ w else 0 := by
  have h : (∑ w ∈ keep, μ w) * (θ * r) ≤
      (∑ w ∈ keep,
        if own₁ + extra₁ w ≤ 2 * θ * r ∧ own₂ + extra₂ w ≤ 2 * θ * r then μ w else 0) *
        (θ * r) + (∑ w ∈ keep, μ w * extra₁ w) + ∑ w ∈ keep, μ w * extra₂ w := by
    rw [Finset.sum_mul, Finset.sum_mul, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro w _
    split
    · exact le_trans (le_add_of_nonneg_right (mul_nonneg (hμ w) (h₃ w)))
        (le_add_of_nonneg_right (mul_nonneg (hμ w) (h₄ w)))
    · rename_i hf
      rw [zero_mul, zero_add, ← mul_add]
      apply mul_le_mul_of_nonneg_left _ (hμ w)
      by_contra! hbad
      apply hf
      constructor <;> linarith [h₃ w, h₄ w]
  rw [hm] at h
  apply le_of_mul_le_mul_right _ (mul_pos ht hr)
  linarith only [h, e₁, e₂]

/-- Count a hit once if any earlier hit in the same block is present. -/
def repeats (g : E → B) (s : Finset E) : Finset E :=
  s.filter fun i => ∃ j ∈ s, j < i ∧ g j = g i

def charge (g : E → B) (b : E → ℝ) (s : Finset E) : ℝ :=
  (∑ i ∈ s, b i) + 2 * ((repeats g s).card : ℝ)

private theorem weighted_cover (s : Finset E) (kept : Ω → Finset E) (W : Finset Ω)
    (μ : Ω → ℝ) (v : E → ℝ) (c : ℝ) (hv : ∀ i, 0 ≤ v i)
    (hsub : ∀ w, kept w ⊆ s)
    (hrate : ∀ i ∈ s, c ≤ ∑ w ∈ W, if i ∈ kept w then μ w else 0) :
    c * ∑ i ∈ s, v i ≤ ∑ w ∈ W, μ w * ∑ i ∈ kept w, v i := by
  calc
    _ ≤ ∑ i ∈ s, (∑ w ∈ W, if i ∈ kept w then μ w else 0) * v i := by
      rw [Finset.mul_sum]
      exact Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hrate i hi) (hv i)
    _ = _ := by
      simp only [Finset.sum_mul, ite_mul, zero_mul]
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro w _
      rw [← Finset.sum_filter, Finset.mul_sum]
      have h : s.filter (fun i => i ∈ kept w) = kept w := by
        ext i
        simp only [Finset.mem_filter, and_iff_right_iff_imp]
        exact fun hi => hsub w hi
      rw [h]

/-- Joint survival suffices even when many repeats share the same earlier
hit. Taking the same role twice supplies the singleton estimate. -/
theorem pair_charge (g : E → B) (b : E → ℝ) (s : Finset E)
    (kept : Ω → Finset E) (W : Finset Ω) (μ : Ω → ℝ) (c : ℝ)
    (hμ : ∀ w ∈ W, 0 ≤ μ w) (hb : ∀ i, 0 ≤ b i)
    (hsub : ∀ w, kept w ⊆ s)
    (hpair : ∀ i ∈ s, ∀ j ∈ s, g j = g i →
      c ≤ ∑ w ∈ W, if i ∈ kept w ∧ j ∈ kept w then μ w else 0) :
    c * charge g b s ≤ ∑ w ∈ W, μ w * charge g b (kept w) := by
  have h₁ := weighted_cover s kept W μ b c hb hsub (by
    intro i hi
    simpa only [and_self] using hpair i hi i hi rfl)
  have h₂ := weighted_cover (repeats g s) (fun w => repeats g (kept w)) W μ
      (fun _ => 1) c (fun _ => zero_le_one) (by
        intro w i hi
        obtain ⟨hi', j, hj, hlt, heq⟩ := Finset.mem_filter.mp hi
        exact Finset.mem_filter.mpr ⟨hsub w hi', j, hsub w hj, hlt, heq⟩) (by
        intro i hi
        obtain ⟨hi', j, hj, hlt, heq⟩ := Finset.mem_filter.mp hi
        apply le_trans (hpair i hi' j hj heq)
        apply Finset.sum_le_sum
        intro w hw
        by_cases h : i ∈ kept w ∧ j ∈ kept w
        · have hk : i ∈ repeats g (kept w) :=
            Finset.mem_filter.mpr ⟨h.1, j, h.2, hlt, heq⟩
          rw [if_pos h, if_pos hk]
        · rw [if_neg h]
          split
          · exact hμ w hw
          · exact le_rfl)
  simp only [Finset.sum_const, nsmul_eq_mul, mul_one] at h₂
  unfold charge
  simp only [mul_add, Finset.sum_add_distrib]
  apply add_le_add h₁
  rw [mul_left_comm c 2]
  apply le_trans (mul_le_mul_of_nonneg_left h₂ (by norm_num : (0:ℝ) ≤ 2))
  rw [Finset.mul_sum]
  exact le_of_eq (Finset.sum_congr rfl fun w _ => mul_left_comm 2 (μ w) _)

/-- Jensen for the retained charge, before dropping the injection event. -/
theorem pair_exp (W : Finset Ω) (μ cost : Ω → ℝ) (full slope c : ℝ)
    (hs : 0 ≤ slope) (hμ : ∀ w ∈ W, 0 ≤ μ w) (hone : ∑ w ∈ W, μ w = 1)
    (hm : c * full ≤ ∑ w ∈ W, μ w * cost w) :
    Real.exp (slope * c * full) ≤ ∑ w ∈ W, μ w * Real.exp (slope * cost w) := by
  have hj := convexOn_exp.map_sum_le (p := fun w => slope * cost w) hμ hone
    (fun _ _ => Set.mem_univ _)
  simp only [smul_eq_mul] at hj
  apply le_trans _ hj
  apply Real.exp_le_exp.mpr
  rw [mul_assoc]
  apply le_trans (mul_le_mul_of_nonneg_left hm hs)
  rw [Finset.mul_sum]
  exact le_of_eq (Finset.sum_congr rfl fun w _ => mul_left_comm slope (μ w) (cost w))

#print axioms joint_free
#print axioms pair_charge
#print axioms pair_exp

end DepthSix
