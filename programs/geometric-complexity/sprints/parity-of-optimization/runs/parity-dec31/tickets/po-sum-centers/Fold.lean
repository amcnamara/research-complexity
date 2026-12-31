import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.DivisionRing
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.Linarith

/- The compressed comparisons use one integer matrix for every trace.
   All row coordinates and comparison slopes may be taken over ℚ. -/
namespace FixedContributors

open Finset Module
variable {T G E : Type} [Fintype T] [Fintype G] [AddCommGroup E] [Module ℚ E]

def mix {n : ℕ} (row : G → E) (c : G → Fin n) : E :=
  ∑ j, (↑(c j).val : ℚ) • row j

/-- If all coefficient vectors were bad, the bad trace could replace
    one free coefficient in an injective encoding. -/
theorem avoid {n : ℕ} (room : Fintype.card T < n)
    (row : T → G → E) (U : T → Submodule ℚ E)
    (out : ∀ t, ∃ j, row t j ∉ U t) :
    ∃ c : G → Fin n, ∀ t, mix (row t) c ∉ U t := by
  classical
  by_contra! bad
  choose pivot outside using out
  choose label inside using bad
  let code : (G → Fin n) × Fin n → (G → Fin n) × T :=
    fun ⟨c,z⟩ => (Function.update c (pivot (label c)) z, label c)
  have inj : Function.Injective code := by
    rintro ⟨c,z⟩ ⟨d,w⟩ eq
    have same : label c = label d := congrArg Prod.snd eq
    have up : Function.update c (pivot (label c)) z =
        Function.update d (pivot (label d)) w := congrArg Prod.fst eq
    rw [← same] at up
    let p := pivot (label c)
    have rest : ∀ j, j ≠ p → c j = d j := by
      intro j hj
      simpa only [Function.update_of_ne (show j ≠ pivot (label c) from hj)] using
        congrFun up j
    have middle : c p = d p := by
      have hd := inside d
      rw [← same] at hd
      have sub := (U (label c)).sub_mem (inside c) hd
      unfold mix at sub
      rw [← sum_sub_distrib, sum_eq_single_of_mem p (mem_univ p)
        (by intros j _ h; rw [rest j h, sub_self]), ← sub_smul] at sub
      by_contra neq
      have nz : (↑(c p).val : ℚ) - ↑(d p).val ≠ 0 := by
        apply sub_ne_zero.mpr
        exact_mod_cast (show (c p).val ≠ (d p).val from fun e => neq (Fin.ext e))
      exact outside (label c) (((U (label c)).smul_mem_iff nz).mp sub)
    have cd : c = d := by
      funext j
      by_cases h : j = p
      · exact h.symm ▸ middle
      · exact rest j h
    have zw : z = w := by simpa only [Function.update_self] using congrFun up (pivot (label c))
    exact Prod.ext cd zw
  letI : NeZero n := ⟨ne_of_gt (lt_of_le_of_lt (Nat.zero_le _) room)⟩
  have le := Fintype.card_le_of_injective code inj
  rw [Fintype.card_prod, Fintype.card_prod, Fintype.card_fin] at le
  exact (Nat.not_lt_of_ge le) (Nat.mul_lt_mul_of_pos_left room Fintype.card_pos)

/-- No restriction on the number of prices, only on the number of
    possible tables of tied rows. One matrix works for all the tables. -/
theorem compress [FiniteDimensional ℚ E] {n r : ℕ} (room : Fintype.card T < n) (row : T → G → E)
    (rank : ∀ t, r ≤ finrank ℚ (Submodule.span ℚ (Set.range (row t)))) :
    ∃ A : Fin r → G → Fin n, ∀ t, LinearIndependent ℚ (fun i => mix (row t) (A i)) := by
  induction r with
  | zero =>
    exact ⟨Fin.elim0, fun _ => linearIndependent_empty_type⟩
  | succ k ih =>
    obtain ⟨A,ind⟩ := ih (fun t => (Nat.le_succ k).trans (rank t))
    let v := fun t i => mix (row t) (A i)
    let U := fun t => Submodule.span ℚ (Set.range (v t))
    have out : ∀ t, ∃ j, row t j ∉ U t := by
      intro t
      by_contra! all
      have le : Submodule.span ℚ (Set.range (row t)) ≤ U t := by
        apply Submodule.span_le.mpr
        rintro _ ⟨j,rfl⟩
        exact all j
      have upper : finrank ℚ (U t) ≤ k := by
        simpa only [Fintype.card_fin] using finrank_range_le_card (R := ℚ) (v t)
      exact Nat.not_succ_le_self k ((rank t).trans ((Submodule.finrank_mono le).trans upper))
    obtain ⟨c,fresh⟩ := avoid room row U out
    refine ⟨Fin.cons c A, fun t => ?_⟩
    have agree : (fun i : Fin (k+1) => mix (row t) ((Fin.cons c A : Fin (k+1) → G → Fin n) i)) =
        Fin.cons (mix (row t) c) (v t) := by
      funext i
      refine Fin.cases ?_ (fun j => ?_) i <;> simp [v]
    rw [agree]
    exact (ind t).fin_cons (fresh t)

omit [Module ℚ E] in
/-- Swapping the order of two children changes the selected slope
    exactly by the local tied row under the first-child convention. -/
theorem twins (l r : ℚ) (x y : E) :
    (if r ≤ l then x else y) - (if l ≤ r then y else x) =
    if l = r then x - y else 0 := by
  rcases lt_trichotomy l r with h|h|h
  · simp [h.le, h.ne, not_le.mpr h]
  · simp [h]
  · simp [h.le, h.ne', not_le.mpr h]

#print axioms avoid
#print axioms compress
#print axioms twins
end FixedContributors
