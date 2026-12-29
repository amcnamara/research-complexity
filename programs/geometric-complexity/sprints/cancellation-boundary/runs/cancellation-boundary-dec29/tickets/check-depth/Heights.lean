import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! A maximum of height one becomes an affine identity on the retained inputs.
Keep that identity as a vertex. Thus pruning removes arcs, and a skip wire
can still enter a deeper maximum. Input slots with the same source count
separately for arity, while the set of predecessors suffices for height. -/

namespace DepthReview

variable {V : Type*}

/-- Cost of a path ending at a specified physical vertex. Paths may start
    anywhere, in particular at a constant or on a branch that skips levels. -/
inductive PathCost (pred : V → Finset V) (pay : V → Bool) : V → ℕ → Prop where
  | start (v : V) : PathCost pred pay v (pay v).toNat
  | step {u v : V} {k : ℕ} : PathCost pred pay u k → u ∈ pred v →
      PathCost pred pay v (k + (pay v).toNat)

/-- Bound the cost of every surviving path using the old height labels.
    The last premise says that a retained maximum is an old maximum with
    some maximum upstream in the old graph. -/
theorem reducedPath (oldPred newPred : V → Finset V) (oldPay newPay : V → Bool)
    (height : V → ℕ)
    (rule : ∀ v, height v = (oldPred v).sup height + (oldPay v).toNat)
    (subset : ∀ v, newPred v ⊆ oldPred v)
    (keep : ∀ v, newPay v = true →
      oldPay v = true ∧ ∃ u ∈ oldPred v, 0 < height u)
    {v : V} {k : ℕ} (path : PathCost newPred newPay v k) :
    k ≤ height v - 1 := by
  have gate (x : V) :
      (oldPred x).sup height - 1 + (newPay x).toNat ≤ height x - 1 := by
    rw [rule x]
    cases h : newPay x with
    | false =>
      simp only [Bool.toNat_false, add_zero]
      exact Nat.sub_le_sub_right (Nat.le_add_right _ _) _
    | true =>
      obtain ⟨ho, u, hu, pos⟩ := keep x h
      have hu' : height u ≤ (oldPred x).sup height := Finset.le_sup hu
      simp only [ho, Bool.toNat_true]
      omega
  induction path with
  | start x => exact (Nat.le_add_left _ _).trans (gate x)
  | @step u x k _ edge ih =>
    have hu : height u ≤ (oldPred x).sup height := Finset.le_sup (subset x edge)
    exact (Nat.add_le_add_right (ih.trans (Nat.sub_le_sub_right hu 1)) _).trans (gate x)

/-- Index by the same physical nodes before and after restriction, assigning
    zero maximum slots to an affine gate. Sharing has no multiplicative cost. -/
theorem budget (nodes : Finset V) (oldSlots newSlots : V → ℕ)
    (prune : ∀ v ∈ nodes, newSlots v ≤ oldSlots v) :
    ∑ v ∈ nodes, (newSlots v).choose 2 ≤ ∑ v ∈ nodes, (oldSlots v).choose 2 := by
  exact Finset.sum_le_sum fun v hv => Nat.choose_le_choose 2 (prune v hv)

#print axioms reducedPath
#print axioms budget

end DepthReview
