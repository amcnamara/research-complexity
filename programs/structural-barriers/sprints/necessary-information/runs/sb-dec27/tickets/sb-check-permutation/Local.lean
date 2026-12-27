import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-! A local bound for one run of a layered bit reader. We expose all
other table bits, partition the addresses by entry state and pay for
the exit state separately on each part. -/

noncomputable section
open Finset Real
open scoped BigOperators Classical
namespace RunCheck

variable {I S : Type}

def hit (v d : Bool) : ℝ := if v = d then 1 else 0

def price (v d : Bool) := hit v d * log 2 - log (3/2)

private theorem normalized (d : Bool) : (𝔼 b : Bool, exp (price b d)) = 1 := by
  rw [Fintype.expect_eq_sum_div_card, Fintype.sum_bool]
  cases d <;> norm_num [price, hit, exp_sub, exp_neg, exp_log]

variable [Fintype I] [DecidableEq I]

private theorem independent (w : I → Bool → ℝ) :
    (𝔼 v : I → Bool, ∏ i, w i (v i)) = ∏ i, 𝔼 b, w i b := by
  simp_rw [Fintype.expect_eq_sum_div_card]
  rw [prod_div_distrib, Fintype.prod_sum (κ := fun _ : I => Bool) w,
    prod_const, card_univ, Fintype.card_fun, Nat.cast_pow]

variable [Fintype S] [Nonempty S]

/-- One exit strategy chosen after seeing the fresh table. The set of
tested coordinates is fixed before revealing those bits. -/
theorem cell (P : I → Prop) [DecidablePred P]
    (B : (I → Bool) → S) (D : S → I → Bool) :
    (𝔼 v, ∑ i, if P i then price (v i) (D (B v) i) else 0) ≤
      log (Fintype.card S) := by
  let cost (s : S) (v : I → Bool) := ∑ i, if P i then price (v i) (D s i) else 0
  have fixed (s : S) : (𝔼 v, exp (cost s v)) = 1 := by
    let w (i : I) (b : Bool) := exp (if P i then price b (D s i) else 0)
    simp_rw [cost, exp_sum]
    rw [independent w]
    exact prod_eq_one fun i _ => by
      by_cases h : P i
      · simpa [w,h] using normalized (D s i)
      · simp [w,h]
  let n : ℝ := Fintype.card S
  have pos : 0 < n := by unfold n; exact_mod_cast Fintype.card_pos
  have point (v : I → Bool) :
      n * (cost (B v) v - log n + 1) ≤ ∑ s, exp (cost s v) := by
    refine le_trans ?_ (single_le_sum (f := fun s => exp (cost s v))
      (fun s _ => (exp_pos _).le) (mem_univ (B v)))
    have h := add_one_le_exp (cost (B v) v - log n)
    rwa [exp_sub, exp_log pos, le_div_iff₀ pos, mul_comm] at h
  have h := expect_le_expect (s := univ) fun v _ => point v
  rw [← mul_expect, expect_add_distrib, expect_sub_distrib, Fintype.expect_const,
    Fintype.expect_const] at h
  conv_rhs at h => rw [expect_sum_comm]
  simp only [fixed, sum_const, card_univ, nsmul_eq_mul, mul_one] at h
  have q := le_of_mul_le_mul_left (h.trans (mul_one n).ge) pos
  change (𝔼 v, cost (B v) v) ≤ log n
  linarith only [q]

/-- A second averaging table supplies the independent coordinates of a
single interval. Exchanging those coordinates preserves the product law. -/
def mix (P : I → Prop) [DecidablePred P] (u v : I → Bool) (i : I) : Bool :=
  if P i then v i else u i

theorem remix (P : I → Prop) [DecidablePred P] (f : (I → Bool) → ℝ) :
    (𝔼 u, 𝔼 v, f (mix P u v)) = 𝔼 u, f u := by
  let swap (t : (I → Bool) × (I → Bool)) := (mix P t.1 t.2, mix P t.2 t.1)
  have inv (t) : swap (swap t) = t := by
    apply Prod.ext <;> funext i <;> by_cases h : P i <;> simp [swap, mix, h]
  let e : Equiv.Perm ((I → Bool) × (I → Bool)) := ⟨swap, swap, inv, inv⟩
  have eq := Fintype.sum_equiv e (fun t => f (mix P t.1 t.2)) (fun t => f t.1)
    (fun _ => rfl)
  rw [Fintype.sum_prod_type, Fintype.sum_prod_type] at eq
  calc
    _ = 𝔼 u, 𝔼 _v : I → Bool, f u := by
      simp_rw [Fintype.expect_eq_sum_div_card, div_eq_mul_inv, ← sum_mul]
      rw [eq]
    _ = _ := by simp

variable [DecidableEq S]

/-- The price of different entry states is additive. -/
theorem interval (P : I → Prop) [DecidablePred P]
    (E : I → S) (B : S → (I → Bool) → S) (D : S → I → Bool) :
    (𝔼 v, ∑ i, if P i then price (v i) (D (B (E i) v) i) else 0) ≤
      Fintype.card S * log (Fintype.card S) := by
  have h := sum_le_sum (s := univ) fun s _ =>
    cell (fun i => E i = s ∧ P i) (B s) D
  rw [sum_const, card_univ, nsmul_eq_mul, ← expect_sum_comm] at h
  refine le_trans (le_of_eq ?_) h
  refine expect_congr rfl fun v _ => ?_
  rw [sum_comm]
  refine sum_congr rfl fun i _ => ?_
  simp [ite_and]

/- The public layer is encoded by its own transition. After the two
addresses are set equal, an address read can be any bit of the index. -/
structure Wire (I S : Type) where
  src : I ⊕ (I → Bool)
  step : S → Bool → S

def Wire.read (v : I → Bool) (i : I) (s : S) (w : Wire I S) : S :=
  w.step s (Sum.elim v (fun f => f i) w.src)

def eval (l : List (Wire I S)) (v : I → Bool) (i : I) (s : S) :=
  l.foldl (Wire.read v i) s

def outside (P : I → Prop) (w : Wire I S) : Prop :=
  Sum.elim (fun k => ¬ P k) (fun _ => True) w.src

def inside (P : I → Prop) (w : Wire I S) : Prop :=
  Sum.elim P (fun _ => False) w.src

omit [Fintype I] [DecidableEq I] [DecidableEq S] [Fintype S] [Nonempty S] in
theorem locality (P : I → Prop) [DecidablePred P] (u v : I → Bool)
    (l : List (Wire I S)) (i : I) (s : S) :
    ((∀ w ∈ l, outside P w) → eval l (mix P u v) i s = eval l u i s) ∧
    ((∀ w ∈ l, inside P w) → ∀ k, eval l (mix P u v) i s = eval l v k s) := by
  induction l generalizing s with
  | nil => simp [eval]
  | cons w l ih =>
    simp only [List.forall_mem_cons]
    constructor
    · rintro ⟨h, hl⟩
      have e : Wire.read (mix P u v) i s w = Wire.read u i s w := by
        unfold Wire.read
        cases a : w.src with
        | inl t =>
          have ht : ¬ P t := by simpa [outside, a] using h
          simp [mix, ht]
        | inr => rfl
      simp only [eval, List.foldl_cons, e]
      exact (ih _).1 hl
    · rintro ⟨h, hl⟩ k
      have e : Wire.read (mix P u v) i s w = Wire.read v k s w := by
        unfold Wire.read
        cases a : w.src with
        | inl t =>
          have ht : P t := by simpa [inside, a] using h
          simp [mix, ht]
        | inr => simp [inside, a] at h
      simp only [eval, List.foldl_cons, e]
      exact (ih _).2 hl k

/-- The run partition is a certificate on the actual instruction list.
No bound on the lengths of the intervening address stretches is needed. -/
structure Layout (I S : Type) where
  layers : List (Wire I S)
  start : S
  out : S → Bool
  runs : ℕ
  tag : I → Fin runs
  cut : ∀ j, ∃ a b c, layers = a ++ b ++ c ∧
    (∀ w ∈ a, outside (fun i => tag i = j) w) ∧
    (∀ w ∈ b, inside (fun i => tag i = j) w) ∧
    (∀ w ∈ c, outside (fun i => tag i = j) w)

def Layout.answer (A : Layout I S) (v : I → Bool) (i : I) : Bool :=
  A.out (eval A.layers v i A.start)

variable [Nonempty I]

theorem one_run (A : Layout I S) (j : Fin A.runs) :
    (𝔼 v, ∑ i, if A.tag i = j then price (v i) (A.answer v i) else 0) ≤
      Fintype.card S * log (Fintype.card S) := by
  obtain ⟨a,b,c,cut,ha,hb,hc⟩ := A.cut j
  let P (i : I) := A.tag i = j
  let k := Classical.arbitrary I
  rw [← remix P]
  refine expect_le univ_nonempty fun u _ => ?_
  let E (i : I) := eval a u i A.start
  let B (s : S) (v : I → Bool) := eval b v k s
  let D (s : S) (i : I) := A.out (eval c u i s)
  have eq (v : I → Bool) (i : I) : A.answer (mix P u v) i = D (B (E i) v) i := by
    unfold Layout.answer
    rw [cut]
    simp only [eval, List.foldl_append]
    change A.out (eval c (mix P u v) i
      (eval b (mix P u v) i (eval a (mix P u v) i A.start))) = _
    rw [(locality P u v a i _).1 ha, (locality P u v b i _).2 hb k,
        (locality P u v c i _).1 hc]
  refine le_trans (le_of_eq ?_) (interval P E B D)
  refine expect_congr rfl fun v _ => sum_congr rfl fun i _ => ?_
  rw [eq]
  change (if P i then price (mix P u v i) _ else _) = _
  by_cases h : P i <;> simp [mix, h]

theorem fixed (A : Layout I S) :
    (𝔼 v, ∑ i, price (v i) (A.answer v i)) ≤
      A.runs * (Fintype.card S * log (Fintype.card S)) := by
  have h := sum_le_sum (s := univ) fun j _ => one_run A j
  rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, ← expect_sum_comm] at h
  refine le_trans (le_of_eq ?_) h
  refine expect_congr rfl fun v _ => ?_
  rw [sum_comm]
  simp

/-- A rational comparison giving a uniform additive constant. -/
theorem rate : log 2 / 15 ≤ (2:ℝ)/3 * log 2 - log (3/2) := by
  have a := log_le_log (show (0:ℝ) < (3/2)^5 by norm_num)
    (show ((3:ℝ)/2)^5 ≤ 2^3 by norm_num)
  rw [log_pow, log_pow] at a
  norm_num at a
  linarith only [a]

variable {R : Type} [Fintype R]

/-- Only the diagonal is tested. The lengths, orders, cuts and widths
may vary with the seed within one common padded state alphabet. -/
theorem mixture (A : R → Layout I S)
    (p : R → ℝ) (nn : ∀ r, 0 ≤ p r) (mass : ∑ r, p r = 1)
    (good : ∀ v i, (2:ℝ)/3 ≤ ∑ r, p r * hit (v i) ((A r).answer v i)) :
    Fintype.card I * (log 2 / 15) ≤
      (∑ r, p r * (A r).runs) * (Fintype.card S * log (Fintype.card S)) := by
  have point (v : I → Bool) (i : I) :
      log 2 / 15 ≤ ∑ r, p r * price (v i) ((A r).answer v i) := by
    simp_rw [price, mul_sub, ← mul_assoc]
    rw [sum_sub_distrib, ← sum_mul, ← sum_mul, mass, one_mul]
    exact rate.trans (sub_le_sub (mul_le_mul_of_nonneg_right
      (good v i) (log_nonneg (by norm_num))) le_rfl)
  have h := sum_le_sum (s := univ) fun r _ =>
    mul_le_mul_of_nonneg_left (fixed (A r)) (nn r)
  conv_rhs at h =>
    simp only [← mul_assoc]
    rw [← sum_mul, ← sum_mul, mul_assoc]
  refine le_trans ?_ h
  simp_rw [mul_expect]
  rw [← expect_sum_comm]
  refine le_expect univ_nonempty fun v _ => ?_
  have bound := sum_le_sum (s := univ) fun i _ => point v i
  rw [sum_const, card_univ, nsmul_eq_mul, sum_comm] at bound
  simpa only [mul_sum] using bound

/-- State is charged in binary bits including control. The output is a function of the last state. -/
theorem bit_bound {s : ℕ} (A : R → Layout I (Fin s → Bool))
    (p : R → ℝ) (nn : ∀ r, 0 ≤ p r) (mass : ∑ r, p r = 1)
    (good : ∀ v i, (2:ℝ)/3 ≤ ∑ r, p r * hit (v i) ((A r).answer v i)) :
    (Fintype.card I : ℝ) ≤ 15 * (∑ r, p r * (A r).runs) * (s:ℝ) * 2^s := by
  have h := mixture A p nn mass good
  simp only [Fintype.card_fun, Fintype.card_fin, Fintype.card_bool, Nat.cast_pow,
    Nat.cast_ofNat, log_pow] at h
  apply le_of_mul_le_mul_right _ (log_pos (show (1:ℝ) < 2 by norm_num))
  linarith only [h]

/-- This version uses the actual alphabet size, even if the bit budget
is real and the width is not a power of two. -/
theorem lower {n : ℕ} (hn : 0 < n) (card : Fintype.card I = 2^n)
    {K s : ℝ} (hK : 1 ≤ K)
    (width : log (Fintype.card S) ≤ s * log 2)
    (A : R → Layout I S)
    (p : R → ℝ) (nn : ∀ r, 0 ≤ p r) (mass : ∑ r, p r = 1)
    (budget : (∑ r, p r * (A r).runs) ≤ K)
    (good : ∀ v i, (2:ℝ)/3 ≤ ∑ r, p r * hit (v i) ((A r).answer v i)) :
    (n:ℝ) - log n / log 2 - log K / log 2 - 4 ≤ s := by
  have logtwo := log_pos (show (1:ℝ) < 2 by norm_num)
  have N : 1 ≤ (n:ℝ) := by exact_mod_cast hn
  have k := log_nonneg hK
  have z := log_nonneg N
  rcases le_total (n:ℝ) s with big|small
  · linarith only [big, div_nonneg z logtwo.le, div_nonneg k logtwo.le]
  have hs : 0 < (Fintype.card S : ℝ) := by exact_mod_cast Fintype.card_pos
  have bound := mixture A p nn mass good
  rw [card, Nat.cast_pow, Nat.cast_ofNat] at bound
  have v := mul_le_mul_of_nonneg_right budget (mul_nonneg hs.le
    (log_nonneg (show 1 ≤ (Fintype.card S : ℝ) by exact_mod_cast Fintype.card_pos)))
  have e := le_trans (le_trans bound v) (mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_left (width.trans (mul_le_mul_of_nonneg_right small logtwo.le))
      hs.le) (zero_le_one.trans hK))
  have q : (2:ℝ)^n ≤ 2^4 * K * Fintype.card S * (n:ℝ) := by
    apply le_of_mul_le_mul_right _ logtwo
    linarith only [e, show 0 ≤ K * Fintype.card S * (n:ℝ) * log 2 from by
      have : 0 ≤ K := zero_le_one.trans hK
      positivity]
  have kp := zero_lt_one.trans_le hK
  have np := zero_lt_one.trans_le N
  have t := log_le_log (by positivity) q
  rw [log_mul (by positivity) np.ne', log_mul (by positivity) hs.ne',
      log_mul (by norm_num) kp.ne', log_pow, log_pow] at t
  norm_num at t
  apply le_of_mul_le_mul_right _ logtwo
  rw [sub_mul, sub_mul, sub_mul, div_mul_cancel₀ _ logtwo.ne', div_mul_cancel₀ _ logtwo.ne']
  linarith only [t, width]

#print axioms cell
#print axioms remix
#print axioms interval
#print axioms locality
#print axioms one_run
#print axioms fixed
#print axioms rate
#print axioms mixture
#print axioms bit_bound
#print axioms lower

end RunCheck
