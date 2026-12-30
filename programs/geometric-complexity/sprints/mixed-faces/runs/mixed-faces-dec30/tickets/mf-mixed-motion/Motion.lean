import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/- Finite estimates for the mixed-only lower bound, independent of the
underlying lift. The ambient word distribution stays uniform. -/

open Finset Real

namespace MixedMotion

/-- Membership bits on the full binary suffix tree, including dead leaves. -/
inductive Trie : ℕ → Type where
  | leaf (hit : Bool) : Trie 0
  | fork {n : ℕ} (l r : Trie n) : Trie (n+1)

namespace Trie

def live : {n : ℕ} → Trie n → Bool
  | _, .leaf b => b
  | _, .fork l r => l.live || r.live

/-- Average f of the number of forced decisions, with offset k,
over supported leaves, normalized by the number of *all* leaves.
A step to a supported leaf is forced exactly when the sibling is dead. -/
noncomputable def avg : {n : ℕ} → Trie n → (ℕ → ℝ) → ℕ → ℝ
  | _, .leaf b, f, k => if b then f k else 0
  | _, .fork l r, f, k =>
      (l.avg f (if r.live then k else k+1) +
       r.avg f (if l.live then k else k+1)) / 2

theorem moment {n : ℕ} (T : Trie n) (k : ℕ) :
    T.avg (fun i => (2:ℝ)^i) k = if T.live then (2:ℝ)^k else 0 := by
  induction T generalizing k with
  | leaf b => rfl
  | fork l r ihl ihr =>
    rw [avg, live, ihl, ihr]
    cases h : l.live <;> cases h' : r.live <;> simp [pow_succ]

theorem square_pow (k : ℕ) : (k:ℝ)^2 ≤ 9/8 * (2:ℝ)^k := by
  induction k with
  | zero => norm_num
  | succ k ih =>
    rcases k with _ | k
    · norm_num
    rcases k with _ | k
    · norm_num
    rcases k with _ | k
    · norm_num
    rw [pow_succ (2:ℝ)]
    push_cast at ih ⊢
    have hk : (0:ℝ) ≤ k := Nat.cast_nonneg _
    nlinarith only [ih, hk, sq_nonneg (k:ℝ)]

theorem square_le {n : ℕ} (T : Trie n) (k : ℕ) :
    T.avg (fun i => (i:ℝ)^2) k ≤ 9/8 * T.avg (fun i => (2:ℝ)^i) k := by
  induction T generalizing k with
  | leaf b => cases b <;> simp [avg, square_pow]
  | fork l r ihl ihr =>
    rw [avg, avg]
    linarith only [ihl (if r.live then k else k+1), ihr (if l.live then k else k+1)]

theorem suffix_cost {n : ℕ} (T : Trie n) :
    T.avg (fun i => (i:ℝ)^2) 0 ≤ 9/8 * (if T.live then 1 else 0) := by
  simpa only [moment, pow_zero] using T.square_le 0

end Trie

section Threshold

variable {ι κ Ω : Type*}

/-- Count all affordable positions at once. A word in Ω records a label
and both banks. I and J record its forced positions. A and D are the two
full-opposite-word projections. All finsets are allowed, including empty ones. -/
theorem threshold (L : Finset ι) (R : Finset κ) (W : Finset Ω)
    (w : Ω → ℝ) (I : Ω → ι → ℝ) (J : Ω → κ → ℝ)
    (hw : ∀ z ∈ W, 0 ≤ w z) (hi : ∀ z ∈ W, ∀ a ∈ L, 0 ≤ I z a)
    (hj : ∀ z ∈ W, ∀ b ∈ R, 0 ≤ J z b)
    (A : ι → ℝ) (D : κ → ℝ) (Q : ι × κ → ℝ)
    (hA : ∀ e ∈ L ×ˢ R, A e.1 ≤ Q e)
    (hD : ∀ e ∈ L ×ˢ R, D e.2 ≤ Q e)
    (t : ℝ)
    (hx : ∑ z ∈ W, w z * (∑ a ∈ L with A a ≤ t, I z a)^2 ≤ 9/8 * t)
    (hy : ∑ z ∈ W, w z * (∑ b ∈ R with D b ≤ t, J z b)^2 ≤ 9/8 * t) :
    ∑ e ∈ L ×ˢ R with Q e ≤ t, (∑ z ∈ W, w z * (I z e.1 * J z e.2)) ≤
      9/8 * t := by
  classical
  let X := L.filter (fun a => A a ≤ t)
  let Y := R.filter (fun b => D b ≤ t)
  have sub : (L ×ˢ R).filter (fun e => Q e ≤ t) ⊆ X ×ˢ Y := by
    intro e he
    obtain ⟨he, ht⟩ := mem_filter.mp he
    obtain ⟨hl, hr⟩ := mem_product.mp he
    exact mem_product.mpr ⟨mem_filter.mpr ⟨hl, (hA e he).trans ht⟩,
                          mem_filter.mpr ⟨hr, (hD e he).trans ht⟩⟩
  rw [sum_comm]
  calc
    _ ≤ ∑ z ∈ W, (w z * (∑ a ∈ X, I z a)^2 + w z * (∑ b ∈ Y, J z b)^2)/2 := by
      refine sum_le_sum fun z hz => ?_
      rw [← mul_sum]
      have le : ∑ e ∈ L ×ˢ R with Q e ≤ t, I z e.1 * J z e.2 ≤
          (∑ a ∈ X, I z a) * (∑ b ∈ Y, J z b) := by
        have h : ∑ e ∈ X ×ˢ Y, I z e.1 * J z e.2 =
            (∑ a ∈ X, I z a) * (∑ b ∈ Y, J z b) := by
          rw [sum_product, sum_mul_sum]
        rw [← h]
        refine sum_le_sum_of_subset_of_nonneg sub ?_
        intro e he _
        obtain ⟨ha, hb⟩ := mem_product.mp he
        exact mul_nonneg (hi z hz _ (mem_filter.mp ha).1) (hj z hz _ (mem_filter.mp hb).1)
      have sq := sq_nonneg ((∑ a ∈ X, I z a) - (∑ b ∈ Y, J z b))
      linarith only [mul_le_mul_of_nonneg_left le (hw z hz), mul_nonneg (hw z hz) sq]
    _ ≤ _ := by
      simp only [div_eq_mul_inv, ← sum_mul, sum_add_distrib]
      unfold X Y
      linarith only [hx, hy]

end Threshold

#print axioms Trie.moment
#print axioms Trie.square_pow
#print axioms Trie.suffix_cost
#print axioms threshold

section Sharing
variable {ι : Type*}

/-- The other labels must all avoid a zero, even when only one
label's positive entry is being charged. -/
theorem survival [DecidableEq ι] (s : Finset ι) (q : ι → ℝ) (j : ι)
    (hj : j ∈ s) (hq : ∀ i ∈ s, q i ≤ 1) :
    ∏ i ∈ s.erase j, (1 - q i/2) ≤
      exp (1/2) * exp (-(∑ i ∈ s, q i)/2) := by
  calc
    _ ≤ ∏ i ∈ s.erase j, exp (-q i/2) := by
      refine prod_le_prod ?_ ?_
      · exact fun i hi => by linarith only [hq i (mem_of_mem_erase hi)]
      · exact fun i _ => by linarith only [add_one_le_exp (-q i/2)]
    _ ≤ _ := by
      rw [← Real.exp_sum, ← exp_add, exp_le_exp]
      simp only [div_eq_mul_inv, ← sum_mul, sum_neg_distrib]
      linarith only [hq j hj, sum_erase_add _ q hj]

/-- Discrete version of the exponential-tail calculation in Section 4.
The next atom at threshold Q costs at most its mass times the density
at the right end of the corresponding mass interval. -/
theorem tail_step (s m Q : ℝ) (hm : 0 ≤ m) (h : s + m ≤ 9/8 * Q) :
    9/4 * (1 - exp (-(4/9)*s)) + m * exp (-Q/2) ≤
      9/4 * (1 - exp (-(4/9)*(s+m))) := by
  have small : exp (-Q/2) ≤ exp (-(4/9)*(s+m)) := by
    rw [exp_le_exp]
    linarith only [h]
  have inc := mul_le_mul_of_nonneg_left (add_one_le_exp (4/9*m))
    (exp_pos (-(4/9)*(s+m))).le
  rw [← exp_add, show -(4/9 : ℝ)*(s+m)+4/9*m = -(4/9)*s by ring] at inc
  linarith only [inc, mul_le_mul_of_nonneg_left small hm]

theorem finite_tail (s : Finset ι) (Q M : ι → ℝ)
    (hq : ∀ i ∈ s, 0 ≤ Q i) (hm : ∀ i ∈ s, 0 ≤ M i)
    (cap : ∀ t : ℝ, 0 ≤ t → ∑ i ∈ s with Q i ≤ t, M i ≤ 9/8 * t) :
    ∑ i ∈ s, M i * exp (-Q i/2) ≤
      9/4 * (1 - exp (-(4/9)*(∑ i ∈ s, M i))) := by
  classical
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    rcases s.eq_empty_or_nonempty with h | h
    · simp [h]
    obtain ⟨j, hj, top⟩ := s.exists_max_image Q h
    have cap' : ∀ t : ℝ, 0 ≤ t → ∑ i ∈ s.erase j with Q i ≤ t, M i ≤ 9/8 * t := by
      intro t ht
      apply le_trans _ (cap t ht)
      exact sum_le_sum_of_subset_of_nonneg (filter_subset_filter _ (erase_subset j s))
        (fun i hi _ => hm i (mem_filter.mp hi).1)
    have recBound := ih (s.erase j) (erase_ssubset hj)
      (fun i hi => hq i (mem_of_mem_erase hi))
      (fun i hi => hm i (mem_of_mem_erase hi)) cap'
    have last := cap (Q j) (hq j hj)
    rw [filter_true_of_mem top, ← sum_erase_add _ M hj] at last
    rw [← sum_erase_add s (fun i => M i * exp (-Q i/2)) hj, ← sum_erase_add s M hj]
    exact (add_le_add recBound le_rfl).trans (tail_step _ _ _ (hm j hj) last)

/-- The hypothesis on charge is the per-position estimate from
surviving all other labels and testing the target bit. -/
theorem slot (s : Finset ι) (Q M charge : ι → ℝ)
    (hq : ∀ i ∈ s, 0 ≤ Q i) (hm : ∀ i ∈ s, 0 ≤ M i)
    (cap : ∀ t : ℝ, 0 ≤ t → ∑ i ∈ s with Q i ≤ t, M i ≤ 9/8 * t)
    (paid : ∀ i ∈ s, charge i ≤ exp (1/2)/2 * (M i * exp (-Q i/2))) :
    ∑ i ∈ s, charge i ≤ 9/8 * exp (1/2) := by
  have h := sum_le_sum paid
  rw [← mul_sum] at h
  have t := finite_tail s Q M hq hm cap
  have b : ∑ i ∈ s, M i * exp (-Q i/2) ≤ 9/4 := by
    linarith only [t, exp_pos (-(4/9)*(∑ i ∈ s, M i))]
  exact h.trans ((mul_le_mul_of_nonneg_left b (by positivity)).trans_eq (by ring))

theorem count (s : Finset ι) (cost : ι → ℝ) (p m : ℝ)
    (each : ∀ i ∈ s, cost i ≤ 9/8 * exp (1/2))
    (cover : p*m^2/4 ≤ ∑ i ∈ s, cost i) :
    2/(9*exp (1/2)) * p*m^2 ≤ (s.card:ℝ) := by
  have h := cover.trans (sum_le_sum each)
  rw [sum_const, nsmul_eq_mul] at h
  apply le_of_mul_le_mul_right _ (show (0:ℝ) < 9*exp (1/2) by positivity)
  field_simp
  linarith only [h]

end Sharing

#print axioms survival
#print axioms tail_step
#print axioms finite_tail
#print axioms slot
#print axioms count

end MixedMotion
