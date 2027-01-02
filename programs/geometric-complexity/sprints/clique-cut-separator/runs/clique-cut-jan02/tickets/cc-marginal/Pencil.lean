import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

open Polynomial

namespace MarginalPencil

variable {Word Level : Type*}

/-- Substitute t = q(x) + u w(x) into a sum in u with coefficients
    depending polynomially on t, in order of increasing powers of u. -/
noncomputable def substitute (q w : Word → ℝ) (x : Word) : List (Word → ℝ[X]) → ℝ[X]
  | [] => 0
  | p :: ps => (p x).comp (C (q x) + X * C (w x)) + X * substitute q w x ps

/-- Each level is a uniqueness set for this coefficient space. -/
def determines (q : Word → ℝ) (t : ℝ) (p : Word → ℝ[X]) : Prop :=
  (∀ x, q x = t → (p x).eval t = 0) → ∀ x, (p x).eval t = 0

/-- The vanishing on the perturbed locus forces every coefficient to
    vanish. This statement takes the combinatorial uniqueness step as input. -/
theorem rigidity [Fintype Level] (q w : Word → ℝ) (t : Level → ℝ)
    (ht : Function.Injective t) (ps : List (Word → ℝ[X]))
    (span : ∀ p ∈ ps, ∀ l, determines q (t l) p)
    (deg : ∀ p ∈ ps, ∀ x, (p x).natDegree < Fintype.card Level)
    (vanish : ∀ x, substitute q w x ps = 0) :
    ∀ p ∈ ps, ∀ x, p x = 0 := by
  induction ps with
  | nil => simp
  | cons p ps ih =>
    have htop (x : Word) : (p x).eval (q x) = 0 := by
      have e := congrArg (eval 0) (vanish x)
      simpa [substitute, eval_comp] using e
    have hp (x : Word) : p x = 0 := by
      apply eq_zero_of_natDegree_lt_card_of_eval_eq_zero _ ht _ (deg p (by simp) x)
      intro l
      apply span p (by simp) l _ x
      intro y hy
      rw [← hy]
      exact htop y
    have tail (x : Word) : substitute q w x ps = 0 := by
      have hmul : X * substitute q w x ps = 0 := by
        simpa [substitute, hp x] using vanish x
      exact (mul_eq_zero.mp hmul).resolve_left X_ne_zero
    intro f hf
    rcases List.mem_cons.mp hf with he | he
    · subst f
      exact hp
    · exact ih (fun g hg => span g (by simp [hg])) (fun g hg => deg g (by simp [hg]))
        tail f he

/-- Swapping two unit weights for one unit at the next position. -/
theorem carries (a : ℕ → ℝ) (b : ℕ)
    (h : ∀ j, j + 1 < b → a (j+1) = a j + a j) :
    ∀ j, j < b → a j = 2^j * a 0 := by
  intro j
  induction j with
  | zero => simp
  | succ j ih =>
    intro hj
    rw [h j hj, ih (Nat.lt_of_succ_lt hj), pow_succ]
    linarith

#print axioms rigidity
#print axioms carries
end MarginalPencil
