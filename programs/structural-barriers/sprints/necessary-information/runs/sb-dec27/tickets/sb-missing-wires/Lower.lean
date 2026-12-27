import Score
import ExactPrices

/-! Size from the diagonal path interface of a single seed.
The elementary logarithm, power and score conversions adapt Bound.lean
of sb-layer-slack at 8c61a8bf3b4c2cc637095175e7dee7a7086d6813. -/

namespace PartialRead.Paths
open Finset Real Slack
open scoped Classical
open scoped BigOperators
noncomputable section
variable {I V : Type} [DecidableEq I] {n L s k m c : ℕ} (P : Paths n L s I V)

def period (n : ℕ) := 2^(n/2)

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

/-- Each actually requested cell labels some vertex. -/
theorem linear (label : V → Option I)
    (target : ∀ x i, P.live x i → ∃ v, label v = some i)
    (good : (2:ℝ)/3 * Fintype.card I ≤ 𝔼 x, P.correct x) :
    Fintype.card I ≤ 3 * Fintype.card V := by
  let D := univ.filter fun i => ∃ v, label v = some i
  have bound : D.card ≤ Fintype.card V := by
    have sub : D.image some ⊆ univ.image label := by
      intro v hv
      obtain ⟨i,hi,rfl⟩ := mem_image.mp hv
      obtain ⟨w,hw⟩ := (mem_filter.mp hi).2
      exact mem_image.mpr ⟨w,mem_univ _,hw⟩
    have e := (card_le_card sub).trans card_image_le
    rwa [card_image_of_injective _ (Option.some_injective I),card_univ] at e
  have one (i : I) : (𝔼 x, if x i = P.answer x i then (1:ℝ) else 0) ≤
      1/2 + (if i ∈ D then 1/2 else 0) := by
    by_cases h : i ∈ D
    · rw [if_pos h]
      exact expect_le univ_nonempty (fun x _ => by split <;> norm_num)
    have dead (x) : ¬ P.live x i := fun live => h (mem_filter.mpr ⟨mem_univ _,target x i live⟩)
    have e := P.skipped_mean i (fun _ => True) (fun x _ => dead x) (fun _ _ => trivial)
      1 (-1) (by norm_num)
    have eq (x) : (if x i = P.answer x i then (1:ℝ) else -1) =
        2*(if x i = P.answer x i then 1 else 0)-1 := by split <;> norm_num
    simp only [if_true,eq,expect_sub_distrib,Fintype.expect_const,← mul_expect] at e
    rw [if_neg h]
    linarith
  unfold correct at good
  rw [expect_sum_comm] at good
  have h := good.trans (sum_le_sum fun i _ => one i)
  rw [sum_add_distrib,← sum_filter,show univ.filter (fun i => i ∈ D) = D by ext; simp,
    sum_const,sum_const,nsmul_eq_mul,nsmul_eq_mul,card_univ] at h
  have le : (Fintype.card I:ℝ) ≤ 3*D.card := by linarith
  exact le_trans (by exact_mod_cast le : Fintype.card I ≤ 3*D.card) (Nat.mul_le_mul_left _ bound)

include P in
theorem length_le (count : Fintype.card I = 2^n) (small : 2*s ≤ L) :
    L+1 ≤ 2*Fintype.card V := by
  obtain ⟨i⟩ := Fintype.card_pos_iff.mp (show 0 < Fintype.card I by rw [count]; exact Nat.two_pow_pos _)
  let x := fun _ : I => false
  have sub : ((range (L+1)) \ P.H x i).card ≤ (univ : Finset V).card := by
    refine card_le_card_of_injOn (P.visit x i) (fun _ _ => mem_univ _) ?_
    intro a ha b hb eq
    obtain ⟨ua,va⟩ := mem_sdiff.mp ha
    obtain ⟨ub,vb⟩ := mem_sdiff.mp hb
    have e := congrArg P.rank eq
    rwa [P.ranked x i a (Nat.le_of_lt_succ (mem_range.mp ua)) va,
      P.ranked x i b (Nat.le_of_lt_succ (mem_range.mp ub)) vb] at e
  rw [card_univ] at sub
  have e := (le_card_sdiff (P.H x i) (range (L+1))).trans sub
  rw [card_range] at e
  have := P.holes x i
  omega

private theorem arithmetic (N H m c F n s : ℝ) (C : ℝ)
    (raw : F*H ≤ F*C + H*(s*5) + N*(18*log N))
    (cost : m*C ≤ 2800*(1+c)*N) (small : 32*s ≤ F)
    (room : n*m ≤ F) (price : log N ≤ 2*n) (p : 0 < F)
    (hn : 0 ≤ N) (hc : 0 ≤ c) (hm : 0 ≤ m) (hh : 0 ≤ H) :
    m*H ≤ 6000*(1+c)*N := by
  have hlog := mul_le_mul_of_nonneg_right price (mul_nonneg hn hm)
  have budget : m*(N*(18*log N)) ≤ 36*F*N := by
    linarith only [hlog,mul_le_mul_of_nonneg_right room hn]
  have loss : 5*s ≤ F/2 := by linarith
  apply le_of_mul_le_mul_left _ p
  linarith only [mul_le_mul_of_nonneg_left raw hm,mul_le_mul_of_nonneg_left cost p.le,
    mul_le_mul_of_nonneg_right loss (mul_nonneg hm hh),budget,
    mul_nonneg p.le hn,mul_nonneg (mul_nonneg hc p.le) hn]

theorem size (price : P.Prices k m c) (hc : 6+c ≤ n-k) (hm : 32 ≤ m) (hk : k = m/2)
    (hmn : m ≤ n) (small : 32*s ≤ 2^(n-k)) (count : Fintype.card I = 2^n) (fill : 2^n ≤ L)
    (good : (2:ℝ)/3 * Fintype.card I ≤ 𝔼 x, P.correct x) :
    m*2^n ≤ 6000*(1+c)*Fintype.card V := by
  let F := 2^(n-k)
  let N := Fintype.card V
  have len := P.length_le count (by
    have le := Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.sub_le n k)
    omega)
  by_cases cheap : N < n*2^n
  · have cost : (m:ℝ) * (𝔼 x, (P.good k x).card * (5:ℝ)) ≤ 2800*(1+(c:ℝ))*N := by
      rw [mul_expect]
      apply expect_le univ_nonempty
      intro x _
      have bound : (m:ℝ) * (P.good k x).card ≤ 560*(1+(c:ℝ))*N := by
        exact_mod_cast (P.trace price small x).volume hc hm hk (by omega) len fill
      linarith
    have room : n*m ≤ F := by
      calc
        _ ≤ n^2 := by rw [sq]; exact Nat.mul_le_mul_left _ hmn
        _ ≤ period n := scale n (by omega)
        _ ≤ F := Nat.pow_le_pow_right (by decide) (by omega : n/2 ≤ n-k)
    have eq := (mul_le_mul_of_nonneg_left (P.lower_score good)
      (Nat.cast_nonneg (α := ℝ) F)).trans (P.total k)
    have main := arithmetic N (Fintype.card I) m c F n s _ eq cost (by exact_mod_cast small)
      (by exact_mod_cast room) (growth n N (by omega) (by unfold N; omega) cheap)
      (by exact_mod_cast (Nat.two_pow_pos (n-k))) (by positivity) (by positivity)
      (by positivity) (by positivity)
    rw [← count]
    exact_mod_cast main
  exact ((Nat.mul_le_mul_right _ hmn).trans (le_of_not_gt cheap)).trans
    (Nat.le_mul_of_pos_left _ (by omega))

#print axioms linear
#print axioms size
end
end PartialRead.Paths
