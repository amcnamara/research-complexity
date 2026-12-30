import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Recovery with a common shift, an arbitrary restricted domain, and
a triangular signal. Count only the positions of wrong binary decisions. -/
namespace WeakOrder.Recovery
noncomputable section
open Finset
variable {I : Type*} [Fintype I] [LinearOrder I]

def signal (base : I → (I → Bool) → ℝ) (gap : I → ℝ) (x : I → Bool) (i : I) :=
  base i x + if x i then gap i else 0

def errors (base : I → (I → Bool) → ℝ) (gap v : I → ℝ) (x : I → Bool) :=
  univ.filter fun i => decide (base i x + gap i / 2 ≤ v i) ≠ x i

variable (base : I → (I → Bool) → ℝ) (gap : I → ℝ)

/-- A tie is predicted as true. The greatest disagreement has the same
predictor for both inputs, so it cannot give the same mistake bit. -/
theorem uniqueBits (tri : ∀ i x y, (∀ j, i < j → x j = y j) → base i x = base i y)
    (v : I → ℝ) (x y : I → Bool) (same : errors base gap v x = errors base gap v y) :
    x = y := by
  by_contra ne
  have diff : ∃ i, x i ≠ y i := Function.ne_iff.mp ne
  let s := univ.filter fun i => x i ≠ y i
  have hn : s.Nonempty := by
    obtain ⟨i, hi⟩ := diff
    exact ⟨i, mem_filter.mpr ⟨mem_univ _, hi⟩⟩
  let i := s.max' hn
  have dx : x i ≠ y i := (mem_filter.mp (s.max'_mem hn)).2
  have e : base i x = base i y := by
    apply tri
    intro j hj
    by_contra d
    have mem : j ∈ s := mem_filter.mpr ⟨mem_univ _, d⟩
    exact (not_le.mpr hj) (le_max' s j mem)
  have h : i ∈ errors base gap v x ↔ i ∈ errors base gap v y := by rw [same]
  simp only [errors, mem_filter, mem_univ, true_and, e] at h
  cases ex : x i <;> cases ey : y i <;>
    cases he : decide (base i y + gap i / 2 ≤ v i) <;> simp_all

omit [LinearOrder I] in
theorem energy (v : I → ℝ) (x : I → Bool) (b : ℝ) (gapBound : ∀ i, 2*b ≤ gap i)
    (pb : 0 < b) :
    ((errors base gap v x).card : ℝ)*b^2 ≤ ∑ i, (v i - signal base gap x i)^2 := by
  have each (i : I) (hi : i ∈ errors base gap v x) :
      b^2 ≤ (v i - signal base gap x i)^2 := by
    have h := (mem_filter.mp hi).2
    cases e : x i
    · simp [e] at h
      simp only [signal, e, Bool.false_eq_true, if_false, add_zero]
      exact pow_le_pow_left₀ pb.le (by linarith [gapBound i]) _
    · simp [e] at h
      simp only [signal, e, if_true]
      rw [sub_sq_comm]
      exact pow_le_pow_left₀ pb.le (by linarith [gapBound i]) _
  calc
    _ = ∑ _i ∈ errors base gap v x, b^2 := by rw [sum_const, nsmul_eq_mul]
    _ ≤ _ := (sum_le_sum each).trans (sum_le_sum_of_subset_of_nonneg
      (subset_univ _) (fun _ _ _ => sq_nonneg _))

def masks (I : Type*) [Fintype I] (m : ℕ) :=
  (univ : Finset I).powerset.filter fun s => s.card ≤ m

omit [LinearOrder I] in
theorem masksBound (m : ℕ) (u : ℝ) (lo : 0 ≤ u) (hi : u ≤ 1) :
    ((masks I m).card : ℝ) * u^m ≤ (1+u)^Fintype.card I := by
  calc
    _ = ∑ _s ∈ masks I m, u^m := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ s ∈ masks I m, u^s.card :=
      sum_le_sum fun s h => pow_le_pow_of_le_one lo hi (mem_filter.mp h).2
    _ ≤ ∑ s ∈ (univ : Finset I).powerset, u^s.card :=
      sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun _ _ _ => by positivity
    _ = _ := by
      have e := prod_one_add (f := fun _ : I => u) univ
      simpa only [prod_const, card_univ] using e.symm

/-- Each input may use a different approximation from the common book. -/
theorem count (tri : ∀ i x y, (∀ j, i < j → x j = y j) → base i x = base i y)
    (b : ℝ) (pb : 0 < b) (gapBound : ∀ i, 2*b ≤ gap i)
    (words : Finset (I → Bool)) (book : Finset (I → ℝ)) (enc : (I → Bool) → I → ℝ)
    (mem : ∀ x ∈ words, enc x ∈ book)
    (fit : ∀ x ∈ words, 1024 * (∑ i, (enc x i - signal base gap x i)^2) ≤
      (Fintype.card I : ℝ) * b^2) (u : ℝ) (lo : 0 ≤ u) (hi : u ≤ 1) :
    (words.card : ℝ)*u^(Fintype.card I/1024) ≤ (book.card : ℝ)*(1+u)^Fintype.card I := by
  classical
  let m := Fintype.card I / 1024
  let f (x : I → Bool) := (enc x, errors base gap (enc x) x)
  have within (x) (hx : x ∈ words) : f x ∈ book ×ˢ masks I m := by
    refine mem_product.mpr ⟨mem x hx, mem_filter.mpr
      ⟨mem_powerset.mpr (subset_univ _), ?_⟩⟩
    apply (Nat.le_div_iff_mul_le (by norm_num : 0 < 1024)).mpr
    have h := energy base gap (enc x) x b gapBound pb
    have c : (((errors base gap (enc x) x).card : ℝ) * 1024) ≤ (Fintype.card I : ℝ) := by
      apply le_of_mul_le_mul_right _ (sq_pos_of_pos pb)
      linarith only [h, fit x hx]
    exact_mod_cast c
  have inj : Set.InjOn f ↑words := by
    intro x _ y _ h
    have a : enc x = enc y := congrArg Prod.fst h
    have d : errors base gap (enc x) x = errors base gap (enc y) y := congrArg Prod.snd h
    rw [a] at d
    exact uniqueBits base gap tri _ x y d
  have card := card_le_card_of_injOn f within inj
  rw [card_product] at card
  calc
    _ ≤ (book.card : ℝ) * (masks I m).card * u^m :=
      mul_le_mul_of_nonneg_right (by exact_mod_cast card) (by positivity)
    _ ≤ _ := by
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_left (masksBound (I := I) m u lo hi) (by positivity)

#print axioms uniqueBits
#print axioms energy
#print axioms masksBound
#print axioms count

end
end WeakOrder.Recovery
