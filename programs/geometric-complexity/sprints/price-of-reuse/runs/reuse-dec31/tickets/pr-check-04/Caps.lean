import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open Finset

/-! Finite edge selection from a squared load bound. The length input is
needed only on the complement of fewer than L neighbors per source. -/
namespace QuotaCheck

variable {P R : Type*} [Fintype P] [Fintype R] [DecidableEq R]

def number (M : P → Finset R) : ℕ := ∑ p, (M p).card
def degree (M : P → Finset R) (l : R) : ℕ := ∑ p, if l ∈ M p then 1 else 0

theorem double_count (M : P → Finset R) : ∑ l, degree M l = number M := by
  unfold degree number
  rw [sum_comm]
  exact sum_congr rfl fun p _ => by simp [sum_boole]

def Fits (E M : P → Finset R) (L B : ℕ) : Prop :=
  (∀ p, M p ⊆ E p ∧ (M p).card ≤ L) ∧ (∀ l, degree M l ≤ B)

/-- In a maximum-cardinality subfamily no edge can be added at two
unsaturated endpoints. Every selected position is a distinct actual edge. -/
theorem maximal (E : P → Finset R) (L B : ℕ) :
    ∃ M, Fits E M L B ∧
      ∀ p, (M p).card < L → ∀ l ∈ E p \ M p, degree M l = B := by
  classical
  let choices := univ.filter fun M => Fits E M L B
  have hn : choices.Nonempty := by
    refine ⟨fun _ => ∅, mem_filter.mpr ⟨mem_univ _, ?_⟩⟩
    simp [Fits, degree]
  obtain ⟨M, hm, best⟩ := exists_max_image choices number hn
  have fit := (mem_filter.mp hm).2
  refine ⟨M, fit, ?_⟩
  intro p h l hl
  obtain ⟨ha, hb⟩ := mem_sdiff.mp hl
  by_contra ne
  have room := lt_of_le_of_ne (fit.2 l) ne
  let N := fun q => if q = p then insert l (M p) else M q
  have size (q : P) : (N q).card = (M q).card + if q = p then 1 else 0 := by
    by_cases hq : q = p
    · subst q
      simp [N, hb]
    · simp [N, hq]
  have cols (j : R) : degree N j = degree M j + if j = l then 1 else 0 := by
    have step (q : P) : (if j ∈ N q then 1 else 0 : ℕ) =
        (if j ∈ M q then 1 else 0) + if q = p then (if j = l then 1 else 0) else 0 := by
      by_cases hq : q = p
      · subst q
        by_cases hj : j = l
        · subst j
          simp [N, hb]
        · simp [N, hj]
      · simp [N, hq]
    unfold degree
    simp_rw [step, sum_add_distrib]
    simp
  have fits : Fits E N L B := by
    constructor
    · intro q
      by_cases hq : q = p
      · subst q
        exact ⟨by simpa [N] using insert_subset ha (fit.1 p).1,
          by rw [size, if_pos rfl]; exact h⟩
      · simpa [N, hq] using fit.1 q
    · intro j
      rw [cols]
      by_cases hj : j = l
      · subst j
        simpa using room
      · simpa [hj] using fit.2 j
  have more := best N (mem_filter.mpr ⟨mem_univ _, fits⟩)
  unfold number at more
  simp_rw [size, sum_add_distrib] at more
  simp at more

omit [DecidableEq R] in
/-- Total squared load on all positions controls every rectangle on
which each source has the required surviving length. -/
theorem rectangle (D : Finset P) (H : Finset R) (w : P → R → ℝ)
    (pos : ∀ p l, 0 ≤ w p l) {x : ℝ} (hx : 0 ≤ x)
    (large : ∀ p ∈ D, x ≤ (∑ l ∈ H, w p l)^2) :
    (D.card : ℝ)^2 * x ≤ H.card * ∑ l, (∑ p, w p l)^2 := by
  have row (p : P) (hp : p ∈ D) : Real.sqrt x ≤ ∑ l ∈ H, w p l :=
    Real.sqrt_le_iff.mpr ⟨sum_nonneg (fun l _ => pos p l), large p hp⟩
  have add : (D.card : ℝ) * Real.sqrt x ≤ ∑ l ∈ H, ∑ p, w p l := by
    calc
      _ = ∑ _p ∈ D, Real.sqrt x := by rw [sum_const, nsmul_eq_mul]
      _ ≤ ∑ p ∈ D, ∑ l ∈ H, w p l := sum_le_sum row
      _ ≤ _ := by
        rw [sum_comm]
        exact sum_le_sum fun l _ => sum_le_sum_of_subset_of_nonneg (subset_univ D)
          (fun p _ _ => pos p l)
  have sq := pow_le_pow_left₀ (by positivity) add 2
  rw [mul_pow, Real.sq_sqrt hx] at sq
  have cs := sum_mul_sq_le_sq_mul_sq H (fun _ => (1 : ℝ)) (fun l => ∑ p, w p l)
  simp only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one] at cs
  exact sq.trans (cs.trans (mul_le_mul_of_nonneg_left
    (sum_le_sum_of_subset_of_nonneg (subset_univ H) (fun _ _ _ => sq_nonneg _))
    (Nat.cast_nonneg _)))

private theorem impossible {I D H L B d W : ℝ}
    (hi : 0 < I) (hl : 0 < L) (hd : 0 < d) (hh : 0 ≤ H)
    (many : I < 2*D) (few : 2*H*B < I*L)
    (mass : D^2 * (L*d / 65536) ≤ H*W)
    (budget : 131072 * W ≤ B*I*d) : False := by
  have stronger : I^2 < (2*D)^2 := by nlinarith
  have cycle : I^2 * (L*d) < I^2 * (L*d) := by
    calc
      _ < (2*D)^2 * (L*d) := mul_lt_mul_of_pos_right stronger (mul_pos hl hd)
      _ = 262144 * (D^2 * (L*d / 65536)) := by ring
      _ ≤ 262144 * (H*W) := mul_le_mul_of_nonneg_left mass (by norm_num)
      _ = 2*H * (131072*W) := by ring
      _ ≤ 2*H * (B*I*d) := mul_le_mul_of_nonneg_left budget (by positivity)
      _ = 2*H*B * (I*d) := by ring
      _ < I*L * (I*d) := mul_lt_mul_of_pos_right few (mul_pos hi hd)
      _ = _ := by ring
  exact lt_irrefl _ cycle

/-- A concrete constant 2^17 suffices. The input w records lengths, with
zeros off the graph. The selected pairs are edges of E, not directions. -/
theorem select (E : P → Finset R) (L B : ℕ) (hL : 0 < L)
    (w : P → R → ℝ) (pos : ∀ p l, 0 ≤ w p l) (d : ℝ) (hd : 0 < d)
    (survive : ∀ p T, T ⊆ E p → T.card < L →
      (L : ℝ) * d / 65536 ≤ (∑ l ∈ E p \ T, w p l)^2)
    (budget : 131072 * ∑ l, (∑ p, w p l)^2 ≤ B * (Fintype.card P : ℝ) * d) :
    ∃ M, Fits E M L B ∧ Fintype.card P * L ≤ 2 * number M := by
  obtain ⟨M, fit, top⟩ := maximal E L B
  refine ⟨M, fit, ?_⟩
  by_contra! small
  let D := univ.filter fun p => (M p).card < L
  let H := univ.filter fun l => degree M l = B
  have many : Fintype.card P < 2 * D.card := by
    have each (p : P) : L ≤ (M p).card + if (M p).card < L then L else 0 := by
      split <;> omega
    have a := sum_le_sum (s := univ) (fun p _ => each p)
    rw [sum_const, card_univ, nsmul_eq_mul, sum_add_distrib,
        ← sum_filter (fun p => (M p).card < L), sum_const, nsmul_eq_mul] at a
    change Fintype.card P * L ≤ number M + D.card * L at a
    apply Nat.lt_of_mul_lt_mul_right (a := L)
    rw [mul_assoc 2]
    omega
  have few : 2 * H.card * B < Fintype.card P * L := by
    have b : H.card * B ≤ number M := by
      calc
        _ = ∑ _l ∈ H, B := by simp
        _ = ∑ l ∈ H, degree M l :=
          sum_congr rfl fun _ hl => (mem_filter.mp hl).2.symm
        _ ≤ ∑ l, degree M l :=
          sum_le_sum_of_subset_of_nonneg (subset_univ H) (fun _ _ _ => Nat.zero_le _)
        _ = _ := double_count _
    rw [mul_assoc 2]
    omega
  have load (p : P) (hp : p ∈ D) :
      (L : ℝ) * d / 65536 ≤ (∑ l ∈ H, w p l)^2 := by
    have deficit := (mem_filter.mp hp).2
    have inc : E p \ M p ⊆ H := fun l hl =>
      mem_filter.mpr ⟨mem_univ _, top p deficit l hl⟩
    exact (survive p (M p) (fit.1 p).1 deficit).trans
      (pow_le_pow_left₀ (sum_nonneg (fun l _ => pos p l))
        (sum_le_sum_of_subset_of_nonneg inc (fun l _ _ => pos p l)) _)
  have hi := Nat.pos_of_mul_pos_right (lt_of_le_of_lt (Nat.zero_le _) small)
  exact impossible (I := Fintype.card P) (L := L) (B := B)
    (by exact_mod_cast hi) (by exact_mod_cast hL) hd (Nat.cast_nonneg _)
    (by exact_mod_cast many) (by exact_mod_cast few)
    (rectangle D H w pos (by positivity) load) budget

#print axioms double_count
#print axioms maximal
#print axioms rectangle
#print axioms select
end QuotaCheck
