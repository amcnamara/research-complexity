import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Data.Fintype.Perm
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A completion fixes a common linear readout after eliminating
   the chosen cut wires.  Each repetition can permute anchors
   only within the classes left by this readout. -/
namespace PivotCuts
open Finset
variable {X I : Type} [Fintype X] [Fintype I] [DecidableEq X] [DecidableEq I]

theorem two (a b : ℕ) :
    (a+1).factorial * (b+1).factorial ≤ (a+b+1).factorial := by
  induction a with
  | zero => simp
  | succ a ih =>
    rw [Nat.factorial_succ (a+1), mul_assoc, show a+1+b+1=a+b+1+1 by omega, Nat.factorial_succ (a+b+1)]
    exact Nat.mul_le_mul (by omega) ih

omit [Fintype I] in
theorem many (s : Finset I) (f : I → ℕ) (hp : ∀ i ∈ s, 0 < f i) :
    ∏ i ∈ s, (f i).factorial ≤ ((∑ i ∈ s, (f i - 1)) + 1).factorial := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert x s hx ih =>
    rw [prod_insert hx,sum_insert hx]
    have p : 0 < f x := hp x (mem_insert_self _ _)
    have h := ih (fun i hi => hp i (mem_insert_of_mem hi))
    refine (Nat.mul_le_mul_left (f x).factorial h).trans ?_
    have e := two (f x-1) (∑ i ∈ s, (f i - 1))
    rwa [Nat.sub_add_cancel p] at e

abbrev Fibre (f : X → I) (i : I) := {x : X // f x = i}

theorem permCount (f : X → I) (onto : Function.Surjective f)
    (T : Finset (Equiv.Perm X))
    (same : ∀ a ∈ T, ∀ b ∈ T, ∀ x, f (a x) = f (b x)) :
    T.card ≤ (Fintype.card X - Fintype.card I + 1).factorial := by
  classical
  rcases T.eq_empty_or_nonempty with e|⟨b,hb⟩
  · simp [e]
  let encode (a : ↥T) (i : I) : Equiv.Perm (Fibre f i) :=
    { toFun := fun x => ⟨a.val (b.symm x.val), by
        rw [same _ a.property _ hb,b.apply_symm_apply,x.property]⟩
      invFun := fun x => ⟨b (a.val.symm x.val), by
        rw [same _ hb _ a.property,a.val.apply_symm_apply,x.property]⟩
      left_inv := by intro x; apply Subtype.ext; simp
      right_inv := by intro x; apply Subtype.ext; simp }
  have inj : Function.Injective encode := by
    intro a c h
    apply Subtype.ext
    apply Equiv.ext
    intro x
    have eq := congrArg (fun m : (i : I) → Equiv.Perm (Fibre f i) =>
      (m (f (b x)) ⟨b x, rfl⟩).val) h
    simpa [encode] using eq
  let size := fun i => Fintype.card (Fibre f i)
  have pos (i : I) : 0 < size i := by
    obtain ⟨x,h⟩ := onto i
    exact Fintype.card_pos_iff.mpr ⟨⟨x,h⟩⟩
  have tot : (∑ i, size i) = Fintype.card X := by
    simpa [size,Fibre,Fintype.card_subtype] using
      sum_card_fiberwise_eq_card_filter (univ : Finset X) (univ : Finset I) f
  have excess : (∑ i, (size i-1)) = Fintype.card X - Fintype.card I := by
    have eq : (∑ i, (size i-1)) + ∑ _i : I, 1 = ∑ i, size i := by
      rw [← sum_add_distrib]
      exact sum_congr rfl fun i _ => Nat.sub_add_cancel (pos i)
    rw [tot] at eq
    simp only [sum_const, card_univ, smul_eq_mul, mul_one] at eq
    omega
  have le : T.card ≤ ∏ i, (size i).factorial := by
    simpa only [Fintype.card_coe,Fintype.card_pi,Fintype.card_perm,size]
      using Fintype.card_le_of_injective encode inj
  rw [← excess]
  exact le.trans (many univ size (fun i _ => pos i))

section Linear
variable {V Y Z : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    [AddCommGroup Y] [Module ℝ Y]
    [AddCommGroup Z] [Module ℝ Z] [FiniteDimensional ℝ Z]

/-- The same subspace works for every substitution at the marked wires.
    Only independence after the substitution is required. -/
theorem retain (base : V →ₗ[ℝ] Y) (ports : V →ₗ[ℝ] Z) (restore : Z →ₗ[ℝ] Y)
    (inj : Function.Injective (fun v => base v + restore (ports v))) :
    Module.finrank ℝ V ≤ Module.finrank ℝ Z +
      Module.finrank ℝ (LinearMap.range (base.comp (LinearMap.ker ports).subtype)) := by
  have h : Function.Injective (base.comp (LinearMap.ker ports).subtype) := by
    intro x y hxy
    apply Subtype.ext
    apply inj
    have hx := LinearMap.mem_ker.mp x.property
    have hy := LinearMap.mem_ker.mp y.property
    change base x.val + restore (ports x.val) = base y.val + restore (ports y.val)
    rw [hx,hy]
    exact congrArg (fun a => a + restore 0) (show base x.val = base y.val from hxy)
  rw [LinearMap.finrank_range_of_inj h]
  have rank := ports.finrank_range_add_finrank_ker
  have bound := Submodule.finrank_le (LinearMap.range ports)
  omega
end Linear

theorem mask (w z : ℝ) (h : w < -|z| ∨ |z| < w) :
    max (w+z) 0 - max w 0 = if 0 < w then z else 0 := by
  rcases h with a|a
  · rw [max_eq_right (by linarith [le_abs_self z]),max_eq_right (by linarith [abs_nonneg z]),
      if_neg (by linarith [abs_nonneg z])]
    ring
  · rw [max_eq_left (by linarith [neg_le_abs z]),max_eq_left (by linarith [abs_nonneg z]),
      if_pos (by linarith [abs_nonneg z])]
    ring

theorem crossing (u d m : ℝ) :
    u^2 + (m-u)*(u+d)-m^2 = (m-u)*(d-m) := by ring

section Count
variable {A B : Type} [Fintype B] [DecidableEq B]

/-- Swapping just the tied bits is a bijection on the two bit strings. -/
def mix (t x y : A → Bool) : A → Bool := fun i => if t i then x i else y i

theorem recover (t x y : A → Bool) :
    mix t (mix t x y) (mix t y x) = x := by
  funext i
  unfold mix
  split_ifs <;> rfl

/-- A cheap pair is an assignment with a provisional string of tie
    choices. Each has at least a fraction 1/D successful completions.
    For each resulting pair of strings there are at most H assignments. -/
theorem incidence (T : Finset A) (good : A → Finset B)
    (success : A → B → Finset B) (H D : ℕ)
    (manySuccess : ∀ a ∈ T, ∀ x ∈ good a, Fintype.card B ≤ D * (success a x).card)
    (swap : A → Equiv.Perm (B × B))
    (few : ∀ z : B × B, (T.filter fun a =>
      ((swap a) z).2 ∈ success a ((swap a) z).1).card ≤ H) :
    (∑ a ∈ T, (good a).card) * Fintype.card B ≤ D * (Fintype.card B * Fintype.card B * H) := by
  classical
  let f (a : A) (p : B × B) : ℕ := if p.2 ∈ success a p.1 then 1 else 0
  have row (a : A) (ha : a ∈ T) :
      (good a).card * Fintype.card B ≤ D * ∑ z : B × B, f a (swap a z) := by
    rw [Equiv.sum_comp, Fintype.sum_prod_type]
    calc
      _ = ∑ _x ∈ good a, Fintype.card B := by simp
      _ ≤ ∑ x ∈ good a, D * (success a x).card := sum_le_sum fun x hx => manySuccess a ha x hx
      _ ≤ ∑ x : B, D * (success a x).card := sum_le_sum_of_subset (subset_univ _)
      _ = _ := by
        rw [← mul_sum]
        simp [f]
  rw [sum_mul]
  refine (sum_le_sum row).trans ?_
  rw [← mul_sum,sum_comm]
  apply Nat.mul_le_mul_left
  calc
    _ ≤ ∑ _z : B × B, H := by
      apply sum_le_sum
      intro z _
      simpa only [f, ← card_filter] using few z
    _ = _ := by simp [Fintype.card_prod]

#print axioms recover
#print axioms incidence
end Count

#print axioms two
#print axioms many
#print axioms permCount
#print axioms retain
#print axioms mask
#print axioms crossing
end PivotCuts
