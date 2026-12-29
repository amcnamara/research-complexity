import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace Released
open Finset
open scoped Classical
abbrev Bit := ZMod 2

variable {Q Pairs : Type*} [Fintype Q] [Fintype Pairs]

/-- The index p packages the two cycle labels, j is the skeleton symbol.
A full permitted fiber allows retargeting the link marginal to any odd
vector while preserving each pair sum, hence both cycle marginals. -/
theorem retarget (enabled : Pairs → Q → Prop) (x : Pairs → Q → Bit)
    (v : Q → Bit) (p : Pairs) (full : ∀ j, enabled p j)
    (live : ∀ i j, ¬ enabled i j → x i j = 0)
    (old : ∑ j, ∑ i, x i j = 1) (target : ∑ j, v j = 1) :
    ∃ y : Pairs → Q → Bit,
      (∀ i j, ¬ enabled i j → y i j = 0) ∧
      (∀ i, ∑ j, y i j = ∑ j, x i j) ∧
      (∀ j, ∑ i, y i j = v j) := by
  classical
  let d : Q → Bit := fun j => v j - ∑ i, x i j
  have even : ∑ j, d j = 0 := by
    simp only [d, sum_sub_distrib, old, target, sub_self]
  refine ⟨fun i j => x i j + if i = p then d j else 0, ?_, ?_, ?_⟩
  · intro i j disabled
    have ne : i ≠ p := by
      intro h
      exact disabled (h.symm ▸ full j)
    simp [live i j disabled, ne]
  · intro i
    by_cases hp : i = p
    · simp [hp, sum_add_distrib, even]
    · simp [hp]
  · intro j
    rw [sum_add_distrib]
    simp [d]

/-- Independent endpoint changes glue any finite set of released links.
Validity includes totals, unreleased equalities and all cycle constraints. -/
theorem glue {E X : Type*} (valid : X → Prop) (matched : E → X → Prop)
    (s : Finset E) (x : X) (v : valid x)
    (step : ∀ e ∈ s, ∀ z, valid z → ∃ y, valid y ∧ matched e y ∧
      ∀ f, f ≠ e → matched f z → matched f y) :
    ∃ z, valid z ∧ ∀ e ∈ s, matched e z := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨x, v, by simp⟩
  | @insert e s ne ih =>
    obtain ⟨z,hz,prior⟩ := ih (fun f hf => step f (mem_insert_of_mem hf))
    obtain ⟨y,ok,here,keep⟩ := step e (mem_insert_self _ _) z hz
    refine ⟨y,ok,?_⟩
    intro f hf
    rcases mem_insert.mp hf with he | hs
    · exact he.symm ▸ here
    · exact keep f (fun h => ne (h ▸ hs)) (prior f hs)

/-- One extra batch on each bit bounds every nontop positive by the
batch-only label. The repair-only negative is the exact maximum too. -/
theorem selected {X : Type*} (pos neg : X → Prop) (p : X → ℕ)
    (top pin probe : X) (honest : pos pin) (failure : neg probe)
    (high : p probe ≤ p top) (beats : p pin < p probe)
    (paid : ∀ z, pos z → z ≠ top → p z ≤ p pin)
    (upper : ∀ z, neg z → p z ≤ p probe ∨ p z ≤ p pin) :
    (neg probe ∧ ∀ z, neg z → p z ≤ p probe) ∧
    (pos pin ∧ p pin < p probe ∧ ∀ z, pos z → p z < p probe → p z ≤ p pin) := by
  refine ⟨⟨failure, ?_⟩, honest, beats, ?_⟩
  · intro z hz
    rcases upper z hz with h | h
    · exact h
    · exact h.trans (le_of_lt beats)
  · intro z hz h
    exact paid z hz (fun hzt => by subst z; exact (not_lt_of_ge high) h)

#print axioms retarget
#print axioms glue
#print axioms selected
end Released
