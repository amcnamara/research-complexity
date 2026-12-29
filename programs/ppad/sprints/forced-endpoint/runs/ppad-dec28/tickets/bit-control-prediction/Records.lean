import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! A shared feasible record, correctness of a cut read and the
posterior loss calculation for a bounded number of remaining pieces. -/
namespace ControlRecords
open Finset
open scoped Classical
noncomputable section
variable {I C E : Type} [Fintype I] [Fintype C]

def flag (p : Prop) : ℝ := if p then 1 else 0

/-- The sets of forbidden copy numbers need not be independent. -/
theorem common (blocked : I → C → Prop) (b : ℝ)
    (small : ∀ i, ∑ j, flag (blocked i j) ≤ b)
    (enough : Fintype.card I * b < (Fintype.card C : ℝ)) :
    ∃ j, ∀ i, ¬ blocked i j := by
  by_contra! all
  have h (j : C) : (1:ℝ) ≤ ∑ i, flag (blocked i j) := by
    obtain ⟨i, hi⟩ := all j
    have t := single_le_sum (f := fun l => flag (blocked l j))
      (fun _ _ => by simp only [flag]; split <;> simp) (mem_univ i)
    simpa [flag, hi] using t
  apply not_le.mpr enough
  calc
    _ = ∑ _j : C, (1:ℝ) := by simp
    _ ≤ ∑ j, ∑ i, flag (blocked i j) := sum_le_sum fun j _ => h j
    _ = ∑ i, ∑ j, flag (blocked i j) := sum_comm
    _ ≤ ∑ _i : I, b := sum_le_sum fun i _ => small i
    _ = _ := by simp

omit [Fintype I] [Fintype C] in
/-- One bin exposes at most one record. A candidate on a crossing edge can
be recovered from a cut read, then checked on all bins it requires. -/
theorem expose (read : I → Prop) (value : I → Option C) (edge : C → E)
    (need : C → I → Prop) (cross : E → Prop)
    (met : ∀ j, cross (edge j) → ∃ i, read i ∧ need j i)
    (e : E) (he : cross e) :
    (∃ j, edge j = e ∧ ∀ i, need j i → value i = some j) ↔
    (∃ i j, read i ∧ value i = some j ∧ edge j = e ∧
      ∀ l, need j l → value l = some j) := by
  constructor
  · rintro ⟨j, rfl, h⟩
    obtain ⟨i, a, b⟩ := met j he
    exact ⟨i,j,a,h i b,rfl,h⟩
  · rintro ⟨_,j,_,_,a,b⟩
    exact ⟨j,a,b⟩

omit [Fintype I] [Fintype C] in
theorem conflict (value : I → Option C) (need : C → I → Prop)
    (overlap : ∀ j k, ∃ i, need j i ∧ need k i)
    (j k : C) (p : ∀ i, need j i → value i = some j)
    (q : ∀ i, need k i → value i = some k) :
    j = k := by
  obtain ⟨i,a,b⟩ := overlap j k
  exact Option.some.inj ((p i a).symm.trans (q i b))

/-- A short remaining list on a light history makes a fixed saving.
The quantities are normalized by the partition length. -/
theorem saving (reads residual : ℝ) (few : reads ≤ 1/5)
    (cheap : residual ≤ 1/64) : 3/4 ≤ 1 - (reads + residual) := by
  linarith

theorem blockBudget (paid heavy short : ℝ)
    (direct : paid ≤ 3/80)
    (cost : heavy/5 ≤ paid)
    (rest : short ≤ 1/32) : heavy + short ≤ 7/32 := by
  linarith

#print axioms common
#print axioms expose
#print axioms conflict
#print axioms saving
#print axioms blockBudget
end
end ControlRecords
