import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.Order.Floor.Semiring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Adaptive hits for nested families. The order and its threshold can
both depend on the whole sampled tuple. No count of thresholds is paid. -/
namespace DenseLevels
open Finset Real

variable {I Ω O : Type*}

theorem chain [Fintype I] (x y : I → ℝ) (a b : ℝ)
    (same : ∀ i j, x i ≤ x j ↔ y i ≤ y j) :
    (univ.filter (fun i => a ≤ x i) ⊆ univ.filter (fun i => b ≤ y i)) ∨
    (univ.filter (fun i => b ≤ y i) ⊆ univ.filter (fun i => a ≤ x i)) := by
  classical
  by_cases h : ∀ i, a ≤ x i → b ≤ y i
  · exact Or.inl (fun i hi => mem_filter.mpr ⟨mem_univ _, h i (mem_filter.mp hi).2⟩)
  push_neg at h
  obtain ⟨i, ai, ib⟩ := h
  exact Or.inr (fun j hj => mem_filter.mpr ⟨mem_univ _,
    ai.trans ((same i j).mpr (ib.le.trans (mem_filter.mp hj).2))⟩)

theorem fixed [Fintype I] (p u : I → ℝ) (nn : ∀ i, 0 ≤ p i)
    (one : ∀ i, p i ≤ 1) (hit : ∀ i, u i / 2 ≤ p i) :
    (∏ i, (1 - p i + p i * exp (-1))) ≤ exp (-(∑ i, u i) / 4) := by
  have e : exp (-1) ≤ 1 / 2 := by
    rw [exp_neg, inv_eq_one_div]
    exact one_div_le_one_div_of_le (by norm_num) (by linarith [add_one_le_exp 1])
  have eq : -(∑ i, u i)/4 = ∑ i, -u i/4 := by
    simp only [div_eq_mul_inv, ← sum_mul, sum_neg_distrib]
  rw [eq, exp_sum]
  apply prod_le_prod
  · intro i _
    exact add_nonneg (sub_nonneg.mpr (one i)) (mul_nonneg (nn i) (exp_pos _).le)
  · intro i _
    linarith only [mul_le_mul_of_nonneg_left e (nn i), hit i, add_one_le_exp (-u i/4)]

theorem geometric (n : ℕ) : ∑ k ∈ range n, exp (-(k : ℝ)) ≤ 2 := by
  suffices h : ∑ k ∈ range n, exp (-(k : ℝ)) + 2 * exp (-(n : ℝ)) ≤ 2 by
    linarith only [h, exp_pos (-(n : ℝ))]
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, Nat.cast_succ, neg_add, exp_add]
    have e : exp (-1) ≤ 1 / 2 := by
      rw [exp_neg, inv_eq_one_div]
      exact one_div_le_one_div_of_le (by norm_num) (by linarith [add_one_le_exp 1])
    linarith only [ih, mul_le_mul_of_nonneg_left e (exp_pos (-(n : ℝ))).le]

variable [Fintype Ω]

/-- For one order and one lower mass cutoff select the smallest realized
upper set, or use the zero function when none qualifies. -/
theorem representative (E : (Ω → ℝ) →ₗ[ℝ] ℝ)
    (A : Ω → Finset I) (o : Ω → O)
    (nested : ∀ w v, o w = o v → A w ⊆ A v ∨ A v ⊆ A w)
    (U : Finset I → ℝ) (Z : Finset I → Ω → ℝ)
    (nn : ∀ S w, 0 ≤ Z S w)
    (anti : ∀ S T, S ⊆ T → ∀ w, Z T w ≤ Z S w)
    (cost : ∀ S, E (Z S) ≤ exp (-U S/4)) (c : O) (m : ℝ) :
    ∃ Y : Ω → ℝ, (∀ w, 0 ≤ Y w) ∧ E Y ≤ exp (-m/4) ∧
      ∀ w, o w = c → m ≤ U (A w) → Z (A w) w ≤ Y w := by
  classical
  let s := univ.filter (fun w => o w = c ∧ m ≤ U (A w))
  by_cases h : s.Nonempty
  · obtain ⟨v, hv, hmin⟩ := exists_min_image s (fun w => (A w).card) h
    obtain ⟨vc, vm⟩ := (mem_filter.mp hv).2
    refine ⟨Z (A v), nn _, (cost _).trans (exp_le_exp.mpr (by linarith)), ?_⟩
    intro w wc wm
    apply anti
    rcases nested v w (vc.trans wc.symm) with direct|rev
    · exact direct
    · have le : (A v).card ≤ (A w).card :=
        hmin w (mem_filter.mpr ⟨mem_univ _, wc, wm⟩)
      rw [eq_of_subset_of_card_le rev le]
  · refine ⟨0, fun _ => le_rfl, by rw [map_zero]; exact (exp_pos _).le, ?_⟩
    intro w wc wm
    exact (h ⟨w, mem_filter.mpr ⟨mem_univ _, wc, wm⟩⟩).elim

variable [Fintype O]

/-- The nonnegative functions Z are exp(-hits). The expectation in cost
is for a fixed set. On the left it is evaluated on an adaptive set. -/
theorem adaptive (E : (Ω → ℝ) →ₗ[ℝ] ℝ) (mono : Monotone E)
    (A : Ω → Finset I) (o : Ω → O)
    (nested : ∀ w v, o w = o v → A w ⊆ A v ∨ A v ⊆ A w)
    (U : Finset I → ℝ) (Z : Finset I → Ω → ℝ)
    (nn : ∀ S w, 0 ≤ Z S w)
    (anti : ∀ S T, S ⊆ T → ∀ w, Z T w ≤ Z S w)
    (cost : ∀ S, E (Z S) ≤ exp (-U S/4))
    (n : ℕ) (bound : ∀ w, 0 ≤ U (A w)/8 ∧ U (A w)/8 < n) :
    E (fun w => exp (U (A w)/8) * Z (A w) w) ≤ Fintype.card O * exp 2 := by
  classical
  have rep := fun c (k : ℕ) => representative E A o nested U Z nn anti cost c (8*k)
  choose Y yp ye yd using rep
  let V (c : O) (k : ℕ) : Ω → ℝ := exp ((k : ℝ)+1) • Y c k
  have vp (c : O) (k : ℕ) (w : Ω) : 0 ≤ V c k w :=
    mul_nonneg (exp_pos _).le (yp c k w)
  have pw : (fun w => exp (U (A w)/8) * Z (A w) w) ≤
      ∑ c, ∑ k ∈ range n, V c k := by
    intro w
    simp only [sum_apply]
    let k := ⌊U (A w) / 8⌋₊
    have hk : k ∈ range n := mem_range.mpr ((Nat.floor_lt (bound w).1).mpr (bound w).2)
    apply le_trans _ (single_le_sum (f := fun c => ∑ i ∈ range n, V c i w)
      (fun c _ => sum_nonneg fun i _ => vp c i w) (mem_univ (o w)))
    apply le_trans _ (single_le_sum (f := fun i => V (o w) i w)
      (fun i _ => vp _ i w) hk)
    have lo : 8 * (k : ℝ) ≤ U (A w) := by
      have t : (k : ℝ) ≤ U (A w) / 8 := Nat.floor_le (bound w).1
      linarith
    exact mul_le_mul (exp_le_exp.mpr (Nat.lt_floor_add_one _).le)
      (yd (o w) k w rfl lo) (nn _ _) (exp_pos _).le
  apply (mono pw).trans
  simp only [map_sum]
  rw [show (Fintype.card O : ℝ) * exp 2 = ∑ _c : O, exp 2 by simp]
  apply sum_le_sum
  intro c _
  calc
    _ ≤ ∑ k ∈ range n, exp 1 * exp (-(k : ℝ)) := by
      apply sum_le_sum
      intro k _
      unfold V
      rw [map_smul, smul_eq_mul]
      apply (mul_le_mul_of_nonneg_left (ye c k) (exp_pos _).le).trans
      rw [← exp_add, ← exp_add]
      apply exp_le_exp.mpr
      linarith
    _ ≤ exp 2 := by
      rw [← mul_sum, show (2 : ℝ) = 1+1 by norm_num, exp_add]
      exact mul_le_mul_of_nonneg_left ((geometric n).trans
        (by linarith [add_one_le_exp 1])) (exp_pos _).le

#print axioms chain
#print axioms fixed
#print axioms geometric
#print axioms representative
#print axioms adaptive

end DenseLevels
