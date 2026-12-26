import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.RingTheory.Nilpotent.Basic

/-! Full rank on the one-hot restriction. An omitted equality gives a
constant factor. The lower monomials commute and each has square zero
when the alphabet size vanishes in the field. -/

namespace OneHot

open Finset

variable {I A K : Type*} [Fintype I] [DecidableEq I] [Fintype A] [DecidableEq A] [Field K]

def factor (s : Finset I) (i : I) (x y : A) : K :=
  if i ∈ s then 1 else if x = y then 1 else 0

/-- The equality monomial on coordinates outside s. -/
def block (s : Finset I) : Matrix (I → A) (I → A) K :=
  Matrix.of fun x y => ∏ i, factor s i (x i) (y i)

theorem mul_entry (s t : Finset I) (x y : I → A) :
    (block (A := A) (K := K) s * block (A := A) (K := K) t) x y =
      ∏ i, if i ∈ s ∧ i ∈ t then (Fintype.card A : K)
        else if i ∈ s ∨ i ∈ t then 1 else if x i = y i then 1 else 0 := by
  rw [Matrix.mul_apply]
  simp only [block, Matrix.of_apply, ← prod_mul_distrib]
  rw [← Fintype.prod_sum (κ := fun _ : I => A)
    (fun i z => factor s i (x i) z * factor t i z (y i) : ∀ _ : I, A → K)]
  refine prod_congr rfl ?_
  intro i _
  by_cases hs : i ∈ s <;> by_cases ht : i ∈ t <;> simp [factor, hs, ht, ite_mul]

theorem commute_blocks (s t : Finset I) :
    Commute (block (A := A) (K := K) s) (block t) := by
  show block (A := A) (K := K) s * block t = block t * block s
  ext x y
  rw [mul_entry, mul_entry]
  simp [and_comm, or_comm]

theorem square_zero (hm : (Fintype.card A : K) = 0) {s : Finset I} (hs : s.Nonempty) :
    block (A := A) (K := K) s * block s = 0 := by
  obtain ⟨i, hi⟩ := hs
  ext x y
  rw [mul_entry, Matrix.zero_apply]
  exact prod_eq_zero (mem_univ i) (by simp [hi, hm])

/-- Full rank for any combination with coefficient one on the full monomial. -/
theorem fullRank (hm : (Fintype.card A : K) = 0) (sets : Finset (Finset I))
    (hne : ∀ s ∈ sets, s.Nonempty) (coeff : Finset I → K) :
    (1 + ∑ s ∈ sets, coeff s • block (A := A) (K := K) s).rank =
      Fintype.card A ^ Fintype.card I := by
  rw [Matrix.rank_of_isUnit, Fintype.card_fun]
  apply IsNilpotent.isUnit_one_add
  apply Commute.isNilpotent_sum
  · intro s hs
    refine ⟨2, ?_⟩
    rw [pow_two, Matrix.smul_mul, Matrix.mul_smul, square_zero hm (hne s hs)]
    simp
  · intro s t _ _
    change _ * _ = _ * _
    rw [Matrix.smul_mul, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_smul,
      (commute_blocks (A := A) (K := K) s t).eq, smul_comm]

omit [Fintype A] in
theorem full_monomial :
    block (I := I) (A := A) (K := K) ∅ = 1 := by
  ext x y
  rw [Matrix.one_apply, block, Matrix.of_apply]
  by_cases h : x = y
  · subst y
    simp [factor]
  · obtain ⟨i, hi⟩ := Function.ne_iff.mp h
    rw [if_neg h]
    exact prod_eq_zero (mem_univ i) (by simp [factor, hi])

/-- Index a column space by p omitted coordinates and values on the rest. -/
abbrev Cut (I : Type*) [Fintype I] (p : ℕ) := ↥((univ : Finset I).powersetCard p)

abbrev Code (I A : Type*) [Fintype I] [DecidableEq I] (p : ℕ) :=
  Σ d : Cut I p, (↥(d.valᶜ) → A)

variable {p : ℕ}

def project (x : I → A) (d : Cut I p) : ↥(d.valᶜ) → A := fun i => x i.val

def indicator (x : I → A) (z : Code I A p) : K :=
  if project x z.1 = z.2 then 1 else 0

def fill (z : Code I A p) (y : I → A) : I → A :=
  fun i => if hi : i ∈ z.1.valᶜ then z.2 ⟨i, hi⟩ else y i

omit [DecidableEq A] in
theorem card_code (p : ℕ) :
    Fintype.card (Code I A p) =
      (Fintype.card I).choose p * Fintype.card A ^ (Fintype.card I - p) := by
  have h (d : Cut I p) : Fintype.card (↥(d.valᶜ) → A) =
      Fintype.card A ^ (Fintype.card I - p) := by
    rw [Fintype.card_fun, Fintype.card_coe, card_compl, (mem_powersetCard.mp d.property).2]
  rw [Fintype.card_sigma]
  simp_rw [h]
  simp [Cut, Fintype.card_coe]

/-- Any equality monomial missing at least p coordinates factors through
the same family of row indicators. The other factor may depend on the monomial. -/
theorem factor_block (s : Finset I) (hs : p ≤ s.card) :
    ∃ g : Code I A p → (I → A) → K, ∀ x y : I → A,
      block s x y = ∑ z : Code I A p, indicator x z * g z y := by
  obtain ⟨d, hd, he⟩ := exists_subset_card_eq hs
  let D : Cut I p := ⟨d, mem_powersetCard.mpr ⟨subset_univ _, he⟩⟩
  refine ⟨fun z y => if z.1 = D then block s (fill z y) y else 0, ?_⟩
  intro x y
  rw [sum_eq_single (⟨D, project x D⟩ : Code I A p)]
  · simp only [indicator, if_true, one_mul, block, Matrix.of_apply]
    refine prod_congr rfl ?_
    intro i _
    by_cases hi : i ∈ s
    · simp [factor, hi]
    · have ho : i ∈ D.valᶜ := mem_compl.mpr (mt (@hd i) hi)
      simp [fill, ho, project]
  · rintro ⟨e, a⟩ _ hne
    by_cases h : e = D
    · subst e
      have ha : project x D ≠ a := fun heq => hne (by rw [heq])
      simp [indicator, ha]
    · simp [h]
  · simp

/-- A partition by row and column weights. Each support only needs to
agree there with its own polynomial of degree at most the number of
coordinates minus p. This includes signed rectangle weights. -/
theorem partitionBound {T : Type*} [Fintype T]
    (hm : (Fintype.card A : K) = 0) (sets : Finset (Finset I))
    (hne : ∀ s ∈ sets, s.Nonempty) (coeff : Finset I → K)
    (u v : T → (I → A) → K) (c : T → Finset I → K)
    (partition : ∀ x y, ∑ t, u t x * v t y = 1)
    (degree : ∀ t s, s.card < p → c t s = 0)
    (support : ∀ t x y, u t x * v t y ≠ 0 →
      (1 + ∑ s ∈ sets, coeff s • block (A := A) (K := K) s) x y =
        ∑ s : Finset I, c t s * block s x y) :
    Fintype.card A ^ Fintype.card I ≤ Fintype.card T *
      ((Fintype.card I).choose p * Fintype.card A ^ (Fintype.card I - p)) := by
  have aux : ∀ s : Finset I, ∃ g : Code I A p → (I → A) → K,
      ∀ (t : T) (x y : I → A), c t s * block s x y =
        ∑ z, indicator x z * (c t s * g z y) := by
    intro s
    by_cases h : p ≤ s.card
    · obtain ⟨g, hg⟩ := factor_block (A := A) (K := K) s h
      refine ⟨g, fun t x y => ?_⟩
      rw [hg, mul_sum]
      exact sum_congr rfl fun _ _ => mul_left_comm _ _ _
    · exact ⟨fun _ _ => 0, fun t x y => by simp [degree t s (lt_of_not_ge h)]⟩
  obtain ⟨g, hg⟩ := Classical.axiomOfChoice aux
  let L : Matrix (I → A) (T × Code I A p) K :=
    Matrix.of fun x z => u z.1 x * indicator x z.2
  let R : Matrix (T × Code I A p) (I → A) K :=
    Matrix.of fun z y => v z.1 y * ∑ s : Finset I, c z.1 s * g s z.2 y
  let M := 1 + ∑ s ∈ sets, coeff s • block (A := A) (K := K) s
  have he : L * R = M := by
    ext x y
    rw [Matrix.mul_apply, Fintype.sum_prod_type]
    calc
      _ = ∑ t, (u t x * v t y) * M x y := by
        refine sum_congr rfl ?_
        intro t _
        simp only [L, R, Matrix.of_apply]
        simp_rw [mul_mul_mul_comm (u t x) _ (v t y), ← mul_sum]
        by_cases h : u t x * v t y = 0
        · simp [h]
        · apply congrArg ((u t x * v t y) * ·)
          rw [show M x y = _ from support t x y h]
          simp_rw [hg, mul_sum]
          exact sum_comm
      _ = _ := by rw [← sum_mul, partition, one_mul]
  have hr := (Matrix.rank_mul_le_left L R).trans (Matrix.rank_le_card_width L)
  rw [he, show M.rank = _ from fullRank hm sets hne coeff,
    Fintype.card_prod, card_code] at hr
  exact hr

#print axioms full_monomial
#print axioms fullRank
#print axioms partitionBound

end OneHot
