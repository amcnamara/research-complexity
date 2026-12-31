import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Module.Submodule.LinearMap
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ApexEnds
open Finset

section Avoid
variable {E : Type*} [AddCommGroup E] [Module ℝ E]
variable {n : ℕ}

/-- The first restriction leaves no horizontal direction in the
    intersection. -/
def Trans (V W : Submodule ℝ E) (h : E →ₗ[ℝ] ℝ) : Prop :=
  ∀ z ∈ V, z ∈ W → h z = 0 → z = 0

/-- Staying in the second restricted span implies these equations on
    fixed single coordinates. The height and singles have opposite signs. -/
def Hit (V W : Submodule ℝ E) (h : E →ₗ[ℝ] ℝ) (f : Fin n → E →ₗ[ℝ] ℝ)
    (bits : Finset (Fin n)) : Prop :=
  ∃ z ∈ V, z ∈ W ∧ z ≠ 0 ∧ ∀ i, f i z = if i ∈ bits then -h z else 0

theorem one_fix {V W : Submodule ℝ E} {h : E →ₗ[ℝ] ℝ} {f : Fin n → E →ₗ[ℝ] ℝ}
    {b c : Finset (Fin n)} (tr : Trans V W h)
    (hb : Hit V W h f b) (hc : Hit V W h f c) : b = c := by
  obtain ⟨x, xv, xw, xn, fx⟩ := hb
  obtain ⟨y, yv, yw, yn, fy⟩ := hc
  have hx : h x ≠ 0 := fun e => xn (tr x xv xw e)
  have hy : h y ≠ 0 := fun e => yn (tr y yv yw e)
  have sub : h y • x - h x • y = 0 := by
    apply tr
    · exact V.sub_mem (V.smul_mem _ xv) (V.smul_mem _ yv)
    · exact W.sub_mem (W.smul_mem _ xw) (W.smul_mem _ yw)
    · simp only [map_sub, map_smul, smul_eq_mul]
      ring
  ext i
  have eq := congrArg (f i) (sub_eq_zero.mp sub)
  simp only [map_smul, smul_eq_mul, fx, fy] at eq
  by_cases ib : i ∈ b <;> by_cases ic : i ∈ c <;> simp [ib,ic,hx,hy] at *

theorem avoid (vs : List (Submodule ℝ E)) (W : Submodule ℝ E)
    (h : E →ₗ[ℝ] ℝ) (f : Fin n → E →ₗ[ℝ] ℝ)
    (tr : ∀ v ∈ vs, Trans v W h) (cost : vs.length < 2^n) :
    ∃ b, ∀ v ∈ vs, ¬ Hit v W h f b := by
  classical
  have cover (us : List (Submodule ℝ E)) (t : ∀ v ∈ us, Trans v W h) :
      ∃ z : Finset (Finset (Fin n)), z.card ≤ us.length ∧
        ∀ v ∈ us, ∀ b, Hit v W h f b → b ∈ z := by
    induction us with
    | nil => exact ⟨∅, by simp, by simp⟩
    | cons v vs ih =>
      obtain ⟨z, size, prop⟩ := ih (fun u m => t u (List.mem_cons_of_mem _ m))
      let bad := univ.filter fun b => Hit v W h f b
      have small : bad.card ≤ 1 := by
        apply card_le_one.mpr
        intro i hi j hj
        exact one_fix (t v (by simp)) (mem_filter.mp hi).2 (mem_filter.mp hj).2
      refine ⟨bad ∪ z, (card_union_le _ _).trans ?_, ?_⟩
      · rw [List.length_cons]
        omega
      · intro u mem b hit
        rcases List.mem_cons.mp mem with rfl|m
        · exact mem_union.mpr (.inl (mem_filter.mpr ⟨mem_univ _,hit⟩))
        · exact mem_union.mpr (.inr (prop u m b hit))
  obtain ⟨z, size, prop⟩ := cover vs tr
  have hsize : z.card < (univ : Finset (Finset (Fin n))).card :=
    size.trans_lt (by simpa using cost)
  have miss : ∃ b, b ∉ z := by
    by_contra! ha
    exact (not_le.mpr hsize) (card_le_card (fun b _ => ha b))
  obtain ⟨b, hb⟩ := miss
  exact ⟨b, fun v m hv => hb (prop v m b hv)⟩
end Avoid

/-- A mark uses a square slack with a constant apex price. -/
theorem square (a t : ℝ) :
    t^2 - ((2*t-1)*a - a*(a-1)) = (a-t)^2 := by ring

/-- A single upper endpoint on all rows pays for a whole column.
    The positive length may depend on the column. -/
theorem above (p q len h : ℝ) (hpq : q = p - len*h^2) (pos : 0 < len) :
    (0 < p-q ↔ h ≠ 0) := by
  rw [hpq, sub_sub_cancel]
  exact ⟨fun a e => by simp [e] at a, fun e => mul_pos pos (sq_pos_of_ne_zero e)⟩

theorem below (p q len h : ℝ) (hpq : q = p + len*h^2)
    (pos : 0 < len) (feas : q ≤ p) : h = 0 := by
  by_contra nh
  linarith [mul_pos pos (sq_pos_of_ne_zero nh)]

theorem discrepancy (s a n : ℝ) (hs : 0 ≤ s) (hn : 0 ≤ n)
    (signs : s - 2*a ≤ Real.sqrt (n*s)) : s ≤ 4*a+n := by
  have root := Real.sq_sqrt (mul_nonneg hn hs)
  have bound : Real.sqrt (n*s) ≤ (s+n)/2 := by
    by_contra! bad
    nlinarith [sq_nonneg (s-n), mul_pos (show 0 < Real.sqrt (n*s)-(s+n)/2 by linarith)
      (show 0 < Real.sqrt (n*s)+(s+n)/2 by linarith)]
  linarith

#print axioms one_fix
#print axioms avoid
#print axioms square
#print axioms above
#print axioms below
#print axioms discrepancy
end ApexEnds
