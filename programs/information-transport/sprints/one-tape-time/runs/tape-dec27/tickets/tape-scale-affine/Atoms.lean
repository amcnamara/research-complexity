import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Fintype.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
A finite version of the atom estimate for the translated law. The base word
and the target pattern are fixed. The two components of each sample vary.
-/

namespace AffineAtoms

open Finset Polynomial

variable {I K B : Type*} [Fintype I] [Field K] [Fintype K] [Fintype B]

def sign (s : Finset I) (x y : I → Bool) : ℤ :=
  ∏ i ∈ s, if x i = y i then (1 : ℤ) else -1

theorem inversion [DecidableEq I] (x y : I → Bool) :
    ∑ s ∈ (univ : Finset I).powerset, sign s x y =
      if x = y then (2 : ℤ) ^ Fintype.card I else 0 := by
  unfold sign
  rw [← prod_one_add]
  by_cases h : x = y
  · subst x
    simp [show (1 : ℤ) + 1 = 2 by decide]
  · rw [if_neg h]
    obtain ⟨i, hi⟩ := Function.ne_iff.mp h
    apply prod_eq_zero (mem_univ i)
    simp [hi]

omit [Fintype I] in
private theorem sign_le (s : Finset I) (x y : I → Bool) : sign s x y ≤ 1 := by
  have h : |sign s x y| = 1 := by
    classical
    induction s using Finset.induction_on with
    | empty => simp [sign]
    | @insert a s ha ih =>
      unfold sign at *
      rw [prod_insert ha]
      split <;> simp [ih]
  exact (le_abs_self _).trans h.le

/-- A nonzero evaluation allows a permutation of the mask seed that flips
the parity. The exceptional evaluations cost at most the formal degree. -/
theorem parity_bound (f : K → B → ℤ) (P : K[X]) (hn : P ≠ 0) (d : ℕ)
    (hd : P.natDegree ≤ d) (hb : ∀ a b, f a b ≤ 1)
    (hp : ∀ a, P.eval a ≠ 0 → ∃ e : Equiv.Perm B, ∀ b, f a (e b) = -f a b) :
    ∑ a, ∑ b, f a b ≤ (d : ℤ) * Fintype.card B := by
  classical
  have hs : ∀ a, P.eval a ≠ 0 → ∑ b, f a b = 0 := by
    intro a ha
    obtain ⟨e, he⟩ := hp a ha
    have hh := Fintype.sum_equiv e (fun b => -f a b) (f a) (fun b => (he b).symm)
    rw [sum_neg_distrib] at hh
    omega
  let roots := univ.filter fun a => P.eval a = 0
  have hc : roots.card ≤ d := by
    have sub : roots ⊆ P.roots.toFinset := by
      intro a ha
      rw [Multiset.mem_toFinset, Polynomial.mem_roots hn]
      exact (mem_filter.mp ha).2
    exact (card_le_card sub).trans ((Multiset.toFinset_card_le _).trans
      ((Polynomial.card_roots' P).trans hd))
  calc
    _ = ∑ a ∈ roots, ∑ b, f a b := by
      refine (sum_subset (filter_subset _ _) ?_).symm
      intro a ha hnot
      exact hs a fun h => hnot (mem_filter.mpr ⟨ha, h⟩)
    _ ≤ ∑ _ ∈ roots, ∑ _ : B, (1 : ℤ) :=
      sum_le_sum fun a _ => sum_le_sum fun b _ => hb a b
    _ = (roots.card : ℤ) * Fintype.card B := by simp
    _ ≤ _ := mul_le_mul_of_nonneg_right (by exact_mod_cast hc) (by simp)

/-- For each nonempty parity on independent rows the powering construction
supplies one formal polynomial, together with the flip at each nonroot. -/
theorem atom [DecidableEq I] (out : K × B → I → Bool) (y : I → Bool) (d : ℕ)
    (hyp : ∀ s : Finset I, s ≠ ∅ → ∃ P : K[X], P ≠ 0 ∧ P.natDegree ≤ d ∧
      ∀ a, P.eval a ≠ 0 → ∃ e : Equiv.Perm B,
        ∀ b, sign s (out (a, e b)) y = -sign s (out (a, b)) y) :
    #{z | out z = y} * 2 ^ Fintype.card I ≤
      Fintype.card K * Fintype.card B +
      (2 ^ Fintype.card I - 1) * (d * Fintype.card B) := by
  classical
  let masks := (univ : Finset I).powerset
  let total := fun s => ∑ z, sign s (out z) y
  have h0 : total ∅ = (Fintype.card K : ℤ) * Fintype.card B := by
    simp [total, sign, Fintype.card_prod]
  have bounds : ∀ s ∈ masks.erase ∅, total s ≤ (d : ℤ) * Fintype.card B := by
    intro s hs
    obtain ⟨P, hn, hd, hp⟩ := hyp s (mem_erase.mp hs).1
    dsimp [total]
    rw [Fintype.sum_prod_type]
    exact parity_bound (fun a b => sign s (out (a, b)) y) P hn d hd
      (fun a b => sign_le _ _ _) hp
  have hi : (#{z | out z = y} : ℤ) * (2 : ℤ) ^ Fintype.card I =
      ∑ s ∈ masks, total s := by
    dsimp [total, masks]
    rw [sum_comm]
    simp_rw [inversion]
    rw [← sum_filter]
    simp
  have he : ∅ ∈ masks := by simp [masks]
  have hr : (#{z | out z = y} : ℤ) * (2 : ℤ) ^ Fintype.card I ≤
      (Fintype.card K : ℤ) * Fintype.card B +
      (((2 ^ Fintype.card I - 1 : ℕ) : ℤ) * (d * (Fintype.card B : ℤ))) := by
    rw [hi, ← sum_erase_add _ total he, h0, add_comm]
    apply add_le_add_left
    refine (sum_le_card_nsmul _ _ _ bounds).trans ?_
    rw [nsmul_eq_mul, card_erase_of_mem he]
    simp [masks]
  exact_mod_cast hr

#print axioms inversion
#print axioms parity_bound
#print axioms atom

end AffineAtoms
