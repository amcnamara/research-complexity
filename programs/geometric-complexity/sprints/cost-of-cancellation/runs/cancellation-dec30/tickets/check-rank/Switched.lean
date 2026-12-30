import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Alternating the prices that transpose a single label in each of
two blocks. Only the output matrix has zero margins. -/
namespace SwitchedRows
open Finset

variable {I J O : Type*} [Fintype I] [Fintype J] [Fintype O]
abbrev Table (I J : Type*) := I → J → ℝ

noncomputable def pair (X Y : Table I J) : ℝ :=
  ∑ i, ∑ j, X i j * Y i j

def balanced (X : Table I J) :=
  (∀ i, ∑ j, X i j = 0) ∧ ∀ j, ∑ i, X i j = 0

theorem separate (X : Table I J) (hx : balanced X) (l : I → ℝ) (r : J → ℝ) :
    pair X (fun i j => l i + r j) = 0 := by
  unfold pair
  simp only [mul_add, sum_add_distrib, ← sum_mul, hx.1, zero_mul, sum_const_zero, zero_add]
  rw [sum_comm]
  simp only [← sum_mul, hx.2, zero_mul, sum_const_zero]

theorem add (X Y Z : Table I J) :
    pair X (Y+Z) = pair X Y + pair X Z := by
  simp only [pair, Pi.add_apply, mul_add, sum_add_distrib]

theorem many (X : Table I J) (Y : O → Table I J) :
    pair X (∑ o, Y o) = ∑ o, pair X (Y o) := by
  simp only [pair, sum_apply, mul_sum]
  simp_rw [show ∀ i, (∑ j, ∑ o, X i j * Y o i j) =
      ∑ o, ∑ j, X i j * Y o i j from fun _ => sum_comm]
  rw [sum_comm]

theorem tight (X Z : Table I J) (c : ℝ) (h : ∀ i j, c * Z i j = 0) :
    c * pair X Z = 0 := by
  simp only [pair, mul_sum, mul_left_comm c (X _ _), h, mul_zero, sum_const_zero]

variable [DecidableEq I] [DecidableEq J]

/-- A cross edge has weight c unless just one endpoint moves. Moving
only the first gives weight b, and moving only the second gives weight a. -/
noncomputable def row (c a b : ℝ) (Z : Table I J) (u : I) (v : J) : ℝ :=
  ∑ i, ∑ j, (if i = u then (if j = v then c else b)
              else (if j = v then a else c)) * Z i j

theorem expansion (c a b : ℝ) (Z : Table I J) (u : I) (v : J) :
    row c a b Z u v =
      ((c * (∑ i, ∑ j, Z i j) + (b-c) * ∑ j, Z u j) + (a-c) * ∑ i, Z i v)
      + (2*c-a-b) * Z u v := by
  have one (i : I) (j : J) :
      (if i = u then (if j = v then c else b) else (if j = v then a else c)) * Z i j =
      c * Z i j + (if i = u then (b-c)*Z u j else 0)
       + (if j = v then (a-c)*Z i v else 0)
       + (if i = u then (if j = v then (2*c-a-b)*Z u v else 0) else 0) := by
    by_cases p : i = u <;> by_cases q : j = v <;> simp [p, q] <;> ring
  unfold row
  simp_rw [one]
  simp [sum_add_distrib, sum_ite_irrel, mul_sum]

theorem isolate (X Z : Table I J) (hx : balanced X) (c a b : ℝ) :
    pair X (row c a b Z) = (2*c-a-b) * pair X Z := by
  let l := fun u => c * (∑ i, ∑ j, Z i j) + (b-c) * ∑ j, Z u j
  let r := fun v => (a-c) * ∑ i, Z i v
  have eq : row c a b Z = (fun u v => l u + r v) +
      (fun u v => (2*c-a-b)*Z u v) := by
    funext u v
    exact expansion c a b Z u v
  rw [eq, add, separate X hx, zero_add]
  simp only [pair, mul_sum, mul_left_comm (2*c-a-b) (X _ _)]

/-- For the homogeneous equations only sums of two internal weights
survive. Entries of the column arrays may have either sign. -/
theorem read (X : Table I J) (hx : balanced X) (Z : O → Table I J)
    (w : ℝ) (c a b : O → ℝ) (l : I → ℝ) (r : J → ℝ)
    (zero : ∀ o i j, c o * Z o i j = 0)
    (rows : row w (-2) (-2) X + (∑ o, row (c o) (a o) (b o) (Z o)) =
      (fun i j => l i + r j)) :
    2*(w+2)*pair X X = ∑ o, (a o+b o) * pair X (Z o) := by
  have eq := congrArg (pair X) rows
  rw [add, many, isolate X X hx, separate X hx] at eq
  have h (o : O) : pair X (row (c o) (a o) (b o) (Z o)) =
      -((a o+b o)*pair X (Z o)) := by
    rw [isolate X _ hx]
    linarith only [tight X (Z o) (c o) (zero o)]
  simp_rw [h, sum_neg_distrib] at eq
  linarith only [eq]

#print axioms separate
#print axioms add
#print axioms many
#print axioms tight
#print axioms expansion
#print axioms isolate
#print axioms read

end SwitchedRows
