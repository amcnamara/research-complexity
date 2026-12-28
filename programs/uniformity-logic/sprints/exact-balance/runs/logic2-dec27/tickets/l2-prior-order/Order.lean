import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Field.Rat

/-!
A signed coefficient vector on binary words lifts to a signed vector on
orders of distinct names. The insertion count is for one specific omitted
name. At one more level the incidence matrix of a horizontal move gives the
two orientations of the same sum. This file isolates these algebraic steps.
-/

namespace OrderFibre
open Finset

abbrev Word (m : ℕ) := Fin m → Bool
variable {k : ℕ}

def put {X : Type*} (i : Fin (k+1)) (x : X) (u : Fin k → X) : Fin (k+1) → X :=
  Fin.insertNth (α := fun _ => X) i x u

def killed (f : Word (k+1) → ℚ) : Prop :=
  ∀ (a : Bool) (u : Word k), ∑ i : Fin (k+1), f (put i a u) = 0

theorem namedInsertion {X : Type*} (f : Word (k+1) → ℚ) (hf : killed f)
    (colour : X → Bool) (x : X) (u : Fin k → X) (scale : ℚ) :
    ∑ i : Fin (k+1), scale * f (colour ∘ put i x u) = 0 := by
  have eq : ∀ i : Fin (k+1), colour ∘ put i x u =
      put i (colour x) (colour ∘ u) := by
    intro i
    unfold put
    apply Fin.eq_insertNth_iff.mpr
    constructor
    · simp
    · funext j
      simp [Fin.removeNth]
  simp_rw [eq]
  rw [← mul_sum, hf, mul_zero]

/-- Reading the same horizontal edge from its two ends.
The row and column sums can incorporate all the retained names. -/
def transported (n : ℕ) (p : Word (k+1) → ℚ) : Prop :=
  ∀ (i : Fin (k+1)) (u : Word k), ∃ m : Fin n → Fin n → ℚ,
    p (put i false u) = ∑ x, ∑ y, m x y ∧
    p (put i true u)  = ∑ y, ∑ x, m x y

theorem flat {n : ℕ} {p : Word (k+1) → ℚ} (hp : transported n p)
    (w v : Word (k+1)) : p w = p v := by
  have step : ∀ (w : Word (k+1)) (i : Fin (k+1)) (a : Bool),
      p w = p (Function.update w i a) := by
    intro t i a
    let u : Word k := Fin.removeNth (α := fun _ => Bool) i t
    obtain ⟨m, left, right⟩ := hp i u
    have same : p (put i false u) = p (put i true u) :=
      left.trans ((sum_comm (f := m)).trans right.symm)
    have all : ∀ b c, p (put i b u) = p (put i c u) := by
      intro b c
      cases b <;> cases c <;> first | rfl | exact same | exact same.symm
    simpa only [put, u, Fin.insertNth_self_removeNth, Fin.insertNth_removeNth]
      using all (t i) a
  have aux : ∀ s : Finset (Fin (k+1)), ∀ t : Word (k+1),
      (∀ i, i ∉ s → t i = v i) → p t = p v := by
    intro s
    induction s using Finset.induction_on with
    | empty =>
      intro t h
      exact congrArg p (funext fun i => h i (by simp))
    | @insert i s _ ih =>
      intro t h
      apply (step t i (v i)).trans
      apply ih
      intro j hj
      by_cases he : j = i
      · subst j
        exact Function.update_self ..
      · rw [Function.update_of_ne he]
        exact h j (by simp [hj, he])
  exact aux univ w (by simp)

theorem rigid {n : ℕ} {p q : Word (k+1) → ℚ}
    (hp : transported n p) (hq : transported n q)
    (hf : killed (fun w => p w - q w)) : p = q := by
  funext w
  have h := hf false (fun _ => false)
  have he : ∀ i : Fin (k+1), p (put i false (fun _ => false)) -
      q (put i false (fun _ => false)) = p w - q w :=
    fun _ => congrArg₂ (· - ·) (flat hp _ w) (flat hq _ w)
  simp_rw [he] at h
  simpa only [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, mul_eq_zero,
    Nat.cast_eq_zero, Nat.succ_ne_zero, false_or, sub_eq_zero] using h

#print axioms namedInsertion
#print axioms flat
#print axioms rigid
end OrderFibre
