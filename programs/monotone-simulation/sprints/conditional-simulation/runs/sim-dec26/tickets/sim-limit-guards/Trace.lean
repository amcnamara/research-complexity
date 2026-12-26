import Mathlib.Data.Finset.Basic
import Mathlib.Data.Finset.Filter
import Mathlib.Data.Finset.Union
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Erasing a petal and the cost of a restricted guard. -/
namespace GuardTrace

variable {E V : Type} [DecidableEq V]

/-- Keep edges internal to the named vertex set. -/
def traceOn (ends : E → Finset V) (T : Finset E) (S : Finset V) : Finset E :=
  T.filter (fun e => ends e ⊆ S)

theorem mem_trace (ends : E → Finset V) (T : Finset E) (S : Finset V) (e : E) :
    e ∈ traceOn ends T S ↔ e ∈ T ∧ ends e ⊆ S := by
  simp only [traceOn, Finset.mem_filter]

/-- A candidate whose external vertices were all erased has a strict
    subterm of any common-trace image extending outside the core. -/
theorem petal (ends : E → Finset V) (T U : Finset E) (S R : Finset V)
    (common : traceOn ends T S = traceOn ends U S)
    (erased : ∀ e ∈ U, ∀ a ∈ ends e, a ∈ R → a ∈ S)
    (edge : E) (live : edge ∈ traceOn ends T R) (out : ¬ ends edge ⊆ S) :
    traceOn ends U R ⊂ traceOn ends T R := by
  have inside : ∀ e ∈ traceOn ends U R, ends e ⊆ S := by
    intro e he a ha
    obtain ⟨hu, hr⟩ := (mem_trace _ _ _ _).mp he
    exact erased e hu a ha (hr ha)
  constructor
  · intro e he
    obtain ⟨hu, hr⟩ := (mem_trace _ _ _ _).mp he
    have h : e ∈ traceOn ends T S := by
      rw [common]
      exact (mem_trace _ _ _ _).mpr ⟨hu, inside e he⟩
    exact (mem_trace _ _ _ _).mpr ⟨((mem_trace _ _ _ _).mp h).1, hr⟩
  · intro h
    exact out (inside edge (h live))

/-- Minimal images reaching outside the core force a surviving vertex
    off the core in every candidate. -/
theorem hit (ends : E → Finset V) (T U : Finset E) (S R : Finset V)
    (common : traceOn ends T S = traceOn ends U S)
    (minimal : ¬ traceOn ends U R ⊂ traceOn ends T R)
    (edge : E) (live : edge ∈ traceOn ends T R) (out : ¬ ends edge ⊆ S) :
    ∃ e ∈ U, ∃ a ∈ ends e, a ∈ R ∧ a ∉ S := by
  by_contra h
  apply minimal
  apply petal ends T U S R common _ edge live out
  intro e he a ha hr
  by_contra hs
  exact h ⟨e, he, a, ha, hr, hs⟩

/-- Separate endpoint gap using an upper bound on the mean residual support. -/
theorem gap (gamma cost delta eps y n : ℝ) (bias : gamma ≤ y - n)
    (budget : cost * delta ≤ gamma - eps) :
    eps ≤ y - (n + cost * delta) := by
  linarith

#print axioms petal
#print axioms hit
#print axioms gap

end GuardTrace
