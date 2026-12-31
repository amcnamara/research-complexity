import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace ApexStrict
open Finset Module

variable {V I X : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
  [DecidableEq I]

/-- Count different supports of at most t strict rows. Neither the number of
    rows nor their rank away from U enters the bound. -/
theorem sparse (a : I → V →ₗ[ℝ] ℝ) (v : X → V) (b : Finset I) (s : Finset X)
    (U : Submodule ℝ V) (d t : ℕ) (hr : finrank ℝ U ≤ d)
    (hv : ∀ x ∈ s, v x ∈ U)
    (hw : ∀ x ∈ s, (b.filter fun i => a i (v x) ≠ 0).card ≤ t)
    (hd : ∀ x ∈ s, ∀ y ∈ s, (∀ i ∈ b, a i (v x) = 0 ↔ a i (v y) = 0) → x = y) :
    s.card ≤ (d + t).choose d := by
  classical
  induction b using Finset.induction_on generalizing s U d t with
  | empty =>
    have h : s.card ≤ 1 := card_le_one.mpr fun x hx y hy =>
      hd x hx y hy (by simp)
    exact h.trans (Nat.choose_pos (Nat.le_add_right d t))
  | @insert i b hi ih =>
    by_cases hz : ∀ x ∈ s, a i (v x) = 0
    · refine ih s U d t hr hv ?_ ?_
      · intro x hx
        simpa [filter_insert, hz x hx] using hw x hx
      · intro x hx y hy he
        exact hd x hx y hy (by simpa [hz x hx, hz y hy] using he)
    push_neg at hz
    obtain ⟨x, hx, nx⟩ := hz
    let W := U ⊓ LinearMap.ker (a i)
    have lt : W < U := by
      refine lt_of_le_of_ne inf_le_left ?_
      intro eq
      have h : U ≤ W := le_of_eq eq.symm
      exact nx (LinearMap.mem_ker.mp (Submodule.mem_inf.mp (h (hv x hx))).2)
    have drop := lt_of_lt_of_le (Submodule.finrank_lt_finrank_of_lt lt) hr
    have hix : i ∉ b.filter (fun j => a j (v x) ≠ 0) := by simp [hi]
    have cost := hw x hx
    rw [filter_insert, if_pos nx, card_insert_of_not_mem hix] at cost
    cases d with
    | zero => omega
    | succ d =>
      cases t with
      | zero => omega
      | succ t =>
        let p := fun x => a i (v x) = 0
        rw [← filter_card_add_filter_neg_card_eq_card p,
          show d.succ + t.succ = (d + t.succ).succ by omega, Nat.choose_succ_succ]
        refine Nat.add_le_add (ih _ W d t.succ (Nat.le_of_lt_succ drop) ?_ ?_ ?_) ?_
        · intro y hy
          obtain ⟨ys, ey⟩ := mem_filter.mp hy
          exact Submodule.mem_inf.mpr ⟨hv y ys, LinearMap.mem_ker.mpr ey⟩
        · intro y hy
          obtain ⟨ys, ey⟩ := mem_filter.mp hy
          change a i (v y) = 0 at ey
          simpa [filter_insert, ey] using hw y ys
        · intro y hy z hZ he
          obtain ⟨ys, ey⟩ := mem_filter.mp hy
          obtain ⟨zs, ez⟩ := mem_filter.mp hZ
          exact hd y ys z zs (by rw [Finset.forall_mem_insert]; exact ⟨iff_of_true ey ez, he⟩)
        · rw [show d + t.succ = d.succ + t by omega]
          refine ih _ U d.succ t hr ?_ ?_ ?_
          · exact fun y hy => hv y (mem_filter.mp hy).1
          · intro y hy
            obtain ⟨ys, ey⟩ := mem_filter.mp hy
            change a i (v y) ≠ 0 at ey
            have hiy : i ∉ b.filter (fun j => a j (v y) ≠ 0) := by simp [hi]
            have h := hw y ys
            rw [filter_insert, if_pos ey, card_insert_of_not_mem hiy] at h
            exact Nat.le_of_succ_le_succ h
          · intro y hy z hZ he
            obtain ⟨ys, ey⟩ := mem_filter.mp hy
            obtain ⟨zs, ez⟩ := mem_filter.mp hZ
            exact hd y ys z zs (by rw [Finset.forall_mem_insert]; exact ⟨iff_of_false ey ez, he⟩)

/-- Count incidences between centers and binary completions. -/
theorem incidences {C : Type*} (s : Finset X) (b : Finset C) (p : X → C → Prop)
    [∀ x c, Decidable (p x c)] (t n : ℕ) (hb : 0 < b.card)
    (hx : ∀ x ∈ s, b.card ≤ 2 ^ t * (b.filter (p x)).card)
    (hc : ∀ c ∈ b, (s.filter fun x => p x c).card ≤ n) :
    s.card ≤ 2 ^ t * n := by
  apply Nat.le_of_mul_le_mul_right _ hb
  calc
    s.card * b.card = ∑ _x ∈ s, b.card := by simp
    _ ≤ ∑ x ∈ s, 2 ^ t * (b.filter (p x)).card := Finset.sum_le_sum hx
    _ = 2 ^ t * ∑ c ∈ b, (s.filter fun x => p x c).card := by
      rw [← Finset.mul_sum]
      simp only [Finset.card_filter]
      rw [Finset.sum_comm]
    _ ≤ 2 ^ t * ∑ _c ∈ b, n := Nat.mul_le_mul_left _ (Finset.sum_le_sum hc)
    _ = 2 ^ t * n * b.card := by simp [Nat.mul_comm b.card, Nat.mul_assoc]

#print axioms incidences
#print axioms sparse
end ApexStrict
