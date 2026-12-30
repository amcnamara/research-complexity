import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace PrefixFaces

/-- Minimum on a sum splits even if a point has many decompositions.
The second price is independent of the mask. -/
theorem split (x y hx hy : ℝ) (a : hx ≤ x) (b : hy ≤ y) :
    x+y = hx+hy ↔ x = hx ∧ y = hy := by
  constructor
  · intro h
    constructor <;> linarith
  · rintro ⟨rfl, rfl⟩
    rfl

/-- A positive first difference with small total tail suffices.
Use this at every truncation that includes the first difference. -/
theorem first_gap {ι : Type*} (s : Finset ι) (tail : ι → ℝ) (δ w ε M : ℝ)
    (hw : 0 < w)
    (h : ∀ i ∈ s, -(w*ε*M) ≤ tail i)
    (small : (s.card:ℝ)*ε*M < δ) :
    0 < w*δ + ∑ i ∈ s, tail i := by
  have hh : ∑ _i ∈ s, -(w*ε*M) ≤ ∑ i ∈ s, tail i := sum_le_sum h
  rw [sum_const, nsmul_eq_mul] at hh
  linarith only [hh, mul_lt_mul_of_pos_left small hw]

def cell (x y u : Bool) : ℝ := if x = u ∧ y = u then 1 else 0

/-- One visible mask inequality at a one-selector atom. -/
theorem binary (x y u : Bool) :
    (if x then (1:ℝ) else 0) * (if y then (1:ℝ) else 0) -
      (if u then 0 else (if x then (1:ℝ) else 0) + (if y then (1:ℝ) else 0) - 1)
      = cell x y u := by
  cases x <;> cases y <;> cases u <;> norm_num [cell]

abbrev Word (m : ℕ) := Fin m → Bool

variable {m : ℕ}

def agrees (a : Fin m) (x y : Word m) : Prop := ∀ r < a, x r = y r

/-- Earlier entries in row-major order. -/
def prior (a b : Fin m) (e : Fin m × Fin m) : Prop :=
  e.1 < a ∨ (e.1 = a ∧ e.2 < b)

def avoid (a : Fin m) (α β : Word m) (e : Fin m × Fin m) : Bool :=
  if e.1 < a then !(α e.1) else !(β e.2)

/-- The two prefixes kill all higher-priority mask cells. -/
theorem earlier (a b : Fin m) (x y α β : Word m)
    (hx : agrees a x α) (hy : agrees b y β)
    (e : Fin m × Fin m) (he : prior a b e) :
    cell (x e.1) (y e.2) (avoid a α β e) = 0 := by
  rcases he with h | ⟨h, k⟩
  · simp [cell, avoid, h, hx _ h]
  · have g : ¬ e.1 < a := by simp [h]
    simp [cell, avoid, g, hy _ k]

theorem pure_target (a b : Fin m) (x y α β : Word m) (u : Bool)
    (hx : agrees a x α) (hy : agrees b y β)
    (s : Finset (Fin m × Fin m)) (hs : ∀ e ∈ s, prior a b e)
    (w : Fin m × Fin m → ℝ) (t : ℝ) :
    (∑ e ∈ s, w e * cell (x e.1) (y e.2) (avoid a α β e)) + t*cell (x a) (y b) u =
      if x a = u ∧ y b = u then t else 0 := by
  rw [sum_eq_zero (fun e he => by rw [earlier a b x y α β hx hy e (hs e he), mul_zero])]
  by_cases hit : x a = u ∧ y b = u <;> simp [cell, hit]

/-- One fixed support must force both next bits, even if we reveal
the entire opposite word when asking for either prediction. -/
theorem forced (S : Word m → Word m → Prop) (a b : Fin m)
    (x y α β : Word m) (u : Bool)
    (hx : agrees a x α) (hy : agrees b y β) (hit : S x y)
    (safe : ∀ x' y', S x' y' → agrees a x' α → agrees b y' β →
        x' a = u ∧ y' b = u) :
    (∀ x', S x' y → agrees a x' x → x' a = x a) ∧
    (∀ y', S x y' → agrees b y' y → y' b = y b) := by
  obtain ⟨hu, hv⟩ := safe x y hit hx hy
  constructor
  · intro x' h h'
    exact (safe x' y h (fun i hi => (h' i hi).trans (hx i hi)) hy).1.trans hu.symm
  · intro y' h h'
    exact (safe x y' h hx (fun i hi => (h' i hi).trans (hy i hi))).2.trans hv.symm

#print axioms split
#print axioms first_gap
#print axioms binary
#print axioms earlier
#print axioms pure_target
#print axioms forced

end PrefixFaces
