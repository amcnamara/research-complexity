import ScaleUses

/-! Direct charges on paths that can already be distinguished by
their exposed address bits. The time for a fixed scale is forced. -/

namespace PartialRead
open Finset

theorem geometric (n k : ℕ) :
    ∑ e ∈ levels n k, 2^(n-e) ≤ 2*2^k := by
  have sub : (levels n k).image (fun e => n-e) ⊆ range (k+1) := by
    intro i hi
    obtain ⟨e, he, rfl⟩ := mem_image.mp hi
    have := mem_Ico.mp he
    exact mem_range.mpr (by omega)
  have h (m : ℕ) : ∑ j ∈ range m, 2^j ≤ 2^m := by
    induction m with
    | zero => simp
    | succ m ih => rw [sum_range_succ, pow_succ]; omega
  calc
    _ = ∑ j ∈ (levels n k).image (fun e => n-e), 2^j := by
      rw [sum_image]
      intro a ha b hb
      have := mem_Ico.mp ha
      have := mem_Ico.mp hb
      omega
    _ ≤ ∑ j ∈ range (k+1), 2^j := sum_le_sum_of_subset sub
    _ ≤ 2*2^k := by rw [Nat.mul_comm, ← pow_succ]; exact h _

variable {I V : Type} [DecidableEq I] [Fintype V]

def bill (n k : ℕ) (r : V → ℕ) (D : V → Finset I) (i : I) (t : ℕ) :=
  ∑ v, if i ∈ D v then
    ∑ e ∈ levels n k, if r v + 5*2^e = t then 2^(n-e) else 0
  else 0

lemma charge (n k : ℕ) (r : V → ℕ) (D : V → Finset I) (i : I) (v : V)
    (hi : i ∈ D v) (e : ℕ) (he : e ∈ levels n k) :
    2^(n-e) ≤ bill n k r D i (r v + 5*2^e) := by
  unfold bill
  refine le_trans ?_ (single_le_sum (fun _ _ => Nat.zero_le _) (mem_univ v))
  rw [if_pos hi]
  refine le_trans ?_ (single_le_sum (fun _ _ => Nat.zero_le _) he)
  simp

theorem direct (n k T : ℕ) (G : Finset I) (r : V → ℕ) (D : V → Finset I)
    (hk : k ≤ n) (inc : ∀ v, (D v).card ≤ 2^(n-k)) :
    ∑ t ∈ range (T+1), ∑ i ∈ G, bill n k r D i t ≤
    Fintype.card V * (2*2^n) := by
  let g := fun v t => ∑ e ∈ levels n k, if r v + 5*2^e = t then 2^(n-e) else 0
  have cost (v : V) : ∑ t ∈ range (T+1), g v t ≤ 2*2^k := by
    unfold g
    rw [sum_comm]
    refine le_trans ?_ (geometric n k)
    refine sum_le_sum fun e _ => ?_
    rw [sum_ite_eq]
    split
    · exact le_rfl
    exact Nat.zero_le _
  let paid := fun v i t => if i ∈ D v then g v t else 0
  have one (v : V) : ∑ t ∈ range (T+1), ∑ i ∈ G, paid v i t ≤ 2*2^n := by
    have count : (G.filter fun i => i ∈ D v).card ≤ 2^(n-k) :=
      (card_le_card (fun _ hi => (mem_filter.mp hi).2)).trans (inc v)
    unfold paid
    simp only [← sum_filter, sum_const, nsmul_eq_mul, Nat.cast_id, ← Finset.mul_sum]
    exact (Nat.mul_le_mul count (cost v)).trans (by
      rw [Nat.mul_left_comm, Nat.pow_sub_mul_pow 2 hk])
  have all := sum_le_sum (s := univ) fun v _ => one v
  rw [sum_const, nsmul_eq_mul, Nat.cast_id, card_univ, sum_comm] at all
  refine le_trans ?_ all
  apply sum_le_sum
  intro t _
  rw [sum_comm]
  exact le_rfl

#print axioms direct
end PartialRead
