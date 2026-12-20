import Mathlib.Topology.MetricSpace.Contracting
import Mathlib.Analysis.Normed.Group.Constructions
import Mathlib.Topology.Order.OrderClosed
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped NNReal
namespace UniversalCover

/-- On a binary block the exposed zero set is exactly the closed radius-one ball. -/
theorem ball (t : ℕ) : (t:ℝ)*((t:ℝ)-1) = 0 ↔ t = 0 ∨ t = 1 := by
  rw [mul_eq_zero, sub_eq_zero]
  simp

/-- Finite positive correction inside the box, assuming the proved leakage estimates. -/
theorem repair {ι : Type*} [Fintype ι] (p l : ι → ℝ) (hl : l ≤ p)
    (L : (ι → ℝ) → (ι → ℝ))
    (hbox : ∀ x ∈ Set.Icc l p, ∀ i, 0 ≤ L x i ∧ L x i ≤ p i - l i)
    (c : ℝ≥0) (hc : c < 1)
    (hLip : ∀ x ∈ Set.Icc l p, ∀ y ∈ Set.Icc l p,
      dist (L x) (L y) ≤ (c:ℝ) * dist x y) :
    ∃ x ∈ Set.Icc l p, ∀ i, x i + L x i = p i := by
  let s := Set.Icc l p
  haveI : CompleteSpace s := (isClosed_Icc (a := l) (b := p)).completeSpace_coe
  haveI : Nonempty s := ⟨⟨p, hl, le_rfl⟩⟩
  have maps : ∀ x : s, p - L x.val ∈ s := by
    intro x
    constructor
    · intro i
      exact le_sub_comm.mpr (hbox x x.property i).2
    · intro i
      exact sub_le_self _ (hbox x x.property i).1
  let f : s → s := fun x => ⟨p - L x.val, maps x⟩
  have contract : ContractingWith c f := by
    refine ⟨hc, LipschitzWith.of_dist_le_mul ?_⟩
    intro x y
    change dist (p - L x.val) (p - L y.val) ≤ (c:ℝ) * dist x.val y.val
    rw [dist_eq_norm, sub_sub_sub_cancel_left, ← dist_eq_norm, dist_comm]
    exact hLip x x.property y y.property
  let x := ContractingWith.fixedPoint f contract
  have fix : f x = x := contract.fixedPoint_isFixedPt
  refine ⟨x.val, x.property, ?_⟩
  intro i
  have eq : p i - L x.val i = x.val i := congrArg (fun z : s => z.val i) fix
  linarith

#print axioms ball
#print axioms repair
end UniversalCover
