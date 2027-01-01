import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureWalks

theorem update (v v' a : ℝ) (h : v' = v + a) :
    v' ^ 2 = v ^ 2 + a * (v' + v) := by
  rw [h]
  ring

theorem forceSize (m c r : ℝ) (hc : 0 < c) (h : c * (m - r) = 0) : m = r :=
  sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left hc.ne')

theorem integerGap (x : ℤ) : 0 ≤ x ^ 2 - x := by
  rcases le_or_gt x 0 with hn|hp
  · exact sub_nonneg.mpr (hn.trans (sq_nonneg x))
  · have h : 1 ≤ x := hp
    nlinarith

theorem bitAtZero (x : ℤ) (h : x ^ 2 - x = 0) : x = 0 ∨ x = 1 := by
  have h' : x * (x - 1) = 0 := by nlinarith
  exact (mul_eq_zero.mp h').imp_right sub_eq_zero.mp

theorem pairRoot (i j u v : ℤ) (a : i + j = u + v)
    (b : i^2 + j^2 = u^2 + v^2) :
    (i = u ∧ j = v) ∨ (i = v ∧ j = u) := by
  have hz : (i-u)*(i-v) = 0 := by
    have hj : j = u+v-i := by linarith
    rw [hj] at b
    nlinarith
  rcases mul_eq_zero.mp hz with h|h
  · left; constructor <;> linarith
  · right; constructor <;> linarith

theorem threshold (l e j : ℕ) :
    let hits := (if j ≤ l then 1 else 0) + (if l < e then 1 else 0)
      + (if e < j then 1 else 0)
    hits = 1 ∨ hits = 2 := by
  dsimp only
  split_ifs <;> omega

theorem distinguish (j l : ℕ) (h : l < j) :
    (if j ≤ l then 1 else 0) + (if l < l then 1 else 0)
     + (if l < l then 1 else 0) = (0 : ℕ) := by
  simp [not_le.mpr h]

#print axioms update
#print axioms forceSize
#print axioms integerGap
#print axioms bitAtZero
#print axioms pairRoot
#print axioms threshold
#print axioms distinguish
end MixtureWalks
