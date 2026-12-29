import Mathlib.Combinatorics.Enumerative.DoubleCounting
import Mathlib.Tactic

/- One block coloring simultaneously preserves both ends of many pairs. -/
namespace Shared
open Finset
open scoped Classical

theorem colorBlocks {p m d : ℕ} (L R : Fin p → Finset (Fin m))
    (sep : ∀ i, Disjoint (L i) (R i))
    (few : ∀ i, (L i ∪ R i).card ≤ d) :
    ∃ I : Finset (Fin p), p ≤ I.card * 2^d ∧
      ∀ i ∈ I, ∀ j ∈ I, Disjoint (L i) (R j) := by
  let colors := (univ : Finset (Fin m)).powerset
  let ok (i : Fin p) (c : Finset (Fin m)) := L i ⊆ c ∧ Disjoint c (R i)
  have many (i : Fin p) (_hi : i ∈ univ) :
      2^(m-d) ≤ (colors.bipartiteAbove ok i).card := by
    let U := (univ : Finset (Fin m)) \ (L i ∪ R i)
    have size : m-d ≤ U.card := by
      unfold U
      rw [card_sdiff (subset_univ _),card_univ,Fintype.card_fin]
      exact Nat.sub_le_sub_left (few i) m
    refine (Nat.pow_le_pow_right (by decide : 0 < 2) size).trans ?_
    rw [← card_powerset]
    apply card_le_card_of_injOn (fun s => L i ∪ s)
    · intro s hs
      have sub : s ⊆ U := mem_powerset.mp hs
      refine (mem_bipartiteAbove ok).mpr ⟨mem_powerset.mpr (subset_univ _),
        subset_union_left, disjoint_left.mpr ?_⟩
      intro x hx hr
      rcases mem_union.mp hx with hl | h
      · exact disjoint_left.mp (sep i) hl hr
      · exact (mem_sdiff.mp (sub h)).2 (mem_union_right _ hr)
    · have recover (s) (hs : s ∈ U.powerset) : (L i ∪ s) \ L i = s := by
        ext x
        have out (h : x ∈ s) : x ∉ L i := by
          intro h'
          exact (mem_sdiff.mp ((mem_powerset.mp hs) h)).2 (mem_union_left _ h')
        simp only [mem_sdiff,mem_union]
        tauto
      intro s hs t ht eq
      exact (recover s hs).symm.trans ((congrArg (fun c => c \ L i) eq).trans (recover t ht))
  obtain ⟨c, _, best⟩ := exists_max_image colors
    (fun c => (univ.bipartiteBelow ok c).card) ⟨∅, mem_powerset.mpr (empty_subset _)⟩
  let I := univ.bipartiteBelow ok c
  refine ⟨I, ?_, ?_⟩
  · have count : p * 2^(m-d) ≤ 2^m * I.card := by
      have h := card_mul_le_card_mul ok many best
      simpa only [colors,card_univ,Fintype.card_fin,card_powerset] using h
    have e : m ≤ d + (m-d) := by omega
    apply Nat.le_of_mul_le_mul_right _ (show 0 < 2^(m-d) by positivity)
    refine count.trans ?_
    rw [mul_assoc,← pow_add,mul_comm I.card]
    exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide) e)
  · intro i hi j hj
    exact Disjoint.mono_left ((mem_bipartiteBelow ok).mp hi).2.1 ((mem_bipartiteBelow ok).mp hj).2.2

#print axioms colorBlocks

/-- Monochromatic rectangles for a public decision need a separate transcript
    on every diagonal and at least one further transcript. -/
theorem decisionCost {k b : ℕ} (pos : 0 < k)
    (label : (Fin k → Bool) → (Fin k → Bool) → Fin (2^b))
    (rect : ∀ x y u v, label x y = label u v → label x v = label x y)
    (answer : Fin (2^b) → Bool)
    (exactBit : ∀ x y, answer (label x y) = true ↔ x = y) :
    k + 1 ≤ b := by
  let diag := fun x => label x x
  have inj : Function.Injective diag := by
    intro x y same
    apply (exactBit x y).mp
    rw [rect x x y y same]
    exact (exactBit x x).mpr rfl
  let x : Fin k → Bool := fun _ => false
  let y : Fin k → Bool := fun _ => true
  have miss : ¬ Function.Surjective diag := by
    intro all
    obtain ⟨z,h⟩ := all (label x y)
    have eq : x = y := (exactBit x y).mp (by
      rw [← h]
      exact (exactBit z z).mpr rfl)
    have bad := congrFun eq ⟨0, pos⟩
    contradiction
  have lt := Fintype.card_lt_of_injective_not_surjective diag inj miss
  simp only [Fintype.card_fun,Fintype.card_fin,Fintype.card_bool] at lt
  exact Nat.lt_of_not_ge (fun ge => (Nat.not_le_of_gt lt) (Nat.pow_le_pow_right (by decide) ge))

#print axioms decisionCost
end Shared
