import Mathlib.Data.Bool.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic

namespace NameExclusions

/-- A guard successor at a reads b and a tested base bit.
    The predecessor at b copies a. Neither map reads its own output. -/
theorem guard (test b : Bool) : (test && !b) = b ↔ test = false ∧ b = false := by
  cases test <;> cases b <;> decide

variable {X I : Type}

/-- After projection onto a base with possible stray fixed tails, the
    remaining equations use disjoint cross-wired guards. -/
theorem onlyZero (f : X → X) (z : X) (t : I → X → Bool)
    (base : f z = z) (atZero : ∀ i, t i z = false)
    (cover : ∀ x, f x = x → x ≠ z → ∃ i, t i x = true)
    (x : X) (a b : I → Bool) :
    (f x = x ∧ (∀ i, a i = false) ∧ (∀ i, (t i x && !b i) = b i)) ↔
      x = z ∧ (∀ i, a i = false) ∧ (∀ i, b i = false) := by
  simp only [guard]
  constructor
  · rintro ⟨hx, ha, hb⟩
    refine ⟨?_, ha, fun i => (hb i).2⟩
    by_contra hn
    obtain ⟨i, hi⟩ := cover x hx hn
    exact Bool.noConfusion (hi.symm.trans (hb i).1)
  · rintro ⟨rfl, ha, hb⟩
    exact ⟨base, ha, fun i => ⟨atZero i, hb i⟩⟩

/-- Cross terms in the squared error of a two-step weight pair. -/
theorem residual (x y u v : ℝ)
    (cu : 0 ≤ (3*x/4)^2 - u^2) (cv : 0 ≤ (3*y/4)^2 - v^2) :
    x^2 + y^2 ≤ 16*((y-u)^2 + (x-v)^2) := by
  nlinarith only [cu, cv, sq_nonneg (3*y - 4*u), sq_nonneg (3*x - 4*v)]

end NameExclusions
#print axioms NameExclusions.guard
#print axioms NameExclusions.onlyZero
#print axioms NameExclusions.residual
