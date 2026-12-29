import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! Necessary costs for actual joint requests. No randomness or independence
hypothesis is needed after the counts and generating sets are supplied. -/
namespace JointAdverse

theorem fewUnseen (n r c z a b l H J : ℕ)
    (rank : 4*r = n) (middle : 1000*c ≤ 1000*z+n)
    (early : 45*n ≤ 100*H) (late : 8*n ≤ 100*J)
    (split : H ≤ b+c) (wild : J ≤ a+l) (seen : a ≤ c) :
    2*n + 100*r ≤ 100*a + 30*b + 200*l + 100*z := by omega

theorem manyUnseen (n a b : ℕ) (wild : n ≤ 10*(a+b)) :
    3*n ≤ 100*a + 30*b := by omega

/-- The generators are selected among actual sparse fresh sums.
Every required index occurs in a signal in their span. -/
theorem supportBound {I K : Type*} [Field K]
    (need : Finset I) (G : Finset (I → K)) (supp : (I → K) → Finset I)
    (b D : ℕ) (small : ∀ x ∈ G, (supp x).card ≤ b)
    (valid : ∀ x ∈ G, ∀ i, x i ≠ 0 → i ∈ supp x)
    (dimBound : G.card ≤ D+1)
    (required : ∀ i ∈ need, ∃ x ∈ Submodule.span K (G : Set (I → K)), x i ≠ 0) :
    need.card ≤ b*(D+1) := by
  classical
  have cover : need ⊆ G.biUnion supp := by
    intro i hi
    obtain ⟨x,hx,nz⟩ := required i hi
    by_contra miss
    apply nz
    clear nz
    induction hx using Submodule.span_induction with
    | mem y hy =>
        by_contra notZero
        exact miss (Finset.mem_biUnion.mpr ⟨y,hy,valid y hy i notZero⟩)
    | zero => rfl
    | add x y _ _ hx hy => simp [hx,hy]
    | smul a x _ hx => simp [hx]
  exact (Finset.card_le_card cover).trans
    ((Finset.card_biUnion_le_card_mul G supp b small).trans
      (by rw [Nat.mul_comm b]; exact Nat.mul_le_mul_right b dimBound))

/-- On a nonempty space of short words, each active index lies in
half the words by toggling. Count the incidences in the other order. -/
theorem shortUnion {I : Type*} [DecidableEq I]
    (C : Finset (Finset I)) (Z : Finset I) (s : ℕ) (nonempty : C.Nonempty)
    (short : ∀ x ∈ C, x.card < s)
    (balanced : ∀ i ∈ Z, 2*(∑ x ∈ C, if i ∈ x then 1 else 0) = C.card) :
    Z.card < 2*s := by
  classical
  have each (x : Finset I) (hx : x ∈ C) :
      (∑ i ∈ Z, if i ∈ x then 1 else 0) < s := by
    rw [← Finset.sum_filter, Finset.sum_const, smul_eq_mul, mul_one]
    exact lt_of_le_of_lt (Finset.card_le_card
      (show Z.filter (· ∈ x) ⊆ x from fun _ hi ↦ (Finset.mem_filter.mp hi).2)) (short x hx)
  have h := Finset.sum_lt_sum_of_nonempty nonempty each
  rw [Finset.sum_comm, Finset.sum_const, smul_eq_mul] at h
  have bound := Nat.mul_lt_mul_of_pos_left h (show 0 < 2 by decide)
  rw [Finset.mul_sum, Finset.sum_congr rfl balanced,
    Finset.sum_const, smul_eq_mul] at bound
  apply lt_of_mul_lt_mul_right _ (Nat.zero_le C.card)
  nlinarith

#print axioms fewUnseen
#print axioms manyUnseen
#print axioms supportBound
#print axioms shortUnion
end JointAdverse
