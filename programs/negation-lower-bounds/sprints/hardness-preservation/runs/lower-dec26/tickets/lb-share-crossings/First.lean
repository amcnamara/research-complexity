import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CrossingRepair
open Finset

/-- At a fixed tree word the edge-dependent part is empty at every
smaller total. Hence each additional rejection is minimal in both
coordinates, provided the endpoint at an empty graph is still false. -/
theorem firstMinimal {α β : Type*} (F : Finset α → Finset β → Prop)
    (ordered : ∀ x y z, x ⊆ y → F x z → F y z)
    (x : Finset α) (z : Finset β)
    (earlier : ∀ x' z', Finset.card x' + Finset.card z' < x.card + z.card →
      F x' z' → F x' ∅)
    (off : ¬ F x ∅) :
    ∀ x' z', x' ⊆ x → z' ⊆ z → F x' z' → x' = x ∧ z' = z := by
  intro x' z' xx zz yes
  have lower : ¬ x'.card + z'.card < x.card + z.card :=
    fun lt => off (ordered x' x ∅ xx (earlier x' z' lt yes))
  have hx := Finset.card_le_card xx
  have hz := Finset.card_le_card zz
  exact ⟨Finset.eq_of_subset_of_card_le xx (by omega),
    Finset.eq_of_subset_of_card_le zz (by omega)⟩

/-- A cap u-d on all orbit weights in graph zeros forces the displayed
deficit in the tree contribution, with no divisibility hypothesis. -/
theorem treeDeficit {ι : Type*} (A : Finset ι) (s W : ι → ℤ)
    (u d M U V : ℤ) (pos : ∀ i ∈ A, 0 ≤ W i)
    (cap : ∀ i ∈ A, s i ≤ u - d)
    (moment : ∑ i ∈ A, s i * W i = u * M)
    (mass : U - V = (∑ i ∈ A, W i) - M) :
    d * M ≤ (u - d) * (U - V) := by
  have cmp : (∑ i ∈ A, s i * W i) ≤ ∑ i ∈ A, (u-d) * W i :=
    sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (cap i hi) (pos i hi)
  rw [moment, ← mul_sum] at cmp
  rw [mass]
  linarith

/-- The signed changes from (12) annihilate every affine mean, including
a constant, a given graph incidence and each balanced tree incidence. -/
theorem cancelAffine (T slope intercept x : ℚ) :
    T * (slope * (x - 2) + intercept) -
    2 * T * (slope * (x - 1) + intercept) +
    T * (slope * x + intercept) = 0 := by ring

#print axioms firstMinimal
#print axioms treeDeficit
#print axioms cancelAffine
end CrossingRepair
