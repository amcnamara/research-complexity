import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

/-!
The direction subspace K consists of changes to the cross arrays with
all other variables fixed. Its assumed rectangle directions come from
signed differences in the two alternating groups. For a perfect matching
coloring the mask of each color has unit row and column sums.
-/

namespace MatchingTransfer
open Finset
variable {J C T : Type*} [Fintype J] [DecidableEq J] [Fintype C]

abbrev Mat (J : Type*) := J → J → ℝ
abbrev Arrays (J T : Type*) := T → Mat J

def balanced (W : Mat J) :=
  (∀ i, ∑ j, W i j = 0) ∧ ∀ j, ∑ i, W i j = 0

noncomputable def rect (o i j : J) : Mat J :=
  fun u v => ((if i = u then (1 : ℝ) else 0) - (if o = u then 1 else 0)) *
    ((if j = v then 1 else 0) - (if o = v then 1 else 0))

noncomputable def contrast (B : Arrays J T) (o i j : J) (t : T) : ℝ :=
  B t i j - B t i o - (B t o j - B t o o)

noncomputable def dot (W X : Mat J) : ℝ := ∑ i, ∑ j, W i j * X i j

noncomputable def scale (v : T → ℝ) (W : Mat J) : Arrays J T :=
  fun t i j => v t * W i j

omit [DecidableEq J] in
theorem extraction (B : Arrays J T) (W : Mat J) (hw : balanced W) (o : J) (t : T) :
    (∑ i, ∑ j, W i j * contrast B o i j t) = dot W (B t) := by
  have row (i : J) : (∑ j, W i j * B t i o) = 0 := by rw [← sum_mul, hw.1]; simp
  have col : (∑ i, ∑ j, W i j * (B t o j - B t o o)) = 0 := by
    rw [sum_comm]
    exact sum_eq_zero fun j _ => by rw [← sum_mul, hw.2, zero_mul]
  simp only [contrast, mul_sub, sum_sub_distrib, dot] at col ⊢
  simp only [row, sum_const_zero, sub_zero]
  rw [col, sub_zero]

theorem install (W : Mat J) (hw : balanced W) (o u v : J) :
    (∑ i, ∑ j, W i j * rect o i j u v) = W u v := by
  have inside (i : J) : (∑ j, W i j * rect o i j u v) =
      W i v * ((if i = u then (1:ℝ) else 0) - (if o = u then 1 else 0)) := by
    simp only [rect, ← mul_assoc, mul_sub, sum_sub_distrib]
    simp [mul_ite, ← sum_mul, hw.1]
  simp only [inside, mul_sub, sum_sub_distrib]
  simp [mul_ite, ← sum_mul, hw.2]

/-- Any balanced test and any balanced replacement matrix can be used
together on every slot. -/
theorem couple (K : Submodule ℝ (Arrays J T)) (B : Arrays J T) (o : J)
    (box : ∀ i j u v, scale (contrast B o i j) (rect o u v) ∈ K)
    (W Z : Mat J) (hw : balanced W) (hz : balanced Z) :
    scale (fun t => dot W (B t)) Z ∈ K := by
  have one (i j : J) : scale (contrast B o i j) Z ∈ K := by
    have e : scale (contrast B o i j) Z =
        ∑ u, ∑ v, Z u v • scale (contrast B o i j) (rect o u v) := by
      funext t a b
      simp only [sum_apply, scale, Pi.smul_apply, smul_eq_mul]
      conv_lhs => rw [← install Z hz o a b, mul_sum]
      apply sum_congr rfl
      intro u _
      rw [mul_sum]
      exact sum_congr rfl (fun v _ => by ring)
    rw [e]
    exact K.sum_mem fun u _ => K.sum_mem fun v _ => K.smul_mem _ (box i j u v)
  have e : scale (fun t => dot W (B t)) Z =
      ∑ i, ∑ j, W i j • scale (contrast B o i j) Z := by
    funext t a b
    simp only [sum_apply, scale, Pi.smul_apply, smul_eq_mul]
    rw [← extraction B W hw o t, sum_mul]
    apply sum_congr rfl
    intro i _
    rw [sum_mul]
    exact sum_congr rfl (fun j _ => by ring)
  rw [e]
  exact K.sum_mem fun i _ => K.sum_mem fun j _ => K.smul_mem _ (one i j)

noncomputable def total (X : Mat J) : ℝ := ∑ i, ∑ j, X i j

noncomputable def center (a : ℝ) (W : Mat J) : Mat J := fun i j => W i j - a

noncomputable def send (a : ℝ) (M N : C → Mat J) (B : Arrays J T) : Arrays J T :=
  fun t i j => a * ∑ u, dot (M u) (B t) * N u i j

omit [DecidableEq J] in
theorem centered (a : ℝ) (W X : Mat J) :
    dot (center a W) X = dot W X - a * total X := by
  simp only [dot, center, total, sub_mul, sum_sub_distrib, mul_sum]

omit [DecidableEq J] in
theorem partition (M : C → Mat J) (hm : ∀ i j, ∑ u, M u i j = 1) (X : Mat J) :
    (∑ u, dot (M u) X) = total X := by
  unfold dot total
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]
  exact sum_congr rfl (fun j _ => by rw [← sum_mul, hm, one_mul])

theorem shift {a : ℝ} (ha : (Fintype.card C : ℝ) * a = 1)
    (v q : C → ℝ) (e : ℝ) (s : ∑ u, v u = e) (t : ∑ u, q u = 1) :
    (∑ u, (v u - a * e) * (q u - a)) = (∑ u, v u * q u) - a * e := by
  have zero : ∑ u, (v u - a * e) = 0 := by
    rw [sum_sub_distrib, s, sum_const, card_univ, nsmul_eq_mul, ← mul_assoc, ha,
      one_mul, sub_self]
  simp_rw [mul_sub]
  rw [sum_sub_distrib, ← sum_mul, zero, zero_mul, sub_zero]
  simp_rw [sub_mul]
  rw [sum_sub_distrib, ← mul_sum, t, mul_one]

/-- The replacement of the grand mean by a new layout of matching
averages satisfies all homogeneous direction equations at once. -/
theorem replaceMean (K : Submodule ℝ (Arrays J T)) (B : Arrays J T) (o : J)
    (box : ∀ i j u v, scale (contrast B o i j) (rect o u v) ∈ K)
    (M N : C → Mat J) (a : ℝ) (ha : (Fintype.card C : ℝ) * a = 1)
    (ms : ∀ i j, ∑ u, M u i j = 1) (ns : ∀ i j, ∑ u, N u i j = 1)
    (mb : ∀ u, balanced (center a (M u))) (nb : ∀ u, balanced (center a (N u))) :
    send a M N B - (fun t _ _ => a * (a * total (B t))) ∈ K := by
  have equal : send a M N B - (fun t _ _ => a * (a * total (B t))) =
      a • ∑ u, scale (fun t => dot (center a (M u)) (B t)) (center a (N u)) := by
    funext t i j
    simp only [send, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, sum_apply, scale, centered]
    rw [← mul_sub]
    exact congrArg (a * ·) (shift ha (fun u => dot (M u) (B t)) (fun u => N u i j)
      (total (B t)) (partition M ms (B t)) (ns i j)).symm
  rw [equal]
  exact K.smul_mem _ (K.sum_mem fun u _ => couple K B o box _ _ (mb u) (nb u))

omit [DecidableEq J] in
theorem positive (M N : C → Mat J) (B : Arrays J T) (a : ℝ) (ha : 0 ≤ a)
    (hm : ∀ u i j, 0 ≤ M u i j) (hn : ∀ u i j, 0 ≤ N u i j)
    (t : T) (h : ∀ i j, 0 ≤ B t i j) (x y : J) :
    0 ≤ send a M N B t x y := by
  apply mul_nonneg ha
  apply sum_nonneg
  intro u _
  exact mul_nonneg (sum_nonneg fun i _ => sum_nonneg fun j _ =>
    mul_nonneg (hm u i j) (h i j)) (hn u x y)

omit [DecidableEq J] in
/-- Disjoint matching masks of equal size recover exactly the input
color sums on every channel, including the signed output. -/
theorem readback [DecidableEq C] (M N : C → Mat J) (B : Arrays J T)
    (a size : ℝ) (h : a * size = 1) (c : C) (t : T)
    (orth : ∀ u, dot (N c) (N u) = if u = c then size else 0) :
    dot (N c) (send a M N B t) = dot (M c) (B t) := by
  have comm : dot (N c) (send a M N B t) =
      a * ∑ u, dot (M u) (B t) * dot (N c) (N u) := by
    change (∑ i, ∑ j, N c i j * (a * ∑ u, dot (M u) (B t) * N u i j)) =
      a * ∑ u, dot (M u) (B t) * (∑ i, ∑ j, N c i j * N u i j)
    simp only [mul_sum]
    conv_rhs => rw [sum_comm]
    apply sum_congr rfl
    intro i _
    conv_rhs => rw [sum_comm]
    apply sum_congr rfl
    intro j _
    exact sum_congr rfl fun u _ => by ring
  rw [comm]
  simp only [orth, mul_ite, mul_zero, sum_ite_eq', mem_univ, if_true]
  rw [mul_comm (dot _ _), ← mul_assoc, h, one_mul]

#print axioms extraction
#print axioms install
#print axioms couple
#print axioms centered
#print axioms partition
#print axioms shift
#print axioms replaceMean
#print axioms positive
#print axioms readback
end MatchingTransfer
