import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Decode an arbitrary linear observation of each edge label.
The two endpoints can use unrelated tuple types. -/
namespace BandCheck
open Finset
abbrev Bit := ZMod 2

variable {X Y Q I : Type} [Fintype X] [Fintype Y] [Fintype Q] [Fintype I]
  [DecidableEq Q]

def marginal (a : X → Bit) (p : X → Q) (t : Q) : Bit :=
  ∑ x, if p x = t then a x else 0

theorem transport (a : X → Bit) (p : X → Q) (f : Q → Bit) :
    ∑ x, a x * f (p x) = ∑ t, marginal a p t * f t := by
  simp only [marginal, sum_mul]
  rw [sum_comm (s := (univ : Finset Q))]
  simp [ite_mul]

theorem agree {a : X → Bit} {b : Y → Bit} {p : X → Q} {q : Y → Q}
    (h : ∀ t, marginal a p t = marginal b q t) (f : Q → Bit) :
    ∑ x, a x * f (p x) = ∑ y, b y * f (q y) := by
  rw [transport, transport b q]
  simp only [h]

theorem sameMass {a : X → Bit} {b : Y → Bit} {p : X → Q} {q : Y → Q}
    (h : ∀ t, marginal a p t = marginal b q t) :
    ∑ x, a x = ∑ y, b y := by
  simpa using agree h (fun _ => 1)

omit [Fintype Q] [DecidableEq Q] in
/-- Only nonzero coefficients need obey a check. This includes a
unary input forced to zero and an inhomogeneous parity gate. -/
theorem check (a : X → Bit) (label : I → X → Q) (decode : I → Q → Bit)
    (rhs : Bit) (odd : ∑ x, a x = 1)
    (ok : ∀ x, a x ≠ 0 → ∑ i, decode i (label i x) = rhs) :
    ∑ i, (∑ x, a x * decode i (label i x)) = rhs := by
  rw [sum_comm]
  calc
    _ = ∑ x, a x * rhs := by
      refine sum_congr rfl ?_
      intro x _
      rw [← mul_sum]
      by_cases zero : a x = 0
      · simp [zero]
      · rw [ok x zero]
    _ = rhs := by rw [← sum_mul, odd, one_mul]

omit [Fintype Q] in
/-- Enabling any further tuples cannot destroy the one-tuple extension. -/
theorem chosen [DecidableEq X] (z : X) (p : X → Q) (allow : X → Prop)
    (hz : allow z) :
    ∃ a : X → Bit, (∀ x, a x ≠ 0 → allow x) ∧ ∑ x, a x = 1 ∧
       ∀ t, marginal a p t = if p z = t then 1 else 0 := by
  refine ⟨fun x => if z = x then 1 else 0, ?_, by simp, ?_⟩
  · intro x hx
    by_cases e : z = x
    · exact e ▸ hz
    · simp [e] at hx
  intro t
  unfold marginal
  rw [sum_eq_single z]
  · simp
  · intro y _ h
    simp [Ne.symm h]
  · simp

#print axioms transport
#print axioms agree
#print axioms sameMass
#print axioms check
#print axioms chosen
end BandCheck
