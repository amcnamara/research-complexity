import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators

/- Exact mutual edges. A loop passes both tests, an isolate neither.
   We use head minus tail, so an initial source contributes -1. -/
namespace ForcedBit

open Finset

variable {V : Type*} [DecidableEq V] (S P : V → V)

def delta (v : V) : ℤ :=
  (if S (P v) = v then 1 else 0) - (if P (S v) = v then 1 else 0)

def Endpoint (v : V) : Prop :=
  (S (P v) = v ∧ P (S v) ≠ v) ∨ (P (S v) = v ∧ S (P v) ≠ v)

theorem endpoint_iff (v : V) : Endpoint S P v ↔ delta S P v ≠ 0 := by
  by_cases i : S (P v) = v <;> by_cases o : P (S v) = v <;>
    simp [Endpoint, delta, i, o]

theorem source (s : V) (hp : P s = s) (hs : S s ≠ s) (ho : P (S s) = s) :
    delta S P s = -1 := by
  simp [delta, hp, hs, ho]

variable [Fintype V]

-- The successor and predecessor are inverse only on active tails and heads.
theorem boundary (w : V → ℤ) :
    ∑ v, w v * delta S P v =
    ∑ u ∈ univ.filter (fun u => P (S u) = u), (w (S u) - w u) := by
  have heads :
      ∑ v ∈ univ.filter (fun v => S (P v) = v), w v =
      ∑ u ∈ univ.filter (fun u => P (S u) = u), w (S u) := by
    apply sum_nbij' P S
    · intro v hv
      simp [(mem_filter.mp hv).2]
    · intro u hu
      simp [(mem_filter.mp hu).2]
    · exact fun _ h => (mem_filter.mp h).2
    · exact fun _ h => (mem_filter.mp h).2
    · intro v hv
      rw [(mem_filter.mp hv).2]
  rw [sum_sub_distrib, ← heads, sum_filter, sum_filter, ← sum_sub_distrib]
  apply sum_congr rfl
  intro v _
  simp [delta, mul_sub]

theorem balance : ∑ v, delta S P v = 0 := by
  simpa using boundary S P (fun _ => 1)

theorem other (s : V) (h : delta S P s ≠ 0) :
    ∃ v, v ≠ s ∧ Endpoint S P v := by
  by_contra none
  apply h
  calc
    delta S P s = ∑ v, delta S P v := by
      symm
      apply sum_eq_single_of_mem s (mem_univ _)
      intro v _ ne
      by_contra hn
      exact none ⟨v, ne, (endpoint_iff S P v).mpr hn⟩
    _ = 0 := balance S P

-- The factor at the distinguished vertex is retained even for invalid sources.
theorem agreement (s : V) (w : V → ℤ) (b : ℤ)
    (same : ∀ v, v ≠ s → Endpoint S P v → w v = b) :
    ∑ v, w v * delta S P v = (w s - b) * delta S P s := by
  calc
    _ = ∑ v, (w v - b) * delta S P v := by
      simp only [sub_mul, sum_sub_distrib, ← mul_sum, balance, mul_zero, sub_zero]
    _ = _ := by
      apply sum_eq_single_of_mem s (mem_univ _)
      intro v _ ne
      by_cases hv : delta S P v = 0
      · simp [hv]
      · rw [same v ne ((endpoint_iff S P v).mpr hv), sub_self, zero_mul]

-- Each negatively signed endpoint adds exactly two to the unsigned count.
theorem correction (w : V → ℤ) :
    (∑ v, if delta S P v ≠ 0 then w v else 0) =
    (∑ v, w v * delta S P v) + 2 * ∑ v, if delta S P v = -1 then w v else 0 := by
  rw [mul_sum, ← sum_add_distrib]
  apply sum_congr rfl
  intro v _
  by_cases i : S (P v) = v <;> by_cases o : P (S v) = v <;>
    simp [delta, i, o]
  omega

theorem forced (s : V) (w : V → ℤ) (b : ℤ)
    (hp : P s = s) (hs : S s ≠ s) (ho : P (S s) = s)
    (blue : w s = 0) (same : ∀ v, v ≠ s → Endpoint S P v → w v = b) :
    (∃ v, v ≠ s ∧ Endpoint S P v ∧ w v = b) ∧
    (∑ u ∈ univ.filter (fun u => P (S u) = u), (w (S u) - w u)) = b ∧
    (∑ v, if delta S P v ≠ 0 then w v else 0) % 2 = b % 2 := by
  have start := source S P s hp hs ho
  obtain ⟨v, ne, hv⟩ := other S P s (by omega)
  have count : ∑ v, w v * delta S P v = b := by
    rw [agreement S P s w b same, blue, start]
    simp
  refine ⟨⟨v, ne, hv, same v ne hv⟩, (boundary S P w).symm.trans count, ?_⟩
  rw [correction, count]
  omega

#print axioms endpoint_iff
#print axioms source
#print axioms boundary
#print axioms balance
#print axioms other
#print axioms agreement
#print axioms correction
#print axioms forced

end ForcedBit
