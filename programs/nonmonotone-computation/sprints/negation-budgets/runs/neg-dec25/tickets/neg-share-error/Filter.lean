import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Ring

/-!
The global linear correction in repair.md. For applications X is the
tournament cube, flip changes one comparison, χ is a Walsh character
and tag records the edges present in its index. Only permutation of
atoms and character signs are required. Paths may have different lengths.
-/
noncomputable section
namespace RowFilter

open Finset
variable {X I J : Type*} [Fintype X]

def mass (v : X → ℝ) := ∑ x, |v x|
def coeff (χ v : X → ℝ) := ∑ x, χ x * v x

def cut (σ : Equiv.Perm X) (b : Bool) (v : X → ℝ) (x : X) : ℝ :=
  (v x + (if b then -v (σ.symm x) else v (σ.symm x))) / 2

theorem cut_bound (σ : Equiv.Perm X) (b : Bool) (v : X → ℝ) :
    mass (cut σ b v) ≤ mass v := by
  unfold mass cut
  calc
    _ ≤ ∑ x, (|v x| + |v (σ.symm x)|) / 2 := by
      refine sum_le_sum ?_
      intro x _
      rw [abs_div, abs_of_pos (by norm_num : (0:ℝ) < 2)]
      apply div_le_div_of_nonneg_right _ (by norm_num)
      apply (abs_add_le _ _).trans
      cases b <;> simp
    _ = ∑ x, |v x| := by
      rw [← sum_div, sum_add_distrib, Equiv.sum_comp σ.symm (fun x => |v x|)]
      ring

theorem cut_coeff (σ : Equiv.Perm X) (b c : Bool) (χ v : X → ℝ)
    (eig : ∀ x, χ (σ x) = if c then -χ x else χ x) :
    coeff χ (cut σ b v) = if b = c then coeff χ v else 0 := by
  have shift : (∑ x, χ x * v (σ.symm x)) =
      ∑ x, (if c then -χ x else χ x) * v x := by
    rw [← Equiv.sum_comp σ (fun x => χ x * v (σ.symm x))]
    simp_rw [Equiv.symm_apply_apply, eig]
  unfold coeff cut
  cases b <;> cases c <;>
    simp only [Bool.false_eq_true, if_false, if_true, reduceCtorEq, mul_div_assoc',
      mul_add, mul_neg, ← sum_div, sum_add_distrib, sum_neg_distrib, neg_mul] at * <;>
    rw [shift] <;> ring

abbrev Path (I : Type*) := List (I × Bool)

def matchesPath (tag : I → Bool) : Path I → Prop
  | [] => True
  | (i,b) :: rest => b = tag i ∧ matchesPath tag rest

def applyPath (flip : I → Equiv.Perm X) (v : X → ℝ) : Path I → X → ℝ
  | [] => v
  | (i,b) :: rest => cut (flip i) b (applyPath flip v rest)

variable (flip : I → Equiv.Perm X)

theorem path_bound (v : X → ℝ) (p : Path I) :
    mass (applyPath flip v p) ≤ mass v := by
  induction p with
  | nil => exact le_rfl
  | cons a _ ih =>
    obtain ⟨i,b⟩ := a
    exact (cut_bound (flip i) b _).trans ih

open scoped Classical

theorem path_coeff (tag : I → Bool) (χ v : X → ℝ)
    (eig : ∀ i x, χ (flip i x) = if tag i then -χ x else χ x)
    (p : Path I) :
    coeff χ (applyPath flip v p) =
      if matchesPath tag p then coeff χ v else 0 := by
  classical
  induction p with
  | nil => simp [applyPath, matchesPath]
  | cons a rest ih =>
    obtain ⟨i,b⟩ := a
    rw [applyPath, cut_coeff _ _ _ _ _ (eig i), ih]
    by_cases h : b = tag i <;> simp [matchesPath, h]

/-- A single signed correction pays at most the sum of the norms of
the local corrections. Every uniquely assigned character is repaired
by its designated local correction alone. -/
theorem combine [Fintype J] (path : J → Path I) (localChange : J → X → ℝ) :
    ∃ change : X → ℝ, mass change ≤ ∑ j, mass (localChange j) ∧
      ∀ (tag : I → Bool) (χ : X → ℝ),
        (∀ i x, χ (flip i x) = if tag i then -χ x else χ x) →
        ∀ j, matchesPath tag (path j) →
          (∀ a, matchesPath tag (path a) → a = j) →
          coeff χ change = coeff χ (localChange j) := by
  classical
  let f (j : J) := applyPath flip (localChange j) (path j)
  refine ⟨fun x => ∑ j, f j x, ?_, ?_⟩
  · calc
      _ ≤ ∑ x, ∑ j, |f j x| := sum_le_sum fun x _ => abs_sum_le_sum_abs _ _
      _ = ∑ j, mass (f j) := sum_comm
      _ ≤ _ := sum_le_sum fun j _ => path_bound _ _ _
  · intro tag χ eig j hit unique
    unfold coeff
    simp_rw [mul_sum]
    rw [sum_comm, sum_eq_single j]
    · exact (path_coeff flip tag χ (localChange j) eig (path j)).trans (if_pos hit)
    · intro a _ haj
      exact (path_coeff flip tag χ (localChange a) eig (path a)).trans
        (if_neg fun h => haj (unique a h))
    · simp

#print axioms combine
end RowFilter
