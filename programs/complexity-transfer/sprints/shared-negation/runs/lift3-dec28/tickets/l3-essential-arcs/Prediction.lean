import Mathlib.Tactic

namespace DirectArcs.Prediction
open Finset

abbrev Word (n : ℕ) := Fin n → Bool
variable {n : ℕ}

/-- Only earlier positions may determine whether to predict a one. -/
def Past (p : Fin n → Word n → Bool) : Prop :=
  ∀ j x y, (∀ h, h < j → x h = y h) → p j x = p j y

def flip (j : Fin n) (x : Word n) : Word n :=
  fun h => if h = j then !(x h) else x h

def swapAt (j : Fin n) : Equiv.Perm (Word n) where
  toFun := flip j
  invFun := flip j
  left_inv x := by funext h; by_cases ht : h = j <;> simp [flip, ht]
  right_inv x := by funext h; by_cases ht : h = j <;> simp [flip, ht]

def gain (p : Fin n → Word n → Bool) (x : Word n) (j : Fin n) : ℤ :=
  if p j x then (if x j then 1 else -2) else 0

noncomputable def factor (p : Fin n → Word n → Bool) (x : Word n) (j : Fin n) : ℝ :=
  if p j x then (if x j then 3/2 else 1/2) else 1

noncomputable def capital (p : Fin n → Word n → Bool) (x : Word n) (t : ℕ) :=
  ∏ i : Fin n with i.val < t, factor p x i

theorem conserved {p : Fin n → Word n → Bool} (hp : Past p)
    (t : ℕ) (ht : t ≤ n) :
    ∑ x : Word n, capital p x t = (2:ℝ) ^ n := by
  induction t with
  | zero => simp [capital, Word, Fintype.card_fun]
  | succ t ih =>
    let j : Fin n := ⟨t, ht⟩
    have step (x : Word n) : capital p x (t+1) = factor p x j * capital p x t := by
      have ins : (univ.filter (fun i : Fin n => i.val < t+1)) =
          insert j (univ.filter (fun i : Fin n => i.val < t)) := by
        ext i
        simp only [mem_filter, mem_univ, true_and, mem_insert, Fin.ext_iff, j]
        omega
      unfold capital
      rw [ins, prod_insert (by simp [j])]
    have pair (x : Word n) :
        capital p x (t+1) + capital p (swapAt j x) (t+1) = 2 * capital p x t := by
      have same (i : Fin n) (hi : i < j) : swapAt j x i = x i := by
        change flip j x i = x i
        simp [flip, hi.ne]
      have prev (i : Fin n) (hi : i ≤ j) : p i (swapAt j x) = p i x :=
        hp i _ _ (fun a ha => same a (ha.trans_le hi))
      have old : capital p (swapAt j x) t = capital p x t := by
        apply prod_congr rfl
        intro i hi
        have lt : i < j := (mem_filter.mp hi).2
        simp [factor, prev i lt.le, same i lt]
      have bit : swapAt j x j = !(x j) := by
        change flip j x j = _
        simp [flip]
      rw [step, step, old, ← add_mul]
      have rate : factor p x j + factor p (swapAt j x) j = 2 := by
        unfold factor
        rw [prev j le_rfl, bit]
        cases p j x <;> cases x j <;> norm_num
      rw [rate]
    have eq := Finset.sum_congr (s₁ := Finset.univ) rfl
      (fun x _ => pair x)
    rw [sum_add_distrib, Equiv.sum_comp (swapAt j) (fun x => capital p x (t+1)),
        ← mul_sum, ih (by omega)] at eq
    linarith

theorem line (z : ℤ) : (z : ℝ) ≤ (3/2 : ℝ)^z := by
  by_cases hz : z < 0
  · exact (show (z : ℝ) < 0 by exact_mod_cast hz).le.trans (by positivity)
  lift z to ℕ using le_of_not_gt hz
  rw [zpow_natCast, Int.cast_natCast]
  have aux (a : ℕ) : (a : ℝ) + 2 ≤ (3/2 : ℝ)^(a+2) := by
    induction a with
    | zero => norm_num
    | succ a ih =>
      rw [show a.succ + 2 = (a+2)+1 by omega, pow_succ]
      push_cast
      linarith [show (0:ℝ) ≤ a by positivity]
  match z with
  | 0 => norm_num
  | 1 => norm_num
  | a+2 => simpa using aux a

theorem bound (p : Fin n → Word n → Bool) (x : Word n) :
    ((∑ j, gain p x j : ℤ) : ℝ) ≤ capital p x n := by
  apply (line _).trans
  have eq : (univ.filter (fun i : Fin n => i.val < n)) = univ :=
    filter_true_of_mem (fun i _ => i.isLt)
  unfold capital
  have aux (A : Finset (Fin n)) :
      (3/2 : ℝ)^(∑ j ∈ A, gain p x j) = ∏ j ∈ A, (3/2 : ℝ)^gain p x j := by
    induction A using Finset.induction_on with
    | empty => simp
    | @insert a A ha ih =>
      rw [sum_insert ha, prod_insert ha, zpow_add₀ (by norm_num : (3/2:ℝ) ≠ 0), ih]
  rw [eq, aux]
  apply prod_le_prod
  · intro i _
    positivity
  · intro i _
    unfold factor gain
    cases p i x <;> cases x i <;> norm_num

theorem subset {p : Fin n → Word n → Bool} (hp : Past p) (S : Finset (Word n)) :
    ∑ x ∈ S, ((∑ j, gain p x j : ℤ) : ℝ) ≤ 2^n := by
  rw [← conserved hp n le_rfl]
  refine (sum_le_sum (s := S) (fun x _ => bound p x)).trans ?_
  apply sum_le_sum_of_subset_of_nonneg (subset_univ _)
  intro x _ _
  apply prod_nonneg
  intro i _
  unfold factor
  split_ifs <;> norm_num

/-- Predict from any earlier witness whose other one bits cover the prefix.
This predicate does not inspect the current target digit of x. -/
def trigger (S : Set (Word n)) (i j : Fin n) (x : Word n) : Prop :=
  x i = true ∧ ∃ y ∈ S, y i = false ∧ y j = true ∧
  (∀ h, h < i → y h = x h) ∧ (∀ h, h < j → h ≠ i → x h = true → y h = true)

theorem triggerPast {S : Set (Word n)} {i j : Fin n} (ij : i < j)
    {x z : Word n} (eq : ∀ h, h < j → x h = z h) (tr : trigger S i j x) :
    trigger S i j z := by
  obtain ⟨xi, y, hy, yi, yj, pre, oth⟩ := tr
  exact ⟨(eq i ij).symm.trans xi, y, hy, yi, yj, fun h lt =>
    (pre h lt).trans (eq h (lt.trans ij)), fun h lt ne zh =>
    oth h lt ne ((eq h lt).trans zh)⟩

/-- If the source is erased in a pair of ones and collides with a later
erasure or an unchanged word, the predicting branch was available. -/
theorem noCollision {S : Set (Word n)} {x y : Word n} {i j : Fin n}
    (ij : i < j) (xi : x i = true) (xj : x j = true)
    (hy : y ∈ S) (yi : y i = false)
    (pre : ∀ h, h < i → y h = x h) (more : ∀ h, h ≠ i → x h = true → y h = true)
    (skip : ¬trigger S i j x) : False :=
  skip ⟨xi, y, hy, yi, more j ij.ne' xj, pre, fun h _ => more h⟩

/-- Combine both polarities with the matching's two-moment bound. -/
theorem matching (r d h : ℝ) (mass : h ≤ 8 - 2*d)
    (variance : (4*h - r*d)^2 ≤ 3*r*d) : (r+16)*d ≤ 67 := by
  nlinarith [sq_nonneg (4*h - r*d + 3)]

#print axioms conserved
#print axioms line
#print axioms bound
#print axioms subset
#print axioms triggerPast
#print axioms noCollision
#print axioms matching
end DirectArcs.Prediction
