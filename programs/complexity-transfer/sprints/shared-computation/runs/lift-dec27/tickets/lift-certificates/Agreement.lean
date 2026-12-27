import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Powerset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! A weak anticode bound for a product of four-symbol spaces.
Index the polynomial coefficients by subsets instead of degrees. -/
namespace Posterior
open Finset

def corr (a b : Fin 4) : ℚ := if a = b then 1 else -(1/3)

lemma gram (a b : Fin 4) :
    corr a b = (3/4) * ∑ c : Fin 4, corr a c * corr b c := by
  have aux (x y : Fin 4) : corr x y = (if x = y then 4/3 else 0) - 1/3 := by
    by_cases h : x = y <;> norm_num [corr,h]
  have zero : (∑ c : Fin 4, corr b c) = 0 := by
    simp_rw [aux b]
    rw [sum_sub_distrib]
    norm_num
  simp_rw [aux a,sub_mul,ite_mul,zero_mul]
  rw [sum_sub_distrib,← mul_sum,zero]
  simp [corr,eq_comm]
  split <;> norm_num

variable {I : Type} [DecidableEq I]
abbrev Letter (I : Type) := I → Fin 4
variable (A : Finset (Letter I))

def energy (w : Letter I → ℚ) (S : Finset I) : ℚ :=
  ∑ x ∈ A, ∑ y ∈ A, w x * w y * ∏ i ∈ S, corr (x i) (y i)

lemma nonnegEnergy (w : Letter I → ℚ) (S : Finset I) : 0 ≤ energy A w S := by
  induction S using Finset.induction_on generalizing w with
  | empty =>
    simpa [energy,sq,sum_mul_sum] using sq_nonneg (∑ x ∈ A, w x)
  | @insert i S hi ih =>
    let u := fun (c : Fin 4) (x : Letter I) => w x * corr (x i) c
    have eq : energy A w (insert i S) = (3/4) * ∑ c, energy A (u c) S := by
      unfold energy
      rw [sum_comm (s := univ) (t := A),mul_sum]
      apply sum_congr rfl
      intro x _
      rw [sum_comm (s := univ) (t := A),mul_sum]
      apply sum_congr rfl
      intro y _
      rw [prod_insert hi,gram (x i) (y i),mul_assoc (3/4 : ℚ),sum_mul,mul_left_comm, mul_sum]
      congr 1
      apply sum_congr rfl
      intro c _
      unfold u
      ring
    rw [eq]
    exact mul_nonneg (by norm_num) (sum_nonneg fun c _ => ih (u c))

def part (s : ℚ) (S T : Finset I) : ℚ :=
  ∑ x ∈ A, ∑ y ∈ A, (∏ i ∈ S, corr (x i) (y i)) *
    ∏ i ∈ T, (1 + s * corr (x i) (y i))

lemma part_insert (s : ℚ) {i : I} {S T : Finset I} (h : i ∉ S) (g : i ∉ T) :
    part A s S (insert i T) = part A s S T + s * part A s (insert i S) T := by
  unfold part
  simp only [mul_sum,← sum_add_distrib,prod_insert h,prod_insert g]
  apply sum_congr rfl
  intro x _
  apply sum_congr rfl
  intro y _
  ring

lemma compare (S T : Finset I) (h : Disjoint S T) :
    |part A (-1) S T| ≤ part A 1 S T := by
  induction T using Finset.induction_on generalizing S with
  | empty =>
    have z := nonnegEnergy A (fun _ => 1) S
    simp only [energy,one_mul] at z
    simpa [part] using abs_le.mpr (And.intro (neg_le_self z) le_rfl)
  | @insert i T hi ih =>
    obtain ⟨hs,ht⟩ := disjoint_insert_right.mp h
    rw [part_insert A (-1) hs hi, part_insert A 1 hs hi, neg_one_mul, one_mul, ← sub_eq_add_neg]
    exact (abs_sub _ _).trans (add_le_add (ih S ht) (ih _ (disjoint_insert_left.mpr ⟨hi,ht⟩)))

variable [Fintype I]

/-- Multilinear expansion evaluated after all variables receive the same p. -/
lemma evaluate (p s : ℚ) :
    (∑ S : Finset I, p^S.card * part A s S (univ \ S)) =
    ∑ x ∈ A, ∑ y ∈ A, ∏ i, ((p+s)*corr (x i) (y i) + 1) := by
  unfold part
  simp only [mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro x _
  rw [sum_comm]
  apply sum_congr rfl
  intro y _
  have h (i : I) : (p+s)*corr (x i) (y i) + 1 =
      p*corr (x i) (y i) + (1 + s*corr (x i) (y i)) := by ring
  simp_rw [h]
  rw [prod_add,powerset_univ]
  simp only [prod_mul_distrib,prod_const,mul_assoc]

lemma atOne :
    (∑ S : Finset I, part A (-1) S (univ \ S)) = (A.card : ℚ)^2 := by
  simpa [sq] using evaluate A 1 (-1)

lemma atTwo :
    (∑ S : Finset I, 2^S.card * part A 1 S (univ \ S)) =
      (A.card : ℚ) * 4^(Fintype.card I) := by
  rw [evaluate]
  have diag (x y : Letter I) :
      (∏ i, (((2:ℚ)+1) * corr (x i) (y i) + 1)) =
      if x = y then 4^(Fintype.card I) else 0 := by
    by_cases e : x = y
    · subst y
      norm_num [corr]
    rw [if_neg e]
    have diff : ∃ i, x i ≠ y i := by
      by_contra hn
      exact e (funext fun i => by_contra fun hi => hn ⟨i,hi⟩)
    obtain ⟨i,h⟩ := diff
    exact prod_eq_zero (mem_univ i) (by norm_num [corr,h])
  simp_rw [diag]
  have inner (x) (hx : x ∈ A) :
      (∑ y ∈ A, if x = y then (4:ℚ)^(Fintype.card I) else 0) = 4^(Fintype.card I) := by
    simp [hx]
  rw [sum_congr rfl inner]
  simp

def Intersects {T : Type} [DecidableEq T] (B : Finset (I → T)) (k : ℕ) :=
  ∀ x ∈ B, ∀ y ∈ B, k ≤ (univ.filter fun i => x i = y i).card

lemma low {k : ℕ} (h : Intersects A k) (S : Finset I) (hs : S.card < k) :
    part A (-1) S (univ \ S) = 0 := by
  apply sum_eq_zero
  intro x hx
  apply sum_eq_zero
  intro y hy
  have hn : ¬(univ.filter fun i => x i = y i) ⊆ S :=
    fun u => not_le.mpr hs ((h x hx y hy).trans (card_le_card u))
  obtain ⟨i,hi,ni⟩ := not_subset.mp hn
  apply mul_eq_zero_of_right
  apply prod_eq_zero (mem_sdiff.mpr ⟨mem_univ i,ni⟩)
  simp [corr,(mem_filter.mp hi).2]

/-- On any finite four-letter cube, pairwise k agreements
force density at most 2^(-k). -/
theorem four {k : ℕ} (h : Intersects A k) :
    2^k * A.card ≤ 4^(Fintype.card I) := by
  have step (S : Finset I) :
      (2:ℚ)^k * part A (-1) S (univ \ S) ≤ 2^S.card * part A 1 S (univ \ S) := by
    have comp := compare A S (univ \ S) disjoint_sdiff_self_right
    rcases lt_or_ge S.card k with hs | hs
    · rw [low A h S hs,mul_zero]
      exact mul_nonneg (by positivity) ((abs_nonneg _).trans comp)
    calc
      _ ≤ 2^k * |part A (-1) S (univ \ S)| :=
        mul_le_mul_of_nonneg_left (le_abs_self _) (by positivity)
      _ ≤ _ := mul_le_mul (pow_le_pow_right₀ (by norm_num) hs) comp (abs_nonneg _) (by positivity)
  have total := sum_le_sum (s := univ) (fun S _ => step S)
  rw [← mul_sum,atOne,atTwo,sq,← mul_assoc,mul_comm (A.card : ℚ) (4^_)] at total
  by_cases e : A = ∅
  · simp [e]
  have pos : 0 < (A.card : ℚ) := by exact_mod_cast card_pos.mpr (nonempty_iff_ne_empty.mpr e)
  exact_mod_cast le_of_mul_le_mul_right total pos

#print axioms four
end Posterior
