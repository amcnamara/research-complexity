import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.LinearCombination

/- Finite lemmas for the intact supplier test. Arithmetic and circuit
   encodings are separate from these finite incidence hypotheses. -/
namespace Intact
open Finset Polynomial

variable {ι D 𝔽 : Type} [Field 𝔽]

/-- Repeatedly pick an index missing less than a specified number of units.
    The proof uses no replacement or independence convention on the output. -/
theorem shortCover [DecidableEq ι] (I : Finset ι) (hne : I.Nonempty)
    (miss : D → ι → Prop)
    [∀ d, DecidablePred (miss d)] (J : ℕ) (l : ℕ)
    (U : Finset D)
    (inc : ∀ d ∈ U, (I.filter (miss d)).card * J ≤ I.card)
    (small : U.card < J ^ l) :
    ∃ T : Finset ι, T ⊆ I ∧ T.card ≤ l ∧ ∀ d ∈ U, ∃ i ∈ T, ¬ miss d i := by
  classical
  induction l generalizing U with
  | zero =>
    have h : U = ∅ := card_eq_zero.mp (by simpa using small)
    exact ⟨∅, empty_subset _, by simp, by simp [h]⟩
  | succ l ih =>
    let bad (i : ι) := U.filter fun d => miss d i
    have sum : (∑ i ∈ I, (bad i).card) * J ≤ U.card * I.card := by
      calc
        _ = (∑ i ∈ I, ∑ d ∈ U, if miss d i then 1 else 0) * J := by
          simp [bad, ← sum_filter]
        _ = ∑ d ∈ U, (I.filter (miss d)).card * J := by
          rw [sum_comm, sum_mul]
          simp [← sum_filter]
        _ ≤ ∑ _d ∈ U, I.card := sum_le_sum inc
        _ = _ := by simp
    have pick : ∃ i ∈ I, (bad i).card < J ^ l := by
      by_contra! h
      have lb : I.card * J ^ l ≤ ∑ i ∈ I, (bad i).card := by
        simpa using (sum_le_sum h : ∑ _i ∈ I, J ^ l ≤ ∑ i ∈ I, (bad i).card)
      have badLt := (Nat.mul_le_mul_right J lb).trans sum
      rw [mul_assoc, ← pow_succ, mul_comm U.card] at badLt
      exact (not_le.mpr (Nat.mul_lt_mul_of_pos_left small (card_pos.mpr hne))) badLt
    obtain ⟨i, hi, bi⟩ := pick
    obtain ⟨T, sub, len, cov⟩ := ih (bad i)
      (fun d hd => inc d (mem_filter.mp hd).1) bi
    refine ⟨insert i T, insert_subset hi sub, (card_insert_le _ _).trans
      (Nat.succ_le_succ len), ?_⟩
    intro d hd
    by_cases h : miss d i
    · obtain ⟨j, hj, ok⟩ := cov d (mem_filter.mpr ⟨hd,h⟩)
      exact ⟨j, mem_insert_of_mem hj, ok⟩
    exact ⟨i, mem_insert_self _ _, h⟩

/-- The enable predicate is evaluated on that very supplier.
    An unexposed difference cannot introduce a false bit. -/
theorem gatedBit (T : Finset ι) (changed : Prop)
    (v : Prop) (supplier : ι → Prop) (onV onY : ι → Prop)
    (nonzero : v → changed)
    (covered : changed → ∃ i ∈ T, onV i)
    (flags : ∀ i ∈ T, onV i ↔ onY i)
    (raw : ∀ i ∈ T, onY i → (supplier i ↔ v)) :
    v ↔ ∃ i ∈ T, onY i ∧ supplier i := by
  constructor
  · intro hv
    obtain ⟨i, hi, det⟩ := covered (nonzero hv)
    have h := (flags i hi).mp det
    exact ⟨i, hi, h, (raw i hi h).mpr hv⟩
  · rintro ⟨i, hi, h, bit⟩
    exact (raw i hi h).mp bit

/-- A pair of supplier discrepancies with disjoint sets of roots whose
    total exceeds r determines the decomposition of their difference. -/
theorem pairUnique [DecidableEq ι] (A B : Finset ι) (dis : Disjoint A B)
    (point : ι → 𝔽) (inj : Function.Injective point)
    (r : ℕ) (many : r < A.card + B.card)
    (a b a' b' : 𝔽[X]) (da : a.natDegree ≤ r) (da' : a'.natDegree ≤ r)
    (ha : ∀ i ∈ A, a.eval (point i) = 0)
    (ha' : ∀ i ∈ A, a'.eval (point i) = 0)
    (hb : ∀ i ∈ B, b.eval (point i) = 0)
    (hb' : ∀ i ∈ B, b'.eval (point i) = 0)
    (same : a - b = a' - b') : a = a' ∧ b = b' := by
  classical
  have cross : a - a' = b - b' := by linear_combination same
  have zero : a - a' = 0 := by
    by_contra ne
    have deg : (a - a').natDegree ≤ r :=
      (natDegree_sub_le a a').trans (max_le da da')
    have num : ((A ∪ B).image point).card ≤ (a - a').natDegree := by
      apply Polynomial.card_le_degree_of_subset_roots
      intro x hx
      obtain ⟨i, hi, rfl⟩ := mem_image.mp hx
      apply (Polynomial.mem_roots ne).mpr
      change (a - a').eval (point i) = 0
      rcases mem_union.mp hi with h|h
      · rw [eval_sub, ha i h, ha' i h, sub_zero]
      rw [cross, eval_sub, hb i h, hb' i h, sub_zero]
    rw [card_image_of_injective _ inj, card_union_of_disjoint dis] at num
    exact (not_le.mpr many) (num.trans deg)
  exact ⟨sub_eq_zero.mp zero, sub_eq_zero.mp (cross.symm.trans zero)⟩

/-- A budget on direct uses can be averaged over the clean choices.
    The two sets of objects may also be required frame enables and columns. -/
theorem incidentBound (E : Finset ι) (U : Finset D)
    (incident : ι → D → Prop) [∀ i d, Decidable (incident i d)]
    (k p : ℕ)
    (protect : ∀ d ∈ U, k ≤ (E.filter fun i => incident i d).card)
    (price : ∀ i ∈ E, (U.filter (incident i)).card ≤ p) :
    U.card * k ≤ E.card * p := by
  calc
    _ = ∑ _d ∈ U, k := by simp
    _ ≤ ∑ d ∈ U, (E.filter fun i => incident i d).card := sum_le_sum protect
    _ = ∑ d ∈ U, ∑ i ∈ E, if incident i d then 1 else 0 := by simp [← sum_filter]
    _ = ∑ i ∈ E, (U.filter (incident i)).card := by
      rw [sum_comm]
      simp [← sum_filter]
    _ ≤ ∑ _i ∈ E, p := sum_le_sum price
    _ = _ := by simp

/-- Constant pin accounting. The second inequality counts gates with two
    fixed inputs again, since their outputs each supply a further pin. -/
theorem slicePrice (m g j pins size reduced c t f : ℕ)
    (supply : m + j ≤ pins) (slots : pins ≤ g + j)
    (eliminate : reduced + g ≤ size) (budget : size ≤ c + t + 3)
    (fresh : t + 1 + f ≤ m) : reduced + f ≤ c + 2 := by omega

#print axioms incidentBound
#print axioms slicePrice
#print axioms shortCover
#print axioms gatedBit
#print axioms pairUnique
end Intact
