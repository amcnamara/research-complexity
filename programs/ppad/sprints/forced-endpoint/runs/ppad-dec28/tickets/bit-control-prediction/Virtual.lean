import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Local extension of reconstructed replies and transfer by a single fresh test. -/
namespace ControlVirtual
open Finset
open scoped Classical
noncomputable section

variable {Z A D V : Type}

/-- Each reconstructed value uses a chosen list of light labels. If bounded
lists of such labels extend, the whole list of reconstructed values extends. -/
theorem liftList (base : V → Z → A) (live : V → Prop) (raw : Z → A)
    (neigh : Z → D → Z) (combine : Z → (D → A) → A)
    (valid : ∀ v, live v → ∀ z, base v z = combine z (fun j => base v (neigh z j)))
    (zs : List Z)
    (extend : ∃ v, live v ∧ ∀ z ∈ zs, ∀ j, base v (neigh z j) = raw (neigh z j)) :
    ∃ v, live v ∧ ∀ z ∈ zs, base v z = combine z (fun j => raw (neigh z j)) := by
  obtain ⟨v,h,m⟩ := extend
  refine ⟨v,h,fun z hz => ?_⟩
  rw [valid v h z]
  exact congrArg (combine z) (funext (m z hz))

/-- Two light reconstructions at the same label give one value. -/
theorem unique (base : V → Z → A) (live : V → Prop) (raw : Z → A)
    (z : Z) (a b : D → Z) (combine : (D → A) → A)
    (ra : ∀ v, live v → base v z = combine (fun j => base v (a j)))
    (rb : ∀ v, live v → base v z = combine (fun j => base v (b j)))
    (extend : ∃ v, live v ∧ (∀ j, base v (a j) = raw (a j)) ∧
        (∀ j, base v (b j) = raw (b j))) :
    combine (fun j => raw (a j)) = combine (fun j => raw (b j)) := by
  obtain ⟨v,h,m,n⟩ := extend
  rw [← funext m, ← funext n, ← ra v h, ← rb v h]

variable [Fintype Z]
def dist (a b : Z → A) : ℝ := ∑ z, if a z = b z then (0:ℝ) else 1

theorem triangle (a b c : Z → A) : dist a c ≤ dist a b + dist b c := by
  unfold dist
  rw [← sum_add_distrib]
  refine sum_le_sum fun z _ => ?_
  split_ifs <;> norm_num
  rename_i ne h k
  exact ne (h.trans k)

theorem near (a b c : Z → A) (δ : ℝ)
    (sep : a ≠ c → δ ≤ dist a c)
    (best : dist b c ≤ dist a b)
    (wrong : a ≠ c) :
    δ ≤ 2 * dist a b := by
  linarith [triangle a b c, sep wrong]

/-- No conditioning on a successful product run in the comparison.
h is the probability of stopping, e the virtual error, p the actual error. -/
theorem observe (p h e test δ : ℝ)
    (lower : δ * p ≤ test + h) (equal : test ≤ e) :
    δ * p ≤ e + h := by linarith

#print axioms liftList
#print axioms unique
#print axioms triangle
#print axioms near
#print axioms observe
end
end ControlVirtual
