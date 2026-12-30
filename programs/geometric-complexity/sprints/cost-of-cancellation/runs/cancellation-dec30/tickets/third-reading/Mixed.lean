import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Group.MinMax
import Mathlib.Tactic.Abel

/- Directional derivatives on the two lifts of a block variation.
   Their difference is linear on the zero-sum fiber. -/
namespace MixedReadings

variable {V : Type} [AddCommGroup V] [Module ℝ V]

def defect (f : V → ℝ) (x y : V) : ℝ := f (x+y) - f x - f y

/-- At a tie an affine maximum on the fiber forces both linear parts to agree. -/
theorem equal_tangents (u v w : V →ₗ[ℝ] ℝ)
    (rule : ∀ x, w x = max (u x) (v x)) : u = w ∧ v = w := by
  have both (z : V →ₗ[ℝ] ℝ) (hz : ∀ x, z x ≤ w x) : z = w := by
    ext x
    have h := hz (-x)
    rw [map_neg, map_neg, neg_le_neg_iff] at h
    exact le_antisymm (hz x) h
  constructor
  · apply both u
    intro x
    rw [rule]
    exact le_max_left _ _
  · apply both v
    intro x
    rw [rule]
    exact le_max_right _ _

theorem transport_tie (f g p q : V → ℝ) (u v w : V →ₗ[ℝ] ℝ)
    (hf : ∀ x, f x = p x + u x) (hg : ∀ x, g x = q x + v x)
    (rule : ∀ x, w x = max (u x) (v x)) (x : V) :
    max (f x) (g x) = max (p x) (q x) + w x := by
  obtain ⟨hu, hv⟩ := equal_tangents u v w rule
  rw [hf, hg, hu, hv, max_add_add_right]

theorem common_defect (f g : V → ℝ) (u : V →ₗ[ℝ] ℝ)
    (hf : ∀ x, f x = g x + u x) : defect f = defect g := by
  funext x y
  unfold defect
  rw [hf, hf, hf, map_add]
  abel

/-- Here g can be any signed combination of earlier derivative signals.
    A dependent defect costs only an additional linear form. -/
theorem bypass (f g : V → ℝ) (same : defect f = defect g)
    (hom : ∀ a : ℝ, 0 ≤ a → ∀ x : V, f (a • x) - g (a • x) = a * (f x - g x)) :
    ∃ u : V →ₗ[ℝ] ℝ, ∀ x, f x = g x + u x := by
  let h : V → ℝ := fun x => f x - g x
  have add (x y : V) : h (x+y) = h x + h y := by
    have e := congrFun (congrFun same x) y
    unfold defect at e
    change f (x+y) - g (x+y) = (f x - g x) + (f y - g y)
    calc
      _ = (f (x+y) - f x - f y) + f x + f y - g (x+y) := by abel
      _ = _ := by rw [e]; abel
  have zero : h 0 = 0 := by
    simpa only [zero_smul, zero_mul] using hom 0 le_rfl (0 : V)
  have neg (x : V) : h (-x) = -h x := by
    exact eq_neg_of_add_eq_zero_left (by rw [← add, neg_add_cancel, zero])
  have scale (a : ℝ) (x : V) : h (a • x) = a • h x := by
    rw [smul_eq_mul]
    rcases le_total 0 a with pos | nonpos
    · exact hom a pos x
    have e : h ((-a) • x) = -a * h x := hom (-a) (neg_nonneg.mpr nonpos) x
    rwa [neg_smul, neg, neg_mul, neg_inj] at e
  refine ⟨⟨⟨h, add⟩, scale⟩, ?_⟩
  intro x
  change f x = g x + (f x - g x)
  abel

#print axioms equal_tangents
#print axioms transport_tie
#print axioms common_defect
#print axioms bypass
end MixedReadings
