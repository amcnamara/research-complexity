import Mathlib.Combinatorics.SetFamily.FourFunctions
import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Tactic

/-!
A fixed additive subgroup W contains all columns of the available
clause restrictions. The sibling subtree is used in both directions.
The last lemma applies positive association to a dimension budget.
-/
namespace PyramidStacks

variable {V E : Type*} [AddCommGroup E]

/-- S is the set of positions already guaranteed present, P the allowed
superset on the current path. A stored site needs no recursive work. -/
inductive Tree (edge : V → V → V → Prop) (leaf : V → Prop) (S : Set V)
    (allowed : Set V → Prop) : V → Set V → Prop
  | saved {v P} (mem : v ∈ S) : Tree edge leaf S allowed v P
  | base {v P} (isleaf : leaf v) (may : allowed (insert v P)) :
      Tree edge leaf S allowed v P
  | fork {v a b P} (rule : edge v a b)
      (may : allowed (insert v (insert a (insert b P))))
      (left : Tree edge leaf S allowed a (insert v (insert a (insert b P))))
      (right : Tree edge leaf S allowed b (insert v (insert a (insert b P)))) :
      Tree edge leaf S allowed v P

theorem discharge {edge : V → V → V → Prop} {leaf : V → Prop} {S : Set V}
    {allowed : Set V → Prop} {v : V} {P : Set V}
    (proof : Tree edge leaf S allowed v P) (c : Set V → E) (W : AddSubgroup E)
    (base : ∀ x T R, leaf x → allowed R → insert x T ⊆ R → c T - c (insert x T) ∈ W)
    (step : ∀ x a b T R, edge x a b → allowed R → insert x T ⊆ R →
        a ∈ T → b ∈ T → c T - c (insert x T) ∈ W)
    (T : Set V) (lo : S ⊆ T) (hi : T ⊆ P) :
    c T - c (insert v T) ∈ W := by
  induction proof generalizing T with
  | saved mem =>
    rw [Set.insert_eq_of_mem (lo mem), sub_self]
    exact W.zero_mem
  | base lf ok => exact base _ _ _ lf ok (Set.insert_subset_insert hi)
  | @fork x a b R rule ok _ _ left right =>
    have pad : T ⊆ insert x (insert a (insert b R)) :=
      hi.trans ((Set.subset_insert b R).trans
        ((Set.subset_insert a _).trans (Set.subset_insert x _)))
    have xa := Set.insert_subset (by simp : a ∈ insert x (insert a (insert b R))) pad
    have xx := Set.insert_subset (by simp : x ∈ insert x (insert a (insert b R))) pad
    have extend := lo.trans (Set.subset_insert x T)
    have h₁ := left T lo pad
    have h₂ := right (insert a T) (lo.trans (Set.subset_insert a T)) xa
    have h₃ := step x a b (insert b (insert a T)) _ rule ok
        (Set.insert_subset (by simp) (Set.insert_subset (by simp) xa)) (by simp) (by simp)
    have h₄ := right (insert a (insert x T)) (extend.trans (Set.subset_insert a _))
        (Set.insert_subset (by simp) xx)
    have h₅ := left (insert x T) extend xx
    have perm : insert x (insert b (insert a T)) = insert b (insert a (insert x T)) := by
      ext
      simp only [Set.mem_insert_iff]
      tauto
    rw [perm] at h₃
    convert W.sub_mem (W.sub_mem (W.add_mem (W.add_mem h₁ h₂) h₃) h₄) h₅ using 1
    abel

open Finset
/-- A high-probability increasing event preserves at least half the weighted
sum of an increasing dimension. Bound it there by a local charge. -/
theorem budget {α : Type*} [Fintype α] [DistribLattice α]
    (μ f g cost : α → ℕ)
    (product : ∀ a b, μ a * μ b = μ (a ⊓ b) * μ (a ⊔ b))
    (inc : Monotone f) (good : Monotone g)
    (total : 0 < ∑ i, μ i)
    (half : ∑ i, μ i ≤ 2 * ∑ i, μ i * g i)
    (bound : ∀ i, f i * g i ≤ cost i) :
    (∑ i, μ i * f i) ≤ 2 * ∑ i, μ i * cost i := by
  have corr : (∑ a, μ a * f a) * ∑ a, μ a * g a ≤
      (∑ a, μ a) * ∑ a, μ a * (f a * g a) :=
    fkg (f := f) (g := g) (μ := μ) (fun _ => Nat.zero_le _) (fun _ => Nat.zero_le _)
      (fun _ => Nat.zero_le _) inc good (fun a b => le_of_eq (product a b))
  have h := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => Nat.mul_le_mul_left (μ i) (bound i))
  apply Nat.le_of_mul_le_mul_left _ total
  calc
    _ ≤ (2 * ∑ i, μ i * g i) * (∑ i, μ i * f i) := Nat.mul_le_mul_right _ half
    _ = 2 * ((∑ i, μ i * f i) * ∑ i, μ i * g i) := by ring
    _ ≤ 2 * ((∑ i, μ i) * ∑ i, μ i * cost i) :=
      Nat.mul_le_mul_left 2 (corr.trans (Nat.mul_le_mul_left _ h))
    _ = _ := by ring

#print axioms discharge
#print axioms budget
end PyramidStacks
