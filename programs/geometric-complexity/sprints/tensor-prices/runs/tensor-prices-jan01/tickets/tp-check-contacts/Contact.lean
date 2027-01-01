import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Sum
import Mathlib.Tactic.Linarith

open Finset

namespace ContactCheck

variable {I J W K V : Type*}

/-- I can be a continuum of prices. J indexes the actual word/vertex pairs. -/
structure Atom (I J : Type*) where
  row : I → ℝ
  col : J → ℝ
  row_nn : ∀ i, 0 ≤ row i
  col_nn : ∀ j, 0 ≤ col j

def Atom.val (A : Atom I J) (i : I) (j : J) := A.row i * A.col j

theorem Atom.nn (A : Atom I J) (i : I) (j : J) : 0 ≤ A.val i j :=
  mul_nonneg (A.row_nn i) (A.col_nn j)

/-- Group global vertex coordinates by color. Each contacting column
    must select the right vertex on the positive support of this row,
    even if other contacting columns use other simplices. -/
theorem share [Fintype W] [Fintype K]
    (a : I → W → ℝ) (g : W → J → ℝ) (T : I → J → ℝ)
    (color : W → K) (choose : J → K → W)
    (ha : ∀ i w, 0 ≤ a i w) (hg : ∀ w j, 0 ≤ g w j)
    (ties : ∀ i j, T i j = 0 → ∀ w, a i w ≠ 0 → choose j (color w) = w) :
    ∃ A : K → Atom I J, ∀ i j, T i j = 0 →
      ∑ k, (A k).val i j = ∑ w, a i w * g w j := by
  classical
  let left (k : K) (i : I) := ∑ w, if color w = k then a i w else 0
  have nn : ∀ k i, 0 ≤ left k i := fun _ i =>
    sum_nonneg fun w _ => by split <;> first | exact ha i w | exact le_rfl
  refine ⟨fun k => ⟨left k, fun j => g (choose j k) j, nn k, fun j => hg _ j⟩, ?_⟩
  intro i j ht
  simp only [Atom.val, left, sum_mul, ite_mul, zero_mul]
  rw [sum_comm]
  apply sum_congr rfl
  intro w _
  by_cases hw : a i w = 0
  · simp [hw]
  · simp [ties i j ht w hw]

/-- Finite samples with simultaneous nonnegative interpolation of
    discrepancy D and deficit T suffice for a uniform bound. -/
theorem uniformBound [Fintype V] [Fintype J]
    (D T : I → J → ℝ) (sample : V → I) (p : I → V → ℝ)
    (hp : ∀ i v, 0 ≤ p i v)
    (hd : ∀ i j, D i j = ∑ v, p i v * D (sample v) j)
    (ht : ∀ i j, T i j = ∑ v, p i v * T (sample v) j)
    (tn : ∀ i j, 0 ≤ T i j) (agree : ∀ i j, T i j = 0 → D i j = 0) :
    ∃ C : ℝ, 0 < C ∧ ∀ i j, |D i j| ≤ C * T i j := by
  let b (v : V) (j : J) := |D (sample v) j| / T (sample v) j
  have bn : ∀ v j, 0 ≤ b v j := fun _ _ => div_nonneg (abs_nonneg _) (tn _ _)
  let C := 1 + ∑ v, ∑ j, b v j
  have cn : 0 < C :=
    add_pos_of_pos_of_nonneg zero_lt_one (sum_nonneg fun v _ => sum_nonneg fun j _ => bn v j)
  have atSample (v : V) (j : J) : |D (sample v) j| ≤ C * T (sample v) j := by
    rcases (tn (sample v) j).eq_or_lt with hz | hpos
    · simp [agree _ _ hz.symm, ← hz]
    apply (div_le_iff₀ hpos).mp
    calc
      b v j ≤ ∑ k, b v k := single_le_sum (fun k _ => bn v k) (mem_univ j)
      _ ≤ ∑ u, ∑ k, b u k :=
        single_le_sum (fun u _ => sum_nonneg fun k _ => bn u k) (mem_univ v)
      _ ≤ C := le_add_of_nonneg_left zero_le_one
  refine ⟨C, cn, ?_⟩
  intro i j
  rw [hd i j, ht i j, mul_sum]
  apply (abs_sum_le_sum_abs _ _).trans
  apply sum_le_sum
  intro v _
  rw [abs_mul, abs_of_nonneg (hp i v), mul_left_comm C]
  exact mul_le_mul_of_nonneg_left (atSample v j) (hp i v)

/-- A relative error budget can pay a separate atom per column.
    This gives the actual atom functions and their domination, with
    no constraint on the size of the row type. -/
theorem correct [Fintype J] (S P : I → J → ℝ) (δ : ℝ) (hδ : 0 < δ)
    (sn : ∀ i j, 0 ≤ S i j) (err : ∀ i j, 0 ≤ S i j - P i j ∧ S i j - P i j ≤ δ * S i j) :
    ∃ R : J → Atom I J, (∀ h i j, (R h).val i j ≤ S i j) ∧
      ∀ i j, S i j = P i j + ∑ h, δ * (R h).val i j := by
  classical
  let R : J → Atom I J := fun h =>
    ⟨fun i => (S i h - P i h) / δ, fun j => if h = j then 1 else 0,
     fun i => div_nonneg (err i h).1 hδ.le, fun j => by by_cases e : h = j <;> simp [e]⟩
  refine ⟨R, ?_, ?_⟩
  · intro h i j
    by_cases hh : h = j
    · subst h
      simpa [R, Atom.val, div_le_iff₀ hδ, mul_comm] using (err i j).2
    · simpa [R, Atom.val, hh] using sn i j
  · intro i j
    rw [sum_eq_single j]
    · simp [R, Atom.val, mul_div_cancel₀ _ hδ.ne']
    · intro h _ hn
      simp [R, Atom.val, hn]
    · simp

/-- H is the contact payment, T the added-body deficit, M the word loss.
    P is the sum of H and the scaled T factors, S is the true dilated table.
    The budget δ times the number of columns is at most one. -/
theorem dilate [Fintype J] (H T M : I → J → ℝ) (C ε : ℝ)
    (hc : 0 < C) (he : 0 < ε) (hn : ∀ i j, 0 ≤ H i j)
    (tn : ∀ i j, 0 ≤ T i j) (mn : ∀ i j, 0 ≤ M i j)
    (bound : ∀ i j, |M i j - H i j| ≤ C * T i j) :
    ∃ L δ : ℝ, C < L ∧ 0 < δ ∧ (Fintype.card J : ℝ) * δ ≤ 1 ∧
      let P := fun i j => H i j + (L-C) * T i j
      let S := fun i j => M i j + L * T i j
      (∀ i j, 0 ≤ P i j ∧ (1-ε) * S i j ≤ P i j ∧ P i j ≤ S i j ∧
        (T i j = 0 → P i j = M i j)) ∧
      ∃ R : J → Atom I J, (∀ h i j, (R h).val i j ≤ S i j) ∧
        ∀ i j, S i j = P i j + ∑ h, δ * (R h).val i j := by
  let n : ℝ := Fintype.card J
  have hn' : 0 ≤ n := Nat.cast_nonneg _
  let δ := min ε (1 / (1+n))
  have hd : 0 < δ := lt_min he (one_div_pos.mpr (by linarith))
  have hδ : δ * (1+n) ≤ 1 := (le_div_iff₀ (by linarith : 0 < 1+n)).mp (min_le_right _ _)
  have hb : δ ≤ ε := min_le_left _ _
  have hnδ := mul_nonneg hn' hd.le
  let L := 2*C / δ
  have hl : C < L := by
    apply (lt_div_iff₀ hd).mpr
    have := mul_le_mul_of_nonneg_left (show δ ≤ 1 by nlinarith) hc.le
    linarith
  have scale : δ * L = 2*C := mul_div_cancel₀ _ hd.ne'
  refine ⟨L, δ, hl, hd, show n * δ ≤ 1 by nlinarith, ?_⟩
  let P := fun i j => H i j + (L-C) * T i j
  let S := fun i j => M i j + L * T i j
  have sn : ∀ i j, 0 ≤ S i j := fun i j =>
    add_nonneg (mn i j) (mul_nonneg (hc.trans hl).le (tn i j))
  have err (i : I) (j : J) : 0 ≤ S i j - P i j ∧ S i j - P i j ≤ δ * S i j := by
    obtain ⟨lb, ub⟩ := abs_le.mp (bound i j)
    have eq := congrArg (fun z => z * T i j) scale
    dsimp [S, P]
    constructor <;> nlinarith [mul_nonneg hd.le (mn i j)]
  refine ⟨?_, correct S P δ hd sn err⟩
  intro i j
  change 0 ≤ P i j ∧ (1-ε) * S i j ≤ P i j ∧ P i j ≤ S i j ∧ (T i j = 0 → P i j = M i j)
  refine ⟨add_nonneg (hn i j) (mul_nonneg (sub_nonneg.mpr hl.le) (tn i j)), ?_,
    sub_nonneg.mp (err i j).1, ?_⟩
  · linarith [(err i j).2, mul_le_mul_of_nonneg_right hb (sn i j)]
  · intro tie
    have h := bound i j
    rw [tie, mul_zero, abs_nonpos_iff, sub_eq_zero] at h
    simp [P, tie, h]

/-- If the approximation is bounded by S, each of its unit-weight terms
    is admissible. The indices are the disjoint union, with no extra term. -/
theorem combine [Fintype K] [Fintype V] (A : K → Atom I J) (B : V → Atom I J)
    (b : ℝ) (hb : 0 ≤ b) (S : I → J → ℝ)
    (upper : ∀ i j, (∑ k, (A k).val i j) + b * ∑ v, (B v).val i j ≤ S i j) :
    ∃ P : K ⊕ V → Atom I J, (∀ t i j, (P t).val i j ≤ S i j) ∧
      ∀ i j, ∑ t, (P t).val i j = (∑ k, (A k).val i j) + b * ∑ v, (B v).val i j := by
  let P : K ⊕ V → Atom I J := Sum.elim A fun v =>
    ⟨fun i => b * (B v).row i, (B v).col,
      fun i => mul_nonneg hb ((B v).row_nn i), (B v).col_nn⟩
  have pay (i : I) (j : J) :
      ∑ t, (P t).val i j = (∑ k, (A k).val i j) + b * ∑ v, (B v).val i j := by
    rw [Fintype.sum_sum_type, mul_sum]
    simp [P, Atom.val, mul_assoc]
  refine ⟨P, ?_, pay⟩
  intro t i j
  calc
    (P t).val i j ≤ ∑ u, (P u).val i j :=
      single_le_sum (fun u _ => (P u).nn i j) (mem_univ t)
    _ ≤ S i j := (pay i j).trans_le (upper i j)

#print axioms share
#print axioms uniformBound
#print axioms correct
#print axioms dilate
#print axioms combine
end ContactCheck
