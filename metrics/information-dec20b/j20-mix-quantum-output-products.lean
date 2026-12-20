import Mathlib.Algebra.Ring.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace OrderedProduct

variable {R : Type*} [Ring R]

/-- A mark, the true factor and its default. -/
abbrev Entry (R : Type*) := Bool × R × R

/-- Expand differences only on the marked set and truncate on the fly. -/
def cut : List (Entry R) → ℕ → R
  | [], _ => 1
  | (false, x, _) :: t, k => x * cut t k
  | (true, _, b) :: t, 0 => b * cut t 0
  | (true, x, b) :: t, k+1 => b * cut t (k+1) + (x - b) * cut t k

/-- Expand every factor. Charge a mark only on the difference branch,
    and decide at a leaf whether too many marks were charged. -/
def full (r : ℕ) : List (Entry R) → ℕ → R
  | [], j => if j ≤ r then 1 else 0
  | (m, x, b) :: t, j =>
      b * full r t j + (x - b) * full r t (if m then j+1 else j)

theorem over (l : List (Entry R)) (r j : ℕ) (h : r < j) :
    full r l j = 0 := by
  induction l generalizing j with
  | nil => simp [full, Nat.not_le.mpr h]
  | cons a t ih =>
    rcases a with ⟨m,x,b⟩
    cases m <;> simp [full, ih j h, ih (j+1) (by omega)]

theorem regroup (l : List (Entry R)) (r j : ℕ) (h : j ≤ r) :
    full r l j = cut l (r-j) := by
  induction l generalizing j with
  | nil => simp [full, cut, h]
  | cons a t ih =>
    rcases a with ⟨m,x,b⟩
    cases m with
    | false => simp [full, cut, ih j h, sub_mul]
    | true =>
      by_cases eq : j = r
      · subst j
        simp [full, over t r (r+1) (by omega), ih r le_rfl, cut]
      · have h' : j+1 ≤ r := by omega
        simp only [full, if_pos rfl, if_true, ih j h, ih (j+1) h']
        have he : r-j = r-(j+1)+1 := by omega
        rw [he, cut]

theorem price {a A c : ℝ} (hc : 0 < c)
    (h : a ≤ (1-c/2)*a + 2*c*(A-a)) : 5*a ≤ 4*A := by
  apply le_of_mul_le_mul_left _ hc
  linarith

#print axioms regroup
#print axioms price
end OrderedProduct
