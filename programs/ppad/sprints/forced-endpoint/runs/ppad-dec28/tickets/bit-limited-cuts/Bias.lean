import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Push

/- A finite, independent substitute for the fractional plank estimate.
   One forbidden value per coordinate fibre cannot cover the grid. -/
namespace Bias
open Function Finset

variable {J A : Type} [Fintype J] [Fintype A]

theorem avoid (bad : J → (J → A) → Prop)
    (unique : ∀ i v w, bad i v → bad i w → (∀ j, j ≠ i → v j = w j) → v i = w i)
    (size : Fintype.card J < Fintype.card A) :
    ∃ v, ∀ i, ¬ bad i v := by
  classical
  by_contra h
  push_neg at h
  choose i hi using h
  let f : (J → A) × A → J × (J → A) :=
    fun z => (i z.1, update z.1 (i z.1) z.2)
  have inj : Injective f := by
    rintro ⟨v,a⟩ ⟨w,b⟩ he
    have same : i v = i w := congrArg Prod.fst he
    have upd : update v (i v) a = update w (i w) b := congrArg Prod.snd he
    rw [← same] at upd
    have outside (j) (hj : j ≠ i v) : v j = w j := by
      simpa only [update_of_ne hj] using congrFun upd j
    have inside := unique (i v) v w (hi v) (by rw [same]; exact hi w) outside
    have vec : v = w := by
      funext j
      rcases eq_or_ne j (i v) with eq | ne
      · exact eq.symm ▸ inside
      · exact outside j ne
    exact Prod.ext vec (by simpa only [update_self] using congrFun upd (i v))
  have count := Fintype.card_le_of_injective f inj
  rw [Fintype.card_prod, Fintype.card_prod, mul_comm (Fintype.card J)] at count
  haveI : Nonempty A := Fintype.card_pos_iff.mp (lt_of_le_of_lt (Nat.zero_le _) size)
  exact (not_le_of_gt (Nat.mul_lt_mul_of_pos_left size Fintype.card_pos)) count

/-- Uniformly bias every row, with q+1 choices of scalar per column.
    Only the diagonal is constrained. -/
theorem grid (M : J → J → ℝ) (diag : ∀ i, M i i = 1) :
    ∃ x : J → ℝ, (∀ j, |x j| ≤ (Fintype.card J : ℝ)) ∧
      ∀ i, 1 ≤ |∑ j, M i j * x j| := by
  classical
  let n := Fintype.card J
  let val (a : Fin (n+1)) : ℝ := 2 * (a.val : ℝ) - (n : ℝ)
  let bad (i : J) (v : J → Fin (n+1)) := |∑ j, M i j * val (v j)| < 1
  have unique (i v w) (hv : bad i v) (hw : bad i w)
      (off : ∀ j, j ≠ i → v j = w j) : v i = w i := by
    have hdiff : (∑ j, M i j * val (v j)) - (∑ j, M i j * val (w j)) =
        2 * ((v i).val : ℝ) - 2 * ((w i).val : ℝ) := by
      rw [← sum_sub_distrib, Fintype.sum_eq_single i]
      · rw [diag, one_mul, one_mul]
        unfold val
        ring
      · intro j hj
        simp only [off j hj, sub_self]
    obtain ⟨vl,vu⟩ := abs_lt.mp hv
    obtain ⟨wl,wu⟩ := abs_lt.mp hw
    apply Fin.ext
    rcases lt_trichotomy (v i).val (w i).val with h | h | h
    · have lt : ((v i).val : ℝ) + 1 ≤ ((w i).val : ℝ) := by
        exact_mod_cast Nat.succ_le_of_lt h
      linarith
    · exact h
    · have lt : ((w i).val : ℝ) + 1 ≤ ((v i).val : ℝ) := by
        exact_mod_cast Nat.succ_le_of_lt h
      linarith
  obtain ⟨v, hv⟩ := avoid bad unique (by simp [n])
  refine ⟨fun j => val (v j), ?_, fun i => le_of_not_gt (hv i)⟩
  intro j
  change |2 * ((v j).val : ℝ) - (n : ℝ)| ≤ (n : ℝ)
  have upper : ((v j).val : ℝ) ≤ (n : ℝ) := by exact_mod_cast Nat.le_of_lt_succ (v j).isLt
  have lower : 0 ≤ ((v j).val : ℝ) := Nat.cast_nonneg _
  exact abs_le.mpr ⟨by linarith, by linarith⟩

private theorem opposed (a c : ℝ) (hc : 0 ≤ c) (hle : c ≤ a) :
    ∃ x y : ℝ, |x| + |y| ≤ 1 ∧ 1/2 ≤ |x + a*y| ∧ 1/2 ≤ |(-c)*x + y| := by
  let x := 1 / (2 * (1+c))
  have hp : 0 < 2 * (1+c) := by linarith
  have pos : 0 ≤ x := div_nonneg zero_le_one hp.le
  have small : x ≤ 1 := (div_le_iff₀ hp).mpr (by linarith)
  have h : x * (2 * (1+c)) = 1 := div_mul_cancel₀ 1 hp.ne'
  refine ⟨x, 1-x, ?_, ?_, ?_⟩
  · rw [abs_of_nonneg pos, abs_of_nonneg (sub_nonneg.mpr small)]
    exact le_of_eq (by ring)
  · apply le_trans _ (le_abs_self _)
    have hhalf : x ≤ 1/2 := (div_le_iff₀ hp).mpr (by linarith)
    have hmul := mul_le_mul hle (show x ≤ 1-x by linarith) pos (hc.trans hle)
    linarith
  · apply le_trans _ (le_abs_self _)
    linarith

private theorem firstPositive (a b : ℝ) (ha : 0 ≤ a) :
    ∃ x y : ℝ, |x| + |y| ≤ 1 ∧ 1/2 ≤ |x + a*y| ∧ 1/2 ≤ |b*x + y| := by
  rcases le_total 0 b with hb | hb
  · refine ⟨1/2, 1/2, ?_, ?_, ?_⟩
    · rw [abs_of_nonneg (by norm_num : (0:ℝ) ≤ 1/2)]
      norm_num
    · exact le_trans (by linarith) (le_abs_self _)
    · exact le_trans (by linarith) (le_abs_self _)
  rcases le_total (-b) a with le | le
  · simpa only [neg_neg] using opposed a (-b) (neg_nonneg.mpr hb) le
  obtain ⟨x,y,h,hx,hy⟩ := opposed (-b) a ha le
  refine ⟨-y,x,?_,?_,?_⟩
  · rwa [abs_neg, add_comm]
  · rw [show -y + a*x = -((-a)*x + y) by ring, abs_neg]
    exact hy
  · rw [show b*(-y) + x = x + (-b)*y by ring]
    exact hx

/-- The two-cut fractional bound even with conflicting directions. -/
theorem pair (a b : ℝ) :
    ∃ x y : ℝ, |x| + |y| ≤ 1 ∧ 1/2 ≤ |x + a*y| ∧ 1/2 ≤ |b*x + y| := by
  rcases le_total 0 a with ha | ha
  · exact firstPositive a b ha
  obtain ⟨x,y,h,hx,hy⟩ := firstPositive (-a) (-b) (neg_nonneg.mpr ha)
  refine ⟨x,-y,?_,?_,?_⟩
  · rwa [abs_neg]
  · rw [show x+a*(-y) = x+(-a)*y by ring]
    exact hx
  · rw [show b*x + -y = -((-b)*x + y) by ring, abs_neg]
    exact hy

#print axioms pair
#print axioms avoid
#print axioms grid
end Bias
