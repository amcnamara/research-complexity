import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.OrderClosed
import Mathlib.Algebra.Order.Group.MinMax

/- Local increment agreement in the space of left features.
   The two functions in a pair hold two different right arguments fixed. -/
namespace JointRecord
open Filter Topology

variable {X : Type} [TopologicalSpace X] {x : X}
variable {f g u v : X → ℝ}

structure Agree (x : X) (f g : X → ℝ) : Prop where
  left : Continuous f
  right : Continuous g
  shift : ∀ᶠ y in 𝓝 x, f y - f x = g y - g x

theorem shared (x : X) (hf : Continuous f) : Agree x f f :=
  ⟨hf, hf, Eventually.of_forall fun _ => rfl⟩

theorem fixed (x : X) (p q : ℝ) : Agree x (fun _ => p) (fun _ => q) :=
  ⟨continuous_const, continuous_const, Eventually.of_forall fun _ => by simp⟩

theorem combine (a : ℝ) (h : Agree x f g) (k : Agree x u v) :
    Agree x (fun y => a * f y + u y) (fun y => a * g y + v y) := by
  refine ⟨(continuous_const.mul h.left).add k.left,
          (continuous_const.mul h.right).add k.right, ?_⟩
  filter_upwards [h.shift, k.shift] with y hy ky
  rw [add_sub_add_comm, add_sub_add_comm (a * g y), ← mul_sub, ← mul_sub, hy, ky]

/-- Both weak comparisons matter. They distinguish a tie from a strict winner. -/
theorem compareGate (h : Agree x f g) (k : Agree x u v)
    (le : f x ≤ u x ↔ g x ≤ v x) (ge : u x ≤ f x ↔ v x ≤ g x) :
    Agree x (fun y => max (f y) (u y)) (fun y => max (g y) (v y)) := by
  refine ⟨h.left.max k.left, h.right.max k.right, ?_⟩
  rcases lt_trichotomy (f x) (u x) with lt | eq | gt
  · have lt' : g x < v x := lt_of_not_ge (mt ge.mpr (not_le.mpr lt))
    filter_upwards [h.left.continuousAt.eventually_lt k.left.continuousAt lt,
      h.right.continuousAt.eventually_lt k.right.continuousAt lt', k.shift] with y l r e
    simpa only [max_eq_right lt.le, max_eq_right lt'.le, max_eq_right l.le,
      max_eq_right r.le] using e
  · have eq' : g x = v x := le_antisymm (le.mp eq.le) (ge.mp eq.ge)
    filter_upwards [h.shift, k.shift] with y hy ky
    rw [eq] at hy
    rw [eq'] at hy
    rw [eq, eq', max_self, max_self, ← max_sub_sub_right, ← max_sub_sub_right, hy, ky]
  · have gt' : v x < g x := lt_of_not_ge (mt le.mpr (not_le.mpr gt))
    filter_upwards [k.left.continuousAt.eventually_lt h.left.continuousAt gt,
      k.right.continuousAt.eventually_lt h.right.continuousAt gt', h.shift] with y l r e
    simpa only [max_eq_left gt.le, max_eq_left gt'.le, max_eq_left l.le,
      max_eq_left r.le] using e

#print axioms shared
#print axioms fixed
#print axioms combine
#print axioms compareGate
end JointRecord
