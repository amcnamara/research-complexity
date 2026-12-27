import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

open Finset Real
open scoped BigOperators

/-! Independent exponential-moment check for the public-coin table.
The input distribution after fixing a seed is uniform on full words and
tables. Both selections below may inspect the entire argument of their map. -/

noncomputable section
namespace TableChoice

-- A choice from a finite menu costs at most its log cardinality in nats.
private theorem menu {Ω M : Type} [Fintype Ω] [Nonempty Ω] [Fintype M] [Nonempty M]
    (choose : Ω → M) (f : M → Ω → ℝ) (c : ℝ)
    (cost : ∀ m, (𝔼 w, exp (f m w)) ≤ exp c) :
    (𝔼 w, f (choose w) w) ≤ log (Fintype.card M) + c := by
  let y := log (Fintype.card M) + c
  have e : exp y = (Fintype.card M : ℝ) * exp c := by
    unfold y
    rw [exp_add, exp_log (by positivity)]
  have bound : (𝔼 w, exp (f (choose w) w)) ≤ exp y := by
    calc
      _ ≤ 𝔼 w, ∑ m, exp (f m w) := by
        refine expect_le_expect fun w _ => ?_
        exact single_le_sum (f := fun m => exp (f m w))
          (fun _ _ => (exp_pos _).le) (mem_univ (choose w))
      _ = ∑ m, 𝔼 w, exp (f m w) := expect_sum_comm _ _ _
      _ ≤ ∑ _m : M, exp c := sum_le_sum fun m _ => cost m
      _ = exp y := by simp [e]
  have tang : (𝔼 w, (f (choose w) w - y + 1)) ≤
      𝔼 w, (exp (f (choose w) w) / exp y) := by
    refine expect_le_expect fun w _ => ?_
    rw [← exp_sub]
    exact add_one_le_exp _
  rw [expect_add_distrib, expect_sub_distrib, Fintype.expect_const,
    Fintype.expect_const, ← expect_div] at tang
  have h := tang.trans ((div_le_one (exp_pos _)).mpr bound)
  change _ ≤ y
  linarith

-- Factor exponential moments over a uniform word.
private theorem productMoment {I T : Type} [Fintype I] [DecidableEq I] [Fintype T]
    (f : I → T → ℝ) :
    (𝔼 w : I → T, exp (∑ i, f i (w i))) = ∏ i, 𝔼 z, exp (f i z) := by
  simp only [Fintype.expect_eq_sum_div_card, exp_sum, Fintype.card_fun,
    Nat.cast_pow, prod_div_distrib, prod_const, card_univ]
  rw [Fintype.prod_sum (fun i z => exp (f i z))]

/-- The entropy floor in nats, by scoring a correct prediction with log 2. -/
theorem oneWord {J W : Type} [Fintype J] [DecidableEq J] [Fintype W] [Nonempty W]
    (B : (J → Bool) → W) (D : W → J → Bool)
    (good : 2 / 3 * (Fintype.card J : ℝ) ≤
        𝔼 v, ∑ j, if v j = D (B v) j then (1 : ℝ) else 0) :
    (Fintype.card J : ℝ) * (2 / 3 * log 2 - log (3 / 2)) ≤
      log (Fintype.card W) := by
  let f (w : W) (j : J) (z : Bool) : ℝ := log 2 * (if z = D w j then 1 else 0)
  have h (w j) : (𝔼 z, exp (f w j z)) = 3 / 2 := by
    rw [Fintype.expect_eq_sum_div_card, Fintype.sum_bool]
    unfold f
    cases D w j <;> norm_num [exp_log (by norm_num : (0 : ℝ) < 2)]
  have cost (w) : (𝔼 v : J → Bool, exp (∑ j, f w j (v j))) ≤
      exp ((Fintype.card J : ℝ) * log (3 / 2)) := by
    rw [productMoment (f w), exp_nat_mul, exp_log (by norm_num)]
    simp only [h, prod_const, card_univ, le_refl]
  have z := menu B (fun w v => ∑ j, f w j (v j)) _ cost
  simp only [f, ← Finset.mul_sum, ← Finset.mul_expect] at z
  linarith only [z, mul_le_mul_of_nonneg_left good (log_nonneg (by norm_num : (1:ℝ) ≤ 2))]

def agree (z z' : Bool) : ℝ := if z = z' then 1 else -1

def score {K W : Type} [Fintype K] [DecidableEq K]
    (B : (K → Bool) → W) (D : W → K → Bool) (i : K) : ℝ :=
  𝔼 v, agree (v i) (D (B v) i)

/-- The report is allowed to depend on all bits of the table.
    D has one prediction for each bit, with no restriction on correlations. -/
theorem energy {K W : Type} [Fintype K] [DecidableEq K] [Fintype W] [Nonempty W]
    (B : (K → Bool) → W) (D : W → K → Bool) :
    ∑ i, score B D i ^ 2 ≤ 2 * log (Fintype.card W) := by
  let a := score B D
  let f (w : W) (i : K) (z : Bool) := a i * agree z (D w i)
  have mgf (w i) : (𝔼 z, exp (f w i z)) ≤ exp (a i ^ 2 / 2) := by
    refine le_trans ?_ (cosh_le_exp_half_sq _)
    rw [Fintype.expect_eq_sum_div_card, Fintype.sum_bool, cosh_eq]
    unfold f agree
    cases D w i <;> simp [add_comm]
  have cost (w) : (𝔼 v : K → Bool, exp (∑ i, f w i (v i))) ≤
      exp (∑ i, a i ^ 2 / 2) := by
    rw [productMoment (f w), exp_sum]
    exact prod_le_prod (fun i _ => expect_nonneg (fun _ _ => (exp_pos _).le))
      (fun i _ => mgf w i)
  have z := menu B (fun w v => ∑ i, f w i (v i)) _ cost
  have av : (𝔼 v, ∑ i, f (B v) i (v i)) = ∑ i, a i ^ 2 := by
    rw [expect_sum_comm]
    refine sum_congr rfl fun i _ => ?_
    simp only [f, ← mul_expect, sq]
    rfl
  rw [av, show (∑ i, a i ^ 2 / 2) = (∑ i, a i ^ 2) / 2 by
    simp only [div_eq_mul_inv, sum_mul]] at z
  change ∑ i, a i ^ 2 ≤ _
  linarith

-- An exponential majorant valid also for a negative mean correlation.
private def term (x : ℝ) (n : ℕ) := (n.factorial : ℝ)⁻¹ * x ^ n

private lemma summableTerm (x : ℝ) : Summable (fun n => term x (n + 2)) := by
  apply (summable_nat_add_iff 2).mpr
  simpa only [term, smul_eq_mul] using NormedSpace.expSeries_summable' (𝕂 := ℝ) x

private lemma expand (x : ℝ) : exp x = 1 + x + ∑' n, term x (n + 2) := by
  have h := (summable_nat_add_iff 2).mp (summableTerm x)
  have he : exp x = ∑' n, term x n := by
    rw [exp_eq_exp_ℝ, NormedSpace.exp_eq_tsum]
    simp only [term, smul_eq_mul]
  rw [he, ← h.sum_add_tsum_nat_add 2]
  norm_num [sum_range_succ, term]

private lemma majorant (s a : ℝ) (hs : 0 ≤ s) (ha : a ≤ 1) :
    exp (s * a) ≤ 3 / 2 + (3 / 2 * exp s) * a ^ 2 := by
  rcases le_total a 0 with hn | hn
  · have hm := exp_le_one_iff.mpr (mul_nonpos_of_nonneg_of_nonpos hs hn)
    linarith only [hm, mul_nonneg (exp_nonneg s) (sq_nonneg a)]
  have rest : (∑' n, term (s * a) (n + 2)) ≤ (∑' n, term s (n + 2)) * a ^ 2 := by
    rw [← tsum_mul_right]
    refine (summableTerm _).tsum_le_tsum (fun i => ?_) ((summableTerm s).mul_right _)
    simp only [term, mul_pow, ← mul_assoc]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one hn ha (by omega)) (by positivity)
  have half : s ≤ exp (s / 2) := by
    have h := add_one_le_exp (s / 2 - log 2)
    rw [exp_sub, exp_log (by norm_num)] at h
    linarith only [h, log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < 2)]
  have cross := sq_nonneg (1 - exp (s / 2) * a)
  rw [sub_sq, mul_pow, sq (exp _), ← exp_add, add_halves] at cross
  have tail : (∑' n, term s (n + 2)) ≤ exp s := by linarith only [hs, expand s]
  linarith only [expand (s * a), rest.trans (mul_le_mul_of_nonneg_right tail (sq_nonneg a)),
    cross, mul_le_mul_of_nonneg_right half hn]

private lemma sq_mean {J : Type} [Fintype J] [Nonempty J] (a : J → ℝ) :
    (𝔼 j, a j) ^ 2 ≤ 𝔼 j, a j ^ 2 := by
  let m := 𝔼 j, a j
  have h : 0 ≤ 𝔼 j, (a j ^ 2 - 2 * m * a j + m ^ 2) :=
    expect_nonneg fun j _ => by linarith only [sq_nonneg (a j - m)]
  rw [expect_add_distrib, expect_sub_distrib, ← mul_expect, Fintype.expect_const] at h
  unfold m at h
  linarith

private lemma rowMoment {I J W : Type} [Fintype I] [Fintype J] [Nonempty I] [Nonempty J]
    [DecidableEq I] [DecidableEq J] [Fintype W] [Nonempty W]
    (B : (I × J → Bool) → W) (D : W → I × J → Bool) (s : ℝ) (hs : 0 ≤ s) :
    (𝔼 i, exp (s * (𝔼 j, score B D (i, j)))) ≤ 3 / 2 + 3 / 2 * exp s *
      (2 * log (Fintype.card W) / ((Fintype.card I : ℝ) * Fintype.card J)) := by
  let a := score B D
  have he := energy B D
  rw [Fintype.sum_prod_type] at he
  have avg : (𝔼 i, 𝔼 j, a (i,j) ^ 2) ≤
      2 * log (Fintype.card W) / ((Fintype.card I : ℝ) * Fintype.card J) := by
    apply (le_div_iff₀' (by positivity)).mpr
    rw [mul_assoc, mul_expect]
    simp only [Fintype.card_mul_expect]
    exact he
  let c := 3 / 2 * exp s
  have hc : 0 ≤ c := by unfold c; positivity
  have top (i : I) (j : J) : a (i,j) ≤ 1 := by
    apply expect_le univ_nonempty
    intro v _
    unfold agree
    split <;> norm_num
  calc
    _ ≤ 𝔼 i, (3 / 2 + c * (𝔼 j, a (i, j) ^ 2)) := by
      refine expect_le_expect fun i _ => ?_
      have hi := expect_le univ_nonempty (fun j _ => top i j)
      exact (majorant s _ hs hi).trans
        (add_le_add (le_refl _) (mul_le_mul_of_nonneg_left (sq_mean (fun j => a (i,j))) hc))
    _ ≤ _ := by
      rw [expect_add_distrib, Fintype.expect_const, ← mul_expect]
      exact add_le_add (le_refl _) (mul_le_mul_of_nonneg_left avg hc)

/-- Direct two-message bound on the deterministic uniform test. The inequality
    in good is the mean signed correctness summed over all positions. -/
theorem table {U I J M W : Type} [Fintype U] [Fintype I] [Fintype J]
    [Fintype M] [Fintype W] [DecidableEq U] [DecidableEq I] [DecidableEq J]
    [Nonempty U] [Nonempty I] [Nonempty J] [Nonempty M] [Nonempty W]
    (A : (U → I) → M) (B : M → U → (I × J → Bool) → W)
    (D : W → U → I × J → Bool)
    (good : (Fintype.card U : ℝ) / 3 ≤
      𝔼 x, ∑ u, 𝔼 j, score (B (A x) u) (fun w => D w u) (x u,j)) :
    (Fintype.card I : ℝ) * Fintype.card J ≤
      54 * log (Fintype.card W) * exp (3 * (log (Fintype.card M) / Fintype.card U)) := by
  let t := (Fintype.card U : ℝ)
  let n := (Fintype.card I : ℝ) * Fintype.card J
  have ht : 0 < t := by unfold t; positivity
  have hn : 0 < n := by unfold n; positivity
  have logcard (X : Type) [Fintype X] [Nonempty X] :
      0 ≤ log (Fintype.card X) := log_nonneg (by exact_mod_cast (Fintype.card_pos (α := X)))
  let d := log (Fintype.card M) / t
  let s := 3 * (d + log 3)
  have hs : 0 ≤ s := by
    have hd := div_nonneg (logcard M) ht.le
    have hl := log_nonneg (by norm_num : (1 : ℝ) ≤ 3)
    unfold s d
    positivity
  let δ := 2 * log (Fintype.card W) / n
  let c := 3 / 2 + 3 / 2 * exp s * δ
  have hc : 0 < c := by
    have hδ : 0 ≤ δ := div_nonneg (mul_nonneg (by norm_num) (logcard W)) hn.le
    unfold c
    positivity
  let g (m : M) (u : U) (i : I) := 𝔼 j, score (B m u) (fun w => D w u) (i,j)
  have step (m : M) : (𝔼 x : U → I, exp (∑ u, s * g m u (x u))) ≤ exp (t * log c) := by
    rw [productMoment (fun u i => s * g m u i)]
    calc
      _ ≤ ∏ _ : U, c := prod_le_prod
        (fun u _ => expect_nonneg (fun _ _ => (exp_pos _).le))
        (fun u _ => rowMoment (B m u) (fun w => D w u) s hs)
      _ = exp (t * log c) := by
        unfold t
        rw [prod_const, card_univ, exp_nat_mul, exp_log hc]
  have upper := menu A (fun m x => ∑ u, s * g m u (x u)) _ step
  simp only [← Finset.mul_sum, ← Finset.mul_expect] at upper
  have lower : s * (t / 3) ≤ log (Fintype.card M) + t * log c :=
    (mul_le_mul_of_nonneg_left good hs).trans upper
  have eq : s * (t / 3) = log (Fintype.card M) + t * log 3 := by
    unfold s d
    field_simp
    ring
  rw [eq] at lower
  have hlog : log 3 ≤ log c :=
    le_of_mul_le_mul_left (le_of_add_le_add_left lower) ht
  have three : 3 ≤ c := by
    simpa only [exp_log hc, exp_log (by norm_num : (0 : ℝ) < 3)] using exp_le_exp.mpr hlog
  have hδ : 1 ≤ exp s * δ := by
    unfold c at three
    linarith
  have scale : exp s = 27 * exp (3 * d) := by
    rw [show s = log 3 + log 3 + log 3 + 3 * d by unfold s; ring,
      exp_add, exp_add, exp_add, exp_log (by norm_num)]
    ring
  unfold δ at hδ
  rw [scale, ← mul_div_assoc] at hδ
  have last := (le_div_iff₀ hn).mp hδ
  change n ≤ 54 * log (Fintype.card W) * exp (3 * d)
  linarith only [last]

#print axioms table

#print axioms oneWord
#print axioms energy
end TableChoice
