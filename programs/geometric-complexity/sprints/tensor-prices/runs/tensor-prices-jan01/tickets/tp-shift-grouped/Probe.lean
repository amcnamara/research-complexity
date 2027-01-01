import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/- Signed contraction on one pair. No assumption of a product across
   the two copies in either input vector. -/
namespace Probe
noncomputable section
open Finset

variable {I J L X Y W : Type} [Fintype I] [Fintype J] [Fintype L]

def atWeight (a h : I → ℝ) := ∑ i, a i * h i
def pull (a : I → ℝ) (b : J → ℝ) (T : I → J → ℝ) :=
  -(∑ i, ∑ j, a i * b j * T i j)

lemma pull_add (a : I → ℝ) (b : J → ℝ) (T U : I → J → ℝ) :
    pull a b (fun i j => T i j + U i j) = pull a b T + pull a b U := by
  simp only [pull, mul_add, sum_add_distrib]
  ring

lemma pull_scale (a : I → ℝ) (b : J → ℝ) (t : ℝ) (T : I → J → ℝ) :
    pull a b (fun i j => t * T i j) = t * pull a b T := by
  simp only [pull, mul_neg, mul_sum]
  congr 1
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

lemma pull_prod (a f : I → ℝ) (b g : J → ℝ) :
    pull a b (fun i j => f i * g j) = -(atWeight a f * atWeight b g) := by
  simp only [pull, atWeight, sum_mul, mul_sum]
  congr 1
  rw [sum_comm (s := (univ : Finset J))]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

lemma pull_sum (a : I → ℝ) (b : J → ℝ) (f : L → I → ℝ) (g : L → J → ℝ) :
    pull a b (fun i j => ∑ l, f l i * g l j) =
      ∑ l, -(atWeight a (f l) * atWeight b (g l)) := by
  simp_rw [← pull_prod]
  unfold pull
  simp only [mul_sum, ← sum_neg_distrib]
  rw [sum_comm (s := (univ : Finset L))]
  apply sum_congr rfl
  intro i _
  exact sum_comm

/-- The opposite list has zero on the full diagonal before contraction. -/
theorem zero_diagonal (a : I → ℝ) (b : J → ℝ) (D : W → W → I → J → ℝ)
    (hz : ∀ w i j, D w w i j = 0) (w : W) :
    pull a b (D w w) = 0 := by simp [pull, hz]

/-- If each contraction is nonnegative, it has a factorization with absolute
    values. In (11) D is the sum from the opposite list. -/
theorem grouped (a : I → ℝ) (b : J → ℝ) (T : I → J → ℝ) (P : X → Y → ℝ)
    (f : X → L → I → ℝ) (g : Y → L → J → ℝ)
    (D : X → Y → I → J → ℝ) (c : ℝ) (ha : ∑ i, a i = 0)
    (h : ∀ x y i j, P x y * T i j = (∑ l, f x l i * g y l j) + D x y i j + c)
    (hs : ∀ x y l, 0 ≤ -(atWeight a (f x l) * atWeight b (g y l))) (x : X) (y : Y) :
    pull a b T * P x y - pull a b (D x y) =
      ∑ l, |atWeight a (f x l)| * |atWeight b (g y l)| := by
  have e : (fun i j => P x y * T i j) =
      fun i j => (∑ l, f x l i * g y l j) + D x y i j + (1:ℝ) * c := by
    funext i j
    rw [one_mul, h]
  have e' := congrArg (pull a b) e
  rw [pull_scale, pull_add, pull_add, pull_prod a (fun _ => 1) b (fun _ => c),
    pull_sum] at e'
  have z : atWeight a (fun _ => 1) = 0 := by simp [atWeight, ha]
  rw [z, zero_mul, neg_zero, add_zero] at e'
  rw [mul_comm, e', add_sub_cancel_right]
  apply sum_congr rfl
  intro l _
  rw [← abs_mul, abs_of_nonpos (neg_nonneg.mp (hs x y l))]

/-- Surviving parity mask, allowing arbitrary nonnegative modulation on the
    complementary side. The coefficient hypotheses encode orthogonality. -/
theorem fiber {u v s m n : ℝ} (hu : u = s*m/2) (hv : v = -s*n)
    (hm : 0 ≤ m) (hn : 0 ≤ n) : 0 ≤ -(u*v) := by
  rw [hu, hv]
  have eq : -(s*m/2*(-s*n)) = s^2 * m * n / 2 := by ring
  rw [eq]
  exact div_nonneg (mul_nonneg (mul_nonneg (sq_nonneg _) hm) hn) (by norm_num)

#print axioms Probe.grouped
#print axioms Probe.zero_diagonal
#print axioms Probe.fiber

end
end Probe
