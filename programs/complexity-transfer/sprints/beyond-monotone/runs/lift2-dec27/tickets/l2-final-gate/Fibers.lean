import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Gate.Fibers
open Finset

/-- u and v are endpoints of a score interval.  At every marked w
the integer curve b gains at least (y-w)/d before a later y. -/
theorem charge (d : ℕ) (b : ℕ → ℕ) (mono : Monotone b) (v : ℕ)
    (E : Finset ℕ) (u : ℕ) (uv : u ≤ v)
    (lower : ∀ w ∈ E, u ≤ w)
    (step : ∀ w ∈ E, ∃ y, w < y ∧ y ≤ v ∧ y + d*b w ≤ w + d*b y) :
    E.card + d*b u ≤ d*b v := by
  induction E using Finset.strongInductionOn generalizing u with
  | _ E ih =>
    by_cases ne : E.Nonempty
    · let w := E.min' ne
      have we : w ∈ E := E.min'_mem ne
      obtain ⟨y, wy, yv, pay⟩ := step w we
      let F := E.filter (fun x => y ≤ x)
      have fe : F ⊂ E := by
        refine ⟨filter_subset _ _, fun h => ?_⟩
        exact (not_le_of_gt wy) (mem_filter.mp (h we)).2
      have tail := ih F fe y yv (fun x hx => (mem_filter.mp hx).2)
        (fun x hx => step x (mem_filter.mp hx).1)
      have sub : E ⊆ Ico w y ∪ F := by
        intro x hx
        by_cases h : x < y
        · exact mem_union_left _ (mem_Ico.mpr ⟨E.min'_le x hx, h⟩)
        · exact mem_union_right _ (mem_filter.mpr ⟨hx, le_of_not_gt h⟩)
      have size := (card_le_card sub).trans (card_union_le _ _)
      rw [Nat.card_Ico] at size
      have ub := Nat.mul_le_mul_left d (mono (lower w we))
      omega
    · rw [Finset.not_nonempty_iff_eq_empty.mp ne, card_empty, zero_add]
      exact Nat.mul_le_mul_left d (mono uv)

theorem growth (b : ℕ → ℕ → ℕ) (d R v : ℕ)
    (rise : ∀ i w, i + 1 < R → w + d ≤ v → b i w + 1 ≤ b (i+1) (w+d))
    (i j w : ℕ) (lt : i + j < R) (room : w + j*d ≤ v) :
    b i w + j ≤ b (i+j) (w+j*d) := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Nat.succ_mul, ← Nat.add_assoc] at room ⊢
    have g := rise (i+j) (w+j*d) (by omega) room
    have prev := ih (by omega) (by omega)
    rw [← Nat.add_assoc i j 1, ← Nat.add_assoc w (j*d) d]
    omega

/-- A matched value at an earlier stage forces a later paid interval. -/
theorem marks (b : ℕ → ℕ → ℕ) (d R v : ℕ) (dpos : 0 < d)
    (rise : ∀ i w, i + 1 < R → w + d ≤ v → b i w + 1 ≤ b (i+1) (w+d))
    (i j w : ℕ) (ij : i < j) (lt : j < R) (room : w + (R-1)*d ≤ v)
    (repeat_at : b i w = b j w) :
    ∃ y, w < y ∧ y ≤ v ∧ y + d*b j w ≤ w + d*b j y := by
  have h := Nat.mul_le_mul_right d (show j-i ≤ R-1 by omega)
  have ok : w + (j-i)*d ≤ v := by omega
  have g := growth b d R v rise i (j-i) w (by omega) ok
  rw [Nat.add_sub_of_le ij.le, repeat_at] at g
  have p := Nat.mul_pos (Nat.sub_pos_of_lt ij) dpos
  have g' := Nat.mul_le_mul_left d g
  rw [Nat.mul_add, Nat.mul_comm d (j-i)] at g'
  exact ⟨_, by exact Nat.lt_add_of_pos_right p, ok, by omega⟩

/-- The product of total weights shrinks relative to any misordered pair.
U,V are the masses before an update, A,B the masses passing the test. -/
theorem product_step (R U V A B : ℕ)
    (bounded : A ≤ U) (pos : 0 < R)
    (gap : U*V + R*(B*U) ≤ R*(A*V)) :
    (2*R*U-A) * (2*R*V+B) ≤ (4*R^2-2)*(U*V) := by
  have h : A ≤ 2*R*U := bounded.trans (Nat.le_mul_of_pos_left U (by omega))
  have h' : 2 ≤ 4*R^2 := by
    have : 0 < R^2 := Nat.pow_pos pos
    omega
  rw [Nat.sub_mul, Nat.sub_mul]
  have e : 4*R^2*(U*V) + 2*(R*(B*U)) = 2*R*U*(2*R*V+B) := by ring
  have f : A*(2*R*V+B) = 2*(R*(A*V)) + A*B := by ring
  have hl := Nat.mul_le_mul_right (2*R*V+B) h
  have hr := Nat.mul_le_mul_right (U*V) h'
  omega

#print axioms charge
#print axioms growth
#print axioms marks
#print axioms product_step
end Gate.Fibers
