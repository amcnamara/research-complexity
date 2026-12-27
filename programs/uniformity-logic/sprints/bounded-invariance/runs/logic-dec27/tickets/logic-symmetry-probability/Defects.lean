import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Real.Irrational
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace QuarterDegree

noncomputable section

def alpha : ℝ := (2 - Real.sqrt 2) / 4
def unit : ℝ := 29 * Real.sqrt 2 - 41
def mu : ℝ := 3 - 2 * Real.sqrt 2

private theorem rootSq : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)

theorem bounds : 0 < unit ∧ unit < 1/80 ∧ 1/8 < alpha ∧ 0 < mu ∧ mu < 1/5 := by
  have pos := Real.sqrt_nonneg 2
  have low : 41/29 < Real.sqrt 2 := by
    by_contra! h
    nlinarith [rootSq]
  have high : Real.sqrt 2 < (41 + 1/80)/29 := by
    by_contra! h
    nlinarith [rootSq]
  unfold unit alpha mu
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem letters :
    17 - alpha*116 = unit ∧ 24 - alpha*164 = unit*(-Real.sqrt 2) ∧
    3 + 2*(-Real.sqrt 2) = mu ∧ 4 + 3*(-Real.sqrt 2) = mu*(-Real.sqrt 2) := by
  unfold alpha unit mu
  refine ⟨?_, ?_, ?_, ?_⟩ <;> nlinarith [rootSq]

theorem criterion (n b : ℕ) (hn : 0 < n) (small : 4*b ≤ n) :
    (n:ℝ)^2 ≤ 8*b*((n:ℝ)-b) ↔ 0 < (b:ℝ)-alpha*n := by
  have ia : Irrational alpha := by
    simpa [alpha] using
      (irrational_sqrt_two.natCast_sub 2).div_natCast (m := 4) (by decide)
  have ne : alpha*n ≠ (b:ℝ) := (ia.mul_natCast hn.ne').ne_nat b
  have hn' : (0:ℝ) < n := by exact_mod_cast hn
  have sb : 4*(b:ℝ) ≤ n := by exact_mod_cast small
  have pos : 0 < (1-alpha)*n-b := by
    have lt : alpha < 1/2 := by unfold alpha; linarith [Real.sqrt_pos.2 (show (0:ℝ) < 2 by norm_num)]
    linarith [mul_lt_mul_of_pos_right lt hn']
  have eq : 8*b*((n:ℝ)-b) - n^2 = 8*((b:ℝ)-alpha*n)*((1-alpha)*n-b) := by
    unfold alpha
    linear_combination -((n:ℝ)^2/2)*rootSq
  constructor
  · intro test
    by_contra! h
    have neg := mul_neg_of_neg_of_pos
      (show 8*((b:ℝ)-alpha*n) < 0 by rcases lt_or_gt_of_ne ne with e|e <;> linarith) pos
    linarith
  · intro h
    have hit := mul_pos (show 0 < 8*((b:ℝ)-alpha*n) by linarith) pos
    linarith

-- W is the signed sum of a subset, V counts horizontal edges crossing it.
-- P and Q are first-child projections in the two rows.
theorem control {S : Type} [Fintype S] [Nonempty S]
    (W V : S → ℝ) (P Q : S → S) (r d : ℝ)
    (hr : 0 ≤ r) (hd : 0 ≤ d) (hv : ∀ s, 0 ≤ V s)
    (edges : ∀ s, V (P s) + V (Q s) ≤ V s + 4*d)
    (step : ∀ s, W s ≤ r + 56*d + 14*V s + mu*(W (P s) + W (Q s))) :
    ∀ s, W s ≤ 2*r + 120*d + 20*V s := by
  let F (s : S) := W s - 20*V s
  obtain ⟨z, _, top⟩ := Finset.exists_max_image Finset.univ F Finset.univ_nonempty
  have hi : ∀ s, W s - 20*V s ≤ F z := fun s => top s (Finset.mem_univ s)
  suffices m : F z ≤ 2*r + 120*d by
    intro s
    linarith [hi s]
  by_cases low : F z ≤ 0
  · linarith
  obtain ⟨_, _, _, mp, ml⟩ := bounds
  have comp : W (P z) + W (Q z) ≤ 2*F z + 20*(V z + 4*d) := by
    linarith [hi (P z), hi (Q z), edges z]
  have f := mul_le_mul_of_nonneg_left comp mp.le
  have g := mul_le_mul_of_nonneg_right ml.le
    (show 0 ≤ 2*F z + 20*(V z + 4*d) by linarith [hv z])
  change W z - 20 * V z ≤ _
  unfold F at g f
  linarith [step z, hv z]

-- Scores on a full mask and on the active rows. At least one good
-- root must survive even after one root is charged for each defective cell.
theorem survive (r d k W A margin : ℝ) (hk : 0 < k)
    (hd : 0 ≤ d)
    (base : W ≤ 2*r + 120*d) (extra : A ≤ 2*r + 120*d)
    (cap : margin ≤ k*(unit*(W+A) - alpha*116*d)) (hit : 0 < margin) :
    d < r := by
  by_contra! h
  obtain ⟨p, m, lo, _, _⟩ := bounds
  have a := mul_le_mul_of_nonneg_left (show W+A ≤ 244*d by linarith) p.le
  have b := mul_le_mul_of_nonneg_right m.le (show 0 ≤ 244*d by linarith)
  have c := mul_le_mul_of_nonneg_right lo.le hd
  have neg : unit*(W+A) - alpha*116*d ≤ 0 := by linarith
  have bad := mul_nonpos_of_nonneg_of_nonpos hk.le neg
  linarith

#print axioms bounds
#print axioms letters
#print axioms criterion
#print axioms control
#print axioms survive
end
end QuarterDegree
