import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Fair subsets as Boolean cubes. All means are over the entire finite cube. -/
noncomputable section
namespace Padding
open Finset
abbrev Cube (I : Type) := I → Bool

variable {I : Type} [Fintype I] [DecidableEq I]

def avg (f : Cube I → ℝ) : ℝ :=
  (∑ x, f x) / Fintype.card (Cube I)

lemma den : 0 < (Fintype.card (Cube I) : ℝ) := by
  exact_mod_cast (Fintype.card_pos (α := Cube I))

lemma mono {f g : Cube I → ℝ} (h : ∀ x, f x ≤ g x) : avg f ≤ avg g :=
  div_le_div_of_nonneg_right (sum_le_sum fun x _ => h x) den.le

@[simp] lemma const (a : ℝ) : avg (fun _ : Cube I => a) = a := by
  unfold avg
  rw [sum_const, card_univ, nsmul_eq_mul]
  exact mul_div_cancel_left₀ _ den.ne'

lemma add (f g : Cube I → ℝ) :
    avg (fun x => f x + g x) = avg f + avg g := by
  simp only [avg, sum_add_distrib, add_div]

lemma sub (f g : Cube I → ℝ) :
    avg (fun x => f x - g x) = avg f - avg g := by
  simp only [avg, sum_sub_distrib, sub_div]

lemma scale (a : ℝ) (f : Cube I → ℝ) :
    avg (fun x => a * f x) = a * avg f := by
  simp only [avg, ← mul_sum, mul_div_assoc]

lemma times (a : ℝ) (f : Cube I → ℝ) :
    avg (fun x => f x * a) = avg f * a := by
  simpa only [mul_comm a] using scale a f

lemma series {J : Type} (s : Finset J) (f : J → Cube I → ℝ) :
    avg (fun x => ∑ j ∈ s, f j x) = ∑ j ∈ s, avg (f j) := by
  simp only [avg, div_eq_mul_inv, sum_mul]
  rw [sum_comm]

lemma swap (f : Cube I → Cube I → ℝ) :
    avg (fun x => avg (f x)) = avg (fun y => avg (fun x => f x y)) := by
  simp only [avg, div_eq_mul_inv, sum_mul]
  rw [sum_comm]

def flip (i : I) (x : Cube I) : Cube I :=
  fun j => if j = i then !(x j) else x j

omit [Fintype I] in
@[simp] lemma flip_same (i : I) (x : Cube I) : flip i x i = !(x i) := by simp [flip]
omit [Fintype I] in
lemma flip_other {i j : I} (h : j ≠ i) (x : Cube I) : flip i x j = x j := if_neg h

theorem reindex (i : I) (f : Cube I → ℝ) :
    avg (fun x => f (flip i x)) = avg f := by
  have hh : Function.Involutive (flip i) := by
    intro x
    funext j
    by_cases h : j = i <;> simp [flip, h]
  unfold avg
  exact congrArg (fun z : ℝ => z / Fintype.card (Cube I)) (Equiv.sum_comp hh.toPerm f)

def sign (i : I) (x : Cube I) : ℝ := if x i then -1 else 1

omit [Fintype I] in
@[simp] theorem sign_flip (i : I) (x : Cube I) :
    sign i (flip i x) = -sign i x := by
  cases h : x i <;> simp [sign, h]

theorem pair (i : I) (f : Cube I → ℝ) :
    avg (fun x => f x + f (flip i x)) = 2 * avg f := by
  rw [add, reindex, two_mul]

theorem ortho (i j : I) :
    avg (fun x => sign i x * sign j x) = if i = j then 1 else 0 := by
  by_cases h : i = j
  · subst j
    rw [if_pos rfl]
    have sq : ∀ x : Cube I, sign i x * sign i x = 1 := by
      intro x
      unfold sign
      split <;> norm_num
    simp only [sq, const]
  rw [if_neg h]
  have eq := pair i (fun x => sign i x * sign j x)
  have hz : ∀ x : Cube I,
      sign i x * sign j x + sign i (flip i x) * sign j (flip i x) = 0 := by
    intro x
    rw [sign_flip, show sign j (flip i x) = sign j x by simp [sign,flip_other (Ne.symm h)]]
    ring
  simp only [hz, const] at eq
  linarith only [eq]

def linear (a : I → ℝ) (x : Cube I) := ∑ i, a i * sign i x

lemma inner (a : I → ℝ) (f : Cube I → ℝ) :
    avg (fun x => linear a x * f x) =
      ∑ i, a i * avg (fun x => sign i x * f x) := by
  simp only [linear, sum_mul, mul_assoc]
  rw [series univ (fun i x => a i * (sign i x * f x))]
  simp only [scale]

lemma coeff (a : I → ℝ) (i : I) :
    avg (fun x => sign i x * linear a x) = a i := by
  simp_rw [mul_comm (sign i _) (linear a _)]
  rw [inner]
  simp [ortho]

/-- Bessel's inequality for the coordinate signs. -/
theorem level_one (f : Cube I → ℝ) (hf : ∀ x, |f x| ≤ 1) :
    ∑ i, (avg (fun x => sign i x * f x))^2 ≤ 1 := by
  let a := fun i => avg (fun x => sign i x * f x)
  have bound : avg (fun x => 2 * (linear a x * f x) - linear a x * linear a x)
      ≤ avg (fun _ : Cube I => (1 : ℝ)) := by
    apply mono
    intro x
    rcases abs_le.mp (hf x) with ⟨hl,hr⟩
    nlinarith only [sq_nonneg (linear a x - f x),
      mul_nonneg (sub_nonneg.mpr hr) (sub_nonneg.mpr hl)]
  rw [sub, scale, inner, inner, const] at bound
  simp only [coeff] at bound
  change 2 * (∑ i, a i * a i) - (∑ i, a i * a i) ≤ 1 at bound
  change ∑ i, a i ^ 2 ≤ 1
  simp_rw [sq]
  linarith only [bound]

def cut (D B : Cube I) : Cube I := fun j => D j && B j
def setBit (x : Cube I) (i : I) (b : Bool) : Cube I :=
  fun j => if j = i then b else x j
def diff (d : Cube I → ℝ) (i : I) (x : Cube I) :=
  d (setBit x i true) - d (setBit x i false)
def effect (d : Cube I → ℝ) (D : Cube I) (i : I) :=
  avg (fun B => diff d i (cut D B))

lemma on_row (d : Cube I → ℝ) (D : Cube I) (i : I) (hi : D i = true) :
    effect d D i = -2 * avg (fun B => sign i B * d (cut D B)) := by
  have id (B : Cube I) : cut D B = setBit (cut D B) i (B i) := by
    funext j
    by_cases h : j = i <;> simp [h, setBit, cut, hi]
  have id' (B : Cube I) : cut D (flip i B) = setBit (cut D B) i (!(B i)) := by
    funext j
    by_cases h : j = i <;> simp [h, setBit, cut, hi, flip]
  have point (B : Cube I) : sign i B * d (cut D B) +
      sign i (flip i B) * d (cut D (flip i B)) = (-1) * diff d i (cut D B) := by
    rw [sign_flip, id' B]
    conv_lhs => lhs; rhs; arg 1; rw [id B]
    cases h : B i <;> simp [diff, sign, h] <;> ring
  have e := pair i (fun B => sign i B * d (cut D B))
  simp only [point, scale] at e
  unfold effect
  linarith only [e]

def inside (d : Cube I → ℝ) (D : Cube I) :=
  ∑ i, if D i then (effect d D i)^2 else 0

theorem inside_le (d : Cube I → ℝ) (hd : ∀ x, |d x| ≤ 1) (D : Cube I) :
    inside d D ≤ 4 := by
  have b := level_one (fun B => d (cut D B)) (fun _ => hd _)
  refine le_trans ?_ (show 4 * (∑ i, (avg (fun B => sign i B * d (cut D B)))^2) ≤ 4
    from by linarith only [b])
  unfold inside
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  split
  · rename_i h
    rw [on_row d D i h]
    exact le_of_eq (by ring)
  · exact mul_nonneg (by norm_num) (sq_nonneg _)

#print axioms level_one
#print axioms inside_le
end Padding
