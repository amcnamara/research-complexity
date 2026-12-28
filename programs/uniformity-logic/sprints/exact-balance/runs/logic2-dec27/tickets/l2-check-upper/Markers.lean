import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace UpperReview

/-- Usable division output. -/
def good (x : ℝ) : Prop := 9 ≤ 8*x ∧ 3*x ≤ 4

/-- Hit another usable output at this positive distance in rows.
The two constructors for continuation forbid skipping an earlier hit.
The two transition branches include equality in the longer step. -/
inductive Gap : ℝ → ℕ → Prop where
  | three {x} (lo : 2*x ≤ 3) (ok : good (4*x/3)) : Gap x 3
  | two {x} (hi : 3 < 2*x) (ok : good (2*x/3)) : Gap x 2
  | plusThree {x d} (lo : 2*x ≤ 3) (miss : ¬ good (4*x/3))
      (more : Gap (4*x/3) d) : Gap x (d+3)
  | plusTwo {x d} (hi : 3 < 2*x) (miss : ¬ good (2*x/3))
      (more : Gap (2*x/3) d) : Gap x (d+2)

theorem returnGap (x : ℝ) (hx : good x) :
    Gap x 5 ∨ Gap x 8 ∨ Gap x 13 := by
  obtain ⟨h1,h2⟩ := hx
  by_cases edge : 8*x = 9
  · right; left
    apply Gap.plusThree (d := 5) (by linarith) (fun h => by linarith [h.2])
    apply Gap.plusThree (d := 2) (by linarith) (fun h => by linarith [h.2])
    apply Gap.two (by linarith)
    constructor <;> linarith
  have he : 9 < 8*x := lt_of_le_of_ne h1 (Ne.symm edge)
  by_cases upper : 81 ≤ 64*x
  · left
    apply Gap.plusThree (d := 2) (by linarith) (fun h => by linarith [h.2])
    apply Gap.two (by linarith)
    constructor <;> linarith
  · right; right
    apply Gap.plusThree (d := 10) (by linarith) (fun h => by linarith [h.2])
    apply Gap.plusTwo (d := 8) (by linarith) (fun h => by linarith [h.1])
    apply Gap.plusThree (d := 5) (by linarith) (fun h => by linarith [h.2])
    apply Gap.plusThree (d := 2) (by linarith) (fun h => by linarith [h.2])
    apply Gap.two (by linarith)
    constructor <;> linarith

/-- Under the singleton and pair probabilities for M = 2r+1, the expectation
of (Y-r)(Y-r-1) is negative. -/
theorem pairWitness (r : ℝ) (mean factorial : ℝ)
    (one : mean = r + 1/2) (two : factorial = mean*(mean-1)) :
    factorial - 2*r*mean + r*(r+1) = -1/4 := by
  rw [two, one]
  ring

theorem impossibleInteger (y r : ℤ) : 0 ≤ (y-r)*(y-r-1) := by
  by_cases h : y ≤ r
  · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  · exact mul_nonneg (by omega) (by omega)

#print axioms returnGap
#print axioms pairWitness
#print axioms impossibleInteger
end UpperReview
