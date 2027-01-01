import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace ForcedReadings

open Finset

variable {I X : Type*} [DecidableEq I]

/-- Evaluating a simultaneous coefficient array on dual data reads off
each forced vector. This also covers redundant lists and cancellation. -/
theorem necessary {D K R : Type*} [Semiring R] (Bank : I → D → R) (A : Finset I)
    (i : I) (v : D) (dual : ∀ j ∈ A, Bank j v = if j = i then 1 else 0)
    (S : Finset I) (sub : S ⊆ A) (w : I → K → R) (resp : D → K → R)
    (exact : ∀ y k, resp y k = ∑ j ∈ S, w j k * Bank j y)
    (hit : ∃ k, resp v k ≠ 0) : i ∈ S := by
  by_contra miss
  obtain ⟨k, nz⟩ := hit
  apply nz
  rw [exact]
  refine sum_eq_zero fun j hj => ?_
  have ne : j ≠ i := by rintro rfl; exact miss hj
  rw [dual _ (sub hj), if_neg ne, mul_zero]

/-- All lists are fixed for this comparison. Retain only words that
do not use the deleted index. -/
def keep (S : X → Finset I) (W : Finset X) (i : I) : Finset X :=
  W.filter fun x => i ∉ S x

/-- Even after conditioning on earlier deletions the cheapest optional
index loses at most the current average number of incidences per index. -/
theorem choose (S : X → Finset I) (W : Finset X) (O : Finset I)
    (t : ℕ) (pos : 0 < O.card) (cap : ∀ x ∈ W, (S x).card ≤ t) :
    ∃ i ∈ O, (W.card : ℚ) * (1 - (t : ℚ) / O.card) ≤ (keep S W i).card := by
  have h : ∑ i ∈ O, (W.filter (fun x => i ∈ S x)).card ≤ W.card * t := by
    simp_rw [card_filter]
    rw [sum_comm]
    calc
      _ ≤ ∑ _x ∈ W, t := by
        apply sum_le_sum
        intro x hx
        rw [← card_filter]
        exact (card_le_card (show O.filter (fun i => i ∈ S x) ⊆ S x from
          fun _ hi => (mem_filter.mp hi).2)).trans (cap x hx)
      _ = W.card * t := by simp
  obtain ⟨i, hi, hle⟩ : ∃ i ∈ O,
      (W.filter (fun x => i ∈ S x)).card * O.card ≤ W.card * t := by
    by_contra! bad
    have badsum := sum_lt_sum_of_nonempty (card_pos.mp pos) bad
    rw [← sum_mul, sum_const] at badsum
    simp only [nsmul_eq_mul, Nat.cast_id] at badsum
    rw [mul_assoc, mul_comm O.card, ← sum_mul] at badsum
    exact (not_lt_of_ge (Nat.mul_le_mul_right _ h)) badsum
  refine ⟨i, hi, ?_⟩
  have eq := filter_card_add_filter_neg_card_eq_card (s := W) (fun x => i ∈ S x)
  have diff : (W.card : ℚ) ≤ (W.filter (fun x => i ∈ S x)).card + (keep S W i).card := by
    unfold keep
    exact_mod_cast eq.ge
  have hp : 0 < (O.card : ℚ) := by exact_mod_cast pos
  have hb : ((W.filter (fun x => i ∈ S x)).card : ℚ) * O.card ≤ W.card * (t : ℚ) :=
    by exact_mod_cast hle
  rw [mul_sub, mul_one, ← mul_div_assoc]
  linarith [(le_div_iff₀ hp).mpr hb]

noncomputable def loss (q t : ℕ) : ℕ → ℚ
  | 0 => 1
  | n+1 => (1 - (t : ℚ) / (q+n+1 : ℕ)) * loss q t n

theorem interval (q t : ℕ) (ht : t ≤ q) (r : ℕ) :
    0 ≤ loss q t r ∧ loss q t r ≤ 1 := by
  induction r with
  | zero => simp [loss]
  | succ n ih =>
    have pos : 0 < ((q+n+1 : ℕ) : ℚ) := by positivity
    have tn : (t : ℚ) ≤ ((q+n+1 : ℕ) : ℚ) := by exact_mod_cast (show t ≤ q+n+1 by omega)
    have a := (div_le_one₀ pos).mpr tn
    have b := div_nonneg (show (0 : ℚ) ≤ t by positivity) pos.le
    rw [loss]
    exact ⟨mul_nonneg (sub_nonneg.mpr a) ih.1,
      (mul_le_of_le_one_left ih.1 (sub_le_self _ b)).trans ih.2⟩

/-- 'valid' will mean that the surviving measurements span all data
functionals. We only need the lower bound on cardinality of a valid bank. -/
def optional (valid : Finset I → Prop) [DecidablePred valid] (A : Finset I) :=
  A.filter fun i => valid (A.erase i)

theorem concentrate (valid : Finset I → Prop) [DecidablePred valid]
    (S : X → Finset I) (d q t : ℕ) (ht : t ≤ q)
    (dim : ∀ B, valid B → d ≤ B.card)
    (r : ℕ) (A : Finset I) (W : Finset X)
    (ok : valid A) (size : A.card = d + r)
    (fits : ∀ x ∈ W, S x ⊆ A) (cap : ∀ x ∈ W, (S x).card ≤ t) :
    ∃ B ⊆ A, valid B ∧ (optional valid B).card + d ≤ B.card + q ∧
      ∃ U ⊆ W, (W.card : ℚ) * loss q t r ≤ (U.card : ℚ) ∧ ∀ x ∈ U, S x ⊆ B := by
  induction r generalizing A W with
  | zero =>
    have empty : optional valid A = ∅ := by
      apply eq_empty_of_forall_not_mem
      intro i hi
      obtain ⟨hiA, good⟩ := mem_filter.mp hi
      have e := card_erase_add_one hiA
      have g := dim _ good
      omega
    refine ⟨A, Subset.rfl, ok, ?_, W, Subset.rfl, ?_, fits⟩
    · rw [empty, card_empty]
      omega
    · simp [loss]
  | succ n ih =>
    by_cases few : (optional valid A).card + d ≤ A.card + q
    · refine ⟨A, Subset.rfl, ok, few, W, Subset.rfl, ?_, fits⟩
      exact mul_le_of_le_one_right (by positivity) (interval q t ht _).2
    have large : q+n+1 ≤ (optional valid A).card := by omega
    obtain ⟨i, hi, retained⟩ := choose S W (optional valid A) t (by omega) cap
    obtain ⟨hiA, good⟩ := mem_filter.mp hi
    have e := card_erase_add_one hiA
    have inside : ∀ x ∈ keep S W i, S x ⊆ A.erase i := by
      intro x hx j hj
      obtain ⟨hxW, no⟩ := mem_filter.mp hx
      exact mem_erase.mpr ⟨fun eq => no (eq ▸ hj), fits x hxW hj⟩
    obtain ⟨B, sub, okB, bound, U, subU, mass, agree⟩ :=
      ih (A.erase i) (keep S W i) good (by omega) inside
        (fun x hx => cap x (mem_filter.mp hx).1)
    refine ⟨B, sub.trans (erase_subset i A), okB, bound, U,
      subU.trans (filter_subset _ _), ?_, agree⟩
    have price : (t : ℚ) / (optional valid A).card ≤ (t : ℚ) / (q+n+1 : ℕ) :=
      div_le_div_of_nonneg_left (by positivity) (by positivity) (by exact_mod_cast large)
    rw [loss, ← mul_assoc]
    exact (mul_le_mul_of_nonneg_right
      ((mul_le_mul_of_nonneg_left (sub_le_sub_left price 1) (by positivity :
        (0 : ℚ) ≤ W.card)).trans retained) (interval q t ht n).1).trans mass

/-- Bernoulli's inequality gives the loss of one deletion in a form
that telescopes even for large excess. Here m is q plus excess minus one. -/
theorem ratio (m : ℚ) (t : ℕ) (hm : 0 < m) (small : 2 * (t : ℚ) ≤ m) :
    m ^ (2*t) ≤ (1 - (t : ℚ) / (m+1)) * (m+1) ^ (2*t) := by
  have hm1 : 0 < m + 1 := by linarith
  have monotone : 0 ≤ 1 - (t : ℚ) / (m+1) :=
    sub_nonneg.mpr ((div_le_one₀ hm1).mpr (by linarith))
  have growth : 1 + ((2*t : ℕ) : ℚ) * (1/m) ≤ ((m+1)/m) ^ (2*t) := by
    rw [add_div, div_self hm.ne']
    exact one_add_mul_le_pow (by linarith [one_div_pos.mpr hm]) _
  have enough : 1 ≤ (1 - (t : ℚ)/(m+1)) * (1 + ((2*t : ℕ) : ℚ) * (1/m)) := by
    push_cast
    field_simp
    rw [le_div_iff₀ (mul_pos hm1 hm)]
    nlinarith [mul_nonneg (show (0 : ℚ) ≤ t by positivity)
      (show 0 ≤ m+2-2*(t : ℚ) by linarith)]
  have h := enough.trans (mul_le_mul_of_nonneg_left growth monotone)
  rw [div_pow, ← mul_div_assoc, le_div_iff₀ (pow_pos hm _), one_mul] at h
  exact h

theorem product_bound (q t : ℕ) (hq : 0 < q) (ht : 2*t ≤ q) (r : ℕ) :
    (q : ℚ) ^ (2*t) ≤ loss q t r * ((q+r : ℕ) : ℚ) ^ (2*t) := by
  induction r with
  | zero => simp [loss]
  | succ r ih =>
    have h := ratio ((q+r : ℕ) : ℚ) t (by positivity)
      (by exact_mod_cast (show 2*t ≤ q+r by omega))
    have bound := ih.trans (mul_le_mul_of_nonneg_left h (interval q t (by omega) r).1)
    rw [loss, Nat.add_succ, Nat.cast_succ, mul_comm _ (loss q t r), mul_assoc]
    simpa only [Nat.cast_add, Nat.cast_succ, Nat.cast_one, add_assoc] using bound

/-- q ≤ d/2, t ≤ d/24. Compare the negative log masses after the
moment bound and the greedy product bound have both been applied. -/
theorem scale (d q t s a b c retry : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hq : 2*q ≤ d) (ht : 24*t ≤ d) (hs : t ≤ 2*s)
    (upper : (d-q)*a/3 - t*a ≤ retry)
    (lower : retry ≤ c + 2*t*b)
    (large : 16*c ≤ d*a) :
    d*a ≤ 64*s*b := by
  linarith only [upper, lower, large, mul_le_mul_of_nonneg_right hq ha,
    mul_le_mul_of_nonneg_right ht ha, mul_le_mul_of_nonneg_right hs hb]

#print axioms necessary
#print axioms ratio
#print axioms product_bound
#print axioms scale
#print axioms choose
#print axioms interval
#print axioms concentrate

end ForcedReadings
