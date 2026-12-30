import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.FieldSimp

/-!
A finite list with wildcard ties. The sharp estimate uses a numerical binary entropy bound per coordinate.
A version in natural units is derived from the covering bound alone. All sums count list entries, including repetitions.
-/

namespace FiniteReversal
open Finset Real
noncomputable section

variable {X I : Type*} [Fintype X] [Fintype I] [DecidableEq I]

def allow (r : Option Bool) (b : Bool) : ℝ :=
  match r with
  | none => 1
  | some a => if a = b then 1 else 0

def strict (r : Option Bool) (b : Bool) : ℝ := if r = some b then 1 else 0

def visits (r : X → I → Option Bool) (i : I) (b : Bool) : ℝ :=
  ∑ x, strict (r x i) b

def cover (r : X → I → Option Bool) (a : I → Bool) : ℝ :=
  ∑ x, ∏ i, allow (r x i) (a i)

def chance (w : I → Bool → ℝ) (r : X → I → Option Bool) (x : X) (i : I) : ℝ :=
  ∑ b, w i b * allow (r x i) b

def charge (w : I → Bool → ℝ) (r : X → I → Option Bool) (i : I) : ℝ :=
  ∑ x, -log (chance w r x i)

def opposite (r : X → I → Option Bool) (x y : X) : ℝ :=
  ∑ i, (strict (r x i) true * strict (r y i) false +
        strict (r x i) false * strict (r y i) true)

/-- A product distribution still covers at most L list entries on average. -/
theorem coverage (r : X → I → Option Bool) (w : I → Bool → ℝ) (L : ℝ)
    (hCap : ∀ a, cover r a ≤ L)
    (hw : ∀ i b, 0 ≤ w i b) (hu : ∀ i, ∑ b, w i b = 1) :
    ∑ x, ∏ i, chance w r x i ≤ L := by
  let S := Fintype.piFinset (fun _ : I => (univ : Finset Bool))
  calc
    _ = ∑ x, ∑ a ∈ S, (∏ i, w i (a i)) * (∏ i, allow (r x i) (a i)) := by
      refine sum_congr rfl fun x _ => ?_
      simp only [chance, S, prod_univ_sum (fun _ : I => (univ : Finset Bool)),
        prod_mul_distrib]
    _ = ∑ a ∈ S, (∏ i, w i (a i)) * cover r a := by
      rw [sum_comm]
      simp only [cover, mul_sum]
    _ ≤ ∑ a ∈ S, (∏ i, w i (a i)) * L := by
      refine sum_le_sum fun a _ => mul_le_mul_of_nonneg_left (hCap a) ?_
      exact prod_nonneg fun i _ => hw i (a i)
    _ = L := by
      rw [← sum_mul]
      simp only [S, sum_prod_piFinset _ w, hu, prod_const_one, one_mul]

omit [DecidableEq I] in
/-- Jensen's step with positive probability on every observed entry. -/
theorem entropy (r : X → I → Option Bool) (w : I → Bool → ℝ) (L : ℝ)
    (hL : 0 < L) (hn : L ≤ (Fintype.card X : ℝ))
    (hp : ∀ x i, 0 < chance w r x i)
    (hs : ∑ x, ∏ i, chance w r x i ≤ L) :
    Fintype.card X * log (Fintype.card X / L) ≤ ∑ i, charge w r i := by
  let c : ℝ := Fintype.card X / L
  have cp : 0 < c := div_pos (hL.trans_le hn) hL
  have one (x : X) : log c - (∑ i, -log (chance w r x i)) ≤
      c * (∏ i, chance w r x i) - 1 := by
    have H := prod_pos (s := univ) (f := chance w r x) fun i _ => hp x i
    have h := Real.log_le_sub_one_of_pos (mul_pos cp H)
    rw [Real.log_mul cp.ne' H.ne', Real.log_prod _ _ (fun i _ => (hp x i).ne')] at h
    simpa only [sum_neg_distrib, sub_neg_eq_add] using h
  have tot := sum_le_sum (s := univ) (fun x _ => one x)
  simp only [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul, mul_one,
      ← mul_sum] at tot
  have upper := mul_le_mul_of_nonneg_left hs cp.le
  have heq : c * L = Fintype.card X := div_mul_cancel₀ _ hL.ne'
  unfold charge
  rw [sum_comm]
  change (Fintype.card X : ℝ) * log c ≤ _
  linarith

omit [DecidableEq I] in
/-- Both entries must be strict. Opposite choices at a tie contribute zero. -/
theorem oppCount (r : X → I → Option Bool) :
    ∑ x, ∑ y, opposite r x y =
      ∑ i, 2 * (visits r i true * visits r i false) := by
  unfold opposite
  conv_lhs =>
    arg 2
    ext x
    rw [sum_comm]
  rw [sum_comm]
  refine sum_congr rfl fun i _ => ?_
  simp only [sum_add_distrib, ← mul_sum, ← sum_mul, visits]
  ring

/-- The mean lower bound in records.md after clearing denominators.
For K = log 2 the analytic bound on binary entropy is supplied by hbin. -/
theorem meanBound (r : X → I → Option Bool) (w : I → Bool → ℝ) (L : ℝ)
    (hL : 0 < L) (hn : L ≤ (Fintype.card X : ℝ))
    (hCap : ∀ a, cover r a ≤ L)
    (hw : ∀ i b, 0 ≤ w i b) (hu : ∀ i, ∑ b, w i b = 1)
    (hp : ∀ x i, 0 < chance w r x i)
    (K : ℝ) (hbin : ∀ i, charge w r i ^ 2 ≤
      4 * K ^ 2 * (visits r i true * visits r i false)) :
    (Fintype.card X * log (Fintype.card X / L)) ^ 2 ≤
      2 * (Fintype.card I : ℝ) * K ^ 2 * ∑ x, ∑ y, opposite r x y := by
  have h := entropy r w L hL hn hp (coverage r w L hCap hw hu)
  have pos : 0 ≤ (Fintype.card X : ℝ) * log (Fintype.card X / L) :=
    mul_nonneg (hL.trans_le hn).le (Real.log_nonneg ((one_le_div hL).mpr hn))
  calc
    _ ≤ (∑ i, charge w r i) ^ 2 := pow_le_pow_left₀ pos h _
    _ ≤ (Fintype.card I : ℝ) * ∑ i, charge w r i ^ 2 := by
      simpa using (sq_sum_le_card_mul_sum_sq (s := univ) (f := charge w r))
    _ ≤ (Fintype.card I : ℝ) * ∑ i, 4 * K ^ 2 *
        (visits r i true * visits r i false) := by
      exact mul_le_mul_of_nonneg_left (sum_le_sum fun i _ => hbin i) (Nat.cast_nonneg _)
    _ = _ := by
      rw [oppCount, ← mul_sum, ← mul_sum]
      ring

/-- Translation costs cancel in the actual price chart. -/
theorem reflectionGap {c a b v v' p q z : ℝ}
    (first : v = c) (second : v' ≤ c - 6)
    (center : p = c + 1 - a) (other : q = c + 1 - b)
    (witness : 2 * (v - a) - (v' - b) ≤ z) :
    2 * p + 5 ≤ q + z := by linarith

/-- With a gap of five, three unit errors cannot share one affine output. -/
theorem incompatible {p q z a b c : ℝ}
    (gap : 2 * p + 5 ≤ q + z) (hp : a ≤ p + 1)
    (hq : q - 1 ≤ b) (hz : z - 1 ≤ c) : 2 * a < b + c := by linarith


section RootWeights
omit [DecidableEq I] [Fintype I]

theorem visitsNN (r : X → I → Option Bool) (i : I) (b : Bool) :
    0 ≤ visits r i b := by
  unfold visits
  exact sum_nonneg fun x _ => by simp [strict]; split <;> simp

def root (r : X → I → Option Bool) (i : I) (b : Bool) : ℝ :=
  √(visits r i b)

def weight (r : X → I → Option Bool) (i : I) (b : Bool) : ℝ :=
  if root r i true + root r i false = 0 then 1 / 2
  else root r i b / (root r i true + root r i false)

theorem weightNN (r : X → I → Option Bool) (i : I) (b : Bool) :
    0 ≤ weight r i b := by
  unfold weight root
  split
  · exact div_nonneg zero_le_one (by norm_num)
  · exact div_nonneg (sqrt_nonneg _) (add_nonneg (sqrt_nonneg _) (sqrt_nonneg _))

theorem weightSum (r : X → I → Option Bool) (i : I) :
    ∑ b, weight r i b = 1 := by
  rw [Fintype.sum_bool]
  unfold weight
  split
  · norm_num
  · rename_i h
    rw [← add_div, div_self h]

theorem massPositive (r : X → I → Option Bool) (x : X) (i : I) :
    0 < chance (weight r) r x i := by
  unfold chance
  cases h : r x i with
  | none => simpa [allow] using (show 0 < ∑ b, weight r i b by rw [weightSum]; exact one_pos)
  | some b =>
    have obs : 0 < visits r i b := by
      have hh : 1 ≤ visits r i b := by
        unfold visits
        have g : ∀ y ∈ (univ : Finset X), 0 ≤ strict (r y i) b := by
          intro y _
          unfold strict
          split <;> simp
        simpa [strict, h] using single_le_sum g (mem_univ x)
      exact one_pos.trans_le hh
    have pos : 0 < weight r i b := by
      unfold weight root
      split
      · norm_num
      · rename_i hne
        exact div_pos (Real.sqrt_pos.2 obs)
          (lt_of_le_of_ne (add_nonneg (sqrt_nonneg _) (sqrt_nonneg _)) (Ne.symm hne))
    simpa [allow] using pos

theorem rootTerm (p q : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) :
    p ^ 2 * (-log (if p + q = 0 then 1 / 2 else p / (p + q))) ≤ p * q := by
  rcases hp.eq_or_lt with h | h
  · rw [← h]; simp
  have den := add_pos_of_pos_of_nonneg h hq
  rw [if_neg den.ne', ← Real.log_inv, inv_div]
  have k := mul_le_mul_of_nonneg_left
    (Real.log_le_sub_one_of_pos (div_pos den h)) (sq_nonneg p)
  apply k.trans
  apply le_of_eq
  field_simp
  ring

theorem rootCharge (r : X → I → Option Bool) (i : I) :
    charge (weight r) r i ^ 2 ≤ 4 * (1 : ℝ) ^ 2 *
      (visits r i true * visits r i false) := by
  have expr : charge (weight r) r i =
      visits r i true * (-log (weight r i true)) +
      visits r i false * (-log (weight r i false)) := by
    unfold charge visits
    rw [sum_mul, sum_mul, ← sum_add_distrib]
    refine sum_congr rfl fun x _ => ?_
    unfold chance
    cases h : r x i with
    | none =>
      simp only [allow, mul_one, weightSum]
      simp [strict]
    | some b => cases b <;> simp [allow, strict]
  have lo : 0 ≤ charge (weight r) r i := by
    refine sum_nonneg fun x _ => neg_nonneg.mpr (Real.log_nonpos (massPositive r x i).le ?_)
    unfold chance
    rw [← weightSum r i]
    refine sum_le_sum fun a _ => mul_le_of_le_one_right (weightNN r i a) ?_
    unfold allow
    cases r x i with
    | none => exact le_rfl
    | some b => cases b <;> cases a <;> simp
  let p := root r i true
  let q := root r i false
  have pt : p^2 = visits r i true := Real.sq_sqrt (visitsNN r i true)
  have qt : q^2 = visits r i false := Real.sq_sqrt (visitsNN r i false)
  have pn : 0 ≤ p := sqrt_nonneg _
  have qn : 0 ≤ q := sqrt_nonneg _
  have hi : charge (weight r) r i ≤ p*q + q*p := by
    rw [expr, ← pt, ← qt]
    refine add_le_add (rootTerm p q pn qn) ?_
    simpa only [weight, add_comm q p, p, q, add_comm (root r i false) (root r i true)]
      using rootTerm q p qn pn
  apply (pow_le_pow_left₀ lo hi 2).trans
  rw [← pt, ← qt]
  exact le_of_eq (by ring)

end RootWeights

/-- No numerical entropy or probability premise. Uses natural logarithms. -/
theorem reversals (r : X → I → Option Bool) (L : ℝ) (hL : 0 < L)
    (hn : L ≤ (Fintype.card X : ℝ)) (hCap : ∀ a, cover r a ≤ L) :
    (Fintype.card X * log (Fintype.card X / L)) ^ 2 ≤
      2 * (Fintype.card I : ℝ) * ∑ x, ∑ y, opposite r x y := by
  simpa using meanBound r (weight r) L hL hn hCap (weightNN r) (weightSum r)
    (massPositive r) 1 (rootCharge r)

#print axioms reversals

#print axioms coverage
#print axioms entropy
#print axioms oppCount
#print axioms meanBound
#print axioms reflectionGap
#print axioms incompatible

end
end FiniteReversal
