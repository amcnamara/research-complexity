import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
Deterministic list in histories.md. Newest action first, as in Histories.lean.
One field point works simultaneously at every layer of a given input.
-/

namespace TotalDeletions
open Polynomial Finset

variable {A F : Type} [Field F] (c : A → F)

noncomputable def tracePoly : List A → F[X]
  | [] => 0
  | a :: p => tracePoly p * X + C (c a)

def location (z : F) : List A → F
  | [] => 0
  | a :: p => location z p * z + c a

theorem value (z : F) (p : List A) : (tracePoly c p).eval z = location c z p := by
  induction p with
  | nil => simp [tracePoly, location]
  | cons a p ih => simp [tracePoly, location, ih]

theorem degree_bound (p : List A) : (tracePoly c p).natDegree ≤ p.length := by
  induction p with
  | nil => simp [tracePoly]
  | cons a p ih =>
    rw [tracePoly, List.length_cons]
    apply natDegree_add_le_of_degree_le
    · exact natDegree_mul_le_of_le ih (by simp)
    · simp

theorem read_back (inj : Function.Injective c) {p q : List A}
    (len : p.length = q.length) (same : tracePoly c p = tracePoly c q) : p = q := by
  induction p generalizing q with
  | nil => simpa using len.symm
  | cons a p ih =>
    cases q with
    | nil => simp at len
    | cons b q =>
      rw [tracePoly, tracePoly] at same
      have head := congrArg (fun f : F[X] => f.coeff 0) same
      simp at head
      have h : a = b := inj head
      subst b
      have tail : tracePoly c p = tracePoly c q :=
        mul_right_cancel₀ X_ne_zero (add_right_cancel same)
      rw [ih (by simpa using len) tail]

omit [Field F] in theorem union_cost {D : Type} [DecidableEq F] (U : Finset D) (sets : D → Finset F)
    (w d : ℕ) (hu : U.card ≤ w) (small : ∀ a ∈ U, (sets a).card ≤ d) :
    (U.biUnion sets).card ≤ w * d := by
  apply card_biUnion_le.trans
  calc
    _ ≤ ∑ _a ∈ U, d := sum_le_sum small
    _ = U.card * d := by simp
    _ ≤ _ := Nat.mul_le_mul_right _ hu

theorem isolates [Fintype F] (inj : Function.Injective c) (r W : ℕ)
    (large : r ^ 2 * W ^ 2 < Fintype.card F)
    (L : ℕ → Finset (List A))
    (width : ∀ i < r, (L (i+1)).card ≤ W)
    (lengths : ∀ i < r, ∀ p ∈ L (i+1), p.length = i+1) :
    ∃ z : F, ∀ i < r, ∀ p ∈ L (i+1), ∀ q ∈ L (i+1),
      location c z p = location c z q → p = q := by
  classical
  let bad := fun p q => (tracePoly c p - tracePoly c q).roots.toFinset
  let badAt := fun i => (L (i+1)).biUnion fun p => (L (i+1)).biUnion (bad p)
  have step (i : ℕ) (hi : i ∈ range r) : (badAt i).card ≤ W * (W * r) := by
    have lt := mem_range.mp hi
    apply union_cost _ _ _ _ (width i lt)
    intro p hp
    apply union_cost _ _ _ _ (width i lt)
    intro q hq
    have dp := degree_bound c p
    have dq := degree_bound c q
    rw [lengths i lt p hp] at dp
    rw [lengths i lt q hq] at dq
    exact (Multiset.toFinset_card_le _).trans ((card_roots' _).trans
      ((natDegree_sub_le _ _).trans (max_le (dp.trans lt) (dq.trans lt))))
  have bound : ((range r).biUnion badAt).card < (univ : Finset F).card := by
    apply lt_of_le_of_lt (union_cost _ _ r _ (by simp) step)
    rw [card_univ]
    have product : r * (W * (W * r)) = r ^ 2 * W ^ 2 := by
      rw [pow_two, pow_two]
      ac_rfl
    exact product ▸ large
  obtain ⟨z, _, hz⟩ := exists_mem_not_mem_of_card_lt_card bound
  refine ⟨z, ?_⟩
  intro i hi p hp q hq collide
  refine Classical.byContradiction fun distinct => ?_
  have ne : tracePoly c p - tracePoly c q ≠ 0 :=
    sub_ne_zero.mpr fun eq => distinct (read_back c inj
      ((lengths i hi p hp).trans (lengths i hi q hq).symm) eq)
  apply hz
  refine mem_biUnion.mpr ⟨i, mem_range.mpr hi, mem_biUnion.mpr
    ⟨p, hp, mem_biUnion.mpr ⟨q, hq, ?_⟩⟩⟩
  apply Multiset.mem_toFinset.mpr
  apply (mem_roots ne).mpr
  rw [IsRoot, eval_sub, value, value, collide, sub_self]

#print axioms TotalDeletions.read_back
#print axioms TotalDeletions.isolates

end TotalDeletions
