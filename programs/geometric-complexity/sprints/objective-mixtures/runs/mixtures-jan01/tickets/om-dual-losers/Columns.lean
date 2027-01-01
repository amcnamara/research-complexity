import Mathlib.Analysis.Convex.Topology
import Mathlib.Analysis.NormedSpace.HahnBanach.Separation
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DirectColumns
open Finset

/-- The common least-word hypothesis eliminates all other columns by convexity.
Coordinates of E can be the actual pure mask rows. -/
theorem retainedHull {E X Z : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [Fintype Z] [Nonempty Z] (g : X → E) (t : Z → E) (label : Z → X)
    (least : ∀ (f : E →L[ℝ] ℝ) (z : Z), (∀ j, f (t z) ≤ f (t j)) →
      ∀ x, f (g (label z)) ≤ f (g x))
    (x : X) (k : Z) :
    g x + t k ∈ convexHull ℝ (Set.range (fun z => g (label z) + t z)) := by
  classical
  let a : Z → E := fun z => g (label z) + t z
  by_contra bad
  obtain ⟨f, u, hu, hall⟩ := geometric_hahn_banach_point_closed
    (convex_convexHull ℝ (Set.range a)) (Set.finite_range a).isClosed_convexHull bad
  obtain ⟨z, _, hz⟩ := exists_min_image univ (fun z => f (t z)) univ_nonempty
  have hmin : ∀ j, f (t z) ≤ f (t j) := fun j => hz j (mem_univ _)
  have hle : f (a z) ≤ f (g x + t k) := by
    dsimp [a]
    rw [map_add, map_add]
    exact add_le_add (least f z hmin x) (hmin k)
  have hgt := hall (a z) (subset_convexHull ℝ (Set.range a) (Set.mem_range_self z))
  exact lt_irrefl u (hgt.trans_le hle |>.trans hu)

/-- Equality of pairings on the whole simplex from pure agreement
and a common subtraction. -/
theorem interpolate {I : Type*} (s : Finset I) (w l : I → ℝ) (t : ℝ)
    (hw : ∑ i ∈ s, w i = 1) :
    ∑ i ∈ s, w i * (l i - t) = (∑ i ∈ s, w i * l i) - t := by
  simp only [mul_sub, sum_sub_distrib, ← sum_mul, hw, one_mul]

/-- A conic combination of facet columns plus padding at the same vertex. -/
theorem pad {I : Type*} (s : Finset I) (w g : I → ℝ) (t m : ℝ)
    (hm : ∑ i ∈ s, w i ≤ m) :
    0 ≤ m - ∑ i ∈ s, w i ∧
    (∑ i ∈ s, w i * (g i + t)) + (m-∑ i ∈ s, w i)*t =
       (∑ i ∈ s, w i * g i)+m*t := by
  refine ⟨sub_nonneg.mpr hm, ?_⟩
  simp only [mul_add, sum_add_distrib, ← sum_mul]
  ring

/-- The missing-label expression. -/
theorem absent (c h : ℝ) :
    (c+h-1)*(c+h-2)/2 =
      (c-1)*(c-2)/2 + (c-1)*h + h*(h-1)/2 := by ring

/-- With exactly r outside labels, substituting the two-hit equations
into the one-hit equations leaves a nonzero common coefficient. -/
theorem outside (r u v : ℝ) (hr : 1 < r)
    (h : (r-3)*(u-v) - 2*(r-2)*(u-v) = 0) : u = v := by
  have hmul : (r-1)*(u-v) = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp hmul).resolve_left (by linarith))

#print axioms retainedHull
#print axioms interpolate
#print axioms pad
#print axioms absent
#print axioms outside
end DirectColumns
