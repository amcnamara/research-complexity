import Mathlib.LinearAlgebra.Matrix.Permanent
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Data.Real.Sqrt
import Mathlib.Topology.Order.Compact
import Mathlib.Tactic

/-! A direct proof of the equal row norm bound needed for the collision
calculation. Smooth two columns in the matrix of squared entries. -/

namespace RowBound
open Finset Equiv

variable {I : Type*} [Fintype I] [DecidableEq I]

noncomputable section

def avg (X : I → I → ℝ) (a b : I) : I → I → ℝ :=
  fun i j => if j = a ∨ j = b then (X i a + X i b)/2 else X i j

def term (X : I → I → ℝ) (σ : Perm I) : ℝ := ∏ j, Real.sqrt (X (σ j) j)

def score (X : I → I → ℝ) : ℝ := ∑ σ : Perm I, term X σ

def penalty (X : I → I → ℝ) : ℝ := ∑ i, ∑ j, (X i j)^2

private theorem two {a b c d : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) :
    Real.sqrt a * Real.sqrt d + Real.sqrt b * Real.sqrt c ≤
      2 * (Real.sqrt ((a+b)/2) * Real.sqrt ((c+d)/2)) := by
  apply le_of_sq_le_sq _ (by positivity)
  have h : (Real.sqrt a * Real.sqrt d + Real.sqrt b * Real.sqrt c)^2 +
      (Real.sqrt a * Real.sqrt c - Real.sqrt b * Real.sqrt d)^2 = (a+b)*(c+d) := by
    calc
      _ = ((Real.sqrt a)^2+(Real.sqrt b)^2) * ((Real.sqrt c)^2+(Real.sqrt d)^2) := by ring
      _ = _ := by rw [Real.sq_sqrt ha, Real.sq_sqrt hb, Real.sq_sqrt hc, Real.sq_sqrt hd]
  rw [mul_pow, mul_pow, Real.sq_sqrt (by positivity), Real.sq_sqrt (by positivity)]
  linarith only [h, sq_nonneg (Real.sqrt a * Real.sqrt c - Real.sqrt b * Real.sqrt d)]

private theorem splitProd (p : I → ℝ) {a b : I} (h : a ≠ b) :
    (∏ i, p i) = p a * p b * ∏ i ∈ (univ.erase a).erase b, p i := by
  rw [← mul_prod_erase _ p (mem_univ a), ← mul_prod_erase _ p (mem_erase.mpr
    ⟨h.symm, mem_univ b⟩), mul_assoc]

private theorem pair (X : I → I → ℝ) (hX : ∀ i j, 0 ≤ X i j)
    {a b : I} (h : a ≠ b) (σ : Perm I) :
    term X σ + term X (σ * swap a b) ≤ 2 * term (avg X a b) σ := by
  have hs (j : I) (hj : j ∈ (univ.erase a).erase b) : j ≠ a ∧ j ≠ b :=
    ⟨(mem_erase.mp (mem_erase.mp hj).2).1, (mem_erase.mp hj).1⟩
  have h1 : (∏ j ∈ (univ.erase a).erase b, Real.sqrt (X ((σ * swap a b) j) j)) =
      ∏ j ∈ (univ.erase a).erase b, Real.sqrt (X (σ j) j) := by
    exact prod_congr rfl fun j hj => by
      rw [Perm.mul_apply, swap_apply_of_ne_of_ne (hs j hj).1 (hs j hj).2]
  have h2 : (∏ j ∈ (univ.erase a).erase b, Real.sqrt (avg X a b (σ j) j)) =
      ∏ j ∈ (univ.erase a).erase b, Real.sqrt (X (σ j) j) := by
    exact prod_congr rfl fun j hj => by simp [avg, (hs j hj).1, (hs j hj).2]
  unfold term
  rw [splitProd _ h, splitProd (fun j => Real.sqrt (X ((σ * swap a b) j) j)) h,
    splitProd (fun j => Real.sqrt (avg X a b (σ j) j)) h, h1, h2,
    ← add_mul, ← mul_assoc]
  apply mul_le_mul_of_nonneg_right _ (prod_nonneg fun _ _ => Real.sqrt_nonneg _)
  simp only [Perm.mul_apply, swap_apply_left, swap_apply_right, avg, true_or, or_true, if_true]
  rw [mul_comm (Real.sqrt (X (σ b) a))]
  exact two (hX _ _) (hX _ _) (hX _ _) (hX _ _)

theorem smooth (X : I → I → ℝ) (hX : ∀ i j, 0 ≤ X i j) {a b : I} (h : a ≠ b) :
    score X ≤ score (avg X a b) := by
  have he := sum_le_sum (s := univ) (fun σ _ => pair X hX h σ)
  rw [sum_add_distrib, ← mul_sum, (Group.mulRight_bijective (swap a b)).sum_comp (term X)] at he
  unfold score
  linarith

private theorem splitSum (p : I → ℝ) {a b : I} (h : a ≠ b) :
    (∑ i, p i) = p a + p b + ∑ i ∈ (univ.erase a).erase b, p i := by
  rw [← add_sum_erase _ p (mem_univ a), ← add_sum_erase _ p (mem_erase.mpr
    ⟨h.symm, mem_univ b⟩), add_assoc]

private theorem unchanged (X : I → I → ℝ) {a b : I} (h : a ≠ b) (i : I) (f : ℝ → ℝ) :
    (∑ j, f (avg X a b i j)) + (f (X i a) + f (X i b)) =
      (∑ j, f (X i j)) + 2 * f ((X i a + X i b)/2) := by
  have h1 : (∑ j ∈ (univ.erase a).erase b, f (avg X a b i j)) =
      ∑ j ∈ (univ.erase a).erase b, f (X i j) := by
    exact sum_congr rfl fun j hj => by
      simp [avg, (mem_erase.mp (mem_erase.mp hj).2).1, (mem_erase.mp hj).1]
  rw [splitSum _ h, splitSum (fun j => f (X i j)) h, h1]
  simp only [avg, true_or, or_true, if_true]
  ring

theorem drop (X : I → I → ℝ) {i a b : I} (hne : X i a ≠ X i b) :
    penalty (avg X a b) < penalty X := by
  have h : a ≠ b := fun he => hne (by rw [he])
  apply sum_lt_sum
  · intro j _
    linarith only [unchanged X h j (fun x => x^2), sq_nonneg (X j a - X j b)]
  · refine ⟨i, mem_univ _, ?_⟩
    linarith only [unchanged X h i (fun x => x^2), sq_pos_of_ne_zero (sub_ne_zero.mpr hne)]

/-- Minimize a strictly convex penalty over the closed superlevel set.
Equalizing any two columns preserves the constraints and cannot lower the score. -/
theorem uniform (X : I → I → ℝ) (hX : ∀ i j, 0 ≤ X i j) {B : ℝ} (hB : 0 ≤ B)
    (cap : ∀ i, ∑ j, X i j ≤ (Fintype.card I : ℝ) * B^2) :
    score X ≤ (Nat.factorial (Fintype.card I) : ℝ) * B ^ Fintype.card I := by
  let R : ℝ := (Fintype.card I : ℝ) * B^2
  let S := {Y : I → I → ℝ | (∀ i j, 0 ≤ Y i j) ∧
    (∀ i, ∑ j, Y i j ≤ R) ∧ score X ≤ score Y}
  have hc : IsCompact S := by
    refine (isCompact_Icc (a := (0 : I → I → ℝ)) (b := fun _ _ => R)).of_isClosed_subset ?_ ?_
    · simp only [S, Set.setOf_and, Set.setOf_forall]
      refine IsClosed.inter (isClosed_iInter fun i => isClosed_iInter fun j =>
        isClosed_le continuous_const (by fun_prop)) (IsClosed.inter
        (isClosed_iInter fun i => isClosed_le (by fun_prop) continuous_const)
        (isClosed_le continuous_const ?_))
      unfold score term
      fun_prop
    · intro Y hY
      refine ⟨hY.1, ?_⟩
      intro i j
      exact (single_le_sum (f := Y i) (fun k _ => hY.1 i k) (mem_univ j)).trans (hY.2.1 i)
  have hp : Continuous (penalty (I := I)) := by unfold penalty; fun_prop
  obtain ⟨Y, hy, hmin⟩ := hc.exists_isMinOn ⟨X, hX, cap, le_rfl⟩ hp.continuousOn
  have he (i a b : I) : Y i a = Y i b := by
    by_contra hne
    have h : a ≠ b := fun e => hne (by rw [e])
    apply not_le_of_gt (drop Y hne)
    apply hmin
    refine ⟨?_, ?_, hy.2.2.trans (smooth Y hy.1 h)⟩
    · intro l j
      unfold avg
      split
      · exact div_nonneg (add_nonneg (hy.1 l a) (hy.1 l b)) (by norm_num)
      · exact hy.1 _ _
    · intro l
      linarith only [unchanged Y h l (fun x => x), hy.2.1 l]
  have hb (i j : I) : Real.sqrt (Y i j) ≤ B := by
    have hcard : 0 < (Fintype.card I : ℝ) := by
      exact_mod_cast Fintype.card_pos_iff.mpr ⟨i⟩
    have hr : (Fintype.card I : ℝ) * Y i j ≤ (Fintype.card I : ℝ) * B^2 := by
      calc
        _ = ∑ _ : I, Y i j := by simp
        _ = ∑ k, Y i k := sum_congr rfl fun k _ => he i j k
        _ ≤ _ := hy.2.1 i
    exact (Real.sqrt_le_iff).mpr ⟨hB, le_of_mul_le_mul_left hr hcard⟩
  apply hy.2.2.trans
  calc
    _ ≤ ∑ _ : Perm I, ∏ _ : I, B := sum_le_sum fun σ _ =>
      prod_le_prod (fun _ _ => Real.sqrt_nonneg _) fun j _ => hb (σ j) j
    _ = _ := by simp [Fintype.card_perm]

theorem bound (A : Matrix I I ℝ) {B : ℝ} (hB : 0 ≤ B)
    (cap : ∀ i, ∑ j, (A i j)^2 ≤ (Fintype.card I : ℝ) * B^2) :
    |A.permanent| ≤ (Nat.factorial (Fintype.card I) : ℝ) * B ^ Fintype.card I := by
  unfold Matrix.permanent
  apply (abs_sum_le_sum_abs _ _).trans
  simpa only [score, term, Real.sqrt_sq_eq_abs, Finset.abs_prod] using
    uniform (fun i j => (A i j)^2) (fun _ _ => sq_nonneg _) hB cap

/-- Deleting two columns from the energy budget only costs exp(1).
There need not be any rows left. -/
theorem deleted (A : Matrix I I ℝ) {D : ℝ} (hD : 0 ≤ D)
    (cap : ∀ i, ∑ j, (A i j)^2 ≤ ((Fintype.card I : ℝ)+2) * D^2 / 4) :
    |A.permanent| ≤ Real.exp 1 *
      ((Nat.factorial (Fintype.card I) : ℝ) * (D/2) ^ Fintype.card I) := by
  by_cases he : Fintype.card I = 0
  · rw [Matrix.permanent_eq_one_of_card_eq_zero he, he]
    simp
  let N : ℝ := Fintype.card I
  have hn : 0 < N := by unfold N; exact_mod_cast Nat.pos_of_ne_zero he
  have hs : N+2 ≤ N * (Real.exp (1/N))^2 := by
    rw [← Real.exp_nat_mul]
    push_cast
    calc
      _ = N * (2*(1/N)+1) := by field_simp; ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (Real.add_one_le_exp _) hn.le
  have row (i : I) : ∑ j, (A i j)^2 ≤ N * (Real.exp (1/N) * (D/2))^2 := by
    refine (cap i).trans ?_
    change (N+2)*D^2/4 ≤ _
    linarith only [mul_le_mul_of_nonneg_right hs (sq_nonneg D)]
  apply (bound A (by positivity : 0 ≤ Real.exp (1/N) * (D/2)) row).trans
  rw [mul_pow, ← Real.exp_nat_mul, show (Fintype.card I : ℝ) * (1/N) = 1 by
    change N*(1/N) = 1
    field_simp]
  exact le_of_eq (by ring)

#print axioms smooth
#print axioms bound
#print axioms deleted

end
end RowBound
