import Faces
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset

/- The sets below are finite. A cell carries its signed Euler weight.
   The hypotheses supplying the cell and face sums are geometric. -/
namespace OneVertex
open Finset

variable {F X : Type} [Fintype X] [Fintype F]

/-- Interchange the sums over the price cells and the faces of G.
    Incidence means that the whole face maximizes on the cell. -/
theorem visible_sum (incident : F → X → Prop) [∀ f, DecidablePred (incident f)]
    (μ : X → ℝ) (sign : F → ℝ) (visible : F → Prop) [DecidablePred visible]
    (ball : ∑ x, μ x = 1)
    (cap : ∀ f, (∑ x, if incident f x then μ x else 0) =
      if visible f then 1 else 0)
    (euler : ∀ x, (∑ f, if incident f x then sign f else 0) = 1) :
    (∑ f, if visible f then sign f else 0) = 1 := by
  calc
    _ = ∑ f, sign f * (∑ x, if incident f x then μ x else 0) := by
        apply sum_congr rfl
        intro f _
        rw [cap f]
        split <;> simp
    _ = ∑ x, (∑ f, if incident f x then sign f else 0) * μ x := by
        simp_rw [mul_sum, sum_mul]
        rw [sum_comm]
        apply sum_congr rfl
        intro x _
        apply sum_congr rfl
        intro f _
        split <;> simp
    _ = 1 := by simpa only [euler, one_mul] using ball

variable {A L : Type} [PartialOrder A] [DecidableEq A]
  [DecidableLE A] [Fintype A] [Fintype L]

/-- The tag here is the closure of the smallest containing face. -/
def mass (tag : L → A) (w : L → ℝ) (a : A) :=
  ∑ l, if tag l = a then w l else 0

theorem group (tag : L → A) (w : L → ℝ) (a : A) :
    ∑ f ∈ univ.filter (· ≤ a), mass tag w f =
      ∑ l, if tag l ≤ a then w l else 0 := by
  unfold mass
  rw [sum_comm]
  apply sum_congr rfl
  intro l _
  simp

/-- A fixed vector of coefficients works exactly when its closed tags
    have the prescribed totals, including zero on the inaccessible side. -/
theorem criterion (tag : L → A) (w : L → ℝ) (dim : A → ℕ)
    (strict : ∀ a b : A, a < b → dim a < dim b)
    (target : A → ℝ)
    (totals : ∀ a : A, (∑ f ∈ univ.filter (· ≤ a), target f) = 1) :
    (∀ a : A, (∑ l, if tag l ≤ a then w l else 0) = 1) ↔
      (∀ f, mass tag w f = target f) := by
  constructor
  · intro ok
    exact LocalFaces.recover dim strict (mass tag w) target
      (fun a => by rw [group, ok, totals])
  · intro eq a
    rw [← group, funext eq, totals]

#print axioms visible_sum
#print axioms group
#print axioms criterion

end OneVertex
