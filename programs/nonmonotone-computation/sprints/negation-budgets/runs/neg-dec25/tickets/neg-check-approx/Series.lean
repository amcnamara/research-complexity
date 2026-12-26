import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/- Degree in the integer displacement, by forward differences. Formal
   series coefficients in the auxiliary variable are functions on Nat.
   The two numerator and two denominator slopes are affine in the step. -/
noncomputable section
namespace ApproxCheck
abbrev Seq := ℕ → ℝ

def step (f : Seq) (a : ℕ) := f (a+1) - f a
def nextTerm (f : Seq) (a : ℕ) := f (a+1)

def low : ℕ → Seq → Prop
  | 0, f => ∀ a, f (a+1) = f a
  | n+1, f => low n (step f)

variable {n : ℕ} {f g : Seq}

theorem low.add (hf : low n f) (hg : low n g) : low n (fun a => f a + g a) := by
  induction n generalizing f g with
  | zero =>
    rw [low] at hf hg ⊢
    intro a
    rw [hf, hg]
  | succ n ih =>
    rw [low] at hf hg ⊢
    have e : step (fun a => f a + g a) = fun a => step f a + step g a := by
      funext a; unfold step; ring
    rw [e]
    exact ih hf hg

theorem low.sub (hf : low n f) (hg : low n g) : low n (fun a => f a - g a) := by
  induction n generalizing f g with
  | zero =>
    rw [low] at hf hg ⊢
    intro a
    rw [hf,hg]
  | succ n ih =>
    rw [low] at hf hg ⊢
    have e : step (fun a => f a - g a) = fun a => step f a - step g a := by
      funext a; unfold step; ring
    rw [e]
    exact ih hf hg

theorem low.shift (hf : low n f) : low n (nextTerm f) := by
  induction n generalizing f with
  | zero =>
    rw [low] at hf ⊢
    exact fun a => hf (a+1)
  | succ n ih =>
    rw [low] at hf ⊢
    exact ih hf

theorem low.raise (hf : low n f) : low (n+1) f := by
  rw [low]
  exact hf.shift.sub hf

theorem low.flat (hf : low n f) (hg : low 0 g) : low n (fun a => g a * f a) := by
  rw [low] at hg
  induction n generalizing f with
  | zero =>
    rw [low] at hf ⊢
    intro a
    rw [hf, hg]
  | succ n ih =>
    rw [low] at hf ⊢
    have e : step (fun a => g a * f a) = fun a => g a * step f a := by
      funext a; simp only [step, hg]; ring
    rw [e]
    exact ih hf

theorem low.linear (hf : low n f) (hg : low 1 g) : low (n+1) (fun a => g a * f a) := by
  rw [low] at hg
  have e (u : Seq) : step (fun a => g a * u a) =
      fun a => step g a * nextTerm u a + g a * step u a := by
    funext a; unfold step nextTerm; ring
  rw [low]
  induction n generalizing f with
  | zero =>
    rw [e]
    have z : step f = fun _ => 0 := by
      rw [low] at hf
      funext a; unfold step; rw [hf, sub_self]
    rw [z]
    simpa using hf.shift.flat hg
  | succ n ih =>
    have h : low n (step f) := hf
    have u : low (n+1) (fun a => g a * step f a) := ih h
    rw [e]
    exact (hf.shift.flat hg).add u

/-- Coefficient of order 2 or greater contributed by two affine factors. -/
def two (u v f g : Seq) (a : ℕ) :=
  (u a + v a) * g a + u a * (v a * f a)

theorem two_degree {u v : Seq} (hu : low 1 u) (hv : low 1 v)
    (hf : low n f) (hg : low (n+2) g) :
    low (n+3) (two u v f g) :=
  (hg.linear (hu.add hv)).add (((hf.linear hv).linear hu).raise)

/-- Compare coefficients in D_a F_(a+1) = N_a F_a, with both N_a and
    D_a products of two factors of constant coefficient one. -/
theorem coefficients (F : ℕ → Seq) {u v x y : Seq}
    (hu : low 1 u) (hv : low 1 v) (hx : low 1 x) (hy : low 1 y)
    (base : low 0 (F 0))
    (one : step (F 1) = fun a => (u a + v a) * F 0 a - (x a + y a) * nextTerm (F 0) a)
    (more : ∀ j, step (F (j+2)) = fun a =>
      two u v (F j) (F (j+1)) a - two x y (nextTerm (F j)) (nextTerm (F (j+1))) a)
    (r : ℕ) : low (2*r) (F r) := by
  induction r using Nat.strong_induction_on with
  | h r ih =>
    match r with
    | 0 => exact base
    | 1 =>
      change low 1 (step (F 1))
      rw [one]
      exact (base.linear (hu.add hv)).sub (base.shift.linear (hx.add hy))
    | j+2 =>
      have a := ih j (by omega)
      have b : low (2*j+2) (F (j+1)) := by
        rw [show 2*j+2 = 2*(j+1) by omega]; exact ih _ (by omega)
      rw [show 2*(j+2) = (2*j+3)+1 by omega, low, more]
      exact (two_degree hu hv a b).sub (two_degree hx hy a.shift b.shift)

open Finset

/-- Build the Newton basis representation by antidifferencing. -/
theorem newton (hf : low n f) :
    ∃ c : Seq, ∀ a : ℕ, f a = ∑ i ∈ range (n+1), c i * (a.choose i : ℝ) := by
  induction n generalizing f with
  | zero =>
    rw [low] at hf
    refine ⟨fun _ => f 0, fun a => ?_⟩
    simp only [zero_add, range_one, sum_singleton, Nat.choose_zero_right, Nat.cast_one, mul_one]
    induction a with
    | zero => rfl
    | succ a ih => exact (hf a).trans ih
  | succ n ih =>
    rw [low] at hf
    obtain ⟨c, hc⟩ := ih hf
    let d : Seq := fun j => if j=0 then f 0 else c (j-1)
    refine ⟨d, fun a => ?_⟩
    rw [sum_range_succ']
    simp only [d, Nat.succ_ne_zero, if_false, Nat.add_sub_cancel, if_true,
      Nat.choose_zero_right, Nat.cast_one, mul_one]
    induction a with
    | zero => simp
    | succ a ih =>
      have h := hc a
      unfold step at h
      simp only [Nat.choose_succ_succ, Nat.cast_add, mul_add, sum_add_distrib]
      rw [← h, add_assoc, ← ih, sub_add_cancel]

/-- Any signed interpolation rule reproducing the indicated binomial
    moments therefore cancels the corresponding prefix coefficients. -/
theorem interpolate (hf : low n f) (s : Finset ℕ) (w : Seq)
    (law : ∀ i ≤ n, ∑ a ∈ s, w a * (a.choose i : ℝ) = ((0:ℕ).choose i : ℝ)) :
    ∑ a ∈ s, w a * f a = f 0 := by
  obtain ⟨c, hc⟩ := newton hf
  simp only [hc, mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i hi
  rw [← law i (Nat.le_of_lt_succ (mem_range.mp hi)), mul_sum]
  apply sum_congr rfl
  intro a _
  ring

#print axioms newton
#print axioms interpolate
#print axioms coefficients
end ApproxCheck
