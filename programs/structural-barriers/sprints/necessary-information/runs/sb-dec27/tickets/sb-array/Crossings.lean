import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Two parts of the crossing argument. L and R mean incidence from the left
and right endpoints of one selected pair to an unmatched vertex.
The derivation of the numerical unit bounds from the graphs is separate. -/
namespace Crossings

variable {C X : Type}

/-- Two distinct colors with disjoint outside targets at each pair of
endpoints preclude any third color at either endpoint. -/
theorem no_third (L R : C → X → Prop)
    (noAug : ∀ {i j u v}, i ≠ j → L i u → R j v → u = v)
    {i j k : C} (ij : i ≠ j) (ki : k ≠ i) (kj : k ≠ j)
    {a b c d : X} (ab : a ≠ b) (ia : L i a) (ib : R i b)
    (jc : L j c) (jd : R j d) (x : X) : ¬ L k x ∧ ¬ R k x := by
  have ad := noAug ij ia jd
  have cb := noAug ij.symm jc ib
  constructor
  · intro h
    exact ab (ad.trans ((noAug kj h jd).symm.trans (noAug ki h ib)))
  · intro h
    exact ab ((noAug ki.symm ia h).trans ((noAug kj.symm jc h).symm.trans cb))

open Finset
/-- Every unused color must pay one unit more than the number of double
pairs. Ordinary pairs can receive one unit, double pairs at most four. -/
theorem excess {I : Type} [Fintype I] [Fintype C] [DecidableEq I]
    (D : Finset I) (units : I → C → ℕ)
    (need : ∀ c, D.card + 1 ≤ ∑ i, units i c)
    (capacity : ∀ i, ∑ c, units i c ≤ 1 + if i ∈ D then 3 else 0)
    (many : Fintype.card I + 1 ≤ Fintype.card C)
    (single : Fintype.card I = 1 → 3 ≤ Fintype.card C) : False := by
  have h : Fintype.card C * (D.card + 1) ≤ Fintype.card I + 3 * D.card := by
    calc
      _ = ∑ _c : C, (D.card + 1) := by simp
      _ ≤ ∑ c : C, ∑ i : I, units i c := sum_le_sum fun c _ => need c
      _ = ∑ i : I, ∑ c : C, units i c := sum_comm
      _ ≤ ∑ i : I, (1 + if i ∈ D then 3 else 0) := sum_le_sum fun i _ => capacity i
      _ = _ := by simp [sum_add_distrib, ← sum_filter, Nat.mul_comm]
  have hd : D.card ≤ Fintype.card I := card_le_univ D
  by_cases z : Fintype.card I = 0
  · have hz : D.card = 0 := by omega
    rw [hz] at h
    omega
  by_cases o : Fintype.card I = 1
  · nlinarith [single o]
  have hi : 2 ≤ Fintype.card I := by omega
  nlinarith [Nat.mul_le_mul_right D.card many, Nat.mul_le_mul_right D.card hi]

#print axioms no_third
#print axioms excess
end Crossings
