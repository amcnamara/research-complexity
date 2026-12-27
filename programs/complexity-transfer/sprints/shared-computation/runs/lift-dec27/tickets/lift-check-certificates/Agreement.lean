import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Pi
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Algebra.Ring.Pi
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
For a family of bad planted rows, take one kernel c per letter.
A positive agreement forces c(x,y) = 1.  The normalized centered
equality kernels in the review are nonnegative sums of rank-one
kernels.  No assumption about a common alphabet size is needed.
-/
namespace PositiveAgreement

open Finset
abbrev Kernel (Ω : Type) := Ω → Ω → ℚ

variable {Ω : Type} [Fintype Ω]

def quad (a : Kernel Ω) (v : Ω → ℚ) : ℚ :=
  ∑ x, ∑ y, v x * v y * a x y

def Within (a b : Kernel Ω) : Prop :=
  ∀ v, |quad a v| ≤ quad b v

variable {a b u v c : Kernel Ω}

lemma quad_add (a b : Kernel Ω) (f : Ω → ℚ) :
    quad (a+b) f = quad a f + quad b f := by
  simp only [quad, Pi.add_apply, mul_add, sum_add_distrib]

lemma quad_sub (a b : Kernel Ω) (f : Ω → ℚ) :
    quad (a-b) f = quad a f - quad b f := by
  simp only [quad, Pi.sub_apply, mul_sub, sum_sub_distrib]

lemma quad_one (f : Ω → ℚ) : quad 1 f = (∑ x, f x)^2 := by
  simp only [quad, Pi.one_apply, mul_one, sq, sum_mul, mul_sum]
  exact sum_comm

lemma one_within : Within (1 : Kernel Ω) 1 := by
  intro f
  rw [quad_one, abs_of_nonneg (sq_nonneg _)]

lemma Within.add (h : Within a b) (g : Within u v) :
    Within (a+u) (b+v) := by
  intro f
  rw [quad_add, quad_add]
  exact (abs_add_le _ _).trans (add_le_add (h f) (g f))

lemma Within.sub (h : Within a b) (g : Within u v) :
    Within (a-u) (b+v) := by
  intro f
  rw [quad_sub, quad_add]
  exact (abs_sub _ _).trans (add_le_add (h f) (g f))

lemma Within.zero (h : Within a b) : Within 0 b := by
  intro f
  have ht : 0 ≤ quad b f := (abs_nonneg _).trans (h f)
  simpa [quad] using ht

def Preserves (c : Kernel Ω) : Prop :=
  ∀ {a b : Kernel Ω}, Within a b → Within (c*a) (c*b)

lemma rank_one (w : ℚ) (hw : 0 ≤ w) (g : Ω → ℚ) :
    Preserves (fun x y => w * g x * g y) := by
  intro a b h f
  have e (u : Kernel Ω) :
      quad ((fun x y => w * g x * g y) * u) f =
        w * quad u (fun x => g x * f x) := by
    simp only [quad, Pi.mul_apply, mul_sum]
    apply sum_congr rfl
    intro x _
    apply sum_congr rfl
    intro y _
    ring
  rw [e, e, abs_mul, abs_of_nonneg hw]
  exact mul_le_mul_of_nonneg_left (h _) hw

lemma gram {ι : Type} (s : Finset ι) (w : ι → ℚ) (hw : ∀ j, 0 ≤ w j)
    (g : ι → Ω → ℚ) :
    Preserves (∑ j ∈ s, (fun x y => w j * g j x * g j y : Kernel Ω)) := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    intro a b _ f
    simp [quad]
  | @insert i s hi ih =>
    intro a b h
    rw [sum_insert hi, add_mul, add_mul]
    exact (rank_one _ (hw i) (g i) h).add (ih h)

-- The comparison kernel weights each letter by 1 + 4c.
def budget : List (Kernel Ω) → Kernel Ω
  | [] => 1
  | c :: l => let b := budget l
              b + c * (b+b+b+b)

-- No coefficient manipulation or choice of a random row is needed.
def score : List (Kernel Ω) → ℕ → Kernel Ω
  | [], 0 => 1
  | [], _+1 => 0
  | _ :: _, 0 => 1
  | c :: l, k+1 => let r := score l k
                   let s := score l (k+1)
                   s + c * (r+r+r-s)

omit [Fintype Ω] in
lemma score_zero (l : List (Kernel Ω)) : score l 0 = 1 := by
  cases l <;> rfl

theorem compare_scores (l : List (Kernel Ω)) (hp : ∀ c ∈ l, Preserves c)
    (k : ℕ) : Within (score l k) (budget l) := by
  induction l generalizing k with
  | nil =>
    cases k
    · exact one_within
    · exact one_within.zero
  | cons c l ih =>
    have hc : Preserves c := by exact hp c (List.mem_cons_self ..)
    have w := ih (fun u hu => hp u (List.mem_cons_of_mem _ hu))
    cases k with
    | zero =>
      have h := w 0
      rw [score_zero] at h
      have z := ((h.add h).add h).add h
      simpa only [score_zero, budget, mul_zero, add_zero] using h.add (hc z.zero)
    | succ k =>
      have h := w k
      have g := w (k+1)
      exact g.add (hc (((h.add h).add h).sub g))

def hits (l : List (Kernel Ω)) (x y : Ω) : ℕ :=
  (l.filter (fun c => decide (c x y = 1))).length

omit [Fintype Ω] in
lemma score_of_hits (l : List (Kernel Ω)) (k : ℕ) (x y : Ω)
    (h : k ≤ hits l x y) : score l k x y = 3^k := by
  induction l generalizing k with
  | nil =>
    have : k = 0 := Nat.eq_zero_of_le_zero h
    subst k
    rfl
  | cons c l ih =>
    cases k with
    | zero => rfl
    | succ k =>
      simp only [score, Pi.add_apply, Pi.mul_apply, Pi.sub_apply]
      by_cases e : c x y = 1
      · simp [hits, e] at h
        rw [e, ih k h, pow_succ]
        ring
      · have h' : k+1 ≤ hits l x y := by simpa [hits, e] using h
        rw [ih k (Nat.le_of_succ_le h'), ih (k+1) h', pow_succ]
        ring

theorem agreement (l : List (Kernel Ω)) (k : ℕ) (p : Ω → ℚ)
    (hp : ∀ c ∈ l, Preserves c) (hh : ∀ x y, k ≤ hits l x y)
    (hb : quad (budget l) p ≤ ∑ x, p x) :
    (3:ℚ)^k * (∑ x, p x) ≤ 1 := by
  have h := (le_abs_self _).trans ((compare_scores l hp k p).trans hb)
  have e : quad (score l k) p = (∑ x, p x)^2 * 3^k := by
    simp only [quad, fun x y => score_of_hits l k x y (hh x y), sq, sum_mul, mul_sum]
    exact sum_comm
  rw [e] at h
  by_cases hz : 0 < ∑ x, p x
  · apply le_of_mul_le_mul_left _ hz
    linarith
  · exact (mul_nonpos_of_nonneg_of_nonpos (by positivity) (le_of_not_gt hz)).trans
      (by decide)

-- Single coordinate with posterior law p on its support. The letter
-- map a reads this coordinate on the rows of the family.
section Letter
variable {L : Type} [Fintype L] [DecidableEq L]
def localK (p : L → ℚ) (r : ℚ) (x y : L) : ℚ :=
  r * ((if x = y then 1 / p x else 0) - 1)

theorem centered (p : L → ℚ) (hp : ∀ j, 0 < p j) (hs : ∑ j, p j = 1)
    (r : ℚ) (hr : 0 ≤ r) (a : Ω → L) :
    Preserves (fun x y => localK p r (a x) (a y)) := by
  let g (j : L) (x : Ω) := (if a x = j then 1 / p j else 0) - 1
  have h (x y : Ω) (j : L) :
      r * p j * g j x * g j y =
      r * ((if a x = j then (if a y = j then 1 / p j else 0) else 0) -
      (if a x = j then 1 else 0) - (if a y = j then 1 else 0) + p j) := by
    have hn := (hp j).ne'
    unfold g
    by_cases hx : a x = j <;> by_cases hy : a y = j <;>
      simp only [hx, hy, if_true, if_false, not_false_eq_true] <;> field_simp <;> ring
  have eq : (fun x y => localK p r (a x) (a y)) =
      ∑ j, (fun x y => r * p j * g j x * g j y : Kernel Ω) := by
    funext x y
    simp only [sum_apply, h, ← mul_sum, sum_add_distrib, sum_sub_distrib]
    simp [localK, hs, eq_comm]
  rw [eq]
  intro b d hh
  exact gram univ (fun j => r * p j) (fun j => mul_nonneg hr (hp j).le) g hh

omit [Fintype Ω] in
lemma normalized (p : L → ℚ) (hp : ∀ j, 0 < p j) (hs : ∑ j, p j = 1)
    (r : ℚ) (x : L) : ∑ y, p y * (1 + 4 * localK p r x y) = 1 := by
  have hx := (hp x).ne'
  simp only [localK, mul_add, mul_sub, mul_one, sum_add_distrib, sum_sub_distrib, hs]
  simp only [mul_ite, mul_zero, sum_ite_eq, mem_univ, if_true]
  simp only [← sum_mul, hs]
  field_simp

omit [Fintype Ω] [Fintype L] in
lemma nonnegative (p : L → ℚ) (hp : ∀ j, 0 < p j)
    (r : ℚ) (hr : 0 ≤ r) (hr' : 4*r ≤ 1) (x y : L) :
    0 ≤ 1 + 4 * localK p r x y := by
  have h : 0 ≤ (if x = y then 1 / p x else 0) := by
    split
    · exact div_nonneg (by decide) (hp x).le
    · exact le_rfl
  unfold localK
  linarith [mul_nonneg hr h]

omit [Fintype Ω] [Fintype L] in
lemma positive_hit (p : L → ℚ) (D : ℚ) (hD : 20 ≤ D) (j : L)
    (hp : p j = 4 / D) :
    0 ≤ 4/(D-4) ∧ 4 * (4/(D-4)) ≤ 1 ∧ localK p (4/(D-4)) j j = 1 := by
  have hd : 0 < D - 4 := by linarith
  have hd' : 0 < D := by linarith
  refine ⟨div_nonneg (by decide) hd.le, ?_, ?_⟩
  · rw [← mul_div_assoc, div_le_one hd]
    linarith
  · simp only [localK, if_true, hp]
    field_simp
end Letter

theorem by_rows (l : List (Kernel Ω)) (k : ℕ) (p : Ω → ℚ)
    (hp : ∀ c ∈ l, Preserves c) (hh : ∀ x y, k ≤ hits l x y)
    (hn : ∀ x, 0 ≤ p x) (hr : ∀ x, ∑ y, p y * budget l x y ≤ 1) :
    (3:ℚ)^k * (∑ x, p x) ≤ 1 := by
  apply agreement l k p hp hh
  apply sum_le_sum
  intro x _
  have h := mul_le_mul_of_nonneg_left (hr x) (hn x)
  simpa only [mul_sum, ← mul_assoc, mul_one] using h

omit [Fintype Ω] in
lemma eval_budget (l : List (Kernel Ω)) (x y : Ω) :
    budget l x y = (l.map (fun c => 1 + 4 * c x y)).prod := by
  induction l with
  | nil => rfl
  | cons c l ih =>
    simp only [budget, Pi.mul_apply, Pi.add_apply, List.map_cons, List.prod_cons, ih]
    ring

-- A product of possibly different posterior supports.  A witness J
-- consists exclusively of positive agreements.
theorem posterior {I : Type} [Fintype I] [DecidableEq I]
    {L : I → Type} [∀ i, Fintype (L i)] [∀ i, DecidableEq (L i)]
    (p : ∀ i, L i → ℚ) (hp : ∀ i j, 0 < p i j) (hs : ∀ i, ∑ j, p i j = 1)
    (r : I → ℚ) (hr : ∀ i, 0 ≤ r i) (hu : ∀ i, 4 * r i ≤ 1)
    (F : Finset (∀ i, L i)) (k : ℕ)
    (hh : ∀ x y : ↥F, ∃ J : Finset I, k ≤ J.card ∧
      ∀ i ∈ J, localK (p i) (r i) (x.val i) (y.val i) = 1) :
    (3:ℚ)^k * (∑ x ∈ F, ∏ i, p i (x i)) ≤ 1 := by
  classical
  let c (i : I) : Kernel ↥F := fun x y => localK (p i) (r i) (x.val i) (y.val i)
  let l := (univ : Finset I).toList.map c
  rw [Finset.sum_subtype F (fun _ => Iff.rfl)]
  apply by_rows l
  · intro a ha
    obtain ⟨i, _, rfl⟩ := List.mem_map.mp ha
    intro b d h
    exact centered (p i) (hp i) (hs i) (r i) (hr i) (fun x : ↥F => x.val i) h
  · intro x y
    obtain ⟨J, hj, e⟩ := hh x y
    unfold hits l
    rw [List.filter_map, List.length_map]
    let u := (univ : Finset I).toList.filter (fun i => decide (c i x y = 1))
    have hsub : J ⊆ u.toFinset := by
      intro i hi
      simp [u, c, e i hi]
    apply (hj.trans (card_le_card hsub)).trans
    exact u.toFinset_card_le
  · intro x
    exact prod_nonneg (fun i _ => (hp i _).le)
  · intro x
    let f (i : I) (j : L i) := p i j * (1 + 4 * localK (p i) (r i) (x.val i) j)
    have htotal : (∑ y : ∀ i, L i, ∏ i, f i (y i)) = 1 := by
      rw [← Fintype.prod_sum]
      exact prod_eq_one (fun i _ => normalized (p i) (hp i) (hs i) (r i) (x.val i))
    refine le_trans ?_ (le_of_eq htotal)
    rw [Finset.univ_eq_attach]
    calc
      _ = ∑ y ∈ F.attach, ∏ i, f i (y.val i) := by
        apply sum_congr rfl
        intro y _
        rw [eval_budget, List.map_map, prod_map_toList]
        simp only [Function.comp_apply, c, f, prod_mul_distrib, l]
      _ = ∑ y ∈ F, ∏ i, f i (y i) := sum_attach F (fun y => ∏ i, f i (y i))
      _ ≤ _ := by
        apply sum_le_sum_of_subset_of_nonneg (subset_univ F)
        intro y _ _
        exact prod_nonneg (fun i _ => mul_nonneg (hp i _).le
          (nonnegative (p i) (hp i) (r i) (hr i) (hu i) _ _))

#print axioms posterior
#print axioms centered
#print axioms normalized
#print axioms nonnegative
#print axioms positive_hit
#print axioms by_rows
#print axioms gram
#print axioms compare_scores
#print axioms agreement
end PositiveAgreement
