import Mathlib.Analysis.Convex.Hull
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- A hard subset alone would not suffice. The hypotheses on every selected
   point and on coverage of the top level force an exact affine image. -/
namespace CrossingAudit

variable {E F : Type} [AddCommGroup E] [Module ℝ E] [AddCommGroup F] [Module ℝ F]

theorem topSlice (A : Set E) (g : E →ₗ[ℝ] ℝ) (m : ℝ) (cap : ∀ x ∈ A, g x ≤ m) :
    convexHull ℝ A ∩ {x | g x = m} = convexHull ℝ (A ∩ {x | g x = m}) := by
  let top := convexHull ℝ (A ∩ {x | g x = m})
  let ok := {x | g x ≤ m ∧ (g x = m → x ∈ top)}
  have good : Convex ℝ ok := by
    rw [convex_iff_forall_pos]
    intro x hx y hy a b ha hb hab
    change g x ≤ m ∧ (g x = m → x ∈ top) at hx
    change g y ≤ m ∧ (g y = m → y ∈ top) at hy
    change g _ ≤ m ∧ (g _ = m → _ ∈ top)
    simp only [map_add, map_smul, smul_eq_mul]
    have total : a*m + b*m = m := by rw [← add_mul, hab, one_mul]
    have ax := mul_le_mul_of_nonneg_left hx.1 ha.le
    have by' := mul_le_mul_of_nonneg_left hy.1 hb.le
    refine ⟨by linarith only [total, ax, by'], fun equal => ?_⟩
    have ex : g x = m := by
      apply hx.1.eq_of_not_lt
      intro h
      linarith only [mul_lt_mul_of_pos_left h ha, equal, total, by']
    have ey : g y = m := by
      apply hy.1.eq_of_not_lt
      intro h
      linarith only [mul_lt_mul_of_pos_left h hb, equal, total, ax]
    exact convex_convexHull ℝ _ (hx.2 ex) (hy.2 ey) ha.le hb.le hab
  have sub : A ⊆ ok := by
    intro x hx
    exact ⟨cap x hx, fun eq => subset_convexHull ℝ _ ⟨hx, eq⟩⟩
  apply Set.Subset.antisymm
  · intro x hx
    exact (convexHull_min sub good hx.1).2 hx.2
  · exact convexHull_min (fun _ hx => ⟨subset_convexHull ℝ A hx.1, hx.2⟩)
      ((convex_convexHull ℝ A).inter (convex_hyperplane g.isLinear m))

/-- For both choices of data A (raw or clipped), g counts the recovered
    graph edges and f reads the recovered nodes. T is the set of independent
    incidence vectors. The cap and soundness must hold for the whole A. -/
theorem filteredImage (A : Set E) (T : Set F) (g : E →ₗ[ℝ] ℝ) (m : ℝ) (f : E →ᵃ[ℝ] F)
    (cap : ∀ x ∈ A, g x ≤ m)
    (sound : ∀ x ∈ A, g x = m → f x ∈ T)
    (complete : ∀ y ∈ T, ∃ x ∈ A, g x = m ∧ f x = y) :
    f '' (convexHull ℝ A ∩ {x | g x = m}) = convexHull ℝ T := by
  rw [topSlice A g m cap, f.image_convexHull]
  congr 1
  apply Set.Subset.antisymm
  · rintro _ ⟨x, hx, rfl⟩
    exact sound x hx.1 hx.2
  · intro y hy
    obtain ⟨x, hx, ex, fx⟩ := complete y hy
    exact ⟨x, ⟨hx, ex⟩, fx⟩

#print axioms topSlice
#print axioms filteredImage

end CrossingAudit
