import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Finite many-table test for one message, tape and slot.
W is the set of possible addressed tuples, U the requested rows,
I the table positions, T the tables and R the report names. -/

namespace BatchLoss
open Finset
noncomputable section

def bit (P : Prop) : ℝ := by classical exact if P then 1 else 0
lemma bit_nn (P : Prop) : 0 ≤ bit P := by unfold bit; split <;> norm_num
lemma bit_le (P : Prop) : bit P ≤ 1 := by unfold bit; split <;> norm_num

variable {W U I T R : Type*}

def count (ok : W → T → Prop) (x : W) (C : Finset T) : ℝ :=
  ∑ t ∈ C, bit (ok x t)

/-- Averaging over report classes by size, discarding the small ones.
A common large class suffices when we average over the good tuples first. -/
lemma large_class [Fintype T] [Fintype R] [Nonempty R]
    (G : Finset W) (hg : G.Nonempty) (ok : W → T → Prop) (r : T → R)
    (L p : ℝ) (hl : 0 < L) (hp : 0 ≤ p)
    (good : ∀ x ∈ G, p * Fintype.card T + Fintype.card R * L ≤ count ok x univ) :
    ∃ (c : R) (C : Finset T), L ≤ C.card ∧ (∀ t ∈ C, r t = c) ∧
      p * C.card * G.card ≤ ∑ x ∈ G, count ok x C := by
  classical
  by_contra! wrong
  let C := fun c => univ.filter fun t => r t = c
  have gp : 0 < (G.card : ℝ) := by exact_mod_cast card_pos.mpr hg
  have per (c : R) : (∑ x ∈ G, count ok x (C c)) <
      p * (C c).card * G.card + L * G.card := by
    by_cases h : L ≤ ((C c).card : ℝ)
    · have no := wrong c (C c) h
      have hs : ∀ t ∈ C c, r t = c := fun t ht => (mem_filter.mp ht).2
      have weak : (∑ x ∈ G, count ok x (C c)) < p * (C c).card * G.card := no hs
      exact weak.trans (lt_add_of_pos_right _ (mul_pos hl gp))
    · have one (x : W) : count ok x (C c) ≤ ((C c).card : ℝ) := by
        calc
          _ ≤ ∑ _t ∈ C c, (1 : ℝ) := sum_le_sum fun _ _ => bit_le _
          _ = _ := by simp
      have upper := sum_le_sum (s := G) fun x _ => one x
      rw [sum_const, nsmul_eq_mul, mul_comm] at upper
      exact (upper.trans_lt (mul_lt_mul_of_pos_right (lt_of_not_ge h) gp)).trans_le
        (le_add_of_nonneg_left (by positivity))
  have strict := sum_lt_sum_of_nonempty univ_nonempty (fun c _ => per c)
  have total : (∑ c, ((C c).card : ℝ)) = Fintype.card T := by
    simpa [C] using sum_fiberwise univ r (fun _ => (1 : ℝ))
  rw [sum_comm, sum_add_distrib, ← sum_mul, ← mul_sum, total,
    sum_const, card_univ, nsmul_eq_mul] at strict
  have sumC (x : W) : (∑ c, count ok x (C c)) = count ok x univ :=
    sum_fiberwise univ r (fun t => bit (ok x t))
  simp_rw [sumC] at strict
  have lower := sum_le_sum good
  rw [sum_const, nsmul_eq_mul] at lower
  linarith only [strict, lower]

section Tuple
variable {J : Type*} [Fintype J] [DecidableEq J]

def draws (C : Finset T) : Finset (J → T) := Fintype.piFinset fun _ => C

lemma draw_count (C : Finset T) :
    ((draws (J := J) C).card : ℝ) = (C.card : ℝ) ^ Fintype.card J := by
  simp [draws]

lemma indicator {α : Type*} (s : Finset α) (P : α → Prop) [DecidablePred P] :
    (∑ y ∈ s, bit (P y)) = ((s.filter P).card : ℝ) := by
  calc
    _ = ∑ y ∈ s, if P y then (1 : ℝ) else 0 := sum_congr rfl fun y _ => by
      by_cases h : P y <;> simp [bit, h]
    _ = _ := sum_boole _ _

lemma good_draws (ok : W → T → Prop) (x : W) (C : Finset T) :
    (∑ z ∈ draws (J := J) C, bit (∀ j, ok x (z j))) =
      count ok x C ^ Fintype.card J := by
  classical
  have eq : ((draws C).filter fun z : J → T => ∀ j, ok x (z j)) =
      draws (C.filter fun t => ok x t) := by
    ext z
    simp only [draws, mem_filter, Fintype.mem_piFinset]
    exact forall_and.symm
  rw [indicator (draws C) (fun z : J → T => ∀ j, ok x (z j)), eq,
    draw_count, count, indicator C (ok x)]

end Tuple

section Minority
variable [Fintype U] {J : Type*} [Fintype J]

def minority (table : T → I → Bool) (z : J → T) (i : I) :=
  min (∑ j, bit (table (z j) i ≠ false)) (∑ j, bit (table (z j) i ≠ true))

/-- The same answer on k successful tables incurs at least the minority
count at each row. Rows with identical addresses are counted separately. -/
lemma minority_loss (query : W → U → I) (table : T → I → Bool)
    (read : W → R → U → Bool) (x : W) (c : R) (z : J → T)
    (budget : ℝ)
    (h : ∀ j, (∑ u, bit (table (z j) (query x u) ≠ read x c u)) ≤ budget) :
    (∑ u, minority table z (query x u)) ≤ Fintype.card J * budget := by
  have total := sum_le_sum (s := univ) fun j _ => h j
  rw [sum_const, card_univ, nsmul_eq_mul, sum_comm] at total
  refine le_trans (sum_le_sum ?_) total
  intro u _
  cases read x c u
  · exact min_le_left _ _
  · exact min_le_right _ _

end Minority

/-- A retained class with many successes gives many successful k-tuples
by the sum-of-powers inequality. -/
lemma many_draws (G : Finset W) (hg : G.Nonempty) (ok : W → T → Prop)
    (C : Finset T) (n : ℕ) (p : ℝ) (hp : 0 ≤ p)
    (mass : p * C.card * G.card ≤ ∑ x ∈ G, count ok x C) :
    (C.card : ℝ)^(n+1) * (p^(n+1) * G.card) ≤
      ∑ z ∈ draws (J := Fin (n+1)) C, ∑ x ∈ G, bit (∀ j, ok x (z j)) := by
  rw [sum_comm]
  simp_rw [good_draws, Fintype.card_fin]
  have gp : 0 < (G.card : ℝ) := by exact_mod_cast card_pos.mpr hg
  have each (x : W) (_ : x ∈ G) : 0 ≤ count ok x C := sum_nonneg fun _ _ => bit_nn _
  have bound := (pow_le_pow_left₀ (by positivity) mass (n+1)).trans
    (pow_sum_le_card_mul_sum_pow each n)
  apply le_of_mul_le_mul_left _ (pow_pos gp n)
  refine le_trans (le_of_eq ?_) bound
  rw [mul_pow, mul_pow]
  ring

section Test
variable [Fintype U] [Fintype W] [Fintype T]

/-- Only a small volume of tuples can serve a large fraction of tables.
The premises rare and volume are the two counts in (5) and (3)-(4).
Here B is a bound on the number of tuples of addressed entries per
typical draw and η bounds the probability of an atypical draw. -/
theorem local_test [Fintype R] [Nonempty R]
    (query : W → U → I) (table : T → I → Bool) (r : T → R)
    (read : W → R → U → Bool) (ok : W → T → Prop)
    (budget : ℝ) (correct : ∀ x t, ok x t →
      (∑ u, bit (table t (query x u) ≠ read x (r t) u)) ≤ budget)
    (G : Finset W) (n : ℕ) (L p B η : ℝ)
    (hl : 0 < L) (hp : 0 ≤ p) (hb : 0 ≤ B) (he : 0 ≤ η)
    (good : ∀ x ∈ G, p * Fintype.card T + Fintype.card R * L ≤ count ok x univ)
    (bad : (Fin (n+1) → T) → Prop)
    (rare : (∑ z, bit (bad z)) ≤ η * L^(n+1))
    (volume : ∀ z, ¬bad z →
      (∑ x, bit ((∑ u, minority table z (query x u)) ≤ ((n:ℝ)+1) * budget)) ≤ B) :
    p^(n+1) * G.card ≤ B + G.card * η := by
  classical
  by_cases hg : G.Nonempty
  · obtain ⟨c, C, hc, same, mass⟩ := large_class G hg ok r L p hl hp good
    let Z := draws (J := Fin (n+1)) C
    have cp := hl.trans_le hc
    have atZ (z : Fin (n+1) → T) (hz : z ∈ Z) :
        (∑ x ∈ G, bit (∀ j, ok x (z j))) ≤ B + G.card * bit (bad z) := by
      by_cases hz' : bad z
      · have top : (∑ x ∈ G, bit (∀ j, ok x (z j))) ≤ ∑ _x ∈ G, (1 : ℝ) :=
          sum_le_sum fun _ _ => bit_le _
        rw [sum_const, nsmul_eq_mul, mul_one] at top
        have one : bit (bad z) = 1 := by simp [bit, hz']
        rw [one, mul_one]
        exact top.trans (le_add_of_nonneg_left hb)
      · have zero : bit (bad z) = 0 := by simp [bit, hz']
        rw [zero, mul_zero, add_zero]
        refine le_trans ?_ (volume z hz')
        refine le_trans ?_ (sum_le_univ_sum_of_nonneg (s := G) fun _ => bit_nn _)
        refine sum_le_sum ?_
        intro x _
        by_cases h : ∀ j, ok x (z j)
        · have per (j : Fin (n+1)) :
              (∑ u, bit (table (z j) (query x u) ≠ read x c u)) ≤ budget := by
            have test := correct x (z j) (h j)
            rw [same _ (Fintype.mem_piFinset.mp hz j)] at test
            exact test
          have bound := minority_loss query table read x c z budget per
          simp only [Fintype.card_fin, Nat.cast_add, Nat.cast_one] at bound
          simp [bit, h, bound]
        · have no : bit (∀ j, ok x (z j)) = 0 := by simp [bit, h]
          rw [no]
          exact bit_nn _
    have up := (many_draws G hg ok C n p hp mass).trans (sum_le_sum atZ)
    rw [sum_add_distrib, sum_const, nsmul_eq_mul, ← mul_sum] at up
    have zsize : (Z.card : ℝ) = (C.card : ℝ)^(n+1) := by
      simp only [Z, draw_count, Fintype.card_fin]
    rw [zsize] at up
    have small := (sum_le_univ_sum_of_nonneg (s := Z) (f := fun z => bit (bad z))
      (fun _ => bit_nn _)).trans rare
    have sh := small.trans (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hl.le hc (n+1)) he)
    have mult := mul_le_mul_of_nonneg_left sh (Nat.cast_nonneg (α := ℝ) G.card)
    apply le_of_mul_le_mul_left _ (pow_pos cp (n+1))
    linarith only [up, mult]
  · simpa [not_nonempty_iff_eq_empty.mp hg] using hb

end Test
end
#print axioms large_class
#print axioms good_draws
#print axioms minority_loss
#print axioms many_draws
#print axioms local_test
end BatchLoss
