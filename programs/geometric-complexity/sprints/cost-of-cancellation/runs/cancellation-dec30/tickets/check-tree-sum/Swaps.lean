import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Logic.Equiv.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Ring

/-!
Take pullbacks on the row and column indices of *all* cross arrays.
The four permutations on one side are a common even transport composed
with id and the three pairwise products of disjoint transpositions.
Contributions to the equations from other coordinates have the form
L(row action) + R(column action). No positivity of signed sums is assumed.
-/

namespace TreeSwaps
variable {J T V : Type*} [DecidableEq J] [AddCommGroup V] [Module ℝ V]

noncomputable def signAt (a b x : J) : ℝ :=
  (if a = x then 1 else 0) - (if b = x then 1 else 0)

noncomputable def mix (g : Fin 4 → ℝ) : ℝ :=
  (g 0 - g 1 - g 2 + g 3) / 2

def family (a b : J) (B C ρ : Equiv.Perm J) (k : Fin 4) (x : J) : J :=
  if k = 0 then ρ x else
  if k = 1 then ρ (Equiv.swap a b (B x)) else
  if k = 2 then ρ (Equiv.swap a b (C x)) else ρ (B (C x))

/-- Exact behavior on one block given the two disjoint dummy swaps. -/
theorem simulate (a b : J) (B C ρ : Equiv.Perm J)
    (e : a ≠ b) (hb : B a = a ∧ B b = b) (hc : C a = a ∧ C b = b)
    (dis : ∀ x, B x = x ∨ C x = x) (x : J) (v : J → ℝ) :
    mix (fun k => v (family a b B C ρ k x)) =
      signAt a b x * (v (ρ a) - v (ρ b)) := by
  by_cases xa : x = a
  · subst x
    simp [mix, family, signAt, hb.1, hc.1, e.symm]
    ring
  by_cases xb : x = b
  · subst x
    simp [mix, family, signAt, hb.2, hc.2, e]
    ring
  have swap (D : Equiv.Perm J) (hd : D a = a ∧ D b = b) :
      Equiv.swap a b (D x) = D x := by
    exact Equiv.swap_apply_of_ne_of_ne
      (fun eq => xa (D.injective (eq.trans hd.1.symm)))
      (fun eq => xb (D.injective (eq.trans hd.2.symm)))
  have sx := Equiv.swap_apply_of_ne_of_ne xa xb
  simp only [mix, family, signAt, swap B hb, swap C hc, if_neg (Ne.symm xa), if_neg (Ne.symm xb)]
  rcases dis x with fix | fix
  · have h : B (C x) = C x := by
      rcases dis (C x) with h | h
      · exact h
      · rw [C.injective h]; exact fix
    simp [h, fix, sx]
  · simp [fix, sx]

noncomputable def linearMix {X : Type*} [AddCommGroup X] [Module ℝ X]
    (p : Fin 4 → X) : X := (2:ℝ)⁻¹ • (p 0 - p 1 - p 2 + p 3)

omit [DecidableEq J] in
theorem components (p : Fin 4 → T → J → J → ℝ) (t : T) (i j : J) :
    linearMix p t i j = mix (fun k => p k t i j) := by
  simp [linearMix, mix, div_eq_mul_inv, mul_comm]

/-- Compose two simulated differences. The other contributions to the
full equations may depend on either permutation separately. -/
theorem box (B : T → J → J → ℝ) (R C : Fin 4 → J → J)
    (o i j u v : J)
    (hr : ∀ x (g : J → ℝ), mix (fun k => g (R k x)) = signAt u o x * (g i - g o))
    (hc : ∀ x (g : J → ℝ), mix (fun k => g (C k x)) = signAt v o x * (g j - g o))
    (F : (T → J → J → ℝ) →ₗ[ℝ] V)
    (L D : Fin 4 → V) (rhs : V)
    (eq : ∀ r s, F (fun t x y => B t (R r x) (C s y)) + L r + D s = rhs) :
    F (fun t x y => (B t i j - B t i o - (B t o j - B t o o)) *
      (signAt u o x * signAt v o y)) = 0 := by
  let X := fun r s t x y => B t (R r x) (C s y)
  let Y := fun r => linearMix (X r)
  have fx (r s) : F (X r s) = rhs - D s - L r :=
    eq_sub_iff_add_eq.mpr (eq_sub_iff_add_eq.mpr (eq r s))
  have fy (r) : F (Y r) = linearMix (fun s => -D s) := by
    simp only [Y, linearMix, map_smul, map_add, map_sub, fx]
    congr 1
    abel
  have fz : F (linearMix Y) = 0 := by
    simp only [linearMix, map_smul, map_add, map_sub, fy, sub_self, zero_sub,
      neg_add_cancel, smul_zero]
  have e : linearMix Y = fun t x y =>
      (B t i j - B t i o - (B t o j - B t o o)) * (signAt u o x * signAt v o y) := by
    funext t x y
    have inside (r) : Y r t x y =
        signAt v o y * (B t (R r x) j - B t (R r x) o) := by
      rw [show Y r = linearMix (X r) from rfl, components]
      exact hc y (B t (R r x))
    rw [components]
    simp_rw [inside]
    rw [hr x (fun a => signAt v o y * (B t a j - B t a o))]
    ring
  rw [e] at fz
  exact fz

#print axioms simulate
#print axioms components
#print axioms box
end TreeSwaps
