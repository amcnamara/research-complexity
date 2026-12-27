import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! A finite simultaneous-success converse. W indexes permutation words,
U the slots, rows and table positions, T tables, A supplier messages,
and R reports. The proof clears the denominators in the two draws. -/

namespace BatchError
open Finset Real
noncomputable section

def bit (P : Prop) : ℝ := by classical exact if P then 1 else 0

lemma bit_pos {P : Prop} (h : P) : bit P = 1 := by simp [bit, h]
lemma bit_neg {P : Prop} (h : ¬P) : bit P = 0 := by simp [bit, h]
lemma bit_nn (P : Prop) : 0 ≤ bit P := by unfold bit; split <;> norm_num
lemma bit_le (P : Prop) : bit P ≤ 1 := by unfold bit; split <;> norm_num

variable {W U T A R : Type*}

section Draw
variable (F : Finset W) (ok : W → T → Prop) (far : T → T → Prop)
    (r : T → R) (B : ℝ)

def flag (ok : W → T → Prop) (far : T → T → Prop) (r : T → R)
    (z : T × T) (x : W) := far z.1 z.2 ∧ r z.1 = r z.2 ∧ ok x z.1 ∧ ok x z.2

def score (F : Finset W) (ok : W → T → Prop) (far : T → T → Prop)
    (r : T → R) (z : T × T) := ∑ x ∈ F, bit (flag ok far r z x)

/-- For tables in a common report class, the intersection is either
charged to the maximal far pair or to the close-pair budget. -/
lemma overlap (z : T × T) (best : ∀ y, score F ok far r y ≤ score F ok far r z)
    (v w : T) (same : r v = r w) :
    (∑ x ∈ F, bit (ok x v) * bit (ok x w)) ≤
      score F ok far r z + F.card * bit (¬far v w) := by
  by_cases h : far v w
  · rw [bit_neg (not_not.mpr h), mul_zero, add_zero]
    refine le_trans ?_ (best (v,w))
    apply sum_le_sum
    intro x _
    by_cases a : ok x v <;> by_cases b : ok x w <;>
      simp [bit, flag, h, same, a, b]
  · rw [bit_pos h, mul_one]
    have nn : 0 ≤ score F ok far r z := sum_nonneg fun _ _ => bit_nn _
    refine le_trans ?_ (le_add_of_nonneg_left nn)
    calc
      _ ≤ ∑ _x ∈ F, (1 : ℝ) := sum_le_sum fun x _ =>
        (mul_le_of_le_one_right (bit_nn _) (bit_le _)).trans (bit_le _)
      _ = _ := by simp

variable [Fintype T]

/-- For each nonempty report class, sum the squared success counts.
The tangent inequality at p allows a single p for all classes. -/
lemma one_class (p : ℝ) (C : Finset T) (same : ∀ v ∈ C, ∀ w ∈ C, r v = r w)
    (z : T × T) (best : ∀ y, score F ok far r y ≤ score F ok far r z)
    (ball : ∀ v, ∑ w, bit (¬far v w) ≤ B) (hb : 0 ≤ B) :
    2*p * (∑ v ∈ C, ∑ x ∈ F, bit (ok x v)) ≤
      C.card * (p^2 * F.card + score F ok far r z) + F.card * B := by
  by_cases hc : C.Nonempty
  · have joint (v : T) (hv : v ∈ C) :
        (∑ w ∈ C, ∑ x ∈ F, bit (ok x v) * bit (ok x w)) ≤
        C.card * score F ok far r z + F.card * B := by
      have h := sum_le_sum (s := C) fun w hw =>
        overlap F ok far r z best v w (same v hv w hw)
      rw [sum_add_distrib, sum_const, nsmul_eq_mul, ← mul_sum] at h
      exact h.trans (add_le_add le_rfl (mul_le_mul_of_nonneg_left
        ((sum_le_univ_sum_of_nonneg fun _ => bit_nn _).trans (ball v))
        (Nat.cast_nonneg _)))
    have up := sum_le_sum (s := C) joint
    rw [sum_const, nsmul_eq_mul] at up
    have eq :
        (∑ v ∈ C, ∑ w ∈ C, ∑ x ∈ F, bit (ok x v) * bit (ok x w)) =
        ∑ x ∈ F, (∑ v ∈ C, bit (ok x v))^2 := by
      simp_rw [sq, sum_mul, mul_sum]
      rw [sum_comm (s := F)]
      exact sum_congr rfl fun _ _ => sum_comm
    rw [eq] at up
    have lo := sum_le_sum (s := F) fun x _ =>
      sq_nonneg ((∑ v ∈ C, bit (ok x v)) - C.card * p)
    simp only [sub_sq, sum_add_distrib, sum_sub_distrib, ← sum_mul, ← mul_sum,
      sum_const, nsmul_eq_mul] at lo
    have pos : 0 < (C.card : ℝ) := by exact_mod_cast card_pos.mpr hc
    rw [sum_comm]
    apply le_of_mul_le_mul_left _ pos
    linarith only [lo, up]
  · rw [not_nonempty_iff_eq_empty.mp hc]
    simpa using (mul_nonneg (Nat.cast_nonneg (α := ℝ) F.card) hb)

lemma sum_count {I J : Type*} [Fintype I] [Fintype J] [DecidableEq J] (g : I → J) :
    (∑ j, ((univ.filter fun i => g i = j).card : ℝ)) = Fintype.card I := by
  simpa using sum_fiberwise (univ : Finset I) g (fun _ => (1 : ℝ))

/-- One witness pair for the whole supplier cell at this slot. When
no eligible pair exists all flags are false and the bound still holds. -/
theorem far_pair [Nonempty T] [Fintype R] (p : ℝ)
    (ball : ∀ v, ∑ w, bit (¬far v w) ≤ B) (hb : 0 ≤ B) :
    ∃ z, (∑ x ∈ F, (2*p * (∑ v, bit (ok x v)) -
      (Fintype.card T * p^2 + Fintype.card R * B))) ≤
      Fintype.card T * (∑ x ∈ F, bit (flag ok far r z x)) := by
  classical
  obtain ⟨z, _, best⟩ := exists_max_image univ (score F ok far r) univ_nonempty
  have part (c : R) := one_class F ok far r B p
    (univ.filter fun v => r v = c)
    (fun _ hv _ hw => (mem_filter.mp hv).2.trans (mem_filter.mp hw).2.symm)
    z (fun y => best y (mem_univ y)) ball hb
  have h := sum_le_sum (s := univ) fun c _ => part c
  rw [← mul_sum, sum_fiberwise univ r (fun v => ∑ x ∈ F, bit (ok x v)),
    sum_add_distrib, ← sum_mul, sum_count r, sum_const,
    card_univ, nsmul_eq_mul] at h
  refine ⟨z, ?_⟩
  rw [sum_sub_distrib, ← mul_sum, sum_comm, sum_const, nsmul_eq_mul]
  unfold score at h
  linarith only [h]

end Draw

section Select
variable [Fintype W] [Fintype U] [Fintype T] [Nonempty T] [Fintype A] [Fintype R]
    (a : W → A) (ok : W → U → T → Prop) (far : T → T → Prop) (r : A → U → T → R)

def active (z : A → U → T × T) (x : W) : Finset U := by
  classical
  exact univ.filter fun j =>
    flag (fun w => ok w j) far (r (a x) j) (z (a x) j) x

/-- Summing the one-cell estimate with the same tangent p throughout gives (5). -/
theorem select_pairs (B p : ℝ) (hb : 0 ≤ B)
    (ball : ∀ v, ∑ w, bit (¬far v w) ≤ B)
    (avg : (∑ j, ∑ x, ∑ v, bit (ok x j v)) =
      (Fintype.card U : ℝ) * Fintype.card W * Fintype.card T * p) :
    ∃ z, (Fintype.card U : ℝ) * Fintype.card W *
      (Fintype.card T * p^2 - Fintype.card R * B) ≤
      Fintype.card T * (∑ x, ((active a ok far r z x).card : ℝ)) := by
  classical
  have ex (b : A) (j : U) := far_pair (univ.filter fun x => a x = b)
    (fun x => ok x j) far (r b j) B p ball hb
  let z := fun b j => Classical.choose (ex b j)
  let val := fun x j =>
    bit (flag (fun w => ok w j) far (r (a x) j) (z (a x) j) x)
  have slot (j : U) :
      (∑ x, (2*p * (∑ v, bit (ok x j v)) -
         (Fintype.card T * p^2 + Fintype.card R * B))) ≤
        Fintype.card T * ∑ x, val x j := by
    rw [← sum_fiberwise univ a, ← sum_fiberwise univ a (fun x => val x j), mul_sum]
    apply sum_le_sum
    intro b _
    apply (Classical.choose_spec (ex b j)).trans
    apply le_of_eq
    congr 1
    apply sum_congr rfl
    intro x hx
    simp only [val, (mem_filter.mp hx).2, z]
  have bound := sum_le_sum (s := univ) fun j _ => slot j
  simp only [sum_sub_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul] at bound
  rw [avg, sum_comm (f := fun j x => val x j)] at bound
  have cnt (x : W) : (∑ j, val x j) = ((active a ok far r z x).card : ℝ) := by
    simp only [val, bit, sum_boole, active]
  simp_rw [cnt] at bound
  exact ⟨z, by linarith only [bound]⟩

end Select

section Cell
variable [DecidableEq U]

def support (pos : W → U → U) (F : Finset W) (i : U) :=
  F.image fun x => pos x i

lemma occupied (pos : W → U → U) {F : Finset W} (hf : F.Nonempty) (i : U) :
    (support pos F i).Nonempty := hf.image _

variable [Fintype U] [Nonempty U]

/-- pos x i is the inverse row of i. Distinct words give distinct tuples. -/
theorem volume (pos : W → U → U) (inj : Function.Injective pos)
    (F : Finset W) (hf : F.Nonempty) :
    (∑ i, log ((Fintype.card U : ℝ) / (support pos F i).card)) ≤
      log ((Fintype.card U : ℝ) ^ Fintype.card U / F.card) := by
  have hs : 0 < (Fintype.card U : ℝ) := by exact_mod_cast Fintype.card_pos
  have hp : 0 < (F.card : ℝ) := by exact_mod_cast card_pos.mpr hf
  have ha (i : U) : 0 < ((support pos F i).card : ℝ) := by
    exact_mod_cast card_pos.mpr (occupied pos hf i)
  have count : F.card ≤ ∏ i, (support pos F i).card := by
    rw [← Fintype.card_piFinset (support pos F)]
    apply card_le_card_of_injOn pos _ inj.injOn
    exact fun x hx => Fintype.mem_piFinset.mpr fun _ => mem_image_of_mem _ hx
  have count' : (F.card : ℝ) ≤ ∏ i, ((support pos F i).card : ℝ) := by
    exact_mod_cast count
  have bound := log_le_log hp count'
  rw [log_prod _ _ (fun i _ => (ha i).ne')] at bound
  simp_rw [fun i => log_div hs.ne' (ha i).ne']
  rw [log_div (pow_pos hs _).ne' hp.ne', log_pow, sum_sub_distrib, sum_const,
    card_univ, nsmul_eq_mul]
  exact sub_le_sub_left bound _

def sparse (S : U → Finset U) (u v : ℝ) :=
  ∀ D : Finset U, D.Nonempty →
    (∑ j, bit (Disjoint (S j) D)) ≤
      Fintype.card U * (u + v * log ((Fintype.card U : ℝ) / D.card))

/-- The missed-incidence bound for one nonempty refined cell. -/
theorem flag_cost (pos : W → U → U) (inj : Function.Injective pos)
    (S : U → Finset U) (u v L : ℝ) (hv : 0 ≤ v) (miss : sparse S u v)
    (F : Finset W) (hf : F.Nonempty) (G : Finset U)
    (avoid : ∀ j ∈ G, ∃ D : Finset U, L ≤ D.card ∧
      ∀ x ∈ F, ∀ i ∈ D, pos x i ∉ S j) :
    L * G.card ≤ (Fintype.card U : ℝ)^2 * u + Fintype.card U * v *
      log ((Fintype.card U : ℝ)^Fintype.card U / F.card) := by
  have per (j : U) (hj : j ∈ G) :
      L ≤ ∑ i, bit (Disjoint (S j) (support pos F i)) := by
    obtain ⟨D, hd, h⟩ := avoid j hj
    have each (i : U) (hi : i ∈ D) : Disjoint (S j) (support pos F i) := by
      rw [disjoint_left]
      intro w hw hi'
      obtain ⟨x,hx,rfl⟩ := mem_image.mp hi'
      exact h x hx i hi hw
    calc
      _ ≤ (D.card : ℝ) := hd
      _ = ∑ _i ∈ D, (1 : ℝ) := by simp
      _ = ∑ i ∈ D, bit (Disjoint (S j) (support pos F i)) :=
        sum_congr rfl fun i hi => (bit_pos (each i hi)).symm
      _ ≤ _ := sum_le_univ_sum_of_nonneg fun _ => bit_nn _
  have upper := sum_le_sum (s := univ) fun i _ => miss _ (occupied pos hf i)
  rw [← mul_sum, sum_add_distrib, sum_const, card_univ, nsmul_eq_mul, ← mul_sum] at upper
  have lo := (sum_le_sum per).trans (sum_le_univ_sum_of_nonneg
    (fun j => sum_nonneg fun _ _ => bit_nn _))
  rw [sum_const, nsmul_eq_mul, sum_comm] at lo
  have mult := mul_le_mul_of_nonneg_left (volume pos inj F hf)
    (mul_nonneg (Nat.cast_nonneg (α := ℝ) (Fintype.card U)) hv)
  linarith only [lo, upper, mult]

end Cell

section Average
variable [Fintype W] [Nonempty W]

/-- Count all labels including empty fibers. This proves the first
inequality of (7) with the size of the full label space in place of K. -/
theorem mean_loss {K : Type*} [Fintype K] [Nonempty K] [DecidableEq K]
    (g : W → K) (M : ℝ) (hm : 0 < M) :
    (∑ y, ((univ.filter fun x => g x = y).card : ℝ) *
      log (M / (univ.filter fun x => g x = y).card)) ≤
      Fintype.card W * log (M / ((Fintype.card W : ℝ) / Fintype.card K)) := by
  let t := (Fintype.card W : ℝ) / Fintype.card K
  have wk : 0 < (Fintype.card K : ℝ) := by exact_mod_cast Fintype.card_pos
  have ww : 0 < (Fintype.card W : ℝ) := by exact_mod_cast Fintype.card_pos
  have ht : 0 < t := div_pos ww wk
  have one (c : ℝ) (hc : 0 ≤ c) : c * log (M/c) ≤ c * log (M/t) + t - c := by
    rcases hc.eq_or_lt with h|h
    · subst c
      simpa using ht.le
    have up := mul_le_mul_of_nonneg_right (log_le_sub_one_of_pos (div_pos ht h)) hc
    rw [sub_mul, div_mul_cancel₀ _ h.ne', log_div ht.ne' h.ne'] at up
    rw [log_div hm.ne' h.ne', log_div hm.ne' ht.ne']
    linarith only [up]
  have bound := sum_le_sum (s := univ) fun y _ =>
    one _ (Nat.cast_nonneg (univ.filter fun x => g x = y).card)
  rw [sum_sub_distrib, sum_add_distrib, ← sum_mul, sum_count g, sum_const,
    card_univ, nsmul_eq_mul, mul_comm _ t, div_mul_cancel₀ _ wk.ne'] at bound
  simpa [t] using bound

variable [Fintype U] [Nonempty U] [DecidableEq U] [Fintype A] [Nonempty A]

omit [Nonempty W] [DecidableEq U] [Nonempty A] in
/-- One bit per slot suffices for the flags. The exponential series
gives h^h / h! ≤ exp h without Stirling's formula. -/
lemma label_loss (words : Fintype.card W = (Fintype.card U).factorial)
    (budget : Fintype.card A = 2 ^ Fintype.card U) :
    log ((Fintype.card U : ℝ) ^ Fintype.card U /
      ((Fintype.card W : ℝ) / Fintype.card (A × Finset U))) ≤
      Fintype.card U * (1 + 2 * log 2) := by
  let h := Fintype.card U
  have hp : 0 < (h : ℝ) := by exact_mod_cast Fintype.card_pos
  have hfac : 0 < (h.factorial : ℝ) := by exact_mod_cast h.factorial_pos
  have hvol := log_le_log (div_pos (pow_pos hp h) hfac) (pow_div_factorial_le_exp _ hp.le h)
  rw [log_exp, log_div (pow_pos hp _).ne' hfac.ne'] at hvol
  rw [words, Fintype.card_prod, Fintype.card_finset, budget, Nat.cast_mul,
    Nat.cast_pow, Nat.cast_ofNat]
  change log ((h : ℝ)^h / (h.factorial / ((2 : ℝ)^h * 2^h))) ≤ h * (1 + 2 * log 2)
  have ht : 0 < (2 : ℝ)^h := by positivity
  rw [log_div (pow_pos hp h).ne' (div_pos hfac (mul_pos ht ht)).ne',
    log_div hfac.ne' (mul_pos ht ht).ne', log_mul ht.ne' ht.ne', log_pow 2]
  linarith only [hvol]

/-- Average (6) and use (7) across all permutation cells, weighted
by their sizes. A slot has the same forbidden indices for the entire
set of flagged words with the same supplier message. -/
theorem label_bound (pos : W → U → U) (inj : Function.Injective pos)
    (words : Fintype.card W = (Fintype.card U).factorial)
    (budget : Fintype.card A = 2 ^ Fintype.card U)
    (S : U → Finset U) (u v L : ℝ) (hv : 0 ≤ v) (miss : sparse S u v)
    (a : W → A) (G : W → Finset U)
    (avoid : ∀ w j, j ∈ G w → ∃ D : Finset U, L ≤ D.card ∧
      ∀ x, a x = a w → j ∈ G x → ∀ i ∈ D, pos x i ∉ S j) :
    L * (∑ x, ((G x).card : ℝ)) ≤
      Fintype.card W * (Fintype.card U : ℝ)^2 * (u + v * (1 + 2 * log 2)) := by
  classical
  let g := fun x => (a x, G x)
  let h := Fintype.card U
  let F := fun y => univ.filter fun x => g x = y
  have hp : 0 < (h : ℝ) := by exact_mod_cast Fintype.card_pos
  have per (y : A × Finset U) :
      (∑ x ∈ F y, L * (G x).card) ≤
        (F y).card * ((h : ℝ)^2 * u) +
        h * v * ((F y).card * log ((h : ℝ)^h / (F y).card)) := by
    by_cases hf : (F y).Nonempty
    · obtain ⟨w, hw⟩ := id hf
      have eq (x : W) (hx : x ∈ F y) : a x = a w ∧ G x = G w :=
        Prod.mk.inj ((mem_filter.mp hx).2.trans (mem_filter.mp hw).2.symm)
      have bound := flag_cost pos inj S u v L hv miss (F y) hf (G w) (by
        intro j hj
        obtain ⟨D, hd, hx⟩ := avoid w j hj
        exact ⟨D, hd, fun x hxy => hx x (eq x hxy).1 (by rw [(eq x hxy).2]; exact hj)⟩)
      calc
        _ = ∑ _x ∈ F y, L * (G w).card := sum_congr rfl fun x hx => by rw [(eq x hx).2]
        _ = (F y).card * (L * (G w).card) := by rw [sum_const, nsmul_eq_mul]
        _ ≤ _ := by
          have mult := mul_le_mul_of_nonneg_left bound (Nat.cast_nonneg (F y).card)
          unfold h
          linarith only [mult]
    · simp [not_nonempty_iff_eq_empty.mp hf]
  have total := sum_le_sum (s := univ) fun y _ => per y
  unfold F at total
  rw [sum_fiberwise univ g (fun x => L * (G x).card), ← mul_sum,
    sum_add_distrib, ← sum_mul, sum_count g, ← mul_sum] at total
  have loss := (mean_loss g _ (pow_pos hp h)).trans
    (mul_le_mul_of_nonneg_left (label_loss words budget) (Nat.cast_nonneg _))
  have mult := mul_le_mul_of_nonneg_left loss (mul_nonneg hp.le hv)
  unfold h at total mult
  linarith only [total, mult]

end Average

section Protocol
variable [Fintype W] [Nonempty W] [Fintype U] [Nonempty U] [DecidableEq U]
    [Fintype T] [Nonempty T] [Fintype A] [Nonempty A] [Fintype R]

def different (table : T → U → Bool) (t t' : T) : Finset U :=
  univ.filter fun i => table t i ≠ table t' i

/-- Equation (3) at one fixed tape. The table ball bound is a
premise. Even a reader allowed the entire word x and the queried
table index i must return the same answer for equal reports. -/
theorem converse (pos : W → U → U) (inj : Function.Injective pos)
    (words : Fintype.card W = (Fintype.card U).factorial)
    (budget : Fintype.card A = 2 ^ Fintype.card U)
    (S : U → Finset U) (u v L B p : ℝ)
    (hv : 0 ≤ v) (miss : sparse S u v) (hl : 0 < L) (hb : 0 ≤ B)
    (table : T → U → Bool)
    (ball : ∀ t, ∑ t', bit (¬ L ≤ ((different table t t').card : ℝ)) ≤ B)
    (a : W → A) (r : A → U → T → R) (read : W → U → R → U → Bool)
    (ok : W → U → T → Prop)
    (correct : ∀ x j t, ok x j t → ∀ i, pos x i ∈ S j →
      read x j (r (a x) j t) i = table t i)
    (avg : (∑ j, ∑ x, ∑ t, bit (ok x j t)) =
      (Fintype.card U : ℝ) * Fintype.card W * Fintype.card T * p) :
    p^2 ≤ Fintype.card R * B / Fintype.card T +
      Fintype.card U * (u + v * (1 + 2 * log 2)) / L := by
  classical
  let far := fun t t' => L ≤ ((different table t t').card : ℝ)
  obtain ⟨z, lower⟩ := select_pairs a ok far r B p hb ball avg
  let G := active a ok far r z
  have avoid (w : W) (j : U) (hw : j ∈ G w) :
      ∃ D : Finset U, L ≤ D.card ∧
        ∀ x, a x = a w → j ∈ G x → ∀ i ∈ D, pos x i ∉ S j := by
    have fw := (mem_filter.mp hw).2
    refine ⟨different table (z (a w) j).1 (z (a w) j).2, fw.1, ?_⟩
    intro x he hx i hi hit
    obtain ⟨_, same, hv₁, hv₂⟩ := (mem_filter.mp hx).2
    rw [← he] at hi
    have h₁ := correct x j _ hv₁ i hit
    have h₂ := correct x j _ hv₂ i hit
    rw [same] at h₁
    exact (mem_filter.mp hi).2 (h₁.symm.trans h₂)
  have upper := label_bound pos inj words budget S u v L hv miss a G avoid
  have hp : 0 < (Fintype.card U : ℝ) := by exact_mod_cast Fintype.card_pos
  have wp : 0 < (Fintype.card W : ℝ) := by exact_mod_cast Fintype.card_pos
  have tp : 0 < (Fintype.card T : ℝ) := by exact_mod_cast Fintype.card_pos
  have lo := mul_le_mul_of_nonneg_left lower hl.le
  have up := mul_le_mul_of_nonneg_left upper tp.le
  unfold G at up
  rw [div_add_div _ _ tp.ne' hl.ne', le_div_iff₀ (mul_pos tp hl)]
  apply le_of_mul_le_mul_left _ (mul_pos hp wp)
  linarith only [lo, up]

end Protocol
end

#print axioms one_class
#print axioms far_pair
#print axioms select_pairs
#print axioms volume
#print axioms flag_cost
#print axioms mean_loss
#print axioms label_loss
#print axioms label_bound
#print axioms converse

end BatchError
