import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.Tactic.Linarith

namespace PermutedRim

/-- Global moments suffice on any support of at most k chunks, with an
    arbitrary number of field symbols per chunk. -/
theorem sparse {I J K : Type} [Fintype I] [Field K] (k : ℕ)
    (a : I → K) (ha : Function.Injective a) (v : I → J → K)
    (s : Finset I) (small : s.card ≤ k)
    (outside : ∀ i, i ∉ s → ∀ j, v i j = 0)
    (vanish : ∀ j, ∀ p : ℕ, p < k → (∑ i, v i j * a i ^ p) = 0) :
    ∀ i j, v i j = 0 := by
  classical
  let e := (Fintype.equivFin s).symm
  have emb : Function.Injective (fun t => a (e t).val) :=
    ha.comp (Subtype.val_injective.comp e.injective)
  intro i j
  by_cases hi : i ∈ s
  · have aux : (fun t => v (e t).val j) = 0 := by
      apply Matrix.eq_zero_of_forall_pow_sum_mul_pow_eq_zero emb
      intro p
      have hp : p.val < k := lt_of_lt_of_le p.isLt (by simpa using small)
      calc
        _ = ∑ x : s, v x.val j * a x.val ^ p.val :=
          Equiv.sum_comp e (fun x : s => v x.val j * a x.val ^ p.val)
        _ = ∑ x ∈ s, v x j * a x ^ p.val := Finset.sum_attach s (fun x => v x j * a x ^ p.val)
        _ = ∑ x, v x j * a x ^ p.val := by
          refine Finset.sum_subset (Finset.subset_univ _) ?_
          intro x _ hx
          rw [outside x hx j, zero_mul]
        _ = 0 := vanish j p.val hp
    simpa using congrFun aux (e.symm ⟨i, hi⟩)
  · exact outside i hi j

/-- The two lists use one seed. No independence hypothesis enters. -/
theorem common {T : Type} [Fintype T] (globalHit localHit : T → Bool)
    (sparseCase : Prop)
    (hg : sparseCase → 15 * Fintype.card T ≤ 16 * ∑ i, (globalHit i).toNat)
    (hl : ¬sparseCase → 11 * Fintype.card T ≤ 16 * ∑ i, (localHit i).toNat) :
    2 * Fintype.card T ≤ 3 * ∑ i, (globalHit i || localHit i).toNat := by
  have left : ∀ x y : Bool, x.toNat ≤ (x || y).toNat := by decide
  have right : ∀ x y : Bool, y.toNat ≤ (x || y).toNat := by decide
  by_cases hs : sparseCase
  · have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => left (globalHit i) (localHit i))
    linarith only [h, hg hs, Nat.zero_le (Fintype.card T)]
  · have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => right (globalHit i) (localHit i))
    linarith only [h, hl hs, Nat.zero_le (Fintype.card T)]

#print axioms sparse
#print axioms common
end PermutedRim
