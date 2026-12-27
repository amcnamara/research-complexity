import Menu
import Mathlib.Data.Real.Sqrt

/-! Equation (2) of effects.md for an arbitrary D-dependent choice
from a fixed finite menu, including a maximizing choice. -/
noncomputable section
namespace Padding
open Finset Real
variable {I M : Type} [Fintype I] [DecidableEq I] [Fintype M]

theorem linear_bound (d : M → Cube I → ℝ) (hd : ∀ b x, |d b x| ≤ 1)
    (choice : Cube I → M) (q : ℕ) (hq : Fintype.card M ≤ 2^q) (h : ℝ) (hh : 0 < h) :
    h * ((avg (fun D => outside (d (choice D)) D) - 4) / 4) ≤
      q * log 2 + 8 * Fintype.card I * h^2 := by
  let f := fun B C D => ∑ i, term (d (choice D)) B C i D
  let cost := q * log 2 + 8 * Fintype.card I * h^2
  have bm : avg (fun B => avg (fun C => h * avg (f B C))) ≤
      avg (fun _ : Cube I => avg (fun _ : Cube I => cost)) := by
    exact mono fun B => mono fun C => menu d hd choice B C q hq h
  simp only [scale, const] at bm
  have init : avg (fun D => outside (d (choice D)) D) ≤
      4 + 4 * avg (fun D => avg (fun B => avg (fun C => f B C D))) := by
    rw [← scale, ← const (I := I) 4, ← add]
    simp only [const]
    apply mono
    intro D
    exact omitted_bound (d (choice D)) (hd _) D
  have align :
      avg (fun D => avg (fun B => avg (fun C => f B C D))) =
      avg (fun B => avg (fun C => avg (f B C))) := by
    rw [swap (fun D B => avg (fun C => f B C D))]
    congr 1
    funext B
    exact swap (fun D C => f B C D)
  rw [align] at init
  change _ ≤ cost
  refine le_trans ?_ bm
  exact mul_le_mul_of_nonneg_left (by linarith only [init]) hh.le

lemma optimize (x n r : ℝ) (hn : 0 < n) (hr : 0 ≤ r)
    (b : ∀ h : ℝ, 0 < h → h*x ≤ r + 8*n*h^2) :
    x ≤ 4 * √(2*n*r) := by
  have hp : 0 ≤ 2*n*r := mul_nonneg (by positivity) hr
  by_cases hx : 0 < x
  · obtain ⟨s,hs,hx'⟩ : ∃ s : ℝ, 0 < s ∧ x = 16*n*s :=
      ⟨x/(16*n), by positivity, (mul_div_cancel₀ x (by positivity : 16*n ≠ 0)).symm⟩
    have bb := mul_le_mul_of_nonneg_left (b s hs) hn.le
    rw [hx'] at bb
    have hs := Real.sq_sqrt hp
    have hsq : x^2 ≤ (4 * √(2*n*r))^2 := by
      rw [mul_pow, hs, hx']
      linarith only [bb]
    exact le_of_sq_le_sq hsq (by positivity)
  · exact le_trans (le_of_not_gt hx) (by positivity)

theorem outside_bound [Nonempty I] (d : M → Cube I → ℝ) (hd : ∀ b x, |d b x| ≤ 1)
    (choice : Cube I → M) (q : ℕ) (hq : Fintype.card M ≤ 2^q) :
    avg (fun D => outside (d (choice D)) D) ≤
      4 + 16 * √(2 * Fintype.card I * (q * log 2)) := by
  have hn : 0 < (Fintype.card I : ℝ) := by exact_mod_cast (Fintype.card_pos (α := I))
  have hlog : 0 ≤ (q : ℝ) * log 2 :=
    mul_nonneg (Nat.cast_nonneg _) (Real.log_nonneg (by norm_num))
  have bound := optimize _ _ _ hn hlog (linear_bound d hd choice q hq)
  linarith only [bound]

#print axioms linear_bound
#print axioms outside_bound
end Padding
