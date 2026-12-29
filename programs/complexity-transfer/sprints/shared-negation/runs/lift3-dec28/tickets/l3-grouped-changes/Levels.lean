import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Module.Pi
import Mathlib.LinearAlgebra.Dual.Lemmas

/-! The prefix exceptions in (21)–(24). Use arbitrary labels for
prefix vertices, so a path can list the appropriate parent and digit at
each level regardless of how other branches are represented. -/
namespace GroupedLevels
open Finset
variable {P I V : Type*} [DecidableEq I] [Fintype I] {j : ℕ}

def hit (T : P → Finset I) (path : Fin j → P × I) : Prop :=
  ∃ i, (path i).2 ∈ T (path i).1

omit [Fintype I] in
theorem combine (U W : P → Finset I) (a b : ℕ)
    (u : ∀ p, (U p).card ≤ a) (w : ∀ p, (W p).card ≤ b) :
    ∃ T : P → Finset I, (∀ p, (T p).card ≤ a+b) ∧
      ∀ path : Fin j → P × I, hit U path ∨ hit W path → hit T path := by
  refine ⟨fun p ↦ U p ∪ W p,fun p ↦ (card_union_le _ _).trans (Nat.add_le_add (u p) (w p)),?_⟩
  rintro path (⟨i,h⟩ | ⟨i,h⟩)
  · exact ⟨i,mem_union.mpr (.inl h)⟩
  · exact ⟨i,mem_union.mpr (.inr h)⟩

/-- Uniform across all paths. A different prefix may account for
an affected leaf in every one of the contributing trees. -/
theorem vote (voters : Finset V) (pos : 0 < voters.card)
    (trees : V → P → Finset I) (z : ℕ)
    (small : ∀ a ∈ voters, ∀ p, (trees a p).card ≤ z) :
    ∃ T : P → Finset I, (∀ p, (T p).card ≤ 4*j*z) ∧
      ∀ path : Fin j → P × I, ∀ bad ⊆ voters,
        voters.card ≤ 4*bad.card → (∀ a ∈ bad, hit (trees a) path) → hit T path := by
  classical
  let mark (p : P) (x : I) (a : V) : ℕ := if x ∈ trees a p then 1 else 0
  let n (p : P) (x : I) := ∑ a ∈ voters, mark p x a
  let T (p : P) := univ.filter fun x ↦ voters.card ≤ 4*j*n p x
  refine ⟨T,?_,?_⟩
  · intro p
    have count : ∑ x ∈ T p, n p x ≤ voters.card * z := by
      unfold n
      rw [sum_comm]
      calc
        _ ≤ ∑ _a ∈ voters, z := by
          apply sum_le_sum
          intro a ha
          have h : ∑ x ∈ T p, mark p x a ≤ ∑ x : I, mark p x a :=
            sum_le_sum_of_subset (subset_univ _)
          apply h.trans
          simpa [mark] using small a ha p
        _ = _ := by simp
    have bound : ∑ _x ∈ T p, voters.card ≤ ∑ x ∈ T p, 4*j*n p x :=
      sum_le_sum fun _ hx ↦ (mem_filter.mp hx).2
    rw [sum_const, smul_eq_mul, ← mul_sum] at bound
    apply Nat.le_of_mul_le_mul_right _ pos
    nlinarith [Nat.mul_le_mul_left (4*j) count]
  · intro path bad sub many fail
    apply Classical.byContradiction
    intro avoid
    have upper (i : Fin j) : 4*j*n (path i).1 (path i).2 < voters.card := by
      apply lt_of_not_ge
      intro h
      exact avoid ⟨i,mem_filter.mpr ⟨mem_univ _,h⟩⟩
    have lower : bad.card ≤ ∑ i, n (path i).1 (path i).2 := by
      unfold n
      rw [sum_comm]
      calc
        _ = ∑ _a ∈ bad, (1 : ℕ) := by simp
        _ ≤ ∑ a ∈ bad, ∑ i, mark (path i).1 (path i).2 a := by
          apply sum_le_sum
          intro a ha
          obtain ⟨i,h⟩ := fail a ha
          have one : mark (path i).1 (path i).2 a = 1 := by simp [mark,h]
          exact one ▸ (single_le_sum (f := fun k ↦ mark (path k).1 (path k).2 a)
            (fun _ _ ↦ Nat.zero_le _) (mem_univ i))
        _ ≤ _ := sum_le_sum_of_subset sub
    have hj : 0 < j := by
      apply Classical.byContradiction
      intro hn
      have j0 : j = 0 := by omega
      subst j
      obtain ⟨a,ha⟩ := card_pos.mp (show 0 < bad.card from by omega)
      obtain ⟨i,_⟩ := fail a ha
      exact Fin.elim0 i
    have step : (∑ i, (4*j*n (path i).1 (path i).2 + 1)) ≤ ∑ _i : Fin j, voters.card :=
      sum_le_sum fun i _ ↦ upper i
    rw [sum_add_distrib, ← mul_sum] at step
    simp only [sum_const, card_univ, Fintype.card_fin, smul_eq_mul, mul_one] at step
    nlinarith [Nat.mul_le_mul_left j (many.trans (Nat.mul_le_mul_left 4 lower))]

theorem charge_link (s r : ℕ) :
    s*(s*r^2 + s*r*r + s*r^2) = 3*(s*r)^2 := by ring

theorem vertical (s r p n : ℕ) :
    n*p*(n*s*r^2) = r*(n^2*s*(p*r)) := by ring

/-- In (26) the child equations add combinations of the current frame.
Composing the parent section with the new frame and restricting the coefficient
space suffices to cover the entire new image. No new ambient lifts are needed. -/
theorem descent {K E F G W R A : Type*} [Field K] [AddCommGroup E] [Module K E]
    [AddCommGroup F] [Module K F] [AddCommGroup G] [Module K G]
    [AddCommGroup W] [Module K W] [AddCommGroup R] [Module K R]
    [AddCommGroup A] [Module K A]
    (D : E →ₗ[K] W) (J : E →ₗ[K] F) (U : A →ₗ[K] E)
    (zero : ∀ a, D (U a) = 0)
    (rep : ∀ x, D x = 0 → ∃ a, J (U a) = J x)
    (add : F →ₗ[K] R) (L : F →ₗ[K] G) :
    {y : G | ∃ x, D x = 0 ∧ add (J x) = 0 ∧ L (J x) = y} =
    {y : G | ∃ a, add (J (U a)) = 0 ∧ L (J (U a)) = y} := by
  ext y
  constructor
  · rintro ⟨x,hD,hA,hL⟩
    obtain ⟨a,e⟩ := rep x hD
    exact ⟨a,(congrArg add e).trans hA,(congrArg L e).trans hL⟩
  · rintro ⟨a,hA,hL⟩
    exact ⟨U a,zero a,hA,hL⟩

#print axioms descent
#print axioms combine
#print axioms vote
#print axioms charge_link
#print axioms vertical
end GroupedLevels
