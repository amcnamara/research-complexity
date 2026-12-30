import Mathlib.Analysis.Convex.Hull
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.LinearAlgebra.Projection
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.LinearAlgebra.Dimension.LinearMap

/- Translate a feasible point to zero and parameterize the equations by E.
   At x the slack vector is b + S x and the translated image is T x.
   The cap is written in the variables u = S x. -/
open Finset
namespace ImageFaces
noncomputable section
variable {E : Type} [AddCommGroup E] [Module ℝ E] {I J K : Type}
  (S : E →ₗ[ℝ] (J → ℝ)) (T : E →ₗ[ℝ] (I → ℝ)) (b : J → ℝ)

def feasible : Set E := {x | ∀ j, 0 ≤ b j + S x j}

def outputBound : Prop := ∀ i, ∃ M, ∀ x ∈ feasible S b, |T x i| ≤ M

theorem recession (hb : ∀ j, 0 ≤ b j) (bounded : outputBound S T b)
    (v : E) (ray : ∀ j, 0 ≤ S v j) : T v = 0 := by
  ext i
  change T v i = 0
  by_contra h
  obtain ⟨M, hM⟩ := bounded i
  let c := (|M| + 1) / |T v i|
  have hc : 0 < c := div_pos (by positivity) (abs_pos.mpr h)
  have hfeas : c • v ∈ feasible S b := by
    intro j
    rw [map_smul, Pi.smul_apply, smul_eq_mul]
    exact add_nonneg (hb j) (mul_nonneg hc.le (ray j))
  have hbad := hM _ hfeas
  rw [map_smul, Pi.smul_apply, smul_eq_mul, abs_mul, abs_of_pos hc] at hbad
  unfold c at hbad
  rw [div_mul_cancel₀ _ (abs_pos.mpr h).ne'] at hbad
  linarith [le_abs_self M]

theorem factor (hb : ∀ j, 0 ≤ b j) (bounded : outputBound S T b) :
    ∃ L : (J → ℝ) →ₗ[ℝ] (I → ℝ), ∀ x, L (S x) = T x := by
  obtain ⟨R, hR⟩ :=
    S.rangeRestrict.exists_rightInverse_of_surjective S.range_rangeRestrict
  obtain ⟨L, hL⟩ := (T.comp R).exists_extend
  refine ⟨L, fun x => ?_⟩
  have h₁ : S (R (S.rangeRestrict x)) = S x :=
    congrArg Subtype.val (LinearMap.congr_fun hR (S.rangeRestrict x))
  have h₂ : L (S x) = T (R (S.rangeRestrict x)) :=
    LinearMap.congr_fun hL (S.rangeRestrict x)
  have h₃ := recession S T b hb bounded (R (S.rangeRestrict x) - x)
    (by intro j; simp [h₁])
  rw [map_sub, sub_eq_zero] at h₃
  exact h₂.trans h₃

variable [Fintype J]

def capped (M : ℝ) : Set (J → ℝ) :=
  {u | u ∈ LinearMap.range S ∧ (∀ j, 0 ≤ b j + u j) ∧ ∑ j, (b j + u j) ≤ M}

theorem in_box {M : ℝ} {u : J → ℝ} (hu : u ∈ capped S b M) (j : J) :
    0 ≤ b j + u j ∧ b j + u j ≤ M := by
  exact ⟨hu.2.1 j, (single_le_sum (f := fun k => b k + u k)
    (fun k _ => hu.2.1 k) (mem_univ j)).trans hu.2.2⟩

private theorem convex_cap (M : ℝ) : Convex ℝ (capped S b M) := by
  rintro u ⟨hu, hu₀, huM⟩ v ⟨hv, hv₀, hvM⟩ a c ha hc h
  have he (j : J) : b j + (a • u + c • v) j = a * (b j + u j) + c * (b j + v j) := by
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    linarith only [congrArg (fun r => r * b j) h]
  refine ⟨(LinearMap.range S).convex hu hv ha hc h, fun j => ?_, ?_⟩
  · rw [he]
    exact add_nonneg (mul_nonneg ha (hu₀ j)) (mul_nonneg hc (hv₀ j))
  · simp_rw [he, sum_add_distrib, ← mul_sum]
    linarith only [mul_le_mul_of_nonneg_left huM ha, mul_le_mul_of_nonneg_left hvM hc,
      congrArg (fun r => r * M) h]

/-- The remaining input is a finite list of feasible witnesses whose images
    generate the image by convex hull. No lift boundedness is required. -/
theorem cap [Fintype K] (hb : ∀ j, 0 ≤ b j) (bounded : outputBound S T b)
    (w : K → E) (hw : ∀ k, w k ∈ feasible S b)
    (hull : T '' feasible S b = convexHull ℝ (Set.range fun k => T (w k))) :
    ∃ (M : ℝ) (L : (J → ℝ) →ₗ[ℝ] (I → ℝ)), L '' capped S b M = T '' feasible S b := by
  obtain ⟨L, hL⟩ := factor S T b hb bounded
  let cost := fun k => ∑ j, (b j + S (w k) j)
  have hn (k : K) : 0 ≤ cost k := sum_nonneg fun j _ => hw k j
  refine ⟨∑ k, cost k, L, Set.Subset.antisymm ?_ ?_⟩
  · rintro _ ⟨u, hu, rfl⟩
    obtain ⟨x, rfl⟩ := LinearMap.mem_range.mp hu.1
    exact ⟨x, hu.2.1, (hL x).symm⟩
  · rw [hull]
    apply convexHull_min _ ((convex_cap S b _).linear_image L)
    rintro _ ⟨k, rfl⟩
    exact ⟨S (w k), ⟨⟨w k, rfl⟩, hw k, single_le_sum (f := cost)
      (fun l _ => hn l) (mem_univ k)⟩, hL _⟩

#print axioms cap
#print axioms in_box

end
end ImageFaces
