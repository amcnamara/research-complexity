import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Basic
import Mathlib.Data.Finset.Insert

/-! Local comparisons on the mixed cube in local.md. A recipe is a choice of
directions with every label light. Natural indices allow implementations to
list the other labels with repetitions. -/
namespace Completion
open Finset
open scoped Classical
noncomputable section

abbrev Word (b : ℕ) := Fin b → ZMod 2

/-- One component with at most K relevant pins. The directions induce
an additive map to its vector of pin changes. -/
theorem interpolate (K d : ℕ) (larger : K < d) (L : Word d → Word K)
    (add : ∀ u v, L (u+v) = L u + L v) (zero : L 0 = 0)
    (base : Word K) (f : Word K → ZMod 2) :
    f base = ∑ u ∈ (univ : Finset (Word d)).erase 0, f (base + L u) := by
  have sz : Fintype.card (Word K) < Fintype.card (Word d) := by
    simp only [Word, Fintype.card_fun, Fintype.card_fin, ZMod.card]
    exact pow_lt_pow_right₀ (by decide) larger
  obtain ⟨u,v,ne,e⟩ := Fintype.exists_ne_map_eq_of_card_lt L sz
  have two : ∀ a : ZMod 2, a+a=0 := by decide
  have twice (m) (a : Word m) : a+a=0 := by
    funext i
    exact two (a i)
  let k := u+v
  have nk : k ≠ 0 := by
    intro h
    apply ne
    have p : (u+v)+v=(0:Word d)+v := congrArg (· + v) h
    rwa [add_assoc, twice, add_zero, zero_add] at p
  have lk : L k = 0 := by rw [show k = u+v from rfl, add, e, twice]
  have all : (∑ a, f (base + L a)) = 0 := by
    apply sum_involution (fun a _ => a+k)
    · intro a _
      rw [add, lk, add_zero, two]
    · intro a _ _
      exact fun h => nk (add_left_cancel (h.trans (add_zero a).symm))
    · intro a _
      exact mem_univ _
    · intro a _
      rw [add_assoc, twice, add_zero]
  rw [← add_sum_erase univ _ (mem_univ 0), zero, add_zero] at all
  exact (add_left_cancel (all.trans (two (f base)).symm)).symm

variable {I Z O C : Type}

structure Test (I Z O C : Type) where
  good : Z → C → Prop
  run : Z → C → (I → Bool) → O
  extend : ∀ z c c', good z c → good z c' → ∀ x, ∃ v,
    run z c x = v ∧ run z c' x = v
  existsGood : ∀ z, ∃ c, good z c

def full (T : Test I Z O C) (x : I → Bool) (z : Z) :=
  T.run z (Classical.choose (T.existsGood z)) x

theorem unique (T : Test I Z O C) (x : I → Bool) (z : Z) (c : C)
    (hc : T.good z c) : full T x z = T.run z c x := by
  obtain ⟨v, hv, hv'⟩ := T.extend z _ c (Classical.choose_spec (T.existsGood z)) hc x
  exact hv.trans hv'.symm

def cold (T : Test I Z O C) (i : I) :=
  ∀ z, ∃ c, T.good z c ∧ ∀ x y : I → Bool,
    (∀ j, j ≠ i → x j = y j) → T.run z c x = T.run z c y

theorem step (T : Test I Z O C) (i : I) (hi : cold T i) (x y : I → Bool)
    (same : ∀ j, j ≠ i → x j = y j) : full T x = full T y := by
  funext z
  obtain ⟨c,hc,agree⟩ := hi z
  rw [unique T x z c hc, unique T y z c hc, agree x y same]

theorem chain [DecidableEq I] (T : Test I Z O C) (U : Finset I)
    (hu : ∀ i ∈ U, cold T i) (x y : I → Bool)
    (same : ∀ j ∉ U, x j = y j) : full T x = full T y := by
  induction U using Finset.induction_on generalizing x with
  | empty =>
    have h : x = y := funext fun j => same j (by simp)
    rw [h]
  | @insert i U _ ih =>
    let v (j : I) := if j = i then y i else x j
    refine (step T i (hu i (mem_insert_self _ _)) x v ?_).trans ?_
    · intro j hj
      simp [v,hj]
    · refine ih (fun j hj => hu j (mem_insert_of_mem hj)) v ?_
      intro j hj
      by_cases h : j = i
      · simp [v,h]
      · simp [v,h,same j (by simp [h,hj])]

/-- Different possible common extensions are allowed for every pair of
recipes, even at a fixed argument. -/
def fromExtensions (good : Z → C → Prop) (run : Z → C → (I → Bool) → O)
    (ok : (Z → O) → Prop)
    (realize : ∀ z c c', good z c → good z c' → ∀ x, ∃ F, ok F ∧
      run z c x = F z ∧ run z c' x = F z)
    (existsGood : ∀ z, ∃ c, good z c) : Test I Z O C where
  good := good
  run := run
  extend := by
    intro z c c' h h' x
    obtain ⟨F,_,p,q⟩ := realize z c c' h h' x
    exact ⟨F z,p,q⟩
  existsGood := existsGood

#print axioms interpolate
#print axioms unique
#print axioms step
#print axioms chain
end
end Completion
