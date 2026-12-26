import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
A rectangular product inequality with the cap only on hits, and a
direct bound for the exceptional cuts. All measures are finite sums.
-/

namespace PairCut
open Finset
noncomputable section

variable {X Y L : Type*} [DecidableEq L]

def pay (c l : L) (z t : ℝ) : ℝ := if l = c then min z t else -z

def Capped (I : Finset X) (a : X → L) (f : X → ℝ) (R : ℝ) : Prop :=
  ∀ (c : L) (t : ℝ), 0 ≤ t → (∑ i ∈ I, pay c (a i) (f i) t) ≤ R*t

def margin (I : Finset X) (a : X → L) (f : X → ℝ) (c : L) : ℝ :=
  ∑ i ∈ I, if a i = c then f i else -f i

theorem rescale {I : Finset X} {a : X → L} {f : X → ℝ} {R : ℝ}
    (hr : 0 ≤ R) (h : Capped I a f R) (u : ℝ) (hu : 0 ≤ u) :
    Capped I a (fun i => u*f i) R := by
  intro c t ht
  rcases hu.eq_or_lt with hz | hp
  · subst u
    have eqn (i : X) : pay c (a i) (0*f i) t = 0 := by
      unfold pay
      split <;> simp [ht]
    simp_rw [eqn, sum_const_zero]
    exact mul_nonneg hr ht
  have eqn (i : X) : pay c (a i) (u*f i) t = u * pay c (a i) (f i) (t/u) := by
    by_cases hi : a i = c
    · simp only [pay, if_pos hi, mul_min_of_nonneg _ _ hu, mul_div_cancel₀ _ hp.ne']
    · simp [pay, hi]
  simp_rw [eqn]
  rw [← mul_sum]
  calc
    _ ≤ u * (R * (t/u)) := mul_le_mul_of_nonneg_left (h c _ (div_nonneg ht hu)) hu
    _ = R*t := by rw [mul_left_comm, mul_div_cancel₀ _ hp.ne']

theorem raw {I : Finset X} {a : X → L} {f : X → ℝ}
    (c : L) (u t : ℝ) :
    (∑ i ∈ I, pay c (a i) (u * f i) t) ≤ u * margin I a f c := by
  unfold margin
  rw [mul_sum]
  refine sum_le_sum fun i _ => ?_
  by_cases hi : a i = c
  · simp [pay, hi]
  · simp [pay, hi]

theorem opposed {I : Finset X} {a : X → L} {f : X → ℝ}
    (hf : ∀ i ∈ I, 0 ≤ f i) {c l : L} (hne : l ≠ c) :
    margin I a f c + margin I a f l ≤ 0 := by
  unfold margin
  rw [← sum_add_distrib]
  refine sum_nonpos fun i hi => ?_
  split_ifs with hc hl
  · exact False.elim (hne (hl.symm.trans hc))
  · exact le_of_eq (add_neg_cancel _)
  · exact le_of_eq (neg_add_cancel _)
  · exact add_nonpos (neg_nonpos.mpr (hf i hi)) (neg_nonpos.mpr (hf i hi))

/-- All rows are dominated by one common label and one scale. -/
theorem envelope [Nonempty L] {J : Finset Y} {b : Y → L} {g : Y → ℝ} {S : ℝ}
    (hg : ∀ j ∈ J, 0 ≤ g j) (hs : 0 ≤ S) (h : Capped J b g S) :
    ∃ (c : L) (e : ℝ), 0 ≤ e ∧ ∀ (l : L) (u t : ℝ), 0 ≤ u → 0 ≤ t →
      (∑ j ∈ J, pay l (b j) (u*g j) t) ≤ pay c l (e*u) (S*t) := by
  by_cases H : ∃ c, 0 < margin J b g c
  · obtain ⟨c, hc⟩ := H
    refine ⟨c, margin J b g c, hc.le, ?_⟩
    intro l u t hu ht
    by_cases hl : l = c
    · subst l
      rw [pay, if_pos rfl, mul_comm (margin J b g c)]
      exact le_min (raw c u t) (rescale hs h u hu c t ht)
    · rw [pay, if_neg hl, mul_comm (margin J b g c), ← mul_neg]
      have hneg : margin J b g l ≤ -margin J b g c :=
        by linarith only [opposed (a := b) hg hl]
      exact (raw l u t).trans (mul_le_mul_of_nonneg_left hneg hu)
  · obtain ⟨c⟩ := ‹Nonempty L›
    refine ⟨c, 0, le_rfl, ?_⟩
    intro l u t hu ht
    have hn : margin J b g l ≤ 0 := le_of_not_gt (fun he => H ⟨l, he⟩)
    have hh : pay c l (0*u) (S*t) = 0 := by
      unfold pay
      split <;> simp [mul_nonneg hs ht]
    rw [hh]
    exact (raw l u t).trans (mul_nonpos_of_nonneg_of_nonpos hu hn)

/-- Equal labels after translating one side by the prescribed parity vector. -/
theorem matched [Nonempty L] {I : Finset X} {J : Finset Y}
    {a : X → L} {b : Y → L} {f : X → ℝ} {g : Y → ℝ} {R S t : ℝ}
    (hf : ∀ i ∈ I, 0 ≤ f i) (hg : ∀ j ∈ J, 0 ≤ g j)
    (hr : 0 ≤ R) (hs : 0 ≤ S) (ht : 0 ≤ t)
    (h : Capped I a f R) (k : Capped J b g S) :
    (∑ i ∈ I, ∑ j ∈ J, pay (a i) (b j) (f i*g j) t) ≤ R*S*t := by
  obtain ⟨c, e, he, dom⟩ := envelope hg hs k
  calc
    _ ≤ ∑ i ∈ I, pay c (a i) (e*f i) (S*t) :=
      sum_le_sum fun i hi => dom (a i) _ _ (hf i hi) ht
    _ ≤ R * (S*t) := rescale hr h e he c _ (mul_nonneg hs ht)
    _ = R*S*t := (mul_assoc _ _ _).symm

/-- A clipped hit pays positively. A miss pays its full negative mass. -/
def hits (a : X → L) (f : X → ℝ) (c : L) (t : ℝ) (x : X) : ℝ :=
  if a x = c then min (f x) t else 0

def misses (a : X → L) (f : X → ℝ) (c : L) (x : X) : ℝ :=
  if a x = c then 0 else f x

def pair (a : X → L) (f : X → ℝ) (c : L) (t : ℝ) (x y : X) : ℝ :=
  if a x = c then min (f x) t * min (f y) t else -(f x * f y)

/-- The enumeration premise holds for masks even in each block:
y has the label of x iff y comes from exactly one such mask. -/
theorem ordered (I : Finset X) (D : Finset Y) (flip : X → Y → X)
    (a : X → L) (f : X → ℝ) (c : L) (t : ℝ) (hf : ∀ x, 0 ≤ f x)
    (enum : ∀ x ∈ I, ∀ F : X → ℝ,
      (∑ d ∈ D, F (flip x d)) = ∑ y ∈ I, if a y = a x then F y else 0) :
    (∑ x ∈ I, hits a f c t x)^2 - (∑ x ∈ I, misses a f c x)^2 ≤
      ∑ d ∈ D, ∑ x ∈ I, pair a f c t x (flip x d) := by
  rw [sq, sq, sum_mul_sum, sum_mul_sum, ← sum_sub_distrib]
  conv_rhs => rw [sum_comm]
  refine sum_le_sum fun x hx => ?_
  rw [enum x hx (pair a f c t x), ← sum_sub_distrib]
  refine sum_le_sum fun y _ => ?_
  by_cases ex : a x = c
  · simp [hits, misses, pair, ex, mul_ite]
  by_cases ey : a y = c
  · simp [hits, misses, pair, ex, ey, Ne.symm ex]
  by_cases eqn : a y = a x
  · simp [hits, misses, pair, ex, ey, eqn]
  · simp [hits, misses, ex, ey, eqn, mul_nonneg (hf x) (hf y)]

theorem clipped_pair (a : X → L) (f : X → ℝ) (c : L) (t : ℝ)
    (hf : ∀ x, 0 ≤ f x) (ht : 0 ≤ t) (x y : X) :
    pair a f c t x y ≤ pay c (a x) (f x * f y) (t^2) := by
  unfold pair pay
  split
  · rw [sq]
    exact le_min (mul_le_mul (min_le_left _ _) (min_le_left _ _)
      (le_min (hf y) ht) (hf x))
      (mul_le_mul (min_le_right _ _) (min_le_right _ _) (le_min (hf y) ht) ht)
  · exact le_rfl

/-- This bound is used on the identity and optional all-coordinate flip.
It never requires a bound for a new quadratic on the same number of sites. -/
theorem free_pair (a : X → L) (f : X → ℝ) (c : L) (t : ℝ)
    (hf : ∀ x, 0 ≤ f x) (ht : 0 ≤ t) (x y : X) :
    pair a f c t x y ≤ hits a f c t x * t := by
  unfold pair hits
  split
  · exact mul_le_mul_of_nonneg_left (min_le_right _ _) (le_min (hf x) ht)
  · rw [zero_mul]
    exact neg_nonpos.mpr (mul_nonneg (hf x) (hf y))

theorem close {a b B t k : ℝ} (hb : 0 ≤ b) (ht : 0 ≤ t)
    (hB : 1 ≤ B) (hk : k ≤ 2)
    (h : a^2 - b^2 ≤ (B^2-k*B)*t^2 + k*(a*t)) : a ≤ b + B*t := by
  by_contra! bad
  have h₁ : 0 < a-B*t-b := by linarith
  have h₂ : 0 < a-B*t+b := by linarith
  have h₃ := mul_nonneg (mul_nonneg (show 0 ≤ 2*B-k by linarith) ht)
    (show 0 ≤ a-B*t by linarith)
  nlinarith only [h, mul_pos h₁ h₂, h₃]

/-- Sum all classes of pairs. Only proper cuts need the smaller-instance
bound. The counting input gives their total coefficient. -/
theorem induction_step [DecidableEq Y] (I : Finset X) (D E : Finset Y)
    (flip : X → Y → X) (a : X → L) (f : X → ℝ) (c : L) (t B : ℝ)
    (hf : ∀ x, 0 ≤ f x) (ht : 0 ≤ t) (hB : 1 ≤ B)
    (sub : E ⊆ D) (small : E.card ≤ 2)
    (enum : ∀ x ∈ I, ∀ F : X → ℝ,
      (∑ d ∈ D, F (flip x d)) = ∑ y ∈ I, if a y = a x then F y else 0)
    (cost : Y → ℝ) (mass : ∑ d ∈ D \ E, cost d = B^2 - (E.card : ℝ)*B)
    (proper : ∀ d ∈ D \ E,
      (∑ x ∈ I, pay c (a x) (f x * f (flip x d)) (t^2)) ≤ cost d * t^2) :
    (∑ x ∈ I, pay c (a x) (f x) t) ≤ B*t := by
  let A := ∑ x ∈ I, hits a f c t x
  let b := ∑ x ∈ I, misses a f c x
  let U (d : Y) := ∑ x ∈ I, pair a f c t x (flip x d)
  have hb : 0 ≤ b := by
    refine sum_nonneg fun x _ => ?_
    unfold misses
    split <;> first | exact le_rfl | exact hf x
  have hproper : (∑ d ∈ D \ E, U d) ≤ (B^2 - (E.card : ℝ)*B)*t^2 := by
    rw [← mass, sum_mul]
    exact sum_le_sum fun d hd => (sum_le_sum fun x _ =>
      clipped_pair a f c t hf ht x (flip x d)).trans (proper d hd)
  have hex : (∑ d ∈ E, U d) ≤ (E.card : ℝ)*(A*t) := by
    calc
      _ ≤ ∑ _d ∈ E, A*t := by
        refine sum_le_sum fun d _ => ?_
        unfold A
        rw [sum_mul]
        exact sum_le_sum fun x _ => free_pair a f c t hf ht x (flip x d)
      _ = _ := by rw [sum_const, nsmul_eq_mul]
  have bound : A^2 - b^2 ≤ (B^2 - (E.card : ℝ)*B)*t^2 + (E.card : ℝ)*(A*t) := by
    have hu : A^2 - b^2 ≤ ∑ d ∈ D, U d := ordered I D flip a f c t hf enum
    rw [← sum_sdiff sub] at hu
    exact hu.trans (add_le_add hproper hex)
  have final := close hb ht hB (by exact_mod_cast small : (E.card : ℝ) ≤ 2) bound
  have eqn (x : X) : pay c (a x) (f x) t = hits a f c t x - misses a f c x := by
    unfold pay hits misses
    split <;> simp
  simp_rw [eqn]
  rw [sum_sub_distrib]
  exact sub_le_iff_le_add'.mpr final

#print axioms induction_step
#print axioms ordered
#print axioms clipped_pair
#print axioms free_pair
#print axioms close
#print axioms envelope
#print axioms matched
end
end PairCut
