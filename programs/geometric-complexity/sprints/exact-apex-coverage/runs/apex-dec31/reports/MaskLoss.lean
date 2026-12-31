import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ApexMaskLoss

def pos (x : ℝ) := max x 0
def branch (d u : ℝ) := max (pos (d+u)) (pos (d-u))

theorem branch_zero (d : ℝ) : branch d 0 = pos d := by
  simp [branch]

theorem branch_ge (d u : ℝ) : pos d ≤ branch d u := by
  rcases le_total u 0 with hu | hu
  · exact le_trans (max_le_max (by linarith : d ≤ d-u) le_rfl)
      (le_max_right (pos (d+u)) (pos (d-u)))
  · exact le_trans (max_le_max (by linarith : d ≤ d+u) le_rfl)
      (le_max_left (pos (d+u)) (pos (d-u)))

theorem exact_branch (d u v : ℝ) (h : u = 0 ∨ v = 0) :
    min (branch d u) (branch d v) = pos d := by
  rcases h with rfl | rfl
  · rw [branch_zero, min_eq_left (branch_ge d v)]
  · rw [branch_zero, min_eq_right (branch_ge d u)]

theorem clip_zero (v : ℝ) : max (-(0:ℝ)) (min v 0) = 0 := by
  rw [neg_zero, max_eq_left (min_le_right v 0)]

-- Positive shift. The negative shift exchanges the two interior maxima.
theorem large_shift (d u : ℝ) (hu : 0 ≤ u) (hl : -(u/4) ≤ d) (hr : d ≤ u/4) :
    3*u/4 ≤ pos (d+u) - 0 ∧
    3*u/4 ≤ pos (d-u) - (d-u) ∧
    3*u/4 ≤ branch d u - pos (d-u) ∧
    3*u/4 ≤ branch d u - min (branch d u) (branch d 0) := by
  have hp : pos (d+u) = d+u := max_eq_left (by linarith)
  have hn : pos (d-u) = 0 := max_eq_right (by linarith)
  have h : branch d u = d+u := by
    unfold branch
    rw [hp, hn, max_eq_left (by linarith : 0 ≤ d+u)]
  rw [hp, hn, h, branch_zero]
  have hs : pos d ≤ d + u/4 := max_le (by linarith) (by linarith)
  have hm := min_le_right (d+u) (pos d)
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

theorem reverse_shift (d u : ℝ) : branch d (-u) = branch d u := by
  simp [branch, sub_eq_add_neg, max_comm]

-- Physical signed-slot arithmetic. The cross-additions do not change the gaps.
theorem cross (a b c d : ℝ) :
    max (a+d) (c+b) - (b+d) = max (a-b) (c-d) ∧
    max (a+d) (c+b) - (a+d) = max (a-b) (c-d) - (a-b) ∧
    max (a+d) (c+b) - (c+b) = max (a-b) (c-d) - (c-d) := by
  rcases le_total (a+d) (c+b) with h | h
  · rw [max_eq_right h, max_eq_right (by linarith : a-b ≤ c-d)]
    exact ⟨by ring, by ring, by ring⟩
  · rw [max_eq_left h, max_eq_left (by linarith : c-d ≤ a-b)]
    exact ⟨by ring, by ring, by ring⟩

theorem small_weight (p c d M : ℝ) (hp : 0 ≤ p) (hm : 0 < M)
    (hd : M/2 ≤ d) (hc : p*d ≤ c) : p ≤ 2*c/M := by
  rw [le_div_iff₀ hm]
  nlinarith

-- If the pivot bits agree, two approximated coordinates cannot differ by one.
theorem pivot (x y a b m ε : ℝ) (h : 2*(m+1)*ε < 1)
    (ha : x - a ≤ ε) (hb : b - y ≤ ε) (hc : a-b ≤ m*(2*ε)) :
    x-y < 1 := by
  nlinarith

#print axioms exact_branch
#print axioms branch_ge
#print axioms clip_zero
#print axioms large_shift
#print axioms reverse_shift
#print axioms cross
#print axioms small_weight
#print axioms pivot

end ApexMaskLoss
