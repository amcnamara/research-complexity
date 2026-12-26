import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Conditioned
open Finset

/-- On either final histogram the product of the normalized factors
    has two-sided control, including the empty product. -/
theorem tilt {I : Type} (s : Finset I) (f : I → ℝ) (e : ℝ)
    (he : 0 ≤ e) (small : (s.card : ℝ)*e ≤ 1/2)
    (step : ∀ i ∈ s, 1-e ≤ f i ∧ f i ≤ 1+e) :
    1-(s.card : ℝ)*e ≤ ∏ i ∈ s, f i ∧
    ∏ i ∈ s, f i ≤ 1+2*((s.card : ℝ)*e) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [card_insert_of_not_mem hi, Nat.cast_add, Nat.cast_one] at small ⊢
    have nn := mul_nonneg (Nat.cast_nonneg (α := ℝ) s.card) he
    obtain ⟨l,u⟩ := ih (by linarith) (fun j hj => step j (mem_insert_of_mem hj))
    obtain ⟨a,b⟩ := step i (mem_insert_self i s)
    rw [prod_insert hi]
    constructor
    · have h := mul_le_mul a l (by linarith) (by linarith)
      nlinarith [mul_nonneg nn he]
    · have h := mul_le_mul b u (by linarith) (by linarith)
      nlinarith [mul_le_mul_of_nonneg_right small he, sq_nonneg e]

/-- Comparing a common proof event to any choice of later marginal.
    The hard law inequality is applied to the same positive wiring. -/
theorem pass (low bad hit start common later miss err c d : ℝ)
    (reverse : c*(low-bad) ≤ hit)
    (gap : hit ≤ start+err)
    (persist : start ≤ common)
    (subevent : common ≤ later)
    (forward : later ≤ d*miss+bad) :
    c*low ≤ d*miss+(1+c)*bad+err := by
  linarith

/-- After raising coordinates the same proof survives if those
    coordinates had their negative rails masked. -/
theorem sameProof {E : Type} (P T low high mask : Set E)
    (hp : P ⊆ low) (ht : Disjoint T (low ∪ mask))
    (up : low ⊆ high) (room : high ⊆ low ∪ mask) :
    P ⊆ high ∧ Disjoint T high :=
  ⟨hp.trans up, ht.mono_right room⟩

#print axioms tilt
#print axioms pass
#print axioms sameProof
end Conditioned
