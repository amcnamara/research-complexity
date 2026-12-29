import Mathlib.Tactic

/- Record atoms and entropies on the event of a hit.
   Form the law after conditioning. Zero mass terms contribute zero. -/
namespace RecordEntropy
open Real Finset

theorem condition {a d t : ℝ} (atom : a ≤ (2 : ℝ) ^ (-t))
    (large : (2 : ℝ) ^ (-t / 2) ≤ d) : a / d ≤ (2 : ℝ) ^ (-t / 2) := by
  have pos : 0 < (2 : ℝ) ^ (-t / 2) := by positivity
  apply (div_le_iff₀ (pos.trans_le large)).mpr
  refine atom.trans (le_trans ?_ (mul_le_mul_of_nonneg_left large pos.le))
  rw [← Real.rpow_add (by norm_num : (0 : ℝ) < 2)]
  exact le_of_eq (by congr 1; ring)

noncomputable def bits {I : Type} [Fintype I] (p : I → ℝ) :=
  (∑ i, p i * (-log (p i))) / log 2

theorem term {p a b t : ℝ} (hp : 0 ≤ p) (ha : p ≤ a) (hb : p ≤ b)
    (h : p ≤ (2 : ℝ) ^ (-t / 2)) :
    p * (1 + (t / 2) * log 2) ≤ a*b + p * (-log a) + p * (-log b) := by
  rcases hp.eq_or_lt with zero | pos
  · have ab := mul_nonneg (hp.trans ha) (hp.trans hb)
    rw [← zero]
    simpa using ab
  have ha' := pos.trans_le ha
  have hb' := pos.trans_le hb
  have hab := mul_pos ha' hb'
  have price := log_le_log pos h
  rw [Real.rpow_def_of_pos (by norm_num : (0 : ℝ) < 2), log_exp] at price
  have kl := log_le_sub_one_of_pos (div_pos hab pos)
  rw [log_div hab.ne' pos.ne', log_mul ha'.ne' hb'.ne'] at kl
  have pkl := mul_le_mul_of_nonneg_left kl pos.le
  rw [mul_sub, mul_sub, mul_div_cancel₀ _ pos.ne'] at pkl
  linarith [mul_le_mul_of_nonneg_left price pos.le]

theorem pair {I J : Type} [Fintype I] [Fintype J] (p : I → J → ℝ)
    (a : I → ℝ) (b : J → ℝ) (t : ℝ)
    (pos : ∀ i j, 0 ≤ p i j) (norm : ∑ i, ∑ j, p i j = 1)
    (row : ∀ i, ∑ j, p i j = a i) (col : ∀ j, ∑ i, p i j = b j)
    (small : ∀ i j, p i j ≤ (2 : ℝ) ^ (-t / 2)) :
    t / 2 ≤ bits a + bits b := by
  have ar : ∑ i, a i = 1 := by simp_rw [row] at norm; exact norm
  have bc : ∑ j, b j = 1 := by rw [sum_comm] at norm; simp_rw [col] at norm; exact norm
  have one (i : I) (j : J) :
      p i j * (1 + t / 2 * log 2) ≤ a i*b j + p i j * (-log (a i)) + p i j * (-log (b j)) := by
    apply term (pos i j) _ _ (small i j)
    · rw [← row]
      exact single_le_sum (fun k _ => pos i k) (mem_univ j)
    · rw [← col]
      exact single_le_sum (fun k _ => pos k j) (mem_univ i)
  have total := sum_le_sum (s := univ) (fun i _ =>
    sum_le_sum (s := univ) (fun j _ => one i j))
  have last : (∑ i, ∑ j, p i j * (-log (b j))) = ∑ j, b j * (-log (b j)) := by
    rw [sum_comm]
    simp_rw [← sum_mul, col]
  simp only [sum_add_distrib] at total
  rw [last] at total
  simp_rw [← mul_sum, bc, mul_one, ar, ← sum_mul, row, ar, one_mul] at total
  unfold bits
  rw [← add_div, le_div_iff₀ (Real.log_pos (by norm_num : (1 : ℝ) < 2))]
  linarith

theorem allCuts {A B : Type} (h : A → ℝ) (g : B → ℝ) (t : ℝ)
    (lower : ∀ a b, t / 2 ≤ h a + g b) :
    (∀ a, t / 4 ≤ h a) ∨ (∀ b, t / 4 ≤ g b) := by
  by_contra! bad
  obtain ⟨⟨a, ha⟩, b, hb⟩ := bad
  linarith [lower a b]

#print axioms condition
#print axioms term
#print axioms pair
#print axioms allCuts
end RecordEntropy
