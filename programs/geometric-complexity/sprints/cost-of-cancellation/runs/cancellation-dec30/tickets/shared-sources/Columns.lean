import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset

namespace SharedSources
open Finset

/-- The domains are selector columns. Use the last C column D as
reference instead of taking consecutive differences. -/
theorem directKernels {I V W : Type} [AddCommGroup V] [AddCommGroup W]
    (is : Finset I) (B D : V →+ W) (C : I → V →+ W)
    (inj : ∀ f : I → V, (∑ i ∈ is, (C i (f i) - D (f i))) = 0 →
        ∀ i ∈ is, f i = 0)
    (v : I → V) (z : V)
    (ker : ∀ i ∈ is, C i (v i) = B (v i))
    (last : D z = B z) (total : (∑ i ∈ is, v i) + z = 0) :
    (∀ i ∈ is, v i = 0) ∧ z = 0 := by
  have neg : (∑ i ∈ is, v i) = -z := eq_neg_of_add_eq_zero_left total
  have first : ∀ i ∈ is, v i = 0 := by
    apply inj
    rw [sum_sub_distrib, sum_congr rfl ker, ← map_sum, ← map_sum, neg,
      map_neg, map_neg, last, sub_self]
  rw [sum_eq_zero first, zero_add] at total
  exact ⟨first, total⟩

/-- Subcube count after the bound on the number of orders certified
by each formal word. No chosen word needs to be realizable. -/
theorem subcubePrice {A G : Type} [Fintype G] [DecidableEq G]
    (orders : Finset A) (paid : A → Finset G) (truth : A → G → Bool) (cap : ℕ)
    (bound : ∀ w : G → Bool, (orders.filter
      (fun u => ∀ i ∈ paid u, w i = truth u i)).card ≤ cap) :
    ∑ u ∈ orders, 2 ^ (Fintype.card G - (paid u).card) ≤
      2 ^ Fintype.card G * cap := by
  classical
  let good (u : A) (w : G → Bool) : Prop := ∀ i ∈ paid u, w i = truth u i
  calc
    _ ≤ ∑ u ∈ orders, ∑ w : G → Bool, if good u w then (1:ℕ) else 0 := by
      apply sum_le_sum
      intro u _
      let mask (f : ↥(paid u)ᶜ → Bool) : G → Bool :=
        fun i => if h : i ∈ paid u then truth u i else f ⟨i,mem_compl.mpr h⟩
      let send : (↥(paid u)ᶜ → Bool) → ↥(univ.filter (good u)) :=
        fun f => ⟨mask f, mem_filter.mpr ⟨mem_univ _, fun i hi => dif_pos hi⟩⟩
      have faithful : Function.Injective send := by
        intro f g e
        funext i
        have val : mask f = mask g := congrArg Subtype.val e
        simpa only [mask, dif_neg (mem_compl.mp i.property)] using congrFun val i.val
      rw [← sum_filter]
      simpa only [Fintype.card_fun, Fintype.card_bool, Fintype.card_coe,
        card_compl, sum_const, nsmul_eq_mul, mul_one] using
          Fintype.card_le_of_injective send faithful
    _ ≤ ∑ _w : G → Bool, cap := by
      rw [sum_comm]
      apply sum_le_sum
      intro w _
      rw [← sum_filter]
      simpa [good] using bound w
    _ = _ := by simp

#print axioms directKernels
#print axioms subcubePrice
end SharedSources
