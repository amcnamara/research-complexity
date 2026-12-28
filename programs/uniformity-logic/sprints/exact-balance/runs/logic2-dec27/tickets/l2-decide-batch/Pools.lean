import Mathlib.Algebra.Polynomial.Roots
import Mathlib.NumberTheory.Bertrand
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SparseBatch
open Finset Polynomial

theorem primeInterval (U : ℕ) (hu : 0 < U) :
    ∃ q, q.Prime ∧ U < q ∧ q ≤ 2 * U :=
  Nat.exists_prime_lt_and_le_two_mul U (by omega)

-- Work over the actual evaluation domain. Equal values lie among
-- the roots of the nonzero difference.
theorem agreements {F : Type*} [Field F] (f g : F[X]) (D : ℕ)
    (diff : f ≠ g) (df : f.natDegree ≤ D) (dg : g.natDegree ≤ D)
    (s : Finset F) (same : ∀ x ∈ s, f.eval x = g.eval x) :
    s.card ≤ D := by
  classical
  have ne := sub_ne_zero.mpr diff
  have sub : s ⊆ (f-g).roots.toFinset := by
    intro x hx
    apply Multiset.mem_toFinset.mpr
    apply (Polynomial.mem_roots ne).mpr
    change (f-g).eval x = 0
    rw [Polynomial.eval_sub, same x hx, sub_self]
  exact (card_le_card sub).trans ((Multiset.toFinset_card_le _).trans
    ((card_roots' _).trans (natDegree_sub_le _ _ |>.trans (max_le df dg))))

-- For a fixed low label, hit x i records collision with i at x.
-- No search for a favorable x is needed by the decoder.
theorem light (points bad : Finset ℕ) (hit : ℕ → ℕ → Prop)
    [DecidableRel hit] (d cap : ℕ) (ne : points.Nonempty)
    (pair : ∀ i ∈ bad, (points.filter (fun x => hit x i)).card ≤ d)
    (budget : bad.card*d ≤ points.card*cap) :
    ∃ x ∈ points, (bad.filter (hit x)).card ≤ cap := by
  by_contra! dense
  have eq : ∑ x ∈ points, (bad.filter (hit x)).card =
      ∑ i ∈ bad, (points.filter (fun x => hit x i)).card := by
    simp only [card_filter]
    exact sum_comm
  have lt : points.card*cap < bad.card*d := by
    calc
      _ = ∑ _x ∈ points, cap := (sum_const_nat (fun _ _ => rfl)).symm
      _ < ∑ x ∈ points, (bad.filter (hit x)).card :=
        sum_lt_sum_of_nonempty ne dense
      _ = _ := eq
      _ ≤ ∑ _i ∈ bad, d := sum_le_sum pair
      _ = _ := sum_const_nat (fun _ _ => rfl)
  omega

-- A slot is a table and a unary length, counted once. Restrict to
-- used slots when defining yes and corrupt. Hits inside the middle
-- may be arbitrary on all pools meeting the exceptional set.
theorem low (slots : ℕ → Finset ℕ) (over yes corrupt : Finset ℕ)
    (i D R : ℕ) (outside : i ∉ over)
    (pair : ∀ j ∈ over, j ≠ i → (slots i ∩ slots j).card ≤ D*R)
    (valid : ∀ s ∈ yes, s ∈ corrupt ∨ ∃ j ∈ over, s ∈ slots j)
    (weight : 0 < (slots i).card)
    (sparse : 8*(over.card*(D*R)) ≤ (slots i).card)
    (few : 4*corrupt.card ≤ (slots i).card) :
    2*(slots i ∩ yes).card < (slots i).card := by
  let blocked := over.biUnion (fun j => slots i ∩ slots j)
  have sub : slots i ∩ yes ⊆ corrupt ∪ blocked := by
    intro s hs
    obtain ⟨hi, hy⟩ := mem_inter.mp hs
    rcases valid s hy with hc | ⟨j, hj, hs⟩
    · exact mem_union_left _ hc
    · exact mem_union_right _ (mem_biUnion.mpr ⟨j, hj, mem_inter.mpr ⟨hi, hs⟩⟩)
  have count : blocked.card ≤ over.card*(D*R) := by
    calc
      _ ≤ ∑ j ∈ over, (slots i ∩ slots j).card := card_biUnion_le
      _ ≤ ∑ _j ∈ over, D*R :=
        sum_le_sum (fun j hj => pair j hj (fun eq => outside (eq ▸ hj)))
      _ = _ := sum_const_nat (fun _ _ => rfl)
  have total := (card_le_card sub).trans (card_union_le corrupt blocked)
  omega

theorem high (slots yes corrupt : Finset ℕ)
    (valid : ∀ s ∈ slots, s ∈ corrupt ∨ s ∈ yes)
    (weight : 0 < slots.card) (few : 4*corrupt.card ≤ slots.card) :
    slots.card < 2*(slots ∩ yes).card := by
  have sub : slots ⊆ corrupt ∪ (slots ∩ yes) := by
    intro s hs
    rcases valid s hs with hc | hy
    · exact mem_union_left _ hc
    · exact mem_union_right _ (mem_inter.mpr ⟨hs, hy⟩)
  have total := (card_le_card sub).trans (card_union_le corrupt (slots ∩ yes))
  omega

-- Whole copies of the q-by-q matrix in a concatenation of table shells.
theorem copies (q m B R : ℕ) (fits : q*q ≤ m*B)
    (last : m*B < (R+1)*(q*q)) :
    0 < R ∧ m*B ≤ 2*q*(q*R) := by
  have r : 0 < R := by
    by_contra! h
    rw [show R = 0 by omega, zero_add, one_mul] at last
    omega
  refine ⟨r, last.le.trans ?_⟩
  calc
    _ ≤ (2*R)*(q*q) := Nat.mul_le_mul_right _ (by omega)
    _ = _ := by ring

theorem noise (q m B R E : ℕ) (hq : 0 < q)
    (packed : m*B ≤ 2*q*(q*R)) (budget : 8*q*E ≤ B) :
    4*(m*E) ≤ q*R := by
  apply Nat.le_of_mul_le_mul_left _ (show 0 < 2*q by omega)
  calc
    _ = m*(8*q*E) := by ring
    _ ≤ m*B := Nat.mul_le_mul_left _ budget
    _ ≤ _ := packed

#print axioms primeInterval
#print axioms agreements
#print axioms light
#print axioms low
#print axioms high
#print axioms copies
#print axioms noise
end SparseBatch
