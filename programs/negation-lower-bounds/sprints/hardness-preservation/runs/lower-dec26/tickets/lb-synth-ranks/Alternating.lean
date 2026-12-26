module
import all CslibFrontier.Computability.Circuit.Boolean.SignedSampling
import CslibFrontier.Computability.Circuit.Boolean.SignedMargin
import CslibFrontier.Probability.Minimax.Value
import CslibFrontier.Foundations.Analysis.Convex.ApproximateCaratheodory
import CslibFrontier.Foundations.Analysis.Convex.StdSimplex
import all Mathlib.Topology.MetricSpace.Pseudo.Defs
import all Mathlib.Topology.ContinuousMap.Bounded.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

open Cslib Cslib.BitString Cslib.Circuits Cslib.Circuits.Boolean
open Cslib.Circuits.Boolean.Signed Convexity Finset

namespace Ranked
noncomputable section

/-!
Tests on alternating words. The row player ranges over all joint laws, so
the same marginal occurs on both sides of any interior word. The column
player chooses an edge and a positive Boolean circuit.

Use the CSLib Frontier revision and toolchain given in verification.md.
-/

variable {n u t s b R : ℕ} {h : BitString n → Bool}

def Rank (h : BitString n → Bool) (s u : ℕ) : Prop :=
  ∃ r : BitString n → ℕ, (∀ x, r x ≤ u) ∧
    ∀ i : Fin (2*u+1), IsTest s (fun x => decide (i.val < 2*r x + (h x).toNat))

abbrev Row (h : BitString n → Bool) (t : ℕ) :=
  {x : Fin (t+1) → BitString n // ∀ i, (h (x i)).toNat ≠ i.val % 2}

abbrev Move (n s t : ℕ) := Fin t × Test n s

def payoff (x : Row h t) (a : Move n s t) : ℝ :=
  (((a.2.val (x.val a.1.castSucc)).toNat : ℝ) - (a.2.val (x.val a.1.succ)).toNat)

def Detect (h : BitString n → Bool) (s t b : ℕ) : Prop :=
  ∀ p : StdSimplex ℝ (Row h t), ∃ a : Move n s t,
    1 / (b : ℝ) ≤ ∑ x, p.weights x * payoff x a

/-- Move one column of the sum to the adjacent row, retaining both endpoints. -/
private theorem collect {X : Type} (x : Fin (t+1) → X) (V : ℕ → X → ℝ) :
    (∑ i : Fin t, (V (i.val+1) (x i.castSucc) - V (i.val+1) (x i.succ))) =
    (∑ i : Fin (t+1), (V (i.val+1) (x i) - V i.val (x i))) +
      V 0 (x 0) - V (t+1) (x (Fin.last t)) := by
  rw [sum_sub_distrib, sum_sub_distrib,
    Fin.sum_univ_castSucc (fun i => V (i.val+1) (x i)),
    Fin.sum_univ_succ (fun i => V i.val (x i))]
  simp only [Fin.val_castSucc, Fin.val_succ, Fin.val_zero, Fin.val_last]
  ring

/-- No hypothesis of costless moves between the adjacent pairs. -/
theorem necessary (ranks : Rank h s u) : Detect h s (2*u+1) (2*u+1) := by
  classical
  obtain ⟨r,hr,cuts⟩ := ranks
  let t := 2*u+1
  let V (i : ℕ) (x : BitString n) : ℝ := (decide (i ≤ 2*r x + (h x).toNat)).toNat
  let a (i : Fin t) : Move n s t := (i, ⟨_, cuts i⟩)
  have each (x : Row h t) : ∑ i, payoff x (a i) = 1 := by
    have same (i : Fin (t+1)) : V (i.val+1) (x.val i) = V i.val (x.val i) := by
      have hh := x.property i
      unfold V
      have bit := Bool.toNat_le (h (x.val i))
      simp only [show (i.val+1 ≤ 2*r (x.val i)+(h (x.val i)).toNat) =
          (i.val ≤ 2*r (x.val i)+(h (x.val i)).toNat) from propext (by omega)]
    have last : V (t+1) (x.val (Fin.last t)) = 0 := by
      have lt := hr (x.val (Fin.last t))
      have bit := Bool.toNat_le (h (x.val (Fin.last t)))
      have off : ¬ t+1 ≤ 2*r (x.val (Fin.last t)) + (h (x.val (Fin.last t))).toNat := by
        have ht : t = 2*u+1 := rfl
        omega
      simp [V, off]
    change (∑ i : Fin t, (V (i.val+1) (x.val i.castSucc) -
      V (i.val+1) (x.val i.succ))) = 1
    rw [collect, last]
    simp only [same, sub_self, sum_const_zero]
    simp [V]
  intro p
  have total : ∑ i : Fin t, (∑ x, p.weights x * payoff x (a i)) = 1 := by
    rw [sum_comm]
    simpa only [← mul_sum, each, mul_one] using
      (show ∑ x, p.weights x * (∑ i, payoff x (a i)) = 1 by
        simpa only [each, mul_one] using p.total_of_fintype)
  have pos : (0 : ℝ) < t := by unfold t; positivity
  have many : (∑ _ : Fin t, 1 / (t : ℝ)) ≤ ∑ i : Fin t, (∑ x, p.weights x * payoff x (a i)) := by
    rw [total, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]
    exact le_of_eq (by field_simp)
  obtain ⟨i,_,hi⟩ := exists_le_of_sum_le (by exact ⟨⟨0, by unfold t; omega⟩, mem_univ _⟩) many
  exact ⟨a i,hi⟩

def samples (n t b : ℕ) := trials (n*(t+1)) b

/-- The same sampled moves have positive total payoff on all legal tuples. -/
theorem sample [Nonempty (Row h t)] (hb : 0 < b) (detect : Detect h s t b) :
    ∃ a : Fin (samples n t b) → Move n s t, ∀ x : Row h t, 0 < ∑ j, payoff x (a j) := by
  classical
  have : Nonempty (Move n s t) := by
    obtain ⟨z⟩ := (inferInstance : Nonempty (Row h t))
    obtain ⟨a,_⟩ := detect (StdSimplex.single z)
    exact ⟨a⟩
  obtain ⟨v,⟨p,hp⟩,q,hq⟩ := Cslib.Probability.exists_isMinimaxValue
    (fun (x : Row h t) (a : Move n s t) => payoff x a)
  obtain ⟨a,ha⟩ := detect p
  let g (j : Move n s t) (x : Row h t) := payoff x j
  let S := Set.range g
  have mem : ∑ j, q.weights j • g j ∈ convexHull ℝ S :=
    (convex_convexHull ℝ S).sum_mem (fun j _ => q.weights_nonneg j) q.total_of_fintype
      (fun j _ => subset_convexHull ℝ S (Set.mem_range_self j))
  have bound : ∀ y ∈ S, ‖y‖ ≤ 1 := by
    rintro _ ⟨j,rfl⟩
    rw [pi_norm_le_iff_of_nonneg zero_le_one]
    intro x
    simp only [g, payoff, Real.norm_eq_abs, abs_le]
    cases j.2.val (x.val j.1.castSucc) <;> cases j.2.val (x.val j.1.succ) <;> norm_num
  have count : Fintype.card (Row h t) ≤ Fintype.card (BitString (n*(t+1))) := by
    refine le_trans (Fintype.card_subtype_le _) ?_
    simp [BitString, pow_mul]
  have ht := Signed.tail (n*(t+1)) hb
  have big : 0 < trials (n*(t+1)) b := by unfold trials; positivity
  have th : 2 * (Fintype.card (Row h t) : ℝ) *
      Real.exp (-(trials (n*(t+1)) b * (1 / (4 * (b : ℝ)^2))^2) / 2) < 1 := by
    refine lt_of_le_of_lt ?_ ht
    gcongr
  obtain ⟨y,hy,_,close⟩ := Cslib.Convex.approx_caratheodory_linf_uniform
    bound mem (by positivity) big th
  choose j hj using (show ∀ i, ∃ k, g k = y i from hy)
  refine ⟨j,fun x => ?_⟩
  have err := (abs_le.mp (Real.norm_eq_abs _ ▸ (norm_le_pi_norm _ x).trans close)).2
  simp only [← hj, Pi.sub_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, g] at err
  have realb : (1:ℝ) ≤ b := by exact_mod_cast hb
  have small : 1 / (4 * (b:ℝ)^2) < 1 / (b:ℝ) := by
    apply one_div_lt_one_div_of_lt (by positivity)
    nlinarith
  have step := (ha.trans (hp a)).trans (hq x)
  have pos : 0 < (trials (n*(t+1)) b : ℝ)⁻¹ * ∑ i, payoff x (j i) := by linarith
  exact pos_of_mul_pos_right pos (by positivity)


/-- Number of accepting votes assigned to a given (one-based) link. -/
def tally (a : Fin R → Move n s t) (i : ℕ) (x : BitString n) : ℝ :=
  ∑ j, if (a j).1.val+1 = i then (((a j).2.val x).toNat : ℝ) else 0

private theorem ends (a : Fin R → Move n s t) (x : BitString n) :
    tally a 0 x = 0 ∧ tally a (t+1) x = 0 := by
  constructor
  · simp [tally]
  · unfold tally
    apply sum_eq_zero
    intro j _
    rw [ite_eq_right (by have := (a j).1.isLt; omega)]

private theorem regroup (a : Fin R → Move n s t) (x : Row h t) :
    ∑ j, payoff x (a j) = ∑ i : Fin (t+1),
      (tally a (i.val+1) (x.val i) - tally a i.val (x.val i)) := by
  have eq := collect x.val (tally a)
  rw [(ends _ _).1, (ends _ _).2, add_zero, sub_zero] at eq
  rw [← eq]
  simp only [tally, ← sum_sub_distrib]
  rw [sum_comm (s := (univ : Finset (Fin t)))]
  apply sum_congr rfl
  intro j _
  symm
  rw [sum_eq_single (a j).1]
  · simp [payoff]
  · intro i _ ne
    have diff : (a j).1.val+1 ≠ i.val+1 :=
      fun e => ne (Fin.ext (Nat.succ.inj e).symm)
    simp [show (a j).1.val ≠ i.val by omega]
  · simp

/-- Minimize independently in each row position. The resulting thresholds need
not be monotone, or even nonnegative. -/
theorem thresholdsOfList [Nonempty (Row h t)] (a : Fin R → Move n s t)
    (covers : ∀ x : Row h t, 0 < ∑ j, payoff x (a j)) :
    ∃ p : ℕ → ℝ, p 0 = 0 ∧ 0 < p (t+1) ∧
      ∀ i : Fin (t+1), ∀ x, (h x).toNat ≠ i.val % 2 →
        p i.val ≤ tally a i.val x → p (i.val+1) ≤ tally a (i.val+1) x := by
  classical
  obtain ⟨z⟩ := (inferInstance : Nonempty (Row h t))
  let d (i : ℕ) (x : BitString n) := tally a (i+1) x - tally a i x
  have attain (i : Fin (t+1)) :
      ∃ w, (h w).toNat ≠ i.val % 2 ∧ ∀ y, (h y).toNat ≠ i.val % 2 → d i.val w ≤ d i.val y := by
    let B := univ.filter (fun w => (h w).toNat ≠ i.val % 2)
    have ne : B.Nonempty := ⟨z.val i, mem_filter.mpr ⟨mem_univ _, z.property i⟩⟩
    obtain ⟨w,hw,hmin⟩ := B.exists_min_image (d i.val) ne
    exact ⟨w,(mem_filter.mp hw).2,fun y hy => hmin y (mem_filter.mpr ⟨mem_univ _,hy⟩)⟩
  choose w hw minw using attain
  let dmin (i : ℕ) := if hi : i < t+1 then d i (w ⟨i,hi⟩) else 0
  let p (j : ℕ) := ∑ i ∈ range j, dmin i
  have at_i (i : Fin (t+1)) : dmin i.val = d i.val (w i) := by simp only [dmin, dite_eq_left i.isLt]
  refine ⟨p, by simp [p], ?_, ?_⟩
  · have pos := covers ⟨w,hw⟩
    rw [regroup] at pos
    unfold p
    rw [← Fin.sum_univ_eq_sum_range]
    simpa only [at_i, d] using pos
  · intro i x hx old
    have step : p (i.val+1) = p i.val + d i.val (w i) := by
      unfold p
      rw [sum_range_succ, at_i]
    have le := minw i x hx
    unfold d at step le
    linarith

def price (R s : ℕ) := R*s + 40*(R+1)^3 + 4

private theorem vote (hs : 1 ≤ s) (a : Fin R → Move n s t)
    (p : ℝ) (i : ℕ) :
    IsTest (price R s) (fun x => decide (p ≤ tally a i x)) := by
  let voters (j : Fin R) : Test n s :=
    if (a j).1.val+1 = i then (a j).2 else ⟨_, (IsTest.const false).mono hs⟩
  have eq (x : BitString n) :
      tally a i x = (weight (fun j => (voters j).val x) : ℝ) := by
    rw [weight_eq_sum_toNat, Nat.cast_sum]
    unfold tally
    apply sum_congr rfl
    intro j _
    by_cases hi : (a j).1.val+1 = i
    · simp only [hi, ite_true, voters]
    · simp only [voters, ite_eq_right hi, Bool.toNat_false, Nat.cast_zero]
  simp_rw [eq]
  exact isTest_vote voters (fun k => decide (p ≤ (k : ℝ))) (by
    intro x y hxy
    simp only [Bool.le_iff_imp, decide_eq_true_eq]
    exact fun hx => hx.trans (Nat.cast_le.mpr hxy))

private theorem full (x : BitString t) :
    t ≤ weight x ↔ ∀ j, x j = true := by
  constructor
  · intro h j
    have eq : univ.filter (fun j => x j = true) = univ :=
      eq_of_subset_of_card_le (filter_subset _ _) (by simpa [weight] using h)
    have hj : j ∈ univ.filter (fun j => x j = true) := by rw [eq]; exact mem_univ _
    exact (mem_filter.mp hj).2
  · intro hall
    simp [weight,hall]

/-- Each score cut is a prefix AND of the sampled comparisons. The implementation
uses two applications of the positive CF sorting bound for a single requested cut. -/
theorem rankOfList [Nonempty (Row h (2*u+1))] (hs : 1 ≤ s)
    (a : Fin R → Move n s (2*u+1))
    (covers : ∀ x : Row h (2*u+1), 0 < ∑ j, payoff x (a j)) :
    Rank h (price (2*u+1) (price R s)) u := by
  classical
  obtain ⟨p,p0,last,step⟩ := thresholdsOfList a covers
  have miss (x : BitString n) : ∃ j, tally a (j+1) x < p (j+1) := by
    exact ⟨2*u+1, by rw [(ends _ _).2]; exact last⟩
  let J (x : BitString n) := Nat.find (miss x)
  have cap (x : BitString n) : J x ≤ 2*u+1 :=
    Nat.find_min' (miss x) (by rw [(ends _ _).2]; exact last)
  have before (x : BitString n) (i : ℕ) (hi : i < J x) :
      p (i+1) ≤ tally a (i+1) x := le_of_not_gt (Nat.find_min (miss x) hi)
  have parity (x : BitString n) : (h x).toNat = J x % 2 := by
    by_contra err
    have atJ : p (J x) ≤ tally a (J x) x := by
      rcases hj : J x with _ | l
      · rw [p0, (ends _ _).1]
      · exact before x l (by omega)
    exact not_le_of_gt (Nat.find_spec (miss x))
      (step ⟨J x,Nat.lt_succ_of_le (cap x)⟩ x err atJ)
  refine ⟨fun x => J x / 2, fun x => by change J x / 2 ≤ u; have := cap x; omega, fun i => ?_⟩
  let check (j : Fin (2*u+1)) : Test n (price R s) :=
    if j.val ≤ i.val then ⟨_,vote hs a (p (j.val+1)) (j.val+1)⟩
    else ⟨_,(IsTest.const true).mono (by unfold price; omega)⟩
  have pay := isTest_vote check (fun k => decide (2*u+1 ≤ k)) (by
    intro x y xy
    simp only [Bool.le_iff_imp, decide_eq_true_eq]
    exact fun hx => hx.trans xy)
  suffices (fun x => decide (i.val < 2*(J x / 2)+(h x).toNat)) =
      (fun x => decide (2*u+1 ≤ weight (fun j => (check j).val x))) by
    rw [this]
    exact pay
  funext x
  rw [Bool.eq_iff_iff, decide_eq_true_eq, decide_eq_true_eq, full]
  have par := parity x
  constructor
  · intro yes j
    by_cases ji : j.val ≤ i.val
    · simpa only [check, ite_eq_left ji, decide_eq_true_eq] using before x j.val (by omega)
    · simp only [check, ite_eq_right ji]
  · intro all
    by_contra! low
    have ji : J x ≤ i.val := by omega
    let j : Fin (2*u+1) := ⟨J x,lt_of_le_of_lt ji i.isLt⟩
    have bad : p (J x+1) ≤ tally a (J x+1) x := by
      simpa only [check, j, ite_eq_left ji, decide_eq_true_eq] using all j
    exact not_le_of_gt (Nat.find_spec (miss x)) bad

theorem sufficient [Nonempty (Row h (2*u+1))] (hb : 0 < b) (hs : 1 ≤ s)
    (detect : Detect h s (2*u+1) b) :
    Rank h (price (2*u+1) (price (samples n (2*u+1) b) s)) u := by
  obtain ⟨a, good⟩ := sample hb detect
  exact rankOfList hs a good

#print axioms necessary
#print axioms sample
#print axioms thresholdsOfList
#print axioms rankOfList
#print axioms sufficient

end
end Ranked
