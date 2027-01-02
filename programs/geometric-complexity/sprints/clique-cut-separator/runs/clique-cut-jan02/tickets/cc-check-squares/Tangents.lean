import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SquaresReview

/-- A known target state and bit determine which pair of actual rows to charge. -/
def target (C t s b a : ℝ) : Prop :=
  (1 ≤ C - 2*t ∧ s = t ∧ a = b) ∨ (1 ≤ 2*t - C ∧ s = C - t ∧ a = 1 - b)

def orient (C b y : ℝ) : ℝ := (1-b)*y + b*(C-y)

/-- m is the place value of digit a, r is the remaining low field. -/
theorem digit (m a b r : ℝ) (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1)
    (hr : 0 ≤ r) (hr' : r ≤ m - 1) :
    target (2*m-1) (orient (2*m-1) b (m*a+r)) (orient (m-1) a r) b a := by
  unfold target orient
  rcases ha with rfl|rfl <;> rcases hb with rfl|rfl
  · left
    constructor <;> [linarith; constructor <;> ring]
  · right
    constructor <;> [linarith; constructor <;> ring]
  · right
    constructor <;> [linarith; constructor <;> ring]
  · left
    constructor <;> [linarith; constructor <;> ring]

/-- This is affine in the unknowns x and z. -/
def gap (t x z : ℝ) : ℝ := z - 2*t*x + t^2

theorem tangent_step (C t s b a x y z w u v : ℝ)
    (h : target C t s b a)
    (lo : |u-v| ≤ x-y) (hi : |u+v-1| ≤ C-x-y) (hw : w = z-C*(x-y)) :
    gap s y w ≤ gap t x z ∧ |v-a| + gap s y w ≤ |u-b| + gap t x z := by
  subst w
  rcases h with ⟨h, hs, ha⟩ | ⟨h, hs, ha⟩ <;> subst s a
  · have eq : gap t x z - gap t y (z-C*(x-y)) = (C-2*t)*(x-y) := by unfold gap; ring
    have bd := lo.trans (le_mul_of_one_le_left ((abs_nonneg _).trans lo) h)
    rw [← eq, abs_sub_comm u v] at bd
    constructor <;> linarith [abs_nonneg (v-u), abs_sub_le v u b]
  · have eq : gap t x z - gap (C-t) y (z-C*(x-y)) = (2*t-C)*(C-x-y) := by
      unfold gap
      ring
    have bd := hi.trans (le_mul_of_one_le_left ((abs_nonneg _).trans hi) h)
    rw [← eq, show u+v-1 = v-(1-u) by ring] at bd
    have tr := abs_sub_le v (1-u) (1-b)
    rw [show 1-u-(1-b) = b-u by ring, abs_sub_comm b u] at tr
    constructor <;> linarith [abs_nonneg (v-(1-u))]

/-- Every output bit, even for a fractional witness, is within the square excess
of its target. The targets are supplied by the ordinary input digits. -/
theorem budget (n : ℕ) (C T B X Z U : ℕ → ℝ)
    (base : T 0 = 0 ∧ Z 0 = 0) (top : X n = T n ∧ U n = B n)
    (targ : ∀ j < n, target (C j) (T (j+1)) (T j) (B (j+1)) (B j))
    (lo : ∀ j < n, |U (j+1) - U j| ≤ X (j+1) - X j)
    (hi : ∀ j < n, |U (j+1) + U j - 1| ≤ C j - X (j+1) - X j)
    (eq : ∀ j < n, Z j = Z (j+1) - C j * (X (j+1) - X j))
    (k : ℕ) (hk : k ≤ n) :
    |U k - B k| ≤ Z n - (X n)^2 := by
  let g := fun j => gap (T j) (X j) (Z j)
  have step : ∀ j < n, g j ≤ g (j+1) ∧
      |U j - B j| + g j ≤ |U (j+1) - B (j+1)| + g (j+1) :=
    fun j hj => tangent_step _ _ _ _ _ _ _ _ _ _ _ (targ j hj) (lo j hj) (hi j hj) (eq j hj)
  have pos : 0 ≤ g k := by
    induction k with
    | zero => simp [g, gap, base.1, base.2]
    | succ j ih => exact (ih (by omega)).trans (step j hk).1
  have tail : ∀ j ≤ n, k ≤ j → |U k - B k| + g k ≤ |U j - B j| + g j := by
    intro j hj kj
    induction j, kj using Nat.le_induction with
    | base => exact le_rfl
    | succ i _ ih => exact (ih (by omega)).trans (step i hj).2
  have h := tail n le_rfl hk
  have gn : g n = Z n - (X n)^2 := by dsimp [g, gap]; rw [top.1]; ring
  rw [gn, top.2, sub_self, abs_zero, zero_add] at h
  exact (le_add_of_nonneg_right pos).trans h

#print axioms digit
#print axioms tangent_step
#print axioms budget
end SquaresReview
