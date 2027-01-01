import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Module
import Mathlib.Tactic.Ring

namespace ExteriorTests
open Polynomial

/-- One step in adding unary squares of a prescribed product defect. -/
theorem defect (u a : ℝ) :
    (1 - u^2) + u^2 * (1 - a^2) = 1 - (u*a)^2 := by ring

/-- On an observed fiber the positive exterior scale cancels. -/
theorem recover {I : Type} [Fintype I] (t g : I → ℝ)
    (inj : Function.Injective t) (nz : ∀ i, g i ≠ 0)
    (P : ℝ[X]) (deg : P.natDegree < Fintype.card I) (c : ℝ)
    (h : ∀ i, g i * (c + P.eval (t i)) = g i * c) :
    ∀ k, P.coeff k = 0 := by
  have he : ∀ i, P.eval (t i) = 0 := by
    intro i
    exact add_left_cancel ((mul_left_cancel₀ (nz i) (h i)).trans (add_zero c).symm)
  rw [eq_zero_of_natDegree_lt_card_of_eval_eq_zero P inj he deg]
  simp

/-- The positive exterior coefficient makes a linear restriction faithful. -/
theorem faithful {V W : Type} [AddCommGroup V] [Module ℝ V] [AddCommGroup W]
    [Module ℝ W] (L : V →ₗ[ℝ] W) (e : V → ℝ) (p : W → ℝ) (b : ℝ)
    (hb : b ≠ 0) (hp : p 0 = 0) (he : ∀ u, e u = 0 → u = 0)
    (h : ∀ u, p (L u) = b * e u) : Function.Injective L := by
  intro u v huv
  apply sub_eq_zero.mp
  apply he
  have hk := h (u - v)
  rw [map_sub, huv, sub_self, hp] at hk
  exact (mul_eq_zero.mp hk.symm).resolve_left hb

/-- A pencil contained in finitely many lines cannot have independent generators. -/
theorem finite_lines {V I : Type} [AddCommGroup V] [Module ℝ V] [Finite I]
    (r : I → V) (x y : V)
    (h : ∀ t : ℝ, ∃ i a, x + t • y = (a : ℝ) • r i)
    (ind : ∀ a b : ℝ, a • x + b • y = 0 → a = 0 ∧ b = 0) : False := by
  choose i a ha using h
  letI : Infinite ℝ := Infinite.of_injective (fun n : ℕ => (n : ℝ)) Nat.cast_injective
  obtain ⟨s,t,hst,he⟩ := Finite.exists_ne_map_eq_of_infinite i
  have hz : (a t - a s) • x + (a t*s - a s*t) • y = 0 := by
    calc
      _ = a t • (x+s • y) - a s • (x+t • y) := by module
      _ = 0 := by rw [ha s, ha t, he, smul_comm (a t) (a s), sub_self]
  obtain ⟨h₁,h₂⟩ := ind _ _ hz
  rw [sub_eq_zero.mp h₁, ← mul_sub] at h₂
  have has := (mul_eq_zero.mp h₂).resolve_right (sub_ne_zero.mpr hst)
  have hx := ha s
  rw [has, zero_smul] at hx
  exact one_ne_zero (ind 1 s (by simpa using hx)).1

#print axioms defect
#print axioms recover
#print axioms faithful
#print axioms finite_lines
end ExteriorTests
