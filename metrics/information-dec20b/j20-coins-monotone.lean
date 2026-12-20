import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PathSquares

def credit (t : ℝ) (r : ℕ) : ℝ :=
  if r = 0 then 1 else t ^ (2*r-1)

lemma credit_range (t : ℝ) (ht : 0 ≤ t) (hu : t ≤ 1) (r : ℕ) :
    0 ≤ credit t r ∧ credit t r ≤ t^r := by
  unfold credit
  split
  · next h => simp [h]
  · exact ⟨pow_nonneg ht _, pow_le_pow_of_le_one ht hu (by omega)⟩

lemma smaller_child (t : ℝ) (ht : 0 ≤ t) (hu : t ≤ 1)
    (i j : ℕ) (ord : i ≤ j) (h : 0 < i+j) :
    t^(i+j) ≤ t * credit t i := by
  unfold credit
  split
  · rw [mul_one]
    simpa using (pow_le_pow_of_le_one ht hu (show 1 ≤ i+j by omega))
  · rw [← pow_succ']
    exact pow_le_pow_of_le_one ht hu (by omega)

theorem node (t : ℝ) (ht : 0 ≤ t) (hu : t ≤ 1) (i j : ℕ) :
    credit t (i+j) ≤ (-t)^(i+j) + 2*t*(credit t i + credit t j) := by
  have hl := (credit_range t ht hu i).1
  have hr := (credit_range t ht hu j).1
  by_cases hz : i+j = 0
  · rw [hz, pow_zero, show credit t 0 = 1 from by simp [credit]]
    exact le_add_of_nonneg_right (mul_nonneg (by linarith) (add_nonneg hl hr))
  have hp : t^(i+j) ≤ t*(credit t i + credit t j) := by
    rcases le_total i j with hij | hji
    · exact (smaller_child t ht hu i j hij (by omega)).trans
        (mul_le_mul_of_nonneg_left (le_add_of_nonneg_right hr) ht)
    · rw [Nat.add_comm, add_comm (credit t i)]
      exact (smaller_child t ht hu j i hji (by omega)).trans
        (mul_le_mul_of_nonneg_left (le_add_of_nonneg_right hl) ht)
  have ha := neg_le_abs ((-t)^(i+j))
  rw [abs_pow, abs_neg, abs_of_nonneg ht] at ha
  linarith [(credit_range t ht hu (i+j)).2]

/-- A balanced dyadic interval with r marked leaves and eigenvalue v. -/
inductive Mode (t : ℝ) : ℕ → ℕ → ℝ → Prop where
  | clean : Mode t 0 0 1
  | marked : Mode t 0 1 (-t)
  | join {h i j : ℕ} {u v : ℝ} : Mode t h i u → Mode t h j v →
      Mode t (h+1) (i+j) ((-t)^(i+j) + 2*t*(u+v))

theorem eigenvalue (t : ℝ) (ht : 0 ≤ t) (hu : t ≤ 1)
    {h r : ℕ} {v : ℝ} (mode : Mode t h r v) :
    credit t r - 2*t*(4*t)^h ≤ v := by
  induction mode with
  | clean =>
    simp only [credit, if_true, pow_zero]
    linarith
  | marked =>
    norm_num [credit]
    linarith
  | @join h i j u v _ _ left right =>
    rw [pow_succ]
    linarith [node t ht hu i j,
      mul_le_mul_of_nonneg_left left ht, mul_le_mul_of_nonneg_left right ht]

end PathSquares

#print axioms PathSquares.node
#print axioms PathSquares.eigenvalue
