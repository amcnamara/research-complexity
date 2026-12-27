import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Cost of a certificate for a discrete leaf table.
Levels in this file start at zero. A label at level r has at most
(r+1)k failures. The random level has tail 2^(-r) on its support. -/

noncomputable section
open scoped Classical
open Finset Real
namespace DiscreteLeaf

def tail (r : ℕ) : ℝ := ((2:ℝ)^r)⁻¹

/-- On the chord from probability 1 to probability 1/2. -/
theorem chord {u : ℝ} (h0 : 0 ≤ u) (h1 : u ≤ 1) :
    exp (-u * log 2) ≤ 1 - u/2 := by
  have h := convexOn_exp.2 (Set.mem_univ (-(log 2))) (Set.mem_univ 0)
    h0 (sub_nonneg.mpr h1) (show u+(1-u)=1 by ring)
  simp only [smul_eq_mul, mul_zero, add_zero, exp_neg,
    exp_log (show (0:ℝ) < 2 by norm_num), exp_zero, mul_one, mul_neg] at h
  rw [neg_mul, exp_neg]
  linarith

private theorem tail_sum (m : ℕ) : ∑ r ∈ range m, tail r ≤ 2 := by
  have h (n : ℕ) : (∑ r ∈ range n, tail r) + 2 * tail n = 2 := by
    induction n with
    | zero => norm_num [tail]
    | succ n ih =>
      rw [sum_range_succ]
      have eq : 2 * tail (n+1) = tail n := by
        unfold tail
        rw [pow_succ, mul_inv_rev, ← mul_assoc, mul_inv_cancel₀ (by norm_num : (2:ℝ) ≠ 0),
          one_mul]
      linarith
  have nt : 0 ≤ tail m := by unfold tail; positivity
  linarith only [h m, nt]

variable {J A : Type} [Fintype A]

/-- Sum of sufficient-event failure probabilities on default-correct
blocks. The union bound only counts labels which fail somewhere. -/
theorem good_cost (G : Finset J) (fail : J → A → Prop) (r : A → ℕ)
    (d : J → ℝ) (k : ℝ) (ka : 0 ≤ k) [Nonempty A]
    (cost : ∀ l, (#(G.filter (fun j => fail j l)) : ℝ) ≤ (r l + 1 : ℝ) * k)
    (union : ∀ j ∈ G, (Fintype.card A : ℝ) * d j ≤
      ∑ l, if fail j l then tail (r l) else 0) :
    (∑ j ∈ G, d j) ≤ k := by
  have below (l : A) :
      (∑ j ∈ G, if fail j l then tail (r l) else 0) ≤ k := by
    rw [← sum_filter, sum_const, nsmul_eq_mul, tail, ← div_eq_mul_inv,
      div_le_iff₀ (by positivity), mul_comm k]
    have t : (r l : ℝ) + 1 ≤ 2 ^ r l := by
      exact_mod_cast Nat.lt_two_pow_self (n:=r l)
    exact (cost l).trans (mul_le_mul_of_nonneg_right t ka)
  have pos : 0 < (Fintype.card A : ℝ) := by exact_mod_cast Fintype.card_pos
  apply le_of_mul_le_mul_left _ pos
  rw [mul_sum]
  refine (sum_le_sum union).trans ?_
  rw [sum_comm]
  exact (sum_le_sum (s := univ) (fun l _ => below l)).trans_eq (by simp)

/-- The cost of levels required on the exceptional blocks, via their
tail counts. The code uses a single fallback for every question of a block. -/
theorem level_cost (B : Finset J) (u : J → ℕ) (k : ℕ)
    (size : #B ≤ k) (cap : ∀ j ∈ B, u j ≤ k)
    (rare : ∀ h ∈ range k, (#(B.filter (fun j => h+1 < u j)) : ℝ) ≤ k * tail h) :
    ∑ j ∈ B, (u j : ℝ) ≤ 3 * (k : ℝ) := by
  have point (j : J) (hj : j ∈ B) :
      (u j : ℝ) ≤ 1 + ∑ h ∈ range k, if h+1 < u j then (1:ℝ) else 0 := by
    have eq : (range k).filter (fun h => h+1 < u j) = range (u j - 1) := by
      ext h
      have := cap j hj
      simp only [mem_filter, mem_range]
      omega
    rw [sum_boole, eq, card_range]
    exact_mod_cast (show u j ≤ 1 + (u j - 1) by omega)
  have h := sum_le_sum point
  rw [sum_add_distrib, sum_comm, sum_const, nsmul_eq_mul, mul_one] at h
  have c : (∑ h ∈ range k, ∑ j ∈ B, if h+1 < u j then (1:ℝ) else 0) ≤
      (k : ℝ) * ∑ h ∈ range k, tail h := by
    rw [mul_sum]
    refine sum_le_sum fun m hm => ?_
    rw [sum_boole]
    exact rare m hm
  have a : (#B : ℝ) ≤ k := by exact_mod_cast size
  linarith only [a, h, c, mul_le_mul_of_nonneg_left (tail_sum k) (Nat.cast_nonneg (α:=ℝ) k)]

/-- Splitting at a level fails, and the singleton summands for labels
beyond that level add to at most 2^(-h-1). -/
theorem missed (h : ℕ) (D k b T : ℝ) (hk : 0 < k) (hb : 1 ≤ b)
    (outside : T ≤ tail h/2)
    (unsplit : 1 < exp (-(b * D / k) * log 2) + T) :
    D < k * tail h := by
  have h0 : 0 ≤ tail h := by unfold tail; positivity
  have h1 : tail h ≤ 1 := by
    unfold tail
    exact inv_le_one_of_one_le₀ (one_le_pow₀ (by norm_num))
  by_contra! ge
  have cmp : tail h ≤ b*D/k := by
    rw [le_div_iff₀ hk, mul_comm (tail h)]
    exact ge.trans (le_mul_of_one_le_left (le_trans (mul_nonneg hk.le h0) ge) hb)
  have pos : 0 ≤ log 2 := log_nonneg (by norm_num)
  have e := (exp_le_exp.mpr (mul_le_mul_of_nonneg_right (neg_le_neg cmp) pos)).trans
    (chord h0 h1)
  linarith

private theorem at_nat (n : ℕ) : exp (-(n:ℝ)*log 2) = tail n := by
  rw [neg_mul, exp_neg, exp_nat_mul, exp_log (by norm_num : (0:ℝ) < 2), tail]

private theorem combine (s : Finset J) (p t : J → ℝ)
    (h : ∀ j ∈ s, exp (-t j * log 2) ≤ p j) :
    exp (-(∑ j ∈ s, t j) * log 2) ≤ ∏ j ∈ s, p j := by
  rw [← sum_neg_distrib, sum_mul, exp_sum]
  exact prod_le_prod (fun _ _ => (exp_pos _).le) h

/-- The lower success bound for a certificate. The product on the right
uses independence between blocks only. -/
theorem success (G B : Finset J) (p d : J → ℝ) (u : J → ℕ) (b k : ℕ)
    (hb : 1 ≤ b) (size : #B ≤ k)
    (loss : ∀ j ∈ G, 0 ≤ d j ∧ d j ≤ 1/2 ∧ 1 - d j ≤ p j)
    (hit : ∀ j ∈ B, tail (2*b + u j) ≤ p j)
    (good : (∑ j ∈ G, d j) ≤ (k:ℝ))
    (levels : ∑ j ∈ B, (u j : ℝ) ≤ 3 * (k:ℝ)) :
    tail (7*b*k) ≤ (∏ j ∈ G, p j) * ∏ j ∈ B, p j := by
  have hg := combine G p (fun j => 2*d j) (by
    intro j hj
    obtain ⟨l,r,s⟩ := loss j hj
    exact (chord (u:=2*d j) (by linarith) (by linarith)).trans (by linarith))
  have hh := combine B p (fun j => ((2*b + u j : ℕ) : ℝ)) (by
    intro j hj
    rw [at_nat]
    exact hit j hj)
  have total := mul_le_mul hg hh (exp_pos _).le ((exp_pos _).le.trans hg)
  rw [← exp_add, ← add_mul, ← neg_add] at total
  refine le_trans ?_ total
  rw [← at_nat, exp_le_exp]
  apply mul_le_mul_of_nonneg_right _ (log_nonneg (by norm_num))
  apply neg_le_neg
  push_cast
  rw [← mul_sum, sum_add_distrib, sum_const, nsmul_eq_mul]
  have c : (#B : ℝ) ≤ k := by exact_mod_cast size
  have f : (1:ℝ) ≤ b := by exact_mod_cast hb
  nlinarith

variable {Z : Type}

/-- At an active block choose between the default value and one
fallback. Only the level set, question and public decoder are used. -/
def answer (out : A → Z → Bool) (base backup : A) (H : Finset A) (z : Z) : Bool :=
  if ∀ l ∈ H, out l z = out base z then out base z else out backup z

/-- Safe levels require no condition on the random backup. -/
theorem safe (out : A → Z → Bool) (base backup : A) (H : Finset A)
    (mem : base ∈ H) (z : Z) (v : Bool) (h : ∀ l ∈ H, out l z = v) :
    answer out base backup H z = v := by
  have eq : ∀ l ∈ H, out l z = out base z := fun l hl => (h l hl).trans (h base mem).symm
  rw [answer, if_pos eq, h base mem]

/-- The correcting label in H may vary with z. The backup must work
on the entire requested part of the block. -/
theorem repair (out : A → Z → Bool) (base backup : A) (H : Finset A)
    (need : Z → Prop) (target : Z → Bool)
    (per_question : ∀ z, need z → ∃ l ∈ H, out l z = target z)
    (whole_block : ∀ z, need z → out backup z = target z) :
    ∀ z, need z → answer out base backup H z = target z := by
  intro z hz
  obtain ⟨l, hl, h⟩ := per_question z hz
  unfold answer
  split
  · rename_i eq
    exact (eq l hl).symm.trans h
  · exact whole_block z hz

#print axioms good_cost
#print axioms level_cost
#print axioms missed
#print axioms success
#print axioms safe
#print axioms repair

end DiscreteLeaf
