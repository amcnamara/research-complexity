import Mathlib.Analysis.Convex.Mul
import Mathlib.Analysis.Convex.Jensen
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A column is sampled by putting an independent bit of bias t
   on each position outside the row. Only singleton intersections
   are forbidden. The test does not assume values on larger overlaps. -/
namespace RowMoments
open Finset
noncomputable section
abbrev W (n : ℕ) := Fin n → Bool
abbrev Item (n : ℕ) := W n → Bool
variable {n q g K : ℕ} {t : ℝ}

def put (b : Bool) (x : W n) : W (n+1) := Fin.cons b x
def part (S : Item (n+1)) (b : Bool) : Item n := fun x => S (put b x)
def hits (a x : W n) := ∑ j, if a j = true ∧ x j = true then 1 else 0
def safe (a : W n) (S : Item n) := ∀ x, S x = true → hits a x ≠ 1
def bit (t : ℝ) (a x : Bool) : ℝ := if a then (if x then 0 else 1)
  else (if x then t else 1-t)
def prob (t : ℝ) (a x : W n) := ∏ j, bit t (a j) (x j)
def mass (t : ℝ) (a : W n) (S : Item n) :=
  ∑ x, if S x then prob t a x else 0
open scoped Classical in
def score (t : ℝ) (a : W n) (S : Item n) :=
  if safe a S then mass t a S else 0

lemma split (f : W (n+1) → ℝ) :
    ∑ a, f a = (∑ x : W n, f (put true x)) + ∑ x : W n, f (put false x) := by
  rw [← (Fin.consEquiv (fun _ : Fin (n+1) => Bool)).sum_comp f,
      Fintype.sum_prod_type, Fintype.sum_bool]
  rfl

lemma hitPut (a x : W n) (b c : Bool) :
    hits (put b a) (put c x) = (if b = true ∧ c = true then 1 else 0) + hits a x := by
  unfold hits
  rw [Fin.sum_univ_succ]
  simp [put]

lemma probPut (a x : W n) (b c : Bool) :
    prob t (put b a) (put c x) = bit t b c * prob t a x := by
  simp [prob, Fin.prod_univ_succ, put]

lemma nonneg (lo : 0 ≤ t) (hi : t ≤ 1) (a x : W n) : 0 ≤ prob t a x := by
  apply prod_nonneg
  intro j _
  unfold bit
  split_ifs <;> linarith

lemma posDisjoint (a x : W n) (h : hits a x ≠ 0) : prob t a x = 0 := by
  by_contra hn
  apply h
  apply sum_eq_zero
  intro j hj
  split_ifs with h
  · exact False.elim (hn (prod_eq_zero hj (by simp [bit,h.1,h.2])))
  · rfl

lemma scoreNN (lo : 0 ≤ t) (hi : t ≤ 1) (a : W n) (S : Item n) :
    0 ≤ score t a S := by
  unfold score
  split_ifs
  · apply sum_nonneg
    intro x _
    split_ifs
    · exact nonneg lo hi _ _
    · exact le_rfl
  · exact le_rfl

lemma massPut (a : W n) (S : Item (n+1)) (b : Bool) :
    mass t (put b a) S =
    bit t b true * mass t a (part S true) + bit t b false * mass t a (part S false) := by
  unfold mass
  rw [split,mul_sum,mul_sum]
  simp [probPut,part,mul_ite]

lemma safeTail (a : W n) (S : Item (n+1)) {b c : Bool}
    (h : safe (put b a) S) (hh : ¬ (b = true ∧ c = true)) : safe a (part S c) := by
  intro x hx bad
  exact h (put c x) hx (by rw [hitPut,if_neg hh,bad,zero_add])

lemma zeroTail (a : W n) (S : Item (n+1)) (h : safe (put true a) S) :
    score t a (part S true) = 0 := by
  unfold score
  split_ifs
  · apply sum_eq_zero
    intro x _
    split_ifs with hx
    · apply posDisjoint
      intro eq
      exact h (put true x) hx (by simp [hitPut,eq])
    · rfl
  · rfl

lemma children (lo : 0 ≤ t) (hi : t ≤ 1) (a : W n) (S : Item (n+1)) :
    score t (put false a) S ≤
    (1-t) * score t a (part S false) + t * score t a (part S true) := by
  classical
  by_cases h : safe (put false a) S
  · have h0 := safeTail (c := false) a S h (by simp)
    have h1 := safeTail (c := true) a S h (by simp)
    simp only [score,if_pos h,if_pos h0,if_pos h1,massPut]
    simp [bit,add_comm]
  · rw [score,if_neg h]
    exact add_nonneg (mul_nonneg (sub_nonneg.mpr hi) (scoreNN lo hi _ _))
      (mul_nonneg lo (scoreNN lo hi _ _))

/-- The two rows with a common tail cannot both take the full
    conditional gain. Charge the row beginning in one a factor w. -/
lemma two (lo : 0 ≤ t) (hi : t ≤ 1) (hq : q ≠ 0)
    {w : ℝ} (hw : w + (1-t)^q ≤ 1-t) (a : W n) (S : Item (n+1)) :
    w * score t (put true a) S ^ q + score t (put false a) S ^ q ≤
    (1-t) * score t a (part S false)^q + t * score t a (part S true)^q := by
  classical
  have u := scoreNN lo hi a (part S false)
  have v := scoreNN lo hi a (part S true)
  have e := children lo hi a S
  by_cases h : safe (put true a) S
  · have z := zeroTail (t := t) a S h
    have id : score t (put true a) S = score t a (part S false) := by
      have h0 := safeTail (c := false) a S h (by simp)
      simp only [score,if_pos h,if_pos h0,massPut]
      simp [bit]
    rw [z,mul_zero,add_zero] at e
    have f := pow_le_pow_left₀ (scoreNN lo hi _ _) e q
    rw [mul_pow] at f
    rw [id,z,zero_pow hq,mul_zero,add_zero]
    refine (add_le_add le_rfl f).trans ?_
    rw [← add_mul]
    exact mul_le_mul_of_nonneg_right hw (pow_nonneg u q)
  · have cv := (convexOn_pow (𝕜 := ℝ) q).2
      (show score t a (part S false) ∈ Set.Ici 0 from u)
      (show score t a (part S true) ∈ Set.Ici 0 from v)
      (sub_nonneg.mpr hi) lo (by ring)
    simp only [smul_eq_mul] at cv
    rw [score,if_neg h,zero_pow hq,mul_zero,zero_add]
    exact (pow_le_pow_left₀ (scoreNN lo hi _ _) e q).trans cv

def wt (w : ℝ) (a : W n) := ∏ j, if a j then w else 1
variable {w : ℝ}

lemma wtPut (a : W n) (b : Bool) :
    wt w (put b a) = (if b then w else 1) * wt w a := by
  unfold wt
  rw [Fin.prod_univ_succ]
  simp [put]

lemma wtNN (h : 0 ≤ w) (a : W n) : 0 ≤ wt w a := by
  apply prod_nonneg
  intro _ _
  split_ifs <;> linarith

lemma totalWt : (∑ a : W n, wt w a) = (1+w)^n := by
  induction n with
  | zero => simp [wt,W,Fintype.card_fun]
  | succ n ih =>
    rw [split]
    simp only [wtPut, if_true, Bool.false_eq_true, if_false, one_mul, ← mul_sum, ih]
    ring

theorem moment (lo : 0 ≤ t) (hi : t ≤ 1) (hq : q ≠ 0)
    (hp : 0 ≤ w) (hw : w+(1-t)^q ≤ 1-t) (S : Item n) :
    (∑ a, wt w a * score t a S ^ q) ≤ 1 := by
  induction n with
  | zero =>
    have single (a : W 0) : score t a S ≤ 1 := by
      unfold score
      split_ifs
      · unfold mass
        calc
          _ ≤ ∑ _x : W 0, (1:ℝ) := by
            apply sum_le_sum
            intro x _
            simp [prob]
            split_ifs <;> norm_num
          _ = _ := by simp [W,Fintype.card_fun]
      · exact zero_le_one
    calc
      _ ≤ ∑ a : W 0, wt w a * 1^q := sum_le_sum fun a _ =>
        mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (scoreNN lo hi _ _) (single a) q) (wtNN hp a)
      _ = _ := by simp [wt,W,Fintype.card_fun]
  | succ m ih =>
    rw [split, ← sum_add_distrib]
    calc
      _ ≤ ∑ a : W m, ((1-t) * (wt w a * score t a (part S false)^q) +
          t * (wt w a * score t a (part S true)^q)) := by
        apply sum_le_sum
        intro a _
        have e := mul_le_mul_of_nonneg_left (two lo hi hq hw a S) (wtNN hp a)
        simp only [wtPut,if_true,Bool.false_eq_true,if_false]
        linarith
      _ ≤ (1-t)*1+t*1 := by
        rw [sum_add_distrib,← mul_sum,← mul_sum]
        exact add_le_add (mul_le_mul_of_nonneg_left (ih _) (sub_nonneg.mpr hi))
          (mul_le_mul_of_nonneg_left (ih _) lo)
      _ = _ := by ring

lemma normalized (a : W n) : (∑ x, prob t a x) = 1 := by
  induction n with
  | zero => simp [prob,W,Fintype.card_fun]
  | succ n ih =>
    obtain ⟨⟨b,z⟩,rfl⟩ := (Fin.consEquiv (fun _ : Fin (n+1) => Bool)).surjective a
    change (∑ x, prob t (put b z) x) = 1
    rw [split]
    simp only [probPut, ← mul_sum,ih]
    cases b <;> simp [bit]

theorem cover (lo : 0 ≤ t) (hi : t ≤ 1) (a : W n) (S : Fin g → Item n)
    (good : ∀ i, safe a (S i)) (cov : ∀ x, hits a x = 0 → ∃ i, S i x = true) :
    1 ≤ ∑ i, score t a (S i) := by
  classical
  simp only [score,if_pos (good _),mass]
  rw [sum_comm, ← normalized (t := t) a]
  apply sum_le_sum
  intro x _
  have nn (i : Fin g) : 0 ≤ if S i x then prob t a x else 0 := by
    split_ifs
    · exact nonneg lo hi a x
    · exact le_rfl
  by_cases h : hits a x = 0
  · obtain ⟨i,yes⟩ := cov x h
    have e := single_le_sum (s := univ) (fun j _ => nn j) (mem_univ i)
    simpa only [yes,if_true] using e
  · simp [posDisjoint (t := t) a x h]

/-- Different labels may select overlapping sets. Only the union
    on disjoint pairs and the exclusion of singleton hits are used. -/
theorem lists (lo : 0 ≤ t) (hi : t ≤ 1) (hq : q ≠ 0)
    (hp : 0 ≤ w) (hw : w+(1-t)^q ≤ 1-t) (hg : 0 < g)
    (L : Fin g → Fin K → Item n) (choice : W n → Fin g → Fin K)
    (good : ∀ a i, safe a (L i (choice a i)))
    (cov : ∀ a x, hits a x = 0 → ∃ i, L i (choice a i) x = true) :
    (1+w)^n ≤ (g:ℝ)^q * K := by
  let c := (g:ℝ)⁻¹
  have gp : 0 < (g:ℝ) := by exact_mod_cast hg
  have cp : 0 ≤ c := inv_nonneg.mpr gp.le
  have one : (∑ _i : Fin g, c) = 1 := by simp [c, gp.ne']
  let f := fun (a : W n) i => score t a (L i (choice a i))
  have avg (a : W n) : c^q ≤ ∑ i, c * f a i ^ q := by
    have h : 1 ≤ ∑ i, f a i := cover lo hi a _ (good a) (cov a)
    have cv := (convexOn_pow (𝕜 := ℝ) q).map_sum_le (p := f a)
      (fun _ _ => cp) one (fun i _ => scoreNN lo hi a (L i (choice a i)))
    simp only [smul_eq_mul] at cv
    refine (pow_le_pow_left₀ cp ?_ q).trans cv
    rw [← mul_sum]
    simpa only [mul_one] using mul_le_mul_of_nonneg_left h cp
  have per (i : Fin g) : (∑ a, wt w a * (f a i)^q) ≤ K := by
    calc
      _ ≤ ∑ a, ∑ j : Fin K, wt w a * score t a (L i j)^q := by
        apply sum_le_sum
        intro a _
        exact single_le_sum (f := fun j => wt w a * score t a (L i j)^q)
          (fun j _ => mul_nonneg (wtNN hp _) (pow_nonneg (scoreNN lo hi _ _) _))
          (mem_univ (choice a i))
      _ ≤ ∑ _j : Fin K, (1:ℝ) := by
        rw [sum_comm]
        exact sum_le_sum fun j _ => moment lo hi hq hp hw _
      _ = _ := by simp
  have bound : (1+w)^n * c^q ≤ (K:ℝ) := by
    rw [← totalWt, sum_mul]
    calc
      _ ≤ ∑ a : W n, ∑ i, c * (wt w a * (f a i)^q) := by
        apply sum_le_sum
        intro a _
        refine (mul_le_mul_of_nonneg_left (avg a) (wtNN hp a)).trans ?_
        rw [mul_sum]
        exact le_of_eq (sum_congr rfl fun i _ => by ring)
      _ ≤ ∑ _i : Fin g, c * (K:ℝ) := by
        rw [sum_comm]
        apply sum_le_sum
        intro i _
        rw [← mul_sum]
        exact mul_le_mul_of_nonneg_left (per i) cp
      _ = _ := by rw [← sum_mul,one,one_mul]
  have b := mul_le_mul_of_nonneg_left bound (pow_nonneg gp.le q)
  rwa [← mul_assoc, mul_comm ((g:ℝ)^q), mul_assoc, ← mul_pow,
    show (g:ℝ)*c = 1 from mul_inv_cancel₀ gp.ne',one_pow,mul_one] at b

/-- No assumption on the selection rule is needed for a single item. -/
theorem heavy (lo : 0 ≤ t) (hi : t ≤ 1) (hq : q ≠ 0)
    (hp : 0 ≤ w) (hw : w+(1-t)^q ≤ 1-t)
    (S : Item n) (F : Finset (W n)) {r : ℕ} (size : ∀ a ∈ F, (univ.filter fun j => a j = true).card = r)
    {b : ℝ} (hn : 0 ≤ b) (hitsMass : ∀ a ∈ F, b ≤ score t a S) :
    (F.card : ℝ) * (w^r * b^q) ≤ 1 := by
  calc
    _ = ∑ _a ∈ F, w^r * b^q := by simp
    _ ≤ ∑ a ∈ F, wt w a * score t a S^q := by
      apply sum_le_sum
      intro a ha
      have ww : wt w a = w^r := by
        unfold wt
        rw [← prod_filter,prod_const,size a ha]
      rw [ww]
      exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hn (hitsMass a ha) q)
        (pow_nonneg hp _)
    _ ≤ ∑ a, wt w a * score t a S^q := by
      apply sum_le_sum_of_subset_of_nonneg (subset_univ F)
      intro a _ _
      exact mul_nonneg (wtNN hp _) (pow_nonneg (scoreNN lo hi a S) q)
    _ ≤ _ := moment lo hi hq hp hw _

/-- Local comparison tests for the adverse family. -/
theorem separate (z e p v : ℝ) (h : e < z)
    (small : min |p| (|p+2*z|+|v-z|) ≤ e) :
    (|p| ≤ e ∧ -z < p) ∨ (p < -z ∧ |p+2*z| ≤ e ∧ v ≤ z+e) := by
  rcases min_le_iff.mp small with a|a
  · left
    exact ⟨a, by linarith [(abs_le.mp a).1]⟩
  · right
    have b : |p+2*z| ≤ e := by linarith [abs_nonneg (v-z)]
    exact ⟨by linarith [(abs_le.mp b).2],b,by linarith [le_abs_self (v-z),abs_nonneg (p+2*z)]⟩

theorem withinPair (z e p s u : ℝ) (h : e < z) (a : p < -z) (b : s < -z)
    (small : min |p| (min |s| |u+2*z|) ≤ e) : u ≤ -2*z+e := by
  rcases min_le_iff.mp small with r|r
  · linarith [(abs_le.mp r).1]
  rcases min_le_iff.mp r with l|l
  · linarith [(abs_le.mp l).1]
  · linarith [(abs_le.mp l).2]

theorem strictGain (z e k total others price pair : ℝ)
    (h : (k+2)*e < z) (he : 0 ≤ e) (h0 : -k*e ≤ total)
    (h1 : others ≤ k*e) (h2 : price ≤ z+e) (h3 : pair ≤ -2*z+e) :
    0 < z + total ∧ price + pair + others < 0 := by
  constructor <;> linarith

#print axioms heavy
#print axioms separate
#print axioms withinPair
#print axioms strictGain
#print axioms lists
#print axioms two
#print axioms totalWt
#print axioms moment
#print axioms normalized
#print axioms cover
end
end RowMoments
