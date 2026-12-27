import Replay

/-! End-to-end size and physical width for graded diagonal programs. -/

namespace Slack.Program
open Finset Real
open scoped BigOperators
noncomputable section
variable {I V : Type} [DecidableEq I] {n L : ℕ} (P : Program n L I V)

theorem scale (n : ℕ) (hn : 32 ≤ n) : n^2 ≤ period n := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases h : n ≤ 33
    · rcases (show n = 32 ∨ n = 33 by omega) with rfl|rfl <;> decide
    have hp := ih (n-2) (by omega) (by omega)
    rw [period] at hp ⊢
    rw [show n/2 = (n-2)/2+1 by omega, pow_succ]
    have : (n-2+2)^2 ≤ (n-2)^2*2 := by
      have : 32 ≤ n-2 := by omega
      nlinarith
    rw [Nat.sub_add_cancel (by omega : 2 ≤ n)] at this
    exact this.trans (Nat.mul_le_mul_right _ hp)

private lemma growth (n N : ℕ) (hn : 32 ≤ n) (hN : 0 < N) (h : N < n*2^n) :
    log (N:ℝ) ≤ 2*n := by
  have two : log 2 ≤ 1 := by linarith [log_le_sub_one_of_pos (show (0:ℝ)<2 by norm_num)]
  have hpos : (0:ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have pos : (0:ℝ) < N := by exact_mod_cast hN
  calc
    _ ≤ log ((n:ℝ)*2^n) := log_le_log pos (by exact_mod_cast h.le)
    _ = log (n:ℝ) + (n:ℝ)*log 2 := by rw [log_mul hpos.ne' (by positivity), log_pow]
    _ ≤ 2*n := by linarith [log_le_sub_one_of_pos hpos, mul_le_mul_of_nonneg_left two hpos.le]

variable [Fintype I]
def correct (x : I → Bool) : ℝ := ∑ i, if x i = P.answer x i then (1:ℝ) else 0

theorem lower_score (good : (2:ℝ)/3 * Fintype.card I ≤ 𝔼 x, P.correct x) :
    (Fintype.card I : ℝ) ≤ 𝔼 x, ∑ i, gain (some (P.answer x i)) (x i) := by
  have eq (x : I → Bool) :
      (∑ i, gain (some (P.answer x i)) (x i)) = 12 * P.correct x - 7 * Fintype.card I := by
    have cost : 7 * (Fintype.card I : ℝ) = ∑ _ : I, (7:ℝ) := by simp [mul_comm]
    rw [cost, correct, mul_sum, ← sum_sub_distrib]
    refine sum_congr rfl fun i _ => ?_
    simp only [gain]
    split <;> norm_num
  simp only [eq, expect_sub_distrib, Fintype.expect_const, ← mul_expect]
  linarith

variable [Fintype V]
include P in
theorem length_le (count : Fintype.card I = 2^n) : L+1 ≤ Fintype.card V := by
  obtain ⟨i⟩ := Fintype.card_pos_iff.mp (show 0 < Fintype.card I by rw [count]; exact Nat.two_pow_pos _)
  let x := fun _ : I => false
  rw [← card_range (n := L+1)]
  refine card_le_card_of_injOn (t := univ) (P.path x i) (fun _ _ => mem_univ _) ?_ |>.trans
    (le_of_eq card_univ)
  intro u hu v hv he
  have a := congrArg P.rank he
  rw [P.ranked x i u (Nat.le_of_lt_succ (mem_range.mp hu)),
    P.ranked x i v (Nat.le_of_lt_succ (mem_range.mp hv))] at a
  exact a

theorem score_bound (hn : 8 ≤ n) (hl : L+1 ≤ Fintype.card V) (hf : 2^n ≤ L)
    (r : ℕ) (hr : r < period n)
    (good : (2:ℝ)/3 * Fintype.card I ≤ 𝔼 x, P.correct x) :
    (n:ℝ) * Fintype.card I ≤ 1680 * Fintype.card V +
      n * ((P.grid r).card * (18 * log (Fintype.card V))) := by
  have pos : Nonempty V := ⟨P.start⟩
  have h := P.lower_score good
  have comb := h.trans (expect_le_expect (s := univ) fun x _ => P.split_score r x)
  rw [expect_add_distrib, expect_sum_comm] at comb
  have ex : (∑ v ∈ P.grid r, 𝔼 x, (P.menu r v (P.leave x v)).score x) ≤
      (P.grid r).card * (18 * log (Fintype.card V)) := by
    simpa only [nsmul_eq_mul] using sum_le_card_nsmul (P.grid r)
      (fun v => 𝔼 x, (P.menu r v (P.leave x v)).score x)
      (18 * log (Fintype.card V)) (fun v _ => exit_score (P.menu r v) (fun x => P.leave x v))
  have raw : (n:ℝ) * (𝔼 x, (P.early r x).card * (5:ℝ)) ≤ 1680 * Fintype.card V := by
    rw [mul_expect]
    refine expect_le univ_nonempty fun x _ => ?_
    have c : (n:ℝ) * (P.early r x).card ≤ 336 * Fintype.card V :=
      by exact_mod_cast P.early_count r hr x hn hl hf
    linarith
  have aux := mul_le_mul_of_nonneg_left
    (comb.trans (add_le_add_left ex _)) (Nat.cast_nonneg (α := ℝ) n)
  rw [mul_add] at aux
  exact aux.trans (add_le_add_right raw _)

theorem size (hn : 32 ≤ n) (count : Fintype.card I = 2^n) (hf : 2^n ≤ L)
    (good : (2:ℝ)/3 * Fintype.card I ≤ 𝔼 x, P.correct x) :
    n * 2^n ≤ 1716 * Fintype.card V := by
  by_cases cheap : Fintype.card V < n*2^n
  · have hl := P.length_le count
    obtain ⟨r,hr,hs⟩ := P.sparse
    have high := P.score_bound (by omega) hl hf r hr good
    have hlog := growth n (Fintype.card V) hn (by omega) cheap
    have grid : ((P.grid r).card:ℝ) * (n:ℝ)^2 ≤ Fintype.card V := by
      exact_mod_cast (Nat.mul_le_mul_left _ (scale n hn)).trans hs
    have cost : (n:ℝ) * ((P.grid r).card * (18 * log (Fintype.card V))) ≤
        36 * Fintype.card V := by
      have aux := mul_le_mul_of_nonneg_left hlog
        (show (0:ℝ) ≤ (n:ℝ)*(P.grid r).card*18 by positivity)
      linarith
    have main : (n:ℝ) * Fintype.card I ≤ 1716 * Fintype.card V := by linarith
    rw [← count]
    exact_mod_cast main
  omega

theorem width (W : ℕ) (hn : 32 ≤ n) (count : Fintype.card I = 2^n) (len : L = 2^n+2*n)
    (slots : Fintype.card V ≤ (2*L+1)*W)
    (good : (2:ℝ)/3 * Fintype.card I ≤ 𝔼 x, P.correct x) :
    n ≤ 8580 * W := by
  have h : 2*n ≤ 2^n := by
    have low := scale n hn
    unfold period at low
    have high := Nat.pow_le_pow_right (by decide : 0 < 2) (show n/2 ≤ n by omega)
    nlinarith
  have fac : 2*L+1 ≤ 5*2^n := by have := Nat.two_pow_pos n; omega
  apply Nat.le_of_mul_le_mul_right _ (Nat.two_pow_pos n)
  calc
    _ ≤ _ := P.size hn count (by omega) good
    _ ≤ 1716 * (5*2^n*W) := Nat.mul_le_mul_left _ (slots.trans (Nat.mul_le_mul_right _ fac))
    _ = 8580 * W * 2^n := by ring

#print axioms score_bound
#print axioms size
#print axioms width
end
end Slack.Program
