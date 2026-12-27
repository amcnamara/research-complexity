import Grid
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Data.Fintype.Pigeonhole

/-! Each choice of one variable per Frobenius factor has its own exponent vector. -/
noncomputable section
namespace SpanSource
open Finset MvPolynomial
open scoped Classical

variable {t d : ℕ}

abbrev Part (d t : ℕ) := {J : Finset (Fin d) // J.card ≤ t}
abbrev Term (d t : ℕ) := Option (Fin t → Fin d)

def part : Term d t → Part d t
  | none => ⟨∅,by simp⟩
  | some f => ⟨univ.image f,card_image_le.trans (by simp)⟩

lemma part_onto : Function.Surjective (part (d := d) (t := t)) := by
  rintro ⟨J,hJ⟩
  rcases J.eq_empty_or_nonempty with h|h
  · subst J
    exact ⟨none,rfl⟩
  obtain ⟨i,hi⟩ := h
  letI : Nonempty ↥J := ⟨⟨i,hi⟩⟩
  obtain ⟨m⟩ := Function.Embedding.nonempty_of_card_le
    (show Fintype.card ↥J ≤ Fintype.card (Fin t) by simpa using hJ)
  let f : Fin t → ↥J := Function.invFun m
  refine ⟨some fun j => (f j).val, Subtype.ext ?_⟩
  change univ.image (fun j => (f j).val) = J
  ext k
  rw [mem_image]
  constructor
  · rintro ⟨a,_,rfl⟩
    exact (f a).property
  · intro hk
    refine ⟨m ⟨k,hk⟩,mem_univ _,?_⟩
    exact congrArg Subtype.val (Function.leftInverse_invFun m.injective ⟨k,hk⟩)

def digits (f : Fin t → Fin d) : Fin d →₀ ℕ :=
  ∑ j, Finsupp.single (f j) (2^j.val)

lemma digits_step (f : Fin (t+1) → Fin d) (i : Fin d) :
    digits f i = (if f 0 = i then 1 else 0) + digits (fun j : Fin t => f j.succ) i * 2 := by
  simp only [digits, Finsupp.finset_sum_apply,Finsupp.single_apply]
  rw [Fin.sum_univ_succ, sum_mul]
  simp only [Fin.val_zero,pow_zero,Fin.val_succ,pow_succ,ite_mul,zero_mul]

lemma digits_inj : Function.Injective (digits (t := t) (d := d)) := by
  induction t with
  | zero => exact fun _ _ _ => Subsingleton.elim ..
  | succ t ih =>
    intro f g h
    have key (i) := DFunLike.congr_fun h i
    simp only [digits_step] at key
    have first : f 0 = g 0 := by
      by_contra ne
      have hp := key (g 0)
      rw [if_neg ne,if_pos rfl] at hp
      omega
    have tail : (fun j : Fin t => f j.succ) = fun j : Fin t => g j.succ := by
      apply ih
      ext i
      have hp := key i
      rw [first] at hp
      omega
    funext i
    exact Fin.cases first (fun j => congrFun tail j) i

def power : Term d t → Fin d →₀ ℕ
  | none => 0
  | some f => digits f

theorem power_inj (ht : 0 < t) : Function.Injective (power (t := t) (d := d)) := by
  have pos (f : Fin t → Fin d) : digits f ≠ 0 := by
    cases t with
    | zero => omega
    | succ t =>
      intro bad
      have h := DFunLike.congr_fun bad (f 0)
      rw [digits_step,if_pos rfl,Finsupp.zero_apply] at h
      omega
  rintro (_|f) (_|g) h
  · rfl
  · exact False.elim (pos g h.symm)
  · exact False.elim (pos f h)
  · exact congrArg some (digits_inj h)

theorem powers_sum (t : ℕ) : ∑ j : Fin t, 2^j.val = (2:ℕ)^t - 1 := by
  rw [Fin.sum_univ_eq_sum_range (fun j => (2:ℕ)^j)]
  induction t with
  | zero => simp
  | succ t ih =>
    rw [sum_range_succ,ih,pow_succ]
    have h : 0 < (2:ℕ)^t := by positivity
    omega

lemma digits_weight (f : Fin t → Fin d) : ∑ i, digits f i = 2^t - 1 := by
  simp only [digits,Finsupp.finset_sum_apply,Finsupp.single_apply]
  rw [sum_comm]
  simp only [sum_ite_eq,mem_univ,if_true]
  exact powers_sum t

variable {F : Type} [Field F]

def blocks (J : Part d t) : MvPolynomial (Fin d) F :=
  ∑ a : Term d t with part a = J, monomial (power a) 1

theorem blocks_bound (J : Part d t) : (blocks (F := F) J).totalDegree ≤ 2^t-1 := by
  refine totalDegree_finsetSum_le (fun a _ => (totalDegree_monomial_le ..).trans ?_)
  rw [Finsupp.sum_fintype _ _ (fun _ => rfl)]
  rcases a with _|f
  · simp [power]
  · exact (digits_weight f).le

theorem blocks_coeff (ht : 0 < t) (a : Term d t) (J : Part d t) :
    coeff (power a) (blocks (F := F) J) = if part a = J then 1 else 0 := by
  simp only [blocks,coeff_sum,coeff_monomial,(power_inj ht).eq_iff]
  rw [sum_ite_eq']
  simp

theorem blocks_independent (ht : 0 < t) (w : Part d t → F) (nw : w ≠ 0) :
    form blocks w ≠ 0 := by
  intro h
  apply nw
  funext J
  obtain ⟨a,rfl⟩ := part_onto J
  have eq := congrArg (coeff (power a)) h
  simp only [form,coeff_sum,coeff_C_mul,blocks_coeff ht,mul_ite,mul_one,mul_zero,
    sum_ite_eq,mem_univ,if_true,coeff_zero] at eq
  exact eq

end SpanSource

#print axioms SpanSource.power_inj
#print axioms SpanSource.blocks_bound
#print axioms SpanSource.blocks_independent
