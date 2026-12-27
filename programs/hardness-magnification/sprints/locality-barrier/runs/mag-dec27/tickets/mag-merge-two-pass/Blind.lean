import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace BlindPairs
open Finset
variable {V X : Type} [Fintype V] [DecidableEq V] [Fintype X]

/- A red part is represented by the simple graph of its blind test pairs on
   first parts. Sample the first parts independently. -/
def chosen (w : V → Bool) : Finset V := univ.filter fun i => w i = true

def weight (p : ℝ) (w : V → Bool) : ℝ :=
  ∏ i, if w i then p else 1-p

def hit (a H : Finset V) : ℝ := if a ⊆ H then 1 else 0

lemma mass (p : ℝ) (a : Finset V) :
    ∑ w, weight p w * hit a (chosen w) = p ^ a.card := by
  let f (i : V) (b : Bool) : ℝ := if b then p else if i ∈ a then 0 else 1-p
  calc
    _ = ∑ w : V → Bool, ∏ i, f i (w i) := by
      refine sum_congr rfl fun w _ => ?_
      by_cases h : a ⊆ chosen w
      · simp only [hit, if_pos h, mul_one, weight]
        refine prod_congr rfl fun i _ => ?_
        by_cases hi : i ∈ a
        · have hwi : w i = true := (mem_filter.mp (h hi)).2
          simp [f, hwi]
        · simp [f, hi]
      · obtain ⟨i, hi, hw⟩ := not_subset.mp h
        simp only [hit, if_neg h, mul_zero]
        symm
        apply prod_eq_zero (mem_univ i)
        simp [chosen] at hw
        simp [f, hi, hw]
    _ = ∏ i, ∑ b, f i b := (Fintype.prod_sum f).symm
    _ = ∏ i : V, if i ∈ a then p else 1 := by
      refine prod_congr rfl fun i _ => ?_
      by_cases h : i ∈ a <;> simp [Fintype.sum_bool, f, h]
    _ = _ := by
      rw [← prod_filter (fun i => i ∈ a) (fun _ => p)]
      simp

lemma massChosen (p : ℝ) :
    (∑ w : V → Bool, weight p w * ((chosen w).card : ℝ)) =
      (Fintype.card V : ℝ) * p := by
  calc
    _ = ∑ w : V → Bool, ∑ i, weight p w * hit {i} (chosen w) := by
      refine sum_congr rfl fun w _ => ?_
      rw [← mul_sum]
      simp [hit, sum_boole]
    _ = _ := by rw [sum_comm]; simp [mass]

def count (E : Finset (Finset V)) (H : Finset V) : ℝ :=
  ∑ a ∈ E, hit a H

def active (E : Finset (Finset V)) (H : Finset V) : ℝ :=
  if ∃ a ∈ E, a ⊆ H then 1 else 0

omit [Fintype V] in
lemma productHit (a b H : Finset V) :
    hit a H * hit b H = hit (a ∪ b) H := by
  by_cases ha : a ⊆ H <;> by_cases hb : b ⊆ H <;>
    simp [hit, union_subset_iff, ha, hb]

omit [Fintype V] in
lemma costRow {p : ℝ} (hp : 0 < p) (hp1 : p ≤ 1) (E : Finset (Finset V))
    (pairs : ∀ a ∈ E, a.card = 2)
    (size : (E.card : ℝ) * p^2 ≤ 1)
    (a : Finset V) (ha : a ∈ E)
    (neighbors : ((E.filter (fun b => (a ∪ b).card = 3)).card : ℝ) * p ≤ 2) :
    ∑ b ∈ E, p ^ (a ∪ b).card ≤ 4 * p^2 := by
  calc
    _ ≤ ∑ b ∈ E, (((if b = a then 1 else 0 : ℝ) * p^2) +
         (if (a ∪ b).card = 3 then 1 else 0 : ℝ) * p^3 + p^4) := by
      refine sum_le_sum fun b hb => ?_
      by_cases he : b = a
      · subst b
        simp [pairs a ha]
        positivity
      have large : 3 ≤ (a ∪ b).card := by
        by_contra h
        have sizeA := pairs a ha
        have sizeB := pairs b hb
        exact he ((eq_of_subset_of_card_le subset_union_right (by omega)).trans
          (eq_of_subset_of_card_le subset_union_left (by omega)).symm)
      by_cases h : (a ∪ b).card = 3
      · simp [h, he]
        positivity
      · simp only [if_neg h, if_neg he, zero_mul, zero_add]
        exact pow_le_pow_of_le_one hp.le hp1 (by omega)
    _ = p^2 + ((E.filter fun b => (a ∪ b).card = 3).card : ℝ) * p^3 +
        (E.card : ℝ) * p^4 := by
      rw [sum_add_distrib, sum_add_distrib, ← sum_mul, ← sum_mul,
        sum_ite_eq', if_pos ha, sum_boole, sum_const, nsmul_eq_mul, one_mul]
    _ ≤ _ := by
      nlinarith [mul_le_mul_of_nonneg_right neighbors (sq_nonneg p),
        mul_le_mul_of_nonneg_right size (sq_nonneg p)]


lemma firstMoment (p : ℝ) (E : Finset (Finset V)) (pairs : ∀ a ∈ E, a.card = 2) :
    ∑ w, weight p w * count E (chosen w) = (E.card : ℝ) * p^2 := by
  simp only [count, mul_sum]
  rw [sum_comm]
  simp only [mass]
  calc
    _ = ∑ _ ∈ E, p^2 := sum_congr rfl fun a ha => by rw [pairs a ha]
    _ = _ := by rw [sum_const, nsmul_eq_mul]

lemma secondMoment {p : ℝ} (hp : 0 < p) (hp1 : p ≤ 1) (E : Finset (Finset V))
    (pairs : ∀ a ∈ E, a.card = 2)
    (size : (E.card : ℝ) * p^2 ≤ 1)
    (neighbors : ∀ a ∈ E, ((E.filter (fun b => (a ∪ b).card = 3)).card : ℝ) * p ≤ 2) :
    ∑ w, weight p w * (count E (chosen w))^2 ≤ 4 * ((E.card : ℝ) * p^2) := by
  calc
    _ = ∑ w : V → Bool, ∑ a ∈ E, ∑ b ∈ E, weight p w * hit (a ∪ b) (chosen w) := by
      refine sum_congr rfl fun w _ => ?_
      rw [count, sq, sum_mul_sum]
      simp only [productHit, mul_sum]
    _ = ∑ a ∈ E, ∑ b ∈ E, p^(a ∪ b).card := by
      rw [sum_comm]
      refine sum_congr rfl fun a _ => ?_
      rw [sum_comm]
      simp only [mass]
    _ ≤ ∑ _ ∈ E, 4 * p^2 :=
      sum_le_sum fun a ha => costRow hp hp1 E pairs size a ha (neighbors a ha)
    _ = _ := by rw [sum_const, nsmul_eq_mul]; ring

omit [DecidableEq V] in
lemma wpos {p : ℝ} (hp : 0 < p) (hp1 : p ≤ 1) (w : V → Bool) :
    0 ≤ weight p w := by
  refine prod_nonneg fun i _ => ?_
  split
  · exact hp.le
  · exact sub_nonneg.mpr hp1

omit [Fintype V] in
lemma quadratic (E : Finset (Finset V)) (H : Finset V) :
    8 * count E H ≤ (count E H)^2 + 16 * active E H := by
  by_cases h : ∃ a ∈ E, a ⊆ H
  · rw [active, if_pos h]
    nlinarith [sq_nonneg (count E H - 4)]
  · have zero : count E H = 0 := sum_eq_zero fun a ha =>
      if_neg (fun sub => h ⟨a,ha,sub⟩)
    simp [active, h, zero]

lemma onePart {p : ℝ} (hp : 0 < p) (hp1 : p ≤ 1) (E : Finset (Finset V))
    (pairs : ∀ a ∈ E, a.card = 2)
    (size : (E.card : ℝ) * p^2 ≤ 1)
    (neighbors : ∀ a ∈ E, ((E.filter (fun b => (a ∪ b).card = 3)).card : ℝ) * p ≤ 2) :
    (E.card : ℝ) * p^2 ≤ 4 * ∑ w, weight p w * active E (chosen w) := by
  have big : 8 * (∑ w, weight p w * count E (chosen w)) ≤
      (∑ w, weight p w * (count E (chosen w))^2) +
      16 * ∑ w, weight p w * active E (chosen w) := by
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    refine sum_le_sum fun w _ => ?_
    linarith only [mul_le_mul_of_nonneg_left (quadratic E (chosen w)) (wpos hp hp1 w)]
  rw [firstMoment p E pairs] at big
  linarith only [big, secondMoment hp hp1 E pairs size neighbors]

/-- If on every set of vertices the number of colors represented by induced
    edges is at most the size of that set, the pair count is at most 4|V|/p.
    Apply with p = 1/sqrt(KD), at most KD/2 pairs in each part, and
    at most 2D other pairs sharing exactly one endpoint with any pair. -/
theorem blindBound {p : ℝ} (hp : 0 < p) (hp1 : p ≤ 1) (E : X → Finset (Finset V))
    (pairs : ∀ x, ∀ a ∈ E x, a.card = 2)
    (size : ∀ x, ((E x).card : ℝ) * p^2 ≤ 1)
    (neighbors : ∀ x, ∀ a ∈ E x,
      (((E x).filter (fun b => (a ∪ b).card = 3)).card : ℝ) * p ≤ 2)
    (rank : ∀ H : Finset V, (univ.filter (fun x => ∃ a ∈ E x, a ⊆ H)).card ≤ H.card) :
    (∑ x, ((E x).card : ℝ)) * p ≤ 4 * (Fintype.card V : ℝ) := by
  apply le_of_mul_le_mul_right _ hp
  calc
    _ = ∑ x, ((E x).card : ℝ) * p^2 := by rw [← sum_mul, sq, mul_assoc]
    _ ≤ ∑ x, 4 * ∑ w, weight p w * active (E x) (chosen w) :=
      sum_le_sum fun x _ => onePart hp hp1 (E x) (pairs x) (size x) (neighbors x)
    _ = 4 * ∑ w : V → Bool, weight p w * ∑ x, active (E x) (chosen w) := by
      rw [← mul_sum, sum_comm]
      simp only [mul_sum]
    _ ≤ 4 * ∑ w : V → Bool, weight p w * ((chosen w).card : ℝ) := by
      refine mul_le_mul_of_nonneg_left (sum_le_sum fun w _ =>
        mul_le_mul_of_nonneg_left ?_ (wpos hp hp1 w)) (by norm_num)
      simp only [active, sum_boole]
      exact Nat.cast_le.mpr (rank _)
    _ = _ := by rw [massChosen, mul_assoc]

#print axioms blindBound

/-- No nonzero mask of a tuple with one blind pair per selected color
    has zero parity at every first vertex. -/
def NoEven (E : X → Finset (Finset V)) : Prop :=
  ∀ (S : Finset X) (a : S → Finset V), (∀ x, a x ∈ E x.val) →
    ∀ u : S → ZMod 2, (∀ v : V, (∑ x : S, if v ∈ a x then u x else 0) = 0) →
    ∀ x, u x = 0

omit [Fintype V] in
theorem induced (E : X → Finset (Finset V)) (noEven : NoEven E) (H : Finset V) :
    (univ.filter (fun x => ∃ a ∈ E x, a ⊆ H)).card ≤ H.card := by
  classical
  let S := univ.filter (fun x => ∃ a ∈ E x, a ⊆ H)
  have choosePairs (x : S) : ∃ a ∈ E x.val, a ⊆ H := (mem_filter.mp x.property).2
  choose a ha sub using choosePairs
  let image (u : S → ZMod 2) (v : H) := ∑ x : S, if v.val ∈ a x then u x else 0
  have inj : Function.Injective image := by
    intro u t eq
    have zero : ∀ v : V, (∑ x : S, if v ∈ a x then u x - t x else 0) = 0 := by
      intro v
      by_cases hv : v ∈ H
      · have diff : image u ⟨v,hv⟩ - image t ⟨v,hv⟩ = 0 :=
          sub_eq_zero.mpr (congrFun eq ⟨v,hv⟩)
        unfold image at diff
        rw [← sum_sub_distrib] at diff
        refine Eq.trans (sum_congr rfl (fun x _ => ?_)) diff
        by_cases hx : v ∈ a x <;> simp [hx]
      · exact sum_eq_zero fun x _ => if_neg (fun hx => hv (sub x hx))
    funext x
    exact sub_eq_zero.mp (noEven S a ha (fun i => u i - t i) zero x)
  have card := Fintype.card_le_of_injective image inj
  rw [Fintype.card_fun, Fintype.card_fun, ZMod.card, Fintype.card_coe,
    Fintype.card_coe] at card
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp card

#print axioms induced
end BlindPairs
