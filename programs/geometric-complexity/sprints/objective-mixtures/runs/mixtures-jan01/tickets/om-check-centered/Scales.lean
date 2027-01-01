import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Checks on the actual-row side of the centered lift. -/
namespace CenteredReview
open Finset
open scoped Classical

/-- All errors for the extension of a prefix are nondecreasing. -/
theorem telescoping (a : ℕ → ℝ) (C : ℝ) (hc : 1 ≤ C)
    (ha : ∀ i, 0 ≤ a i) (n : ℕ) :
    ∀ j ≤ n, a n ≤ a j + ∑ i ∈ range n, max 0 (C*a (i+1)-a i) := by
  induction n with
  | zero =>
    intro j hj
    simp [show j = 0 by omega]
  | succ n ih =>
    intro j hj
    rcases eq_or_lt_of_le hj with e|e
    · rw [e]
      exact le_add_of_nonneg_right (sum_nonneg fun _ _ => le_max_left _ _)
    rw [sum_range_succ]
    have h := le_max_right (0:ℝ) (C*a (n+1)-a n)
    linarith [ih j (by omega), mul_le_mul_of_nonneg_right hc (ha (n+1))]

def Copy (a old u D v : ℝ) :=
  0 ≤ v ∧ v ≤ a ∧ v ≤ u ∧ a-v ≤ old-u+D

theorem copy_exists (a old u D : ℝ) (ha : 0 ≤ a) (lo : 0 ≤ u)
    (hi : u ≤ old) (hd : 0 ≤ D) (scale : a ≤ old+D) :
    Copy a old u D (min u a) := by
  refine ⟨le_min lo ha, min_le_right _ _, min_le_left _ _, ?_⟩
  rcases le_total u a with h|h
  · rw [min_eq_left h]; linarith
  · rw [min_eq_right h]; linarith

theorem copy_forced (a old u v : ℝ) (h : Copy a old u 0 v) :
    (u = 0 → v = 0) ∧ (u = old → v = a) := by
  obtain ⟨lo,hi,top,bot⟩ := h
  constructor <;> intro he <;> linarith

/-- Symmetric linear bounds for the product with the signed local copy. -/
theorem local_product (a b z M w : ℝ) (h₀ : -M*b ≤ w) (h₁ : w ≤ M*b)
    (h₂ : -M*(a-b) ≤ z-w) (h₃ : z-w ≤ M*(a-b)) :
    (b = 0 → w = 0) ∧ (b = a → w = z) := by
  constructor <;> intro he
  · subst b; linarith
  · subst b; linarith

/-- The strict gap can be chosen on a finite list which may be empty. -/
theorem finite_gap {A : Type*} [Fintype A] (g : A → ℝ) :
    ∃ η : ℝ, 0 < η ∧ η < 1 ∧ ∀ i, 0 < g i → η < g i := by
  let S := univ.filter fun i => 0 < g i
  by_cases ne : S.Nonempty
  · obtain ⟨j,hj,low⟩ := exists_min_image S g ne
    have h := (mem_filter.mp hj).2
    refine ⟨min 1 (g j) / 2, by positivity, ?_, ?_⟩
    · linarith [min_le_left (1:ℝ) (g j)]
    · intro i hi
      linarith [low i (mem_filter.mpr ⟨mem_univ _,hi⟩), min_le_right (1:ℝ) (g j)]
  · refine ⟨1/2, by norm_num, by norm_num, ?_⟩
    intro i hi
    exact (ne ⟨i, mem_filter.mpr ⟨mem_univ _,hi⟩⟩).elim

/-- At a live non-low prefix a negative excess would accept the predecessor. -/
lemma predecessor (a b H q p σ η : ℝ) (ha : 0 < a)
    (gap : 0 < σ - (q*p/a + H*(b/a)) → η < σ - (q*p/a + H*(b/a)))
    (no : ¬ q*p/a + H*(b/a) ≤ σ - η) :
    -H*b ≤ q*p - a*σ := by
  have h : σ ≤ q*p/a + H*(b/a) := by
    by_contra! lt
    linarith [gap (sub_pos.mpr lt)]
  rw [← mul_div_assoc, ← add_div, le_div_iff₀ ha] at h
  linarith

/-- A clean prefix ends just before the first positive allowance. Keep the
raw value only after a live step before the first low extreme. -/
noncomputable def kept (p a : ℕ → ℝ) (low : ℕ → Prop) : ℕ → ℝ
  | 0 => p 0
  | i+1 => if 0 < a i ∧ ¬low i then p (i+1) else 0

def Feasible (a b H M r p next rhs : ℝ) : Prop :=
  -M*a ≤ r ∧ r ≤ M*a ∧ r ≤ p ∧ -H*b ≤ next ∧ next ≤ rhs

theorem clean_prefix (n : ℕ) (a q p cut : ℕ → ℝ) (low : ℕ → Prop)
    (H M K : ℝ) (hh : 0 ≤ H) (hm : H ≤ M) (start : 0 ≤ p 0)
    (scales : ∀ i ≤ n, 0 ≤ a i)
    (active : ∀ i < n, 0 < a i → 0 ≤ q i ∧ cut i + H*q i ≤ K)
    (nested : ∀ i, i+1 < n → 0 < a (i+1) ∧ ¬low (i+1) → 0 < a i ∧ ¬low i)
    (before : ∀ i < n, 0 < a i ∧ ¬low i →
       |p i| ≤ M*a i ∧ p (i+1) = q i*p i - a i*cut i ∧ -H*a (i+1) ≤ p (i+1)) :
    ∃ r : ℕ → ℝ, ∀ i < n,
      Feasible (a i) (a (i+1)) H M (r i) (kept p a low i) (kept p a low (i+1))
        (q i*r i - a i*cut i + (if low i then K*a i else 0)) := by
  have m0 : 0 ≤ M := hh.trans hm
  have lower (i : ℕ) (hi : i ≤ n) : -H*a i ≤ kept p a low i := by
    cases i with
    | zero =>
      rw [kept]
      nlinarith [scales 0 hi]
    | succ i =>
      rw [kept]
      split
      · rename_i h
        exact (before i hi h).2.2
      · nlinarith [scales (i+1) hi]
  let r (i : ℕ) := if 0 < a i then
    (if low i then min 0 (kept p a low i) else p i) else 0
  refine ⟨r, fun i hi => ?_⟩
  have bound := lower i hi.le
  have an := scales i hi.le
  have hn := lower (i+1) hi
  rcases eq_or_lt_of_le an with zero|live
  · have hz : r i = 0 := if_neg (by linarith)
    have hz' : kept p a low (i+1) = 0 := by
      rw [kept, if_neg (by simp [← zero])]
    refine ⟨?_,?_,?_,hn,?_⟩ <;> simp [hz,hz',← zero]
    simpa [← zero] using bound
  by_cases fired : low i
  · have hr : r i = min 0 (kept p a low i) := by simp [r,live,fired]
    obtain ⟨hq,credit⟩ := active i hi live
    have hr' : -H*a i ≤ r i := by
      rw [hr]
      exact le_min (by nlinarith) bound
    have hz : kept p a low (i+1) = 0 := by simp [kept,fired]
    refine ⟨by nlinarith, ?_, ?_, hn, ?_⟩
    · rw [hr]; exact (min_le_left _ _).trans (mul_nonneg m0 an)
    · rw [hr]; exact min_le_right _ _
    · rw [hz,if_pos fired]
      nlinarith [mul_le_mul_of_nonneg_left hr' hq, mul_le_mul_of_nonneg_left credit an]
  · have hr : r i = p i := by simp [r,live,fired]
    have hp : kept p a low i = p i := by
      cases i with
      | zero => rfl
      | succ i => rw [kept, if_pos (nested i hi ⟨live,fired⟩)]
    obtain ⟨room,eq,_⟩ := before i hi ⟨live,fired⟩
    obtain ⟨lo,up⟩ := abs_le.mp room
    refine ⟨by rw [hr,neg_mul]; exact lo, hr.le.trans up, by rw [hr,hp], hn, ?_⟩
    rw [kept, if_pos ⟨live,fired⟩, hr, eq, if_neg fired, add_zero]

#print axioms telescoping
#print axioms copy_exists
#print axioms copy_forced
#print axioms local_product
#print axioms finite_gap
#print axioms predecessor
#print axioms clean_prefix

end CenteredReview
