import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Order.Basic
import Mathlib.Tactic.Linarith

/- A single bound for determinants built from all physical reference
   slopes. An arbitrary subset of the rows may be fixed in advance. -/
namespace TraceMinors
open Matrix
variable {I : Type} [Fintype I] [DecidableEq I]

def Cap (fixed : Set I) (T : I → I → ℤ) (S : Set (I → ℤ)) (b : ℤ) :=
  ∀ A : Matrix I I ℤ, (∀ i ∈ fixed, A i = T i) →
    (∀ i ∉ fixed, A i ∈ S) → |A.det| ≤ b

theorem extend {fixed : Set I} {T : I → I → ℤ} {S : Set (I → ℤ)} {b : ℤ}
    (h : Cap fixed T S b) (hb : 0 ≤ b) (u v : I → ℤ) (hu : u ∈ S) (hv : v ∈ S) :
    Cap fixed T (insert (u+v) S) (2*b) := by
  classical
  intro A stay rows
  by_cases all : ∀ i ∉ fixed, A i ∈ S
  · exact (h A stay all).trans (by linarith)
  simp only [not_forall, _root_.not_imp] at all
  obtain ⟨i,hi,new⟩ := all
  have eq : A i = u+v := (Set.mem_insert_iff.mp (rows i hi)).resolve_right new
  by_cases dup : ∃ j, i ≠ j ∧ A i = A j
  · obtain ⟨j,ne,copy⟩ := dup
    rw [det_zero_of_row_eq ne copy, abs_zero]
    linarith
  have earlier : ∀ w ∈ S, |(A.updateRow i w).det| ≤ b := by
    intro w hw
    apply h
    · intro j hj
      have ne : j ≠ i := by rintro rfl; exact hi hj
      rw [updateRow_ne ne,stay j hj]
    · intro j hj
      by_cases ne : j = i
      · subst j
        simpa only [updateRow_self] using hw
      rw [updateRow_ne ne]
      apply (Set.mem_insert_iff.mp (rows j hj)).resolve_left
      intro same
      exact dup ⟨j,Ne.symm ne,eq.trans same.symm⟩
  calc
    |A.det| = |(A.updateRow i (u+v)).det| := by rw [← eq, updateRow_eq_self]
    _ ≤ |(A.updateRow i u).det| + |(A.updateRow i v).det| := by
      rw [det_updateRow_add]
      exact abs_add_le _ _
    _ ≤ 2*b := by linarith [earlier u hu,earlier v hv]

inductive Pool (base : Set (I → ℤ)) : ℕ → Set (I → ℤ) → Prop
  | start : Pool base 0 base
  | add {n S} {u v : I → ℤ} (h : Pool base n S) (hu : u ∈ S) (hv : v ∈ S) :
      Pool base (n+1) (insert (u+v) S)

theorem shared {base S : Set (I → ℤ)} {n : ℕ} (built : Pool base n S)
    {fixed : Set I} {T : I → I → ℤ} {b : ℤ}
    (h : Cap fixed T base b) (hb : 0 ≤ b) :
    Cap fixed T S (2^n*b) := by
  induction built with
  | start => simpa using h
  | @add n S u v _ hu hv ih =>
    rw [pow_succ',mul_assoc]
    exact extend ih (mul_nonneg (by positivity) hb) u v hu hv

theorem sparseFactor (j q : ℕ) :
    2^q * j.factorial ≤ max (j+q).factorial (2^(j+q)) := by
  by_cases z : j = 0
  · subst j
    simp
  apply le_trans _ (le_max_left _ _)
  induction q with
  | zero => simp
  | succ q ih =>
    rw [pow_succ', mul_assoc, ← Nat.add_assoc, Nat.factorial_succ]
    exact Nat.mul_le_mul (by omega) ih

/-- The price reading cannot approach the hidden wedge inside the budget. -/
theorem away (u t p : ℝ) (pos : 0 ≤ p) (cap : |t| ≤ p)
    (integral : u = 0 ∨ 1 ≤ |u|) : |t| ≤ |4*p*u-t| := by
  rcases integral with h|h
  · simp [h]
  have large : 4*p ≤ |4*p*u| := by
    rw [abs_mul,abs_of_nonneg (by linarith : 0 ≤ 4*p)]
    simpa using mul_le_mul_of_nonneg_left h (by linarith : 0 ≤ 4*p)
  have tri := abs_add_le (4*p*u-t) t
  rw [sub_add_cancel] at tri
  linarith

theorem openSide (h K t d x : ℝ) (kh : 0 < K) (pos : 0 < h)
    (diff : |t| ≤ d) (bound : -h ≤ x) :
    0 < 2*h+16*K*(2*d-|t|) ∧ 0 < x+(2*h+16*K*(2*d-|t|)) := by
  have mul := mul_nonneg (by linarith : 0 ≤ 16*K)
    (by linarith [abs_nonneg t] : 0 ≤ 2*d-|t|)
  constructor <;> linarith

theorem hidden (K t d x : ℝ) (kh : 0 < K) (pos : 0 < |t|)
    (small : 4*d ≤ |t|) (bound : x ≤ K*|t|) :
    2*(K*|t|)+16*K*(2*d-|t|) < 0 ∧ x+(2*(K*|t|)+16*K*(2*d-|t|)) < 0 := by
  have mul := mul_le_mul_of_nonneg_left small kh.le
  have hp := mul_pos kh pos
  constructor <;> linarith

#print axioms extend
#print axioms shared
#print axioms sparseFactor
#print axioms away
#print axioms openSide
#print axioms hidden
end TraceMinors
