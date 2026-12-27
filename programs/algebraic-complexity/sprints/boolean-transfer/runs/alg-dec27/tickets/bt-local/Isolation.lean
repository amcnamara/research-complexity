import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Ring.Basic

/- Successive independent uniform draws of path indices. A path uses one to
three groups. No assumptions on group geometry or on distinctness of draws. -/
namespace GridIsolation

open Finset

variable {α γ : Type*} [DecidableEq α] [DecidableEq γ]
variable (f : α → Finset γ)

/-- Members of A that use at least one group from U. -/
def touch (A : Finset α) (U : Finset γ) : Finset α :=
  U.biUnion fun g => A.filter fun i => g ∈ f i

lemma touched {A : Finset α} {U : Finset γ} {i : α} :
    i ∈ touch f A U ↔ i ∈ A ∧ ∃ g ∈ U, g ∈ f i := by
  simp only [touch, mem_biUnion, mem_filter]
  constructor
  · rintro ⟨g, hg, ha, hi⟩
    exact ⟨ha, g, hg, hi⟩
  · rintro ⟨ha, g, hg, hi⟩
    exact ⟨g, hg, ha, hi⟩

lemma count (A : Finset α) (U : Finset γ) (k : ℕ)
    (h : ∀ g, (A.filter fun i => g ∈ f i).card ≤ k) :
    (touch f A U).card ≤ U.card * k := by
  unfold touch
  refine card_biUnion_le.trans ?_
  simpa only [smul_eq_mul] using sum_le_card_nsmul U
    (fun g => (A.filter fun i => g ∈ f i).card) k (fun g _ => h g)

/-- All groups used so far are in U. The isolated indices A have mutually
disjoint footprints within U. -/
def Good (U : Finset γ) (A : Finset α) : Prop :=
  (∀ i ∈ A, f i ⊆ U) ∧ (∀ g, (A.filter fun i => g ∈ f i).card ≤ 1)

variable [Fintype α]

/-- A repeated draw removes that index if it was still isolated. -/
def step (U : Finset γ) (A : Finset α) (x : α) : Finset α :=
  if x ∈ touch f univ U then A \ touch f A (f x) else insert x A

variable {f} {U : Finset γ} {A : Finset α}

lemma remains (h : Good f U A) (x : α) :
    Good f (U ∪ f x) (step f U A x) := by
  unfold step
  split
  · exact ⟨fun i hi => (h.1 i (mem_sdiff.mp hi).1).trans subset_union_left,
      fun g => (card_le_card (filter_subset_filter _ sdiff_subset)).trans (h.2 g)⟩
  · rename_i fresh
    have dis : ∀ g ∈ f x, g ∉ U := fun g hg hu =>
      fresh ((touched f).mpr ⟨mem_univ _, g, hu, hg⟩)
    constructor
    · intro i hi
      rcases mem_insert.mp hi with rfl | hi
      · exact subset_union_right
      · exact (h.1 i hi).trans subset_union_left
    · intro g
      rw [card_le_one]
      intro a ha b hb
      obtain ⟨ma, ga⟩ := mem_filter.mp ha
      obtain ⟨mb, gb⟩ := mem_filter.mp hb
      rcases mem_insert.mp ma with rfl | ha' <;> rcases mem_insert.mp mb with rfl | hb'
      · rfl
      · exact (dis g ga (h.1 _ hb' gb)).elim
      · exact (dis g gb (h.1 _ ha' ga)).elim
      · exact card_le_one.mp (h.2 g) a (mem_filter.mpr ⟨ha', ga⟩)
          b (mem_filter.mpr ⟨hb', gb⟩)

lemma fresh_gain (h : Good f U A) (x : α) (hx : (f x).Nonempty)
    (fresh : x ∉ touch f univ U) : (step f U A x).card = A.card + 1 := by
  obtain ⟨g, hg⟩ := hx
  rw [step, if_neg fresh, card_insert_of_not_mem]
  exact fun ha => fresh ((touched f).mpr ⟨mem_univ _, g, h.1 x ha hg, hg⟩)

lemma hit_loss (h : Good f U A) (x : α) (hx : (f x).card ≤ 3)
    (hit : x ∈ touch f univ U) : A.card ≤ (step f U A x).card + 3 := by
  have hc := count f A (f x) 1 h.2
  have hs : touch f A (f x) ⊆ A := fun _ hi => ((touched f).mp hi).1
  have he := card_sdiff_add_card_eq_card hs
  rw [step, if_pos hit]
  omega

private lemma loss_factor {s : ℝ} (lo : 3 / 4 ≤ s) (hi : s ≤ 1) :
    1 ≤ s ^ 3 * (s + 8 * (1 - s)) := by
  have ht : 0 ≤ s - 3 / 4 := by linarith
  have h : 0 ≤ 7 * s ^ 3 - s ^ 2 - s - 1 := by
    nlinarith [pow_nonneg ht 3, sq_nonneg (s - 3 / 4)]
  nlinarith only [mul_nonneg (sub_nonneg.mpr hi) h]

private lemma potential {s : ℝ} (lo : 3 / 4 ≤ s) (hi : s ≤ 1)
    {i j : ℕ} (h : i ≤ j + 3) :
    s ^ j ≤ s ^ (i + 1) + 8 * (1 - s) * s ^ i := by
  have hs : 0 ≤ s := by linarith
  calc
    s ^ j ≤ s ^ j * (s ^ 3 * (s + 8 * (1 - s))) :=
      le_mul_of_one_le_right (pow_nonneg hs _) (loss_factor lo hi)
    _ = s ^ (j + 3) * (s + 8 * (1 - s)) := by rw [pow_add, mul_assoc]
    _ ≤ s ^ i * (s + 8 * (1 - s)) :=
      mul_le_mul_of_nonneg_right (pow_le_pow_of_le_one hs hi h) (by linarith)
    _ = _ := by rw [pow_succ]; ring

/-- A deterministic bound for all continuations of a common history. -/
lemma contract (inv : Good f U A) (small : 16 * (touch f univ U).card ≤ Fintype.card α)
    (nonempty : ∀ x, (f x).Nonempty) (size : ∀ x, (f x).card ≤ 3)
    {s : ℝ} (lo : 3 / 4 ≤ s) (hi : s ≤ 1) :
    ∑ x : α, s ^ (step f U A x).card ≤
      (Fintype.card α : ℝ) * ((1 + s) / 2) * s ^ A.card := by
  let K := 8 * (1 - s) * s ^ A.card
  let H := touch f univ U
  have hs : 0 ≤ s := by linarith
  have hk : 0 ≤ K := mul_nonneg (mul_nonneg (by norm_num) (sub_nonneg.mpr hi))
    (pow_nonneg hs _)
  have hc : 16 * (H.card : ℝ) ≤ Fintype.card α := by exact_mod_cast small
  calc
    _ ≤ ∑ x : α, (s ^ (A.card + 1) + (if x ∈ H then K else 0)) := by
      refine sum_le_sum fun x _ => ?_
      by_cases h : x ∈ H
      · rw [if_pos h]
        exact potential lo hi (hit_loss inv x (size x) h)
      · rw [if_neg h, fresh_gain inv x (nonempty x) h, add_zero]
    _ = Fintype.card α * s ^ (A.card + 1) + H.card * K := by
      rw [sum_add_distrib, ← sum_filter (fun x => x ∈ H) (fun _ => K)]
      simp [filter_mem_eq_inter]
    _ ≤ _ := by
      have h := mul_le_mul_of_nonneg_right hc hk
      unfold K at h ⊢
      rw [pow_succ]
      linarith only [h]

/-- Sum over all ordered continuations, before division by the number of
draw sequences. U records occupied groups and A the isolated draws. -/
noncomputable def mass (f : α → Finset γ) (s : ℝ) :
    ℕ → Finset γ → Finset α → ℝ
  | 0, _, A => s ^ A.card
  | k + 1, U, A => ∑ x : α, mass f s k (U ∪ f x) (step f U A x)

theorem isolation {B m : ℕ} (sparse : 48 * (m - 1) * B ≤ Fintype.card α)
    (nonempty : ∀ x, (f x).Nonempty) (size : ∀ x, (f x).card ≤ 3)
    (cap : ∀ g, (univ.filter fun i => g ∈ f i).card ≤ B)
    {s : ℝ} (lo : 3 / 4 ≤ s) (hi : s ≤ 1) :
    mass f s m ∅ ∅ ≤ ((Fintype.card α : ℝ) * ((1 + s) / 2)) ^ m := by
  let R := (Fintype.card α : ℝ) * ((1 + s) / 2)
  have sr : 0 ≤ s := by linarith
  have hr : 0 ≤ R := by unfold R; positivity
  suffices aux : ∀ k j : ℕ, j + k = m → ∀ U A, U.card ≤ 3 * j → Good f U A →
      mass f s k U A ≤ R ^ k * s ^ A.card by
    have init : Good f ∅ ∅ := by simp [Good]
    simpa only [card_empty, pow_zero, mul_one] using aux m 0 (by omega) ∅ ∅ (by simp) init
  intro k
  induction k with
  | zero =>
    intro j hj U A hu inv
    simp [mass]
  | succ k ih =>
    intro j hj U A hu inv
    have small : 16 * (touch f univ U).card ≤ Fintype.card α := by
      calc
        _ ≤ 16 * (U.card * B) := Nat.mul_le_mul_left 16 (count f univ U B cap)
        _ = 16 * U.card * B := by rw [Nat.mul_assoc]
        _ ≤ 48 * (m - 1) * B := Nat.mul_le_mul_right B (by omega)
        _ ≤ _ := sparse
    rw [mass]
    calc
      _ ≤ ∑ x : α, R ^ k * s ^ (step f U A x).card := by
        refine sum_le_sum fun x _ => ih (j + 1) (by omega) _ _ ?_ (remains inv x)
        have hu' := card_union_le U (f x)
        have hx := size x
        omega
      _ ≤ R ^ k * (R * s ^ A.card) := by
        rw [← mul_sum]
        exact mul_le_mul_of_nonneg_left (contract inv small nonempty size lo hi)
          (pow_nonneg hr _)
      _ = _ := by rw [pow_succ]; exact (mul_assoc _ _ _).symm

#print axioms isolation

end GridIsolation
