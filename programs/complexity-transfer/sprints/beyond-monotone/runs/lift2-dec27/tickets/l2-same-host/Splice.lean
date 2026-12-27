import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FinCases

/-! The connected-slope splice obstruction. A is the binary incidence
    matrix with inactive columns zeroed out. R is the second shore. -/
namespace Splice

open Finset
abbrev Bit := ZMod 2

variable {V E : Type} [Fintype V] [Fintype E] [DecidableEq V]

def divAt (A : V → E → Bit) (x : E → Bit) (v : V) : Bit :=
  ∑ e, A v e * x e

def crossing (A : V → E → Bit) (R : Finset V) (δ : E → Bit) : Bit :=
  ∑ e, (∑ v ∈ R, A v e) * δ e

def splice (R : Finset V) (x δ : E → Bit) : V → E → Bit :=
  fun v e => if v ∈ R then x e + δ e else x e

theorem same (b : Bit) : b + b = 0 := by
  fin_cases b <;> decide

/-- The even-demand hypothesis holds by leaf elimination on a
    connected spanning set of active edges. -/
theorem fits (A : V → E → Bit) (R : Finset V) (c : V → Bit)
    (odd : ∑ v, c v = 1)
    (solve : ∀ r : V → Bit, ∑ v, r v = 0 → ∃ x, ∀ v, divAt A x v = r v)
    (δ : E → Bit) (flip : crossing A R δ = 1) :
    ∃ x, ∀ v, divAt A (splice R x δ v) v = c v := by
  let r : V → Bit := fun v => c v + if v ∈ R then divAt A δ v else 0
  have cut : ∑ v ∈ R, divAt A δ v = crossing A R δ := by
    unfold divAt crossing
    rw [sum_comm]
    simp_rw [sum_mul]
  have even : ∑ v, r v = 0 := by
    unfold r
    rw [sum_add_distrib, odd, ← sum_filter]
    have eq : univ.filter (fun v => v ∈ R) = R := by ext; simp
    rw [eq, cut, flip, same]
  obtain ⟨x, hx⟩ := solve r even
  refine ⟨x, fun v => ?_⟩
  have h := hx v
  by_cases hv : v ∈ R
  · simp only [r, hv, ↓reduceIte] at h
    have eq : divAt A (splice R x δ v) v = divAt A x v + divAt A δ v := by
      simp only [divAt, splice, hv, ↓reduceIte, mul_add, sum_add_distrib]
    rw [eq, h, add_assoc, same, add_zero]
  · simp only [r, hv, ↓reduceIte, add_zero] at h
    simpa only [divAt, splice, hv, ↓reduceIte] using h

/-- A rejected column contains no accepted splice. The conclusion
    constrains the crossing part of every universally accepted difference. -/
theorem orthogonal (A : V → E → Bit) (R : Finset V) (c : V → Bit)
    (odd : ∑ v, c v = 1)
    (solve : ∀ r : V → Bit, ∑ v, r v = 0 → ∃ x, ∀ v, divAt A x v = r v)
    (pass : (V → E → Bit) → Prop)
    (reject : ∀ z, (∀ v, divAt A (z v) v = c v) → ¬ pass z)
    (δ : E → Bit) (accepted : ∀ x, pass (splice R x δ)) :
    crossing A R δ = 0 := by
  by_contra nz
  have flip : crossing A R δ = 1 := by
    generalize crossing A R δ = b at *
    fin_cases b <;> first | rfl | exact (nz rfl).elim
  obtain ⟨x, hx⟩ := fits A R c odd solve δ flip
  exact reject _ hx (accepted x)

#print axioms fits
#print axioms orthogonal
end Splice
