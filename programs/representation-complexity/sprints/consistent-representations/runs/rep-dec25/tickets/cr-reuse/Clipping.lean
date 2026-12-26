import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite layer integration and the simultaneous mixture bound in reuse.md (3). -/
namespace CollectiveReuse
open Finset

variable {X J : Type*}

/-- Remove the bottom slice of a nonnegative, bounded step function.
    The hypothesis is required only at strictly positive thresholds. -/
theorem layer (S : Finset X) (w f : X → ℝ) (D B : ℝ)
    (hD : 0 ≤ D) (hB : 0 ≤ B)
    (hf : ∀ x ∈ S, 0 ≤ f x ∧ f x ≤ B)
    (ht : ∀ t : ℝ, 0 < t → (∑ x ∈ S with t < f x, w x) ≤ D) :
    (∑ x ∈ S, w x * f x) ≤ D * B := by
  classical
  induction S using Finset.strongInductionOn generalizing f B with
  | _ S ih =>
    rcases S.eq_empty_or_nonempty with h | h
    · simpa [h] using mul_nonneg hD hB
    obtain ⟨a, ha, hmin⟩ := S.exists_min_image f h
    obtain ⟨h0, h1⟩ := hf a ha
    have hw : (∑ x ∈ S, w x) * f a ≤ D * f a := by
      rcases h0.eq_or_lt with hz | hp
      · simp [← hz]
      have he : S.filter (fun x => f a / 2 < f x) = S := by
        exact filter_true_of_mem fun x hx => lt_of_lt_of_le (half_lt_self hp) (hmin x hx)
      have aux := ht (f a / 2) (half_pos hp)
      rw [he] at aux
      exact mul_le_mul_of_nonneg_right aux hp.le
    have hs : (∑ x ∈ S.erase a, w x * (f x - f a)) ≤ D * (B - f a) := by
      apply ih (S.erase a) (erase_ssubset ha) (fun x => f x - f a) (B - f a)
        (sub_nonneg.mpr h1)
      · intro x hx
        have hx' := mem_of_mem_erase hx
        exact ⟨sub_nonneg.mpr (hmin x hx'), sub_le_sub (hf x hx').2 le_rfl⟩
      · intro t ht'
        have he : (S.erase a).filter (fun x => t < f x - f a) =
            S.filter (fun x => t + f a < f x) := by
          ext x
          simp only [mem_filter, mem_erase, lt_sub_iff_add_lt]
          constructor
          · rintro ⟨⟨_, hx⟩, hlt⟩
            exact ⟨hx, hlt⟩
          · rintro ⟨hx, hlt⟩
            refine ⟨⟨?_, hx⟩, hlt⟩
            intro hxa
            subst x
            linarith
        rw [he]
        exact ht _ (add_pos_of_pos_of_nonneg ht' h0)
    have he := sum_erase_add _ (fun x => w x * (f x - f a)) ha
    simp only [sub_self, mul_zero, add_zero] at he
    rw [he] at hs
    simp only [mul_sub, sum_sub_distrib, ← sum_mul] at hs
    linarith

/-- Clipping terms separately cannot increase absolute error against a capped target. -/
theorem clipSum (I : Finset J) (v : J → ℝ) {p B : ℝ}
    (hv : ∀ j ∈ I, 0 ≤ v j) (hB : 0 ≤ B) (hp : p ≤ B) :
    |p - ∑ j ∈ I, min (v j) B| ≤ |p - ∑ j ∈ I, v j| := by
  by_cases h : ∀ j ∈ I, v j ≤ B
  · have he := sum_congr (rfl : I = I) (fun j hj => min_eq_left (h j hj))
    rw [he]
  push_neg at h
  obtain ⟨a, ha, hgt⟩ := h
  have hlo : B ≤ ∑ j ∈ I, min (v j) B := by
    exact (min_eq_right hgt.le).symm.le.trans
      (single_le_sum (f := fun j => min (v j) B)
        (fun j hj => le_min (hv j hj) hB) ha)
  have hu : (∑ j ∈ I, min (v j) B) ≤ ∑ j ∈ I, v j :=
    sum_le_sum fun _ _ => min_le_left _ _
  rw [abs_of_nonpos (sub_nonpos.mpr (hp.trans hlo)),
      abs_of_nonpos (sub_nonpos.mpr ((hp.trans hlo).trans hu))]
  linarith

/-- Signed contrast of one clipped term by a threshold bound and the original mass. -/
theorem oneTerm (S : Finset X) (A w f : X → ℝ) (D B : ℝ)
    (hD : 0 ≤ D) (hB : 0 ≤ B)
    (hw : ∀ x ∈ S, w x ≤ A x) (hA : ∀ x ∈ S, 0 ≤ A x)
    (hf : ∀ x ∈ S, 0 ≤ f x)
    (ht : ∀ t : ℝ, 0 < t → (∑ x ∈ S with t < f x, w x) ≤ D) :
    (∑ x ∈ S, w x * min (f x) B) ≤ min (∑ x ∈ S, A x * f x) (D * B) := by
  apply le_min
  · exact sum_le_sum fun x hx => mul_le_mul (hw x hx) (min_le_left _ _)
      (le_min (hf x hx) hB) (hA x hx)
  apply layer S w (fun x => min (f x) B) D B hD hB
    (fun x hx => ⟨le_min (hf x hx) hB, min_le_right _ _⟩)
  intro t h
  by_cases hlt : t < B
  · simpa [lt_min_iff, hlt] using ht t h
  · simpa [lt_min_iff, hlt] using hD

/-- A is the reference mass, w is A times the signed test, p and f j are
    densities relative to A. Each f j already includes its label probability.
    The first sum on the right is twice whole-law TV for normalized inputs. -/
theorem mixture (S : Finset X) (I : Finset J) (A w p : X → ℝ) (f : J → X → ℝ)
    (D B : ℝ) (hD : 0 ≤ D) (hB : 0 ≤ B) (hw : ∀ x ∈ S, |w x| ≤ A x)
    (hp : ∀ x ∈ S, p x ≤ B) (hf : ∀ j ∈ I, ∀ x ∈ S, 0 ≤ f j x)
    (ht : ∀ j ∈ I, ∀ t : ℝ, 0 < t → |∑ x ∈ S with t < f j x, w x| ≤ D) :
    |∑ x ∈ S, w x * p x| ≤ (∑ x ∈ S, A x * |p x - ∑ j ∈ I, f j x|) +
      ∑ j ∈ I, min (∑ x ∈ S, A x * f j x) (D * B) := by
  have hA (x) (hx : x ∈ S) := (abs_nonneg _).trans (hw x hx)
  let c := fun j x => min (f j x) B
  have hj (j) (hj' : j ∈ I) :
      |∑ x ∈ S, w x * c j x| ≤ min (∑ x ∈ S, A x * f j x) (D * B) := by
    rw [abs_le']
    constructor
    · exact oneTerm S A w (f j) D B hD hB (fun x hx => (abs_le'.mp (hw x hx)).1)
        hA (hf j hj') (fun t h => (abs_le'.mp (ht j hj' t h)).1)
    · have hl := oneTerm S A (fun x => -w x) (f j) D B hD hB
        (fun x hx => (abs_le'.mp (hw x hx)).2) hA (hf j hj')
        (fun t h => by simpa only [sum_neg_distrib] using (abs_le'.mp (ht j hj' t h)).2)
      simpa only [neg_mul, sum_neg_distrib] using hl
  have herr : |∑ x ∈ S, w x * (p x - ∑ j ∈ I, c j x)| ≤
      ∑ x ∈ S, A x * |p x - ∑ j ∈ I, f j x| := by
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
    intro x hx
    rw [abs_mul]
    exact mul_le_mul (hw x hx)
      (clipSum I (fun j => f j x) (fun j hj' => hf j hj' x hx) hB (hp x hx))
      (abs_nonneg _) (hA x hx)
  have he : (∑ x ∈ S, w x * p x) =
      (∑ x ∈ S, w x * (p x - ∑ j ∈ I, c j x)) +
      ∑ j ∈ I, ∑ x ∈ S, w x * c j x := by
    rw [sum_comm (s := I) (t := S)]
    simp only [mul_sub, mul_sum, sum_sub_distrib, sub_add_cancel]
  rw [he]
  exact (abs_add_le _ _).trans
    (add_le_add herr ((abs_sum_le_sum_abs _ _).trans (sum_le_sum hj)))

#print axioms layer
#print axioms clipSum
#print axioms oneTerm
#print axioms mixture
end CollectiveReuse
