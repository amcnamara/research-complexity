import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.OrderClosed
import Mathlib.Algebra.Order.Group.MinMax
import Mathlib.Algebra.BigOperators.Pi

/- Two inputs to the joint graph. Increments of the exceptional list agree
   exactly. The ordinary input increments differ by at most d. -/
namespace ThirdReading
open Filter Topology

variable {X : Type} [TopologicalSpace X] {x : X}
variable {f g u v d : X → ℝ} {A B : ℝ}

structure Stable (x : X) (d : X → ℝ) (A : ℝ) (f g : X → ℝ) : Prop where
  left : Continuous f
  right : Continuous g
  bound : ∀ᶠ y in 𝓝 x, |(f y - f x) - (g y - g x)| ≤ A * d y

theorem arbitrary (x : X) (d : X → ℝ) (hf : Continuous f) :
    Stable x d 0 f f :=
  ⟨hf, hf, Eventually.of_forall fun _ => by simp⟩

theorem offsets (x : X) (d : X → ℝ) (p q : ℝ) :
    Stable x d 0 (fun _ => p) (fun _ => q) :=
  ⟨continuous_const, continuous_const, Eventually.of_forall fun _ => by simp⟩

theorem signed (a : ℝ) (h : Stable x d A f g) (k : Stable x d B u v) :
    Stable x d (|a| * A + B) (fun y => a * f y + u y) (fun y => a * g y + v y) := by
  refine ⟨(continuous_const.mul h.left).add k.left,
          (continuous_const.mul h.right).add k.right, ?_⟩
  filter_upwards [h.bound, k.bound] with y hy ky
  rw [add_sub_add_comm, add_sub_add_comm (a * g y), ← mul_sub, ← mul_sub,
      add_sub_add_comm, ← mul_sub, add_mul, mul_assoc]
  refine (abs_add_le _ _).trans (add_le_add ?_ ky)
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left hy (abs_nonneg a)

/-- Both weak comparisons are required to keep ties. -/
theorem binary (hd : ∀ y, 0 ≤ d y) (h : Stable x d A f g) (k : Stable x d B u v)
    (le : f x ≤ u x ↔ g x ≤ v x) (ge : u x ≤ f x ↔ v x ≤ g x) :
    Stable x d (max A B) (fun y => max (f y) (u y)) (fun y => max (g y) (v y)) := by
  refine ⟨h.left.max k.left, h.right.max k.right, ?_⟩
  have hA (y : X) : A * d y ≤ max A B * d y :=
    mul_le_mul_of_nonneg_right (le_max_left _ _) (hd y)
  have hB (y : X) : B * d y ≤ max A B * d y :=
    mul_le_mul_of_nonneg_right (le_max_right _ _) (hd y)
  rcases lt_trichotomy (f x) (u x) with lt | eq | gt
  · have lt' : g x < v x := lt_of_not_ge (mt ge.mpr (not_le.mpr lt))
    filter_upwards [h.left.continuousAt.eventually_lt k.left.continuousAt lt,
      h.right.continuousAt.eventually_lt k.right.continuousAt lt', k.bound] with y l r e
    simpa only [max_eq_right lt.le, max_eq_right lt'.le, max_eq_right l.le,
      max_eq_right r.le] using e.trans (hB y)
  · have eq' : g x = v x := le_antisymm (le.mp eq.le) (ge.mp eq.ge)
    filter_upwards [h.bound, k.bound] with y hy ky
    rw [eq, eq'] at hy
    rw [eq, eq', max_self, max_self, ← max_sub_sub_right (f y) (u y) (u x),
      ← max_sub_sub_right (g y) (v y) (v x)]
    exact (abs_max_sub_max_le_max _ _ _ _).trans
      (max_le (hy.trans (hA y)) (ky.trans (hB y)))
  · have gt' : v x < g x := lt_of_not_ge (mt le.mpr (not_le.mpr gt))
    filter_upwards [k.left.continuousAt.eventually_lt h.left.continuousAt gt,
      k.right.continuousAt.eventually_lt h.right.continuousAt gt', h.bound] with y l r e
    simpa only [max_eq_left gt.le, max_eq_left gt'.le, max_eq_left l.le,
      max_eq_left r.le] using e.trans (hA y)

section Compensation
variable {ι V W : Type} [Fintype ι] [DecidableEq ι] [AddCommGroup V]

/-- The true shift and the compensated shift have identical visible
    functions even after an arbitrary extra probe. -/
theorem compensate (x : ι → V) (zero : ∑ j, x j = 0) (i b : ι) (v : V)
    (F : (ι → V) → W) (blind : ∀ p z, F (p - Pi.single i z) = F p) :
    let y := x + Pi.single b v - Pi.single i v
    (∑ j, y j = 0) ∧ (∀ p, F (y + p) = F (x + Pi.single b v + p)) := by
  dsimp only
  constructor
  · simp [Finset.sum_sub_distrib, Finset.sum_add_distrib, Pi.single_apply, zero]
  · intro p
    rw [sub_add_eq_add_sub, blind]

end Compensation

#print axioms arbitrary
#print axioms offsets
#print axioms signed
#print axioms binary
#print axioms compensate
end ThirdReading
